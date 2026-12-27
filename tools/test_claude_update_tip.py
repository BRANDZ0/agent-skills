"""Exercise the Claude-only startup reminder with an isolated plugin data path."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class UpdateTipTests(unittest.TestCase):
    def setUp(self):
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(market["name"], "brandz0-skills")
        plugins = [p for p in market["plugins"] if "SessionStart" in p.get("hooks", {})]
        self.assertEqual([p["name"] for p in plugins], ["unslop-ui"])
        group, = plugins[0]["hooks"]["SessionStart"]
        self.assertEqual(group["matcher"], "startup")
        hook, = group["hooks"]
        self.assertEqual(hook["shell"], "bash")
        self.command = hook["command"]
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.shell = shutil.which("sh") or shutil.which("bash")
        if not self.shell:
            self.skipTest("Needs a POSIX shell")

    def invoke(self, directory=None):
        env = {"PATH": os.environ["PATH"]}
        if directory:
            env["CLAUDE_PLUGIN_DATA"] = str(directory)
        return subprocess.check_output([self.shell, "-c", self.command],
                                       cwd=self.root, env=env, text=True)

    def test_one_tip_per_plugin_data_directory(self):
        folder = self.root / "path with spaces" / "unslop-ui"
        message = json.loads(self.invoke(folder))["systemMessage"]
        self.assertIn("Unslop UI", message)
        self.assertIn("/plugin > Marketplaces > brandz0-skills > Auto-update", message)
        self.assertEqual(self.invoke(folder), "")
        self.assertEqual(len(list(folder.iterdir())), 1)

    def test_unavailable_storage_is_silent(self):
        self.assertEqual(self.invoke(), "")
        occupied = self.root / "file"
        occupied.write_text("unchanged", encoding="utf-8")
        self.assertEqual(self.invoke(occupied), "")
        self.assertEqual(occupied.read_text(encoding="utf-8"), "unchanged")
