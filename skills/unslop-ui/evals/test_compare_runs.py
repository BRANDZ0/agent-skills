import json
from pathlib import Path
import subprocess
import sys
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "compare_runs.py"


def invoke(rows):
    return subprocess.run([sys.executable, "-I", str(SCRIPT)], text=True,
                          input=json.dumps(rows), capture_output=True)


class Comparison(unittest.TestCase):
    def test_tail_regression(self):
        data = json.loads(invoke([[10, 5]] * 18 + [[10, 30], [10, 40]]).stdout)
        self.assertEqual(data["median_speedup"], 2)
        self.assertEqual(data["candidate"]["p95_ms"], 30)
        self.assertEqual(data["slower_metrics"], ["p95_ms"])
        self.assertEqual(data["slower_pairs"], 2)

    def test_tie(self):
        data = json.loads(invoke([[1, 1], [3, 3]]).stdout)
        self.assertEqual(data["baseline"]["median_ms"], 2)
        self.assertEqual(data["slower_metrics"], [])

    def test_reject_invalid_pairs(self):
        for bad in ([], [[1, 2]], [[1, 2], [1]], [[1, 2], [2, 0]],
                    [[1, 2], [True, 2]], [[1, 2], [2, float("nan")]]):
            with self.subTest(bad=bad):
                self.assertNotEqual(invoke(bad).returncode, 0)
