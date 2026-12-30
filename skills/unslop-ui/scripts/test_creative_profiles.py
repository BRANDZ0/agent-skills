import unittest

from game_scope import requirements, template


class CreativeProfiles(unittest.TestCase):
    def test_automatic_coverage(self):
        cases = {
            "game": "lighting motion_plan type_review",
            "inventory": "type_review item_ui",
            "ui": "type_review",
            "walk": "body_acting motion_plan walk_review",
            "cinematic": "body_acting motion_plan type_review lighting",
            "mma": "mma punch motion_plan body_acting limb_review",
            "laser": "lighting laser",
            "lighting": "lighting",
        }
        for profile, names in cases.items():
            groups = template([profile])["groups"]
            for name in names.split():
                self.assertEqual(groups[name], "use", (profile, name))

    def test_layered_evidence(self):
        gates = {"layer_comparisons", "gameplay_parity", "combined_frame_capture"}
        for profiles in (["layered_motion"], ["layered_scene"],
                         ["layered_motion", "layered_scene", "threejs"], ["walk"]):
            plan = template(profiles)
            plan.update(brief="replay", assumptions="fixture", extra=["test_turn"])
            for key in ("guides", "groups"):
                for name, value in plan[key].items():
                    if not value:
                        plan[key][name] = "skip: excluded by fixture"
            self.assertEqual(gates.intersection(requirements(plan)),
                             set() if profiles == ["walk"] else gates)
            if profiles != ["walk"]:
                self.assertEqual(plan["groups"]["frame_budget"], "use")
                self.assertEqual(plan["groups"]["movement"] == "use",
                                 "layered_motion" in profiles)

    def test_static_and_audio(self):
        for profile in ("turnaround", "audio", "typography"):
            groups = template([profile])["groups"]
            self.assertFalse(groups["body_acting"])
            self.assertFalse(groups["motion_plan"])
