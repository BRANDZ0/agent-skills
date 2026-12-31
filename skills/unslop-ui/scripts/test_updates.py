from pathlib import Path
import tempfile
import unittest
from check_updates import cache_key, DAY, PREFIX, inspect, run, snapshot


class UpdateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.cache = self.root / "cache.json"
        (self.root / "scripts").mkdir()
        (self.root / "scripts/check_updates.py").write_text("fixture")
        (self.root / "SKILL.md").write_bytes(b"guide\r\n")
        self.local = snapshot(self.root)
        self.ids = ["a" * 40, "b" * 40]
        self.trees = {sha: dict(self.local) for sha in self.ids}
        self.trees[self.ids[0]]["SKILL.md"] = "c" * 40
        self.calls = []

    def get(self, path):
        self.calls.append(path)
        if path.startswith("commits?"):
            self.assertIn("path=skills%2Funslop-ui", path)
            return [{"sha": s, "commit": {"message": "Improved layout checks"}} for s in self.ids]
        tree = self.trees[path.split("/")[2].split("?")[0]]
        return dict(truncated=False, tree=[
            dict(path=PREFIX + k, type="blob", mode="100644", sha=v) for k, v in tree.items()
        ])

    def check(self, now=0, force=False):
        return run(self.root, self.cache, self.get, now, force)

    def test_notice(self):
        notice = self.check()
        self.assertEqual(notice["status"], "available")
        self.assertEqual(notice["installed"], self.ids[1])
        self.assertEqual(notice["changed"], ["SKILL.md"])
        self.assertEqual(notice["untrusted_commit_summaries"], ["Improved layout checks"])
        self.assertEqual(snapshot(self.root), self.local)

    def test_cooldown(self):
        self.check()
        self.calls.clear()
        self.assertEqual(self.check(60)["status"], "cached")
        self.assertFalse(self.calls)
        self.assertEqual(self.check(DAY)["status"], "already_notified")
        self.assertEqual(self.check(DAY, True)["status"], "available")

    def test_next_push(self):
        self.check()
        self.ids.insert(0, "d" * 40)
        self.trees[self.ids[0]] = dict(self.local, **{"scripts/new.py": "f"*40})
        self.assertEqual(self.check(DAY)["latest"], self.ids[0])

    def test_current(self):
        self.ids.pop(0)
        self.assertEqual(self.check()["status"], "current")
        self.calls.clear()
        self.assertEqual(self.check(DAY)["status"], "current")
        self.assertEqual(len(self.calls), 1)

    def test_custom_copy(self):
        (self.root / "SKILL.md").write_text("private override")
        self.assertEqual(self.check()["status"], "different")
        self.assertNotIn("private override", self.cache.read_text())
        self.assertNotIn("private override", str(self.calls))

    def test_offline_and_retry(self):
        with self.assertRaises(OSError):
            run(self.root, self.cache, lambda path: self.fail_fetch(), 0)
        self.assertEqual(self.check(1)["status"], "cached")
        self.assertEqual(self.check(DAY)["status"], "available")

    def fail_fetch(self):
        raise OSError("offline")

    def test_partial_tree(self):
        def get(path):
            return self.get(path) if path.startswith("commits?") else {"truncated": True}
        with self.assertRaises(ValueError):
            inspect(self.local, get)

    def test_untrusted_id(self):
        self.ids[0] = "../bad"
        with self.assertRaises(ValueError):
            inspect(self.local, self.get)
        self.assertEqual(len(self.calls), 1)

    def test_managed_profiles(self):
        def key(host, version):
            return cache_key(self.root / host / "plugins/cache/brandz0-skills/unslop-ui" / version)
        self.assertEqual(key(".claude", "old"), key(".claude", "new"))
        self.assertNotEqual(key(".claude", "local"), key(".codex", "local"))
        self.assertNotEqual(cache_key(self.root / "a"), cache_key(self.root / "b"))

    def test_host_refresh_after_prompt(self):
        self.assertEqual(self.check()["status"], "available")
        (self.root / "SKILL.md").write_text("new")
        self.trees[self.ids[0]] = snapshot(self.root)
        result = self.check(1, True)
        self.assertEqual(result["status"], "refreshed")
        self.assertEqual(result["previous"], self.ids[1])
        self.assertEqual(self.check(2, True)["status"], "current")

    def test_host_refresh_before_prompt(self):
        old = self.ids.pop(0)
        self.assertEqual(self.check()["status"], "current")
        self.ids.insert(0, old)
        (self.root / "SKILL.md").write_text("new")
        self.trees[old] = snapshot(self.root)
        self.assertEqual(self.check(DAY)["status"], "refreshed")
        self.assertEqual(self.check(2 * DAY)["status"], "current")

    def test_local_edit_is_not_refresh(self):
        self.assertEqual(self.check()["status"], "available")
        (self.root / "SKILL.md").write_text("edited")
        self.assertEqual(self.check(DAY)["status"], "different")
