import unittest

from game_scope import template
from water_forces import blade_force, buoyancy, jet_force, moment


class Outdoors(unittest.TestCase):
    def test_profiles(self):
        for p, names in {
            "tree_climb": "trees canopy tree_climb walk_review limb_review body_acting",
            "sticks": "carry limb_review sticks",
            "swim": "water swim_motion lake_surface limb_review",
            "jet_ski": "jet_ski rider watercraft hull_motion lake_surface limb_review",
            "rowboat": "rowing watercraft hull_motion lake_surface limb_review",
            "survival": "trees canopy",
        }.items():
            groups = template([p])["groups"]
            for name in names.split():
                self.assertEqual(groups[name], "use", (p, name))
        self.assertFalse(template(["forest"])["groups"]["tree_climb"])
        self.assertFalse(template(["lake"])["groups"]["swim_motion"])

    def test_trim(self):
        lift = buoyancy(.1, .5)
        self.assertAlmostEqual(4*lift, 200*9.81)
        self.assertEqual(buoyancy(.1, 0), 0)
        self.assertEqual(moment((1,0,0), (0,0,lift))[1], -lift)

    def test_oars(self):
        zero, n = (0,0,0), (1,0,0)
        force = blade_force((-2,0,0), zero, n, .1, 1)
        self.assertGreater(force[0], 0)
        yaw = moment((0,1,0), force)[2]
        self.assertNotEqual(yaw, 0)
        self.assertAlmostEqual(yaw + moment((0,-1,0), force)[2], 0)
        self.assertEqual(blade_force(n, zero, n, .1, 0), zero)
        self.assertEqual(blade_force(n, n, n, .1, 1), zero)
        self.assertEqual(blade_force(n, zero, (0,1,0), .1, 1), zero)

    def test_intake(self):
        self.assertEqual(jet_force(500, 1, 0, (1,0,0)), (0,0,0))
        self.assertEqual(jet_force(500, .5, 1, (0,2,0)), (0,250,0))
        with self.assertRaises(ValueError):
            jet_force(500, 1, 1, (0,0,0))
        with self.assertRaises(ValueError):
            buoyancy(1, 1.5)
