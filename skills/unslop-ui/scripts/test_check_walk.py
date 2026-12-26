import unittest

from check_walk import check


def sample():
    return dict(max_slide_m=.015, frames=[
        dict(frame=i, feet={"left": [i*.005, 0, 0]}) for i in range(3)])


class WalkTests(unittest.TestCase):
    def test_drift_from_initial_contact(self):
        data = sample()
        self.assertFalse(check(data))
        data["frames"][2]["feet"]["left"][0] = .018
        self.assertIn("frame 2 left drift", check(data)[0])

    def test_pair_and_release(self):
        data = sample()
        data["max_gap_m"] = .02
        for i, row in enumerate(data["frames"]):
            row["grip"] = [[i, 1, 0], [i, 1, .03*i]] if i < 2 else None
        self.assertIn("frame 1 grip gap", check(data)[0])
        data["frames"][1]["grip"] = None
        with self.assertRaises(ValueError):
            check(data)

    def test_missing_frame(self):
        data = sample()
        data["frames"].pop(1)
        with self.assertRaises(ValueError):
            check(data)

    def test_contact_id_reuse(self):
        data = sample()
        data["frames"][1]["feet"] = {}
        with self.assertRaisesRegex(ValueError, "unique"):
            check(data)

    def test_invalid_point(self):
        data = sample()
        data["frames"][0]["feet"]["left"][0] = float("nan")
        with self.assertRaises(ValueError):
            check(data)


if __name__ == "__main__":
    unittest.main()
