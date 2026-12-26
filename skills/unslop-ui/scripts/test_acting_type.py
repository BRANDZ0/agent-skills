import unittest

from check_glyphs import coverage
from check_motion import check, ranges


class MotionTests(unittest.TestCase):
    def test_windows(self):
        series = [3, 3, 1, 2, 2, 2, 8, -4, 0]
        for width in range(2, len(series)+1):
            chunks = [series[i:i+width] for i in range(len(series)-width+1)]
            self.assertEqual([s for _, s in ranges(series, width)],
                             [max(chunk)-min(chunk) for chunk in chunks])

    def test_hold_and_freeze(self):
        trace = dict(window=3, limits={"chest": [.1, 2], "hand": [0, 0]},
                     frames=[dict(frame=i, chest=x, hand=0) for i, x in enumerate([0, 1, 1, 1, 5])])
        errors = check(trace)
        self.assertEqual(len(errors), 2)
        self.assertIn("frames 1-3: too little", errors[0])
        self.assertIn("too much", errors[1])

    def test_invalid(self):
        for bad in (dict(frame=4, arm=1), dict(frame=1), dict(frame=1, arm=float("nan"))):
            with self.assertRaises(ValueError):
                check(dict(limits={"arm": [0, 2]}, frames=[dict(frame=0, arm=0), bad]))


class TypeTests(unittest.TestCase):
    def test_fallback(self):
        result = coverage("AAé\n水", [{65}, {65, 233}])
        self.assertEqual(result["primary_count"], 1)
        self.assertEqual(result["fallback"], [["U+00E9 é"]])
        self.assertEqual(result["missing"], ["U+6C34 水"])

    def test_empty(self):
        with self.assertRaises(ValueError):
            coverage("\n", [set()])
