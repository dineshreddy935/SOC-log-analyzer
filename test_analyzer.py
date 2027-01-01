import unittest
from contextlib import redirect_stdout
from io import StringIO

from analyzer import analyze_logs, summarize


class AnalyzerTests(unittest.TestCase):
    def test_sample(self):
        with redirect_stdout(StringIO()) as out:
            analyze_logs()
        for phrase in ("Total events: 7", "Failed logins: 5",
                       "203.0.113.10: 3 attempts - SUSPICIOUS",
                       "198.51.100.5: 2 attempts - Below threshold"):
            self.assertIn(phrase, out.getvalue())

    def test_threshold(self):
        with redirect_stdout(StringIO()) as out:
            analyze_logs(threshold=4)
        self.assertNotIn("SUSPICIOUS", out.getvalue())

    def test_invalid_fields(self):
        for field in ("ip=999.0.0.1", "ip=1.2.3.4x", "user=test",
                      "ip=1.2.3.4 ip=5.6.7.8", "ip=::1"):
            with self.subTest(field=field):
                self.assertEqual(summarize(["[FAILED LOGIN] " + field]), (1, {}, 1))

    def test_blank_and_success(self):
        self.assertEqual(summarize([" ", "[SUCCESS LOGIN] ip=1.2.3.4"]), (1, {}, 0))


if __name__ == "__main__":
    unittest.main()
