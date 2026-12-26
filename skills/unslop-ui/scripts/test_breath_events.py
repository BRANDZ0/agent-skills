import unittest

from breath_events import plan


def cue(**changes):
    return dict(dict(id="a", time=1, phase="mouth", temp_c=0, humidity=.6, flow=.7), **changes)


class BreathTests(unittest.TestCase):
    def test_no_release(self):
        for changes in [dict(phase="inhale"), dict(phase="hold"), dict(cover="sealed"),
                        dict(flow=0), dict(temp_c=25)]:
            self.assertEqual(plan([cue(**changes)]), [])

    def test_humidity(self):
        self.assertGreater(plan([cue(humidity=.9)])[0]["mist"], plan([cue(humidity=.1)])[0]["mist"])

    def test_outlets(self):
        for changes in [dict(cover="scarf"), dict(cover="valve"), dict(phase="nose")]:
            row = plan([cue(release="accent", **changes)])[0]
            self.assertEqual(row["droplets"], "none")
            self.assertNotEqual(row["outlet"], "mouth")
        self.assertLess(plan([cue(cover="scarf")])[0]["mist"], plan([cue()])[0]["mist"])

    def test_independent_drops(self):
        self.assertEqual(plan([cue()])[0]["droplets"], "none")
        row = plan([cue(temp_c=25, release="spit")])[0]
        self.assertEqual((row["mist"], row["droplets"]), (0, "spit"))

    def test_replay(self):
        self.assertEqual(len(plan([cue(), cue()])), 1)
        for inputs in [[cue(), cue(flow=.1)], [cue(humidity=80)], [cue(), cue(id="b", time=0)]]:
            with self.assertRaises(ValueError):
                plan(inputs)


if __name__ == "__main__":
    unittest.main()
