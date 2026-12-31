import unittest
from check_face_trace import check
from game_scope import requirements, template


class ScopeTests(unittest.TestCase):
    def gates(self, profile):
        plan = template([profile])
        plan.update(brief="fixture", assumptions="test rig", extra=["project_replay"])
        for key in ("groups", "guides"):
            for name, value in plan[key].items():
                if not value:
                    plan[key][name] = "skip: outside fixture"
        return set(requirements(plan))

    def test_scope(self):
        for profile in ("ui", "game", "fps", "dialogue", "character", "walk", "cinematic"):
            self.assertIn("related_regression_replay", self.gates(profile))
        self.assertIn("prototype_decision", self.gates("game"))
        self.assertNotIn("prototype_decision", self.gates("ui"))
        self.assertNotIn("continuous_face_review", self.gates("ui"))
        for profile in ("character", "walk", "cinematic", "dialogue"):
            self.assertIn("continuous_face_review", self.gates(profile))
        self.assertIn("shoulder_wrist_reach", self.gates("fps"))
        self.assertIn("gravity_support_review", self.gates("character"))


class FaceTests(unittest.TestCase):
    def setUp(self):
        points = {"left": [-1, 0, 0], "right": [1, 0, 0], "bridge": [0, 1, 1]}
        self.master = dict(sheet="approved", actor="A", heads=["a", "b"],
                           anchors={k: dict(xyz=v, limit=.1) for k, v in points.items()})
        self.rows = [dict(frame=i, actor="A", head=h, anchors=dict(points))
                     for i, h in enumerate("aba")]

    def test_approved_lod(self):
        self.rows[1]["anchors"]["jaw"] = [0, -2, 0]
        check(self.master, self.rows, 0, 2)

    def test_bad_binding_and_gap(self):
        for change in (dict(actor="B"), dict(head="proxy"), dict(frame=2), dict(anchors={})):
            with self.assertRaises(ValueError):
                check(self.master, [self.rows[0], dict(self.rows[1], **change), self.rows[2]], 0, 2)
        with self.assertRaises(ValueError):
            check(self.master, self.rows[:-1], 0, 2)

    def test_drift_and_invalid_samples(self):
        for x in (2, float("nan"), float("inf")):
            self.rows[1]["anchors"]["bridge"] = [x, 1, 1]
            with self.assertRaises(ValueError):
                check(self.master, self.rows, 0, 2)
