import unittest

from game_scope import template


class ReactionProfiles(unittest.TestCase):
    def test_mixed_spray(self):
        groups = template(["spray", "spray_reaction", "spray_surface"])["groups"]
        for key in ("walk_review", "limb_review", "body_acting", "spray", "spray_reaction",
                    "spray_surface", "carry", "face"):
            self.assertEqual(groups[key], "use", key)

    def test_no_face_in_surface_only(self):
        groups = template(["spray_surface"])["groups"]
        self.assertFalse(groups["spray_reaction"])
        self.assertFalse(groups["face"])

    def test_wildlife(self):
        for p in ("animal", "hunting", "survival"):
            groups = template([p])["groups"]
            self.assertTrue(groups["animal_acting"])
            self.assertTrue(groups["limb_review"])
            self.assertTrue(groups["motion_plan"])
        self.assertTrue(template(["animal"])["groups"]["animal_encounter"])

    def test_combat(self):
        for p in ("mma", "fight_style", "brawl"):
            groups = template([p])["groups"]
            self.assertTrue(groups["fight_style"])
            self.assertTrue(groups["limb_review"])
