import unittest

from check_handoff import check
from game_scope import template


def trace(events="reserve retrieve offer contact commit stow", outcome="granted"):
    log = dict(item="key-7", source="bag/front", transfer="quest-4", outcome=outcome, events=[])
    grants = 0
    for tick, event in enumerate(events.split()):
        grants += int(event == "commit")
        row = dict(tick=tick, event=event, item=log["item"], transfer=log["transfer"],
                   copies=1, owner="receiver" if grants else "giver", grants=grants)
        if event == "retrieve":
            row["source"] = log["source"]
        if event == "commit":
            row["capacity_ok"] = True
        log["events"].append(row)
    return log


class HandoffTests(unittest.TestCase):
    def test_success(self):
        self.assertFalse(check(trace()))
        self.assertFalse(check(trace("reserve retrieve offer return reserve retrieve offer contact commit reload duplicate_ignored")))

    def test_invalid_sequence(self):
        for events in ("reserve offer contact commit", "reserve retrieve offer commit",
                       "reserve retrieve offer contact commit commit", "reserve retrieve offer"):
            self.assertTrue(check(trace(events)))

    def test_commit_guards(self):
        for field, value in (("capacity_ok", False), ("copies", 2), ("owner", "giver"),
                             ("grants", 2), ("item", "wrong"), ("transfer", "wrong")):
            log = trace()
            log["events"][4][field] = value
            self.assertTrue(check(log))

    def test_death_before(self):
        log = trace("reserve retrieve offer giver_death", "dropped")
        log["events"][-1].update(owner="world", disposition="dropped")
        self.assertFalse(check(log))
        log = trace("reserve retrieve offer giver_death contact commit")
        log["events"][3]["disposition"] = "stored"
        self.assertTrue(check(log))

    def test_death_after(self):
        self.assertFalse(check(trace("reserve retrieve offer contact commit giver_death stow reload")))

    def test_bad_ticks(self):
        log = trace()
        log["events"][2]["tick"] = 0
        with self.assertRaises(ValueError):
            check(log)

    def test_profiles(self):
        for name, required in {
            "handoff": "handoff npc_route walk_review limb_review object_use",
            "npc": "npc_route body_acting walk_review",
            "death": "death impact limb_review",
            "tape": "object_use tape carry limb_review",
            "game": "object_use motion_plan"
        }.items():
            groups = template([name])["groups"]
            for key in required.split():
                self.assertEqual(groups[key], "use", (name, key))
        self.assertFalse(template(["game"])["groups"]["death"])
