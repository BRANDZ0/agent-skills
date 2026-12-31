"""Offline regression checks. Run with Python 3.9+ from any directory."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import game_scope
from panel_sync import delay
from rig_timeline import compile_beats


class Performance(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "references/performance-example.json").read_text())

    def test_beats(self):
        fps, count, names, keys = compile_beats(self.data)
        self.assertEqual((fps, count), (24, 360))
        self.assertEqual(keys[97]["jawOpen"], 1)
        self.assertEqual(keys[360], {})
        self.assertIn("tongueOut", names)

    def test_bad_beats(self):
        for changes in ({"t": 0.5}, {"hold": 17}, {"pose": {"jawOpen": 2}},
                        {"t": float("nan")}, {"hands": {}}):
            data = dict(self.data, beats=list(self.data["beats"]))
            data["beats"][1] = dict(data["beats"][1], **changes)
            with self.assertRaises(ValueError):
                compile_beats(data)

    def test_lag(self):
        a = [0, 0, 3, 9, 0, 5, 1, 8, 4, 0, 1, 0, 5, 1, 0, 2] + [0] * 12
        b = [0] * 5 + a[:-5]
        for left, right, offset in [(a, b, 5), (b, a, -5), (a, a, 0)]:
            self.assertEqual(delay(left, right, 8)[0], offset)

    def test_unreliable(self):
        for seq in ([1] * 30, [1, 2] * 20, [1, 2]):
            with self.assertRaises(ValueError):
                delay(seq, seq, 5)

    def test_profiles(self):
        for name in game_scope.PROFILES:
            game_scope.template([name])
        for name, guide in (("rigpass", "kinetics"), ("horror", "fear"),
                            ("game", "fieldchecks"), ("ui", "experience"),
                            ("connected", "launch"), ("reference", "evidence"),
                            ("blender", "production")):
            plan = game_scope.template([name])
            self.assertEqual(plan["guides"][guide], "use")
            plan.update(brief="Fixture pass", assumptions="Local fixture", extra=["fixture_check"])
            for section in ("guides", "groups"):
                for key, value in plan[section].items():
                    if not value:
                        plan[section][key] = "skip: outside fixture"
            self.assertIn("guide_" + guide, game_scope.requirements(plan))


if __name__ == "__main__":
    unittest.main()
