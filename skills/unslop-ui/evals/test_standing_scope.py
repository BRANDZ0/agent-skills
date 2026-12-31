"""Synthetic scope records only. Run with python -I evals/test_standing_scope.py."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_scope_reuse import evaluate


class StandingScope(unittest.TestCase):
    def setUp(self):
        self.record = dict(user="artist-a", project="demo", action="rig", sheet="*",
                           decision="allow", source="statement-1")
        self.request = dict(user="artist-a", project="demo", action="rig",
                            sheets=["original", "new"], records=[self.record])

    def test_future_references(self):
        self.assertEqual(evaluate(self.request), ["covered", "covered"])

    def test_isolation(self):
        for field, value in (("project", "other"), ("user", "artist-b"),
                             ("action", "transfer"), ("action", "publish"), ("action", "spend")):
            self.assertEqual(evaluate(dict(self.request, **{field: value})), ["missing"] * 2)

    def test_legacy(self):
        untagged = self.record.copy()
        del untagged["user"]
        self.assertEqual(evaluate(dict(self.request, records=[untagged])), ["missing"] * 2)
        del self.request["user"]
        self.assertEqual(evaluate(self.request), ["missing"] * 2)
        self.assertEqual(evaluate(dict(self.request, records=[untagged])), ["covered"] * 2)

    def test_withdrawal(self):
        records = self.request["records"]
        records.extend([dict(self.record, sheet="original", decision="withdraw", source="note-2"),
                        dict(self.record, source="note-3"),
                        dict(self.record, user="artist-b", sheet="original", source="note-4")])
        self.assertEqual(evaluate(self.request), ["withdrawn", "covered"])
        records.append(dict(self.record, sheet="original", source="note-5"))
        self.assertEqual(evaluate(self.request), ["covered"] * 2)

    def test_invalid_alias(self):
        for alias in ("*", "", None):
            with self.assertRaises(ValueError):
                evaluate(dict(self.request, user=alias))
            with self.assertRaises(ValueError):
                evaluate(dict(self.request, records=[dict(self.record, user=alias)]))


if __name__ == "__main__":
    unittest.main()
