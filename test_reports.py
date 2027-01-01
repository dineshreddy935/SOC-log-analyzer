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
