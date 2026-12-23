import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HELPER = Path(__file__).resolve().parents[1] / "skills/token-reducer/scripts/focus.py"


class FocusTests(unittest.TestCase):
    def preview(self, text, *args, encoding="utf-8", status=0):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample log.txt"
            path.write_text(text, encoding=encoding)
            result = subprocess.run([sys.executable, str(HELPER), str(path), *args],
                                    capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, status, result.stderr)
            self.assertEqual(path.read_text(encoding=encoding), text)
            return result.stdout

    def test_group_and_disclose_overflow(self):
        result = self.preview("FAIL a\nWARN b\n\x1b[31mFAIL a\x1b[0m\n", "--limit", "1")
        self.assertIn("L1 x2 last=L3", result)
        self.assertIn("1 unlisted occurrences", result)

    def test_page_search(self):
        text = "a.b\naxb\nA.B"
        self.assertIn("--start 3", self.preview(text, "--find", "a.b", "--limit", "1"))
        self.assertIn("L3 | A.B", self.preview(text, "--find", "a.b", "--start", "3"))

    def test_recover_clipped_utf16(self):
        line = "error " + "x" * 500 + " café"
        self.assertIn("[clipped]", self.preview(line, encoding="utf-16"))
        self.assertEqual(self.preview(line, "--lines", "1", "1", encoding="utf-16"),
                         "L1 | " + line + "\n")

    def test_empty_and_unknown(self):
        self.assertIn("0 lines", self.preview(""))
        self.assertEqual(self.preview("unknown"), "unknown\n")

    def test_invalid_ranges(self):
        for pair in [("2", "1"), ("1", "2"), ("0", "1")]:
            self.preview("one", "--lines", *pair, status=2)

    def test_repeated_output(self):
        text = "warning: duplicate resource\n" * 1000 + "FAIL checkout\n"
        result = self.preview(text)
        self.assertIn("x1000", result)
        self.assertIn("FAIL checkout", result)
        self.assertLess(len(result), len(text) // 10)

    def test_late_failure_displaces_repeated_warning(self):
        text = "warning: retry\n" * 3 + "FAIL checkout\n" + "done\n" * 5
        result = self.preview(text, "--limit", "1")
        self.assertIn("L4 x1 last=L4 | FAIL checkout", result)
        self.assertIn("3 unlisted occurrences", result)

    def test_summary_omits_duplicate_tail(self):
        result = self.preview("warning: retry\n" * 40 + "FAIL checkout\nfinished\n")
        self.assertEqual(result.count("FAIL checkout"), 1)
        self.assertEqual(result.count("warning: retry"), 1)
        self.assertIn("L42 | finished", result)

    def test_rank_distinct_terms_and_stable_ties(self):
        result = self.preview("timeout timeout\nCHECKOUT timeout\ncheckout timeout\nother",
                              "--rank", "timeout", "checkout", "TIMEOUT", "--limit", "1")
        self.assertIn("L2 [2/2] CHECKOUT timeout", result)
        self.assertIn("1 of 3 matching lines", result)
        self.assertNotIn("L3", result)

    def test_rank_miss_and_invalid_query(self):
        self.assertIn("0 of 0", self.preview("ok", "--rank", "missing"))
        self.preview("ok", "--rank", " ", status=2)

    def test_short_passthrough(self):
        self.assertEqual(self.preview("FAIL checkout\n"), "FAIL checkout\n")
