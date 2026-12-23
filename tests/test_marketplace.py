import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class MarketplaceTests(unittest.TestCase):
    def test_catalog_matches_standalone_skills(self):
        manifest = ROOT / ".claude-plugin/marketplace.json"
        catalog = json.loads(manifest.read_text(encoding="utf-8"))
        skills = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertTrue(skills)
        self.assertCountEqual([item["name"] for item in catalog["plugins"]], skills)
        for plugin in catalog["plugins"]:
            name = plugin["name"]
            with self.subTest(skill=name):
                self.assertEqual(plugin["source"], f"./skills/{name}")
                self.assertEqual(plugin["skills"], ["./"])
                self.assertFalse(plugin["strict"])
                guide = (ROOT / "docs" / f"{name}.md").read_text(encoding="utf-8")
                self.assertIn(f"/plugin install {name}@{catalog['name']}", guide)
                self.assertIn(f"skills add BRANDZ0/agent-skills --skill {name}", guide)
                self.assertIn(f"/commits/main/skills/{name}.atom", guide)
