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
        if not marker:
            continue
        ips = [s[3:] for s in fields.split() if s.startswith("ip=")]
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


def analyze_logs(path=LOG_FILE, threshold=3):
    with path.open(encoding="utf-8") as stream:
        events, counts, skipped = summarize(stream)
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
    args = parser.parse_args()
    if args.threshold < 1:
        parser.error("threshold must be positive")
    try:
        analyze_logs(args.path, args.threshold)
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
