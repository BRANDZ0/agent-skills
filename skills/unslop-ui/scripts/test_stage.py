import unittest

from game_scope import route_stage


class StageTests(unittest.TestCase):
    def route(self, task, choice, *signals):
        return route_stage(dict(scope="target", task=task, decision=choice,
                                evidence={s: "fixture" for s in signals}))["action"]

    def test_phases(self):
        for signal, action in [
            ("new", "offer_prototype_once"), ("brief", "offer_prototype_once"),
            ("blockout", "playtest_layout"), ("playable", "validate_loop_then_slice"),
            ("slice", "continue_slice"), ("production", "continue_production"),
            ("polish", "continue_polish"), ("release", "preserve_release_baseline"),
            ("shipped", "preserve_release_baseline")
        ]:
            with self.subTest(signal=signal):
                self.assertEqual(self.route("continue", "unknown", signal), action)

    def test_decisions(self):
        for choice, action in [
            ("asked", "await_existing_choice"), ("chosen", "iterate_layout"),
            ("approved", "style_sample_then_integrate"), ("skip", "style_sample_then_integrate"),
            ("revise", "iterate_layout")
        ]:
            self.assertEqual(self.route("continue", choice, "blockout", "playable"), action)
        self.assertEqual(self.route("build", "chosen", "new"), "build_playable_prototype")
        self.assertEqual(self.route("art", "chosen", "blockout"), "hold_art_for_layout_review")

    def test_focused(self):
        for task in "repair ui animation audio asset tune mechanic".split():
            self.assertEqual(self.route(task, "asked", "production"), "focused_change")
        self.assertEqual(self.route("test", "chosen", "new"), "inspect_only")
        self.assertEqual(self.route("review", "approved", "slice"), "inspect_only")
        self.assertEqual(self.route("release", "unknown", "new"), "verify_release_readiness")

    def test_independent_areas(self):
        self.assertEqual(self.route("build", "unknown", "shipped"), "preserve_release_baseline")
        self.assertEqual(self.route("build", "unknown", "new"), "offer_prototype_once")
        self.assertEqual(self.route("build", "unknown", "new", "shipped"), "reconcile_scope")
        self.assertEqual(self.route("continue", "unknown"), "inspect_target")
        self.assertEqual(self.route("layout", "unknown", "blockout"), "iterate_layout")

    def test_invalid(self):
        for args in [("build", "maybe"), ("continue", "unknown", "screenshot"), ("", "skip")]:
            with self.assertRaises(ValueError):
                self.route(*args)
