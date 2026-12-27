"""Compare disclosure with plugin metadata without launching hook commands."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/unslop-ui"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


class DisclosureTests(unittest.TestCase):
    def test_reviewed_commands(self):
        page = (ROOT / "docs/unslop-ui-trust.md").read_text(encoding="utf-8")
        reminder, tip = re.findall(r"^```sh\n(.*?)\n```$", page, re.M | re.S)
        self.assertEqual(read(SKILL / "hooks/hooks.json"), {
            "hooks": {"UserPromptSubmit": [
                {"hooks": [{"type": "command", "command": reminder, "timeout": 5}]}
            ]}
        })
        market = read(ROOT / ".claude-plugin/marketplace.json")
        plugin, = [p for p in market["plugins"] if p["name"] == "unslop-ui"]
        self.assertEqual(plugin["source"], "./skills/unslop-ui")
        self.assertEqual(plugin["hooks"], {"SessionStart": [
            {"matcher": "startup", "hooks": [
                {"type": "command", "shell": "bash", "command": tip, "timeout": 5}
            ]}
        ]})
        self.assertEqual(set(read(SKILL / ".codex-plugin/plugin.json")),
                         {"name", "description", "skills"})


if __name__ == "__main__":
    unittest.main()
