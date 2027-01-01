import csv
import json
import re

SSH = re.compile(r"\bsshd(?:-session)?(?:\[\d+\])?: Failed (?:password|publickey) for (?:invalid user )?\S+ from (\S+) port \d+\b")

from argparse import ArgumentParser
from collections import Counter
from ipaddress import IPv4Address
from pathlib import Path

LOG_FILE = Path(__file__).with_name("sample_logs.txt")


def summarize(lines):
    counts = Counter()
    events = skipped = 0
    for line in lines:
        if not line.strip():
            continue
        events += 1
        _, marker, fields = line.partition("[FAILED LOGIN]")
        ssh = SSH.search(line)
        if ssh:
            ips = [ssh.group(1)]
        elif marker:
            ips = [s[3:] for s in fields.split() if s.startswith("ip=")]
        else:
            continue
        if len(ips) != 1:
            skipped += 1
            continue
        try:
            address = IPv4Address(ips[0])
        except ValueError:
            skipped += 1
            continue
        counts[str(address)] += 1
    return events, counts, skipped


def analyze_logs(path=LOG_FILE, threshold=3, output=None):
    with path.open(encoding="utf-8") as stream:
        events, counts, skipped = summarize(stream)
    if output:
        rows = [{"ip": ip, "attempts": n, "flagged": n >= threshold}
                for ip, n in counts.most_common()]
        if output.suffix.lower() not in (".json", ".csv"):
            raise ValueError("Use a .json or .csv filename")
        with output.open("x", encoding="utf-8", newline="") as report:
            if output.suffix.lower() == ".json":
                json.dump(rows, report, indent=2)
            else:
                writer = csv.DictWriter(report, fieldnames=["ip", "attempts", "flagged"])
                writer.writeheader()
                writer.writerows(rows)
    print("SOC LOG ANALYZER")
    print(f"Total events: {events}")
    print(f"Failed logins: {sum(counts.values())}")
    print(f"Skipped failures with missing, invalid or ambiguous IPv4: {skipped}")
    for ip, count in counts.most_common():
        status = "SUSPICIOUS" if count >= threshold else "Below threshold"
        print(f"{ip}: {count} attempts - {status}")
    if not counts:
        print("No failed logins with valid IPv4 addresses.")
    print("Repeated failures do not prove an attack.")


if __name__ == "__main__":
    parser = ArgumentParser(description="Count failed logins by IPv4 address.")
    parser.add_argument("path", type=Path, nargs="?", default=LOG_FILE)
    parser.add_argument("--threshold", type=int, default=3)
    parser.add_argument("--output", type=Path, help="New .json or .csv report")
    args = parser.parse_args()
    if args.threshold < 1:
        parser.error("threshold must be positive")
    try:
        analyze_logs(args.path, args.threshold, args.output)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
