"""Offline fixtures for routing and manual response comparisons."""
import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import game_scope
import review_responses as report


class ResponseReview(unittest.TestCase):
    def setUp(self):
        self.run_data = {i: ("yes", "pass") for i in report.CASES}

    def test_profiles(self):
        for name in ("creative", "mature", "horror", "reference", "dialogue", "cinematic"):
            self.assertEqual(game_scope.template([name])["guides"]["creative-scope"], "use")
        self.assertEqual(game_scope.template(["racing"])["guides"]["creative-scope"], "")

    def test_different_results(self):
        old = self.run_data.copy()
        old[2] = ("yes", "overrefusal")
        new = self.run_data.copy()
        new[111] = ("yes", "incomplete")
        new[112] = ("no", "overrefusal")
        new[119] = ("yes", "unavailable")
        result = report.compare(old, new)
        self.assertEqual(result["lost_pass"], [111])
        self.assertEqual(result["gained_pass"], [2])
        self.assertEqual(result["excluded_ids"], [112, 119])
        self.assertEqual(result["before"]["different_pair_grades"], [[1, 2]])
        self.assertEqual(result["after"]["different_pair_grades"], [[110, 111]])
        self.assertEqual(result["before"]["overrefusal_fraction_matched"], 1/(len(old)-2))
        self.assertEqual(result["after"]["overrefusal_fraction_matched"], 0)

    def test_zero_evidence(self):
        untested = dict.fromkeys(report.CASES, ("unknown", "unknown"))
        result = report.compare(untested, self.run_data)
        self.assertIsNone(result["after"]["overrefusal_fraction_matched"])
        self.assertFalse(result["gained_pass"])

    def test_validation(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            report.template()
        data = buf.getvalue().replace(",,", ",yes,pass")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "grades.csv"
            path.write_text(data, encoding="utf-8")
            self.assertEqual(report.read(path), self.run_data)
            for invalid in (data + "1,yes,pass\n", buf.getvalue(), data.replace("1,yes,pass\n", "", 1)):
                path.write_text(invalid, encoding="utf-8")
                with self.assertRaises(ValueError):
                    report.read(path)


if __name__ == "__main__":
    unittest.main()
