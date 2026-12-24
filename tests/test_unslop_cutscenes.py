"""Check the cinematic profile and synthetic outcomes from the guide."""
import json
from pathlib import Path
import sys
import unittest

SKILL = Path(__file__).resolve().parents[1] / "skills/unslop-ui"
sys.path.insert(0, str(SKILL / "scripts"))
import check_cutscene
import game_scope


class CutsceneTests(unittest.TestCase):
    def setUp(self):
        guide = (SKILL / "references/cutscenes.md").read_text(encoding="utf-8")
        self.data = json.loads(guide.split("```json")[1].split("```")[0])
        self.skip = self.data["runs"]["skip"]

    def test_profile(self):
        plan = game_scope.template(["game", "cinematic"])
        self.assertEqual(plan["guides"]["cutscenes"], "use")
        self.assertEqual(plan["groups"]["scene_skip"], "use")
        self.assertEqual(plan["groups"]["scene_network"], "")

    def test_matching(self):
        self.assertEqual(check_cutscene.compare(self.data), [])

    def test_duplicate(self):
        self.skip["events"].append("give_key")
        self.assertTrue(check_cutscene.compare(self.data))

    def test_missing_commit(self):
        self.skip["events"].pop()
        self.assertTrue(check_cutscene.compare(self.data))

    def test_both_wrong(self):
        for row in self.data["runs"].values():
            row["state"]["key_count"] = 2
        self.assertTrue(check_cutscene.compare(self.data))

    def test_cleanup(self):
        for key, value in (("controls_ok", False), ("camera_ok", False), ("locks", ["hud"])):
            with self.subTest(key=key):
                self.data["runs"]["skip_exit"] = dict(self.skip, **{key: value})
                self.assertTrue(check_cutscene.compare(self.data))

    def test_partial_capture(self):
        del self.data["runs"]["watch"]
        self.assertRaises(ValueError, check_cutscene.compare, self.data)

    def test_invalid_oracle(self):
        self.data["expected"]["events"].append("give_key")
        self.assertRaises(ValueError, check_cutscene.compare, self.data)


if __name__ == "__main__":
    unittest.main()
