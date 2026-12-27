import unittest

from game_scope import template


class FaceProfiles(unittest.TestCase):
    def test_visible(self):
        for profile in ("face_identity", "character", "closeup", "emotion", "cinematic",
                        "walk", "npc", "dance", "sheet", "animal", "acting"):
            plan = template([profile])
            self.assertEqual(plan["guides"]["face"], "use", profile)
            self.assertEqual(plan["groups"]["face_identity"], "use", profile)

    def test_audio_and_static(self):
        for profile in ("audio", "dialogue", "typography", "forest", "turnaround"):
            self.assertFalse(template([profile])["groups"]["face_identity"], profile)
