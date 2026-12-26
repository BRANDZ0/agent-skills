import unittest

from check_focus import check


class FocusTests(unittest.TestCase):
    def setUp(self):
        self.controls = {"bag": {"right": "gear", "back": "exit"},
                         "gear": {"left": "bag"}, "exit": {}}
        self.menu = dict(entry="bag", controls=self.controls, exits=["exit"])

    def test_paths(self):
        self.assertFalse(check(self.menu))

    def test_trap(self):
        self.controls["gear"] = {"down": "gear"}
        self.assertEqual(check(self.menu), ["no exit path: gear"])

    def test_removed_target(self):
        self.controls["bag"]["right"] = "deleted"
        self.assertEqual(check(self.menu), ["bag right has missing target deleted",
                                           "unreachable: gear"])

    def test_missing_entry(self):
        self.menu["entry"] = "other"
        with self.assertRaises(ValueError):
            check(self.menu)


if __name__ == "__main__":
    unittest.main()
