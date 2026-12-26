import unittest

from check_route import check


def sample(*steps):
    return dict(stall_s=2, progress_m=.1, samples=[
        dict(time=t, state=state, remaining_m=dist, walking=state=="move",
             penetrating=False, within_reach=True, clear=True)
        for t, (state, dist) in enumerate(steps)])


class Routes(unittest.TestCase):
    def test_detour(self):
        self.assertFalse(check(sample(("move", 2), ("wait", 2), ("replan", 5),
                                      ("move", 5), ("move", 3), ("arrive", 0))))

    def test_stuck(self):
        data = sample(("move", 3), ("move", 2.99), ("move", 3), ("blocked", 3))
        self.assertIn("no meaningful progress", check(data)[0])

    def test_arrival(self):
        data = sample(("move", 1), ("arrive", 0))
        data["samples"][0]["penetrating"] = True
        data["samples"][1]["clear"] = False
        self.assertEqual(len(check(data)), 2)

    def test_after_death(self):
        data = sample(("move", 1), ("dead", 1), ("arrive", 0))
        self.assertTrue(check(data))

    def test_unfinished(self):
        self.assertTrue(check(sample(("move", 1), ("wait", 1))))
