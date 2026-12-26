import unittest

from game_scope import template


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

    def test_static_and_audio(self):
        for profile in ("turnaround", "audio", "typography"):
            groups = template([profile])["groups"]
            self.assertFalse(groups["body_acting"])
            self.assertFalse(groups["motion_plan"])
