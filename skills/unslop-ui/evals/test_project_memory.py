"""Exercise the installed helper in separate processes and a disposable private home."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "project_memory.py"


class ProjectMemory(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.home = self.base / "home"
        self.home.mkdir()
        self.project = self.base / "project one"
        self.project.mkdir()
        self.payload = dict(kind="correction", lesson="Keep grip during fall.",
                            source="User correction", check="Replay landing.")

    def call(self, *args, payload=None, expected=0, project=None, off=False):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home),
                   UNSLOP_UI_MEMORY="off" if off else "on")
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), "--project",
                                 str(project or self.project), *args],
                                env=env, input=json.dumps(payload), capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stderr)
        return json.loads(result.stdout) if result.stdout else None

    def test_round_trip_and_stale_writes(self):
        self.assertFalse(self.call("index")["enabled"])
        self.call("save", "bow", "new", payload=self.payload, expected=2)
        self.assertFalse((self.home / ".unslop-ui").exists())
        self.call("enable")
        rev = self.call("save", "bow", "new", payload=self.payload)["revision"]
        self.assertIn(self.payload["lesson"], self.call("read", "bow")["body"])
        self.assertEqual(self.call("index")["notes"][0]["revision"], rev)
        self.payload["lesson"] = "Keep grip through landing."
        new = self.call("save", "bow", rev, payload=self.payload)["revision"]
        self.call("save", "bow", rev, payload=self.payload, expected=2)
        self.call("forget", "bow", rev, expected=2)
        self.assertEqual(self.call("read", "bow")["revision"], new)
        self.call("forget", "bow", new)
        self.assertEqual(self.call("index")["notes"], [])
        self.assertEqual(list(self.project.iterdir()), [])

    def test_scope_and_disable(self):
        self.call("enable")
        self.call("save", "bow", "new", payload=self.payload)
        other = self.base / "other"
        other.mkdir()
        self.assertFalse(self.call("index", project=other)["enabled"])
        self.assertFalse(self.call("--profile", "second", "index")["enabled"])
        self.assertEqual(self.call("index", off=True), {"disabled": True})
        self.assertEqual(self.call("forget", "bow", "new", off=True), {"disabled": True})
        self.assertEqual(len(self.call("index")["notes"]), 1)
        self.call("enable", project=self.home, expected=2)

    def test_reject_invalid_note(self):
        self.call("enable")
        self.call("save", "../outside", "new", payload=self.payload, expected=2)
        for bad in (dict(kind="permission"), dict(lesson="a\nb"), dict(source=""),
                    dict(check="x"*361), dict(extra="oops")):
            self.call("save", "bow", "new", payload=dict(self.payload, **bad), expected=2)
        self.assertEqual(self.call("index")["notes"], [])

    @unittest.skipUnless(os.name == "posix", "POSIX links")
    def test_linked_store(self):
        (self.home / ".unslop-ui").symlink_to(self.project, target_is_directory=True)
        self.call("enable", expected=2)
        self.assertEqual(list(self.project.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
