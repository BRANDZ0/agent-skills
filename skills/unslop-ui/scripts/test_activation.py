"""Check the plugin entry points without requiring a host or user credentials."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ActivationTests(unittest.TestCase):
    def test_codex_entry_uses_shared_guide(self):
        manifest = json.loads((ROOT / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
        entry = ROOT / manifest["skills"] / manifest["name"] / "SKILL.md"
        text = entry.read_text(encoding="utf-8")
        self.assertIn("name: unslop-ui", text)
        target = re.search(r"\[main Unslop UI instructions\]\(([^)]+)\)", text)
        self.assertIsNotNone(target)
        self.assertEqual((entry.parent / target.group(1)).resolve(), ROOT / "SKILL.md")
        self.assertTrue((ROOT / "SKILL.md").is_file())

    def test_fixed_nonblocking_reminder(self):
        events = json.loads((ROOT / "hooks/hooks.json").read_text(encoding="utf-8"))["hooks"]
        self.assertEqual(set(events), {"UserPromptSubmit"})
        group, = events["UserPromptSubmit"]
        self.assertEqual(set(group), {"hooks"})
        hook, = group["hooks"]
        self.assertEqual(set(hook), {"type", "command", "timeout"})
        self.assertEqual(hook["type"], "command")
        self.assertEqual(hook["timeout"], 5)
        self.assertRegex(hook["command"], r'^echo "[A-Za-z0-9 ,.\-]+"$')
        self.assertIn("unslop-ui", hook["command"])
        self.assertIn("follow-ups", hook["command"])
        self.assertIn("Skip unrelated work", hook["command"])

    def test_standalone_discovery(self):
        settings = (ROOT / "agents/openai.yaml").read_text(encoding="utf-8")
        self.assertIn("allow_implicit_invocation: true", settings)
