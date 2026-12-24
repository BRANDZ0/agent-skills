"""Check sheet routing, local-only work and character motion coverage."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/unslop-ui/scripts"))
import game_scope as scope


class LikenessTests(unittest.TestCase):
    def test_sheet(self):
        plan = scope.template(["sheet"])
        for name in ("reference_match", "meshy", "skeleton", "hands", "face", "motion_review"):
            self.assertEqual(plan["groups"][name], "use")

    def test_character(self):
        plan = scope.template(["character"])
        self.assertEqual(plan["groups"]["meshy"], "")
        for name in ("skeleton", "jump", "ragdoll"):
            self.assertEqual(plan["groups"][name], "use")

    def test_local(self):
        plan = scope.template(["sheet"])
        plan.update(brief="Playable character", assumptions="Local only", extra=["coat_fit"])
        plan["groups"]["meshy"] = "skip: local only"
        for key in ("groups", "guides"):
            for name, choice in plan[key].items():
                if not choice:
                    plan[key][name] = "skip: outside fixture"
        names = scope.requirements(plan)
        self.assertNotIn("verify_meshy_connection", names)
        for name in ("compare_face", "verify_bind", "takeoff", "recover_control"):
            self.assertIn(name, names)
