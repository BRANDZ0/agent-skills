"""Regression tests for the Unslop UI scope and evidence workflow."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/unslop-ui/scripts"))
import game_scope as scope


class ScopeTests(unittest.TestCase):
    def setUp(self):
        self.plan = scope.template(["game", "racing"])
        self.plan.update(brief="Circuit race", assumptions="Interior camera", extra=["lap_time"])
        for key in ("guides", "groups"):
            for name, value in self.plan[key].items():
                if not value:
                    self.plan[key][name] = "skip: outside test fixture"
        self.names = scope.requirements(self.plan)

    def test_profiles(self):
        for profile in scope.PROFILES:
            plan = scope.template([profile])
            self.assertEqual(set(plan["groups"]), set(scope.GROUPS))
            for owner, groups in scope.OWNERS.items():
                if any(plan["groups"][g] == "use" for g in groups.split()):
                    self.assertEqual(plan["guides"][owner], "use")

    def test_missing_guide(self):
        del self.plan["guides"]["web"]
        self.assertRaises(ValueError, scope.requirements, self.plan)

    def test_missing_group(self):
        del self.plan["groups"]["snake"]
        self.assertRaises(ValueError, scope.requirements, self.plan)

    def test_undecided(self):
        self.plan["groups"]["captions"] = ""
        self.assertRaises(ValueError, scope.requirements, self.plan)

    def test_inherited_exclusion(self):
        self.plan["groups"]["snake"] = ""
        self.assertEqual(scope.requirements(self.plan), self.names)

    def test_conflicting_exclusion(self):
        self.plan["guides"]["vehicles"] = "skip: foot race"
        self.assertRaises(ValueError, scope.requirements, self.plan)

    def test_critical_review(self):
        self.plan["guides"]["verification"] = "skip: too hard"
        self.assertRaises(ValueError, scope.requirements, self.plan)

    def test_unexplained_skip(self):
        self.plan["guides"]["web"] = "skip: "
        self.assertRaises(ValueError, scope.requirements, self.plan)

    def test_partial_group(self):
        self.plan["omit_actions"] = {"exit": "Driver remains seated throughout"}
        self.assertNotIn("exit", scope.requirements(self.plan))
        self.plan["omit_actions"]["exit"] = ""
        self.assertRaises(ValueError, scope.requirements, self.plan)

    def test_stale_record(self):
        record = scope.scaffold(self.names)
        self.plan["extra"].append("rain_grip")
        self.assertRaises(ValueError, scope.verify, self.plan, record, Path.cwd())

    def test_complete_and_missing_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            record = scope.scaffold(self.names)
            self.assertTrue(scope.verify(self.plan, record, root))
            for name in ("asset", "evidence"):
                (root / name).write_text("fixture", encoding="utf-8")
            for row in record["actions"].values():
                row.update(event="start", driver="controller", contact="result", exit="reset",
                           test="fixture", assets=["asset"], evidence=["evidence"], status="pass")
            self.assertFalse(scope.verify(self.plan, record, root))
            del record["actions"]["guide_review"]
            self.assertTrue(scope.verify(self.plan, record, root))


if __name__ == "__main__":
    unittest.main()
