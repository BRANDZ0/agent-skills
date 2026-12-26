"""Run with python3 scripts/test_check_audio.py from the skill directory."""
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import wave

from check_audio import inspect


class AudioChecks(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def write(self, samples, width=2, channels=1, name="test.wav"):
        path = self.root / name
        with wave.open(str(path), "wb") as f:
            f.setparams((channels, width, 48000, 0, "NONE", ""))
            f.writeframes(b"".join((x + (128 if width == 1 else 0)).to_bytes(
                width, "little", signed=width != 1) for x in samples))
        return path

    def cli(self, status, *files):
        proc = subprocess.run([sys.executable, Path(__file__).with_name("check_audio.py"),
                               "--loop", *files], capture_output=True, text=True)
        self.assertEqual(proc.returncode, status, proc.stderr)
        return json.loads(proc.stdout)

    def test_widths_and_chunk_boundaries(self):
        for width in range(1, 5):
            scale = 1 << (8 * width - 2)
            samples = [round(scale * math.sin(i * math.pi / 24)) for i in range(9600)]
            row = self.cli(0, self.write(samples, width))[0]
            self.assertEqual(row["sample_peak_dbfs"], [-6.021])
            self.assertEqual(row["seconds"], 0.2)

    def test_stereo(self):
        row = inspect(self.write([-32768, 0, 32767, 0], channels=2))
        self.assertEqual(row["full_scale_samples"], 2)
        self.assertIn("silent channel", row["review"])

    def test_seam(self):
        path = self.write(range(-2000, 2001))
        self.assertFalse(inspect(path)["review"])
        self.assertIn("unusual loop boundary step", self.cli(1, path)[0]["review"])

    def test_duplicates(self):
        a = self.write([10, -10])
        b = self.write([10, -10], name="copy.wav")
        self.assertIn("identical PCM", self.cli(1, a, b)[1]["review"][0])

    def test_dc_and_bad_input(self):
        a = self.write([1024] * 100)
        b = self.write([0] * 100, name="short.wav")
        b.write_bytes(b.read_bytes()[:-10])
        rows = self.cli(2, a, b, self.root / "missing.wav")
        self.assertIn("mean", rows[0]["review"][0])
        self.assertTrue(all("error" in r for r in rows[1:]))


if __name__ == "__main__":
    unittest.main()
