from contextlib import redirect_stdout
import csv
import io
import json
from pathlib import Path
import tempfile
import unittest

from analyzer import analyze_logs, summarize


class ReportTests(unittest.TestCase):
    def test_ssh(self):
        with Path("sample_ssh.log.txt").open() as source:
            self.assertEqual(summarize(source), (4, {"192.0.2.8": 3}, 0))

    def test_reports(self):
        with tempfile.TemporaryDirectory() as folder, redirect_stdout(io.StringIO()):
            for ext in ["csv", "json"]:
                target = Path(folder) / ("report." + ext)
                analyze_logs(output=target)
                with target.open() as stream:
                    rows = list(csv.DictReader(stream)) if ext == "csv" else json.load(stream)
                self.assertEqual([int(r["attempts"]) for r in rows], [3, 2])
                with self.assertRaises(FileExistsError):
                    analyze_logs(output=target)

    def test_mixed_ssh_and_sample_formats(self):
        mixed = "\n".join(
            [
                "Jan  1 10:02:00 lab sshd[100]: Failed password for invalid user demo from 192.0.2.8 port 51000 ssh2",
                "2026-10-11 09:01:10 [FAILED LOGIN] user=admin ip=192.0.2.8",
                "Jan  1 10:04:00 lab sshd[102]: Accepted password for demo from 198.51.100.6 port 51002 ssh2",
                "",
                "2026-10-11 09:01:15 [FAILED LOGIN] user=admin ip=999.0.0.1",
            ]
        )
        total, counts, skipped = summarize(io.StringIO(mixed))
        self.assertEqual(total, 4)
        self.assertEqual(counts, {"192.0.2.8": 2})
        self.assertEqual(skipped, 1)
