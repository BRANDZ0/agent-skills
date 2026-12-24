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

    def test_meshy_permission_and_transfer_are_distinct(self):
        actions = scope.GROUPS["meshy"].split()
        self.assertLess(actions.index("record_owner_permission"), actions.index("confirm_transfer_scope"))
        self.assertLess(actions.index("confirm_transfer_scope"), actions.index("track_model_task"))

    def test_photos_to_sheet(self):
        for profile in ("turnaround", "sheet"):
            plan = scope.template([profile])
            self.assertEqual(plan["groups"]["sheet_intake"], "use")
            self.assertEqual(plan["groups"]["turnaround"], "use")
        plan = scope.template(["turnaround"])
        plan.update(brief="2D reference", assumptions="No model", extra=["match_outfit"])
        for key in ("guides", "groups"):
            for name, choice in plan[key].items():
                if not choice:
                    plan[key][name] = "skip: outside sheet-only fixture"
        names = scope.requirements(plan)
        for action in ("face_front", "face_left", "face_right", "body_front", "body_left",
                       "body_right", "body_back", "record_height_and_age", "generate_sheet",
                       "review_sheet_likeness", "verify_face_across_poses"):
            self.assertIn(action, names)
        for action in ("verify_meshy_connection", "blender_import", "verify_bind"):
            self.assertNotIn(action, names)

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
        self.assertNotIn("record_owner_permission", names)
        for name in ("compare_face", "verify_bind", "takeoff", "recover_control"):
            self.assertIn(name, names)
