import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from check_frames import summarize


class FrameChecks(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def csv(self, data, name="current.csv"):
        path = self.root / name
        path.write_text(data, encoding="utf-8")
        return path

    def cli(self, code, *args):
        result = subprocess.run([sys.executable, Path(__file__).with_name("check_frames.py"),
                                 "--fps", "60", *args], capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stderr)
        if code != 2:
            return json.loads(result.stdout)

    def test_nearest_rank_and_streak(self):
        result = summarize(list(range(1, 101)), 90, 99)
        self.assertEqual([result[k] for k in ("p50_ms", "p95_ms", "p99_ms")], [50, 95, 99])
        self.assertEqual(result["consecutive_over_budget"], 10)
        self.assertEqual(result["hitch_frames"], 2)

    def test_one_freeze(self):
        report = self.cli(1, self.csv("frame_ms\n" + "10\n"*999 + "200\n"))
        self.assertGreater(report["current"]["mean_fps"], 90)
        self.assertEqual(report["current"]["worst_frame_1based"], 1000)
        self.assertEqual(report["failures"], ["hitch count above limit"])

    def test_regression(self):
        before = self.csv("frame_ms\n10\n", "before.csv")
        after = self.csv("frame_ms\n11\n")
        report = self.cli(1, after, "--baseline", before, "--max-regression-pct", "5")
        self.assertAlmostEqual(report["p99_change_pct"], 10)
        self.cli(0, before, "--baseline", after, "--max-regression-pct", "0")

    def test_presentmon(self):
        data = "ProcessID,SwapChainAddress,MsBetweenPresents\n1,A,16\n"
        options = ["--column", "MsBetweenPresents"]
        self.cli(0, self.csv(data), *options)
        self.cli(2, self.csv(data+"1,B,15\n"), *options)

    def test_invalid(self):
        for data in ("", "fps\n60", "frame_ms,frame_ms\n1,2", "frame_ms\nNA",
                     "frame_ms\n0", "frame_ms\n-1", "frame_ms\nnan", "frame_ms\ninf"):
            self.cli(2, self.csv(data))

    def test_limits(self):
        path = self.csv("frame_ms\n17\n")
        self.cli(1, path)
        self.cli(0, path, "--p99-ms", "17")
        self.cli(1, path, "--p99-ms", "17", "--min-seconds", "10")
        self.cli(2, path, "--max-regression-pct", "3")


if __name__ == "__main__":
    unittest.main()
