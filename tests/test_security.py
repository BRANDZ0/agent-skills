import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "skills/security"
SCRIPT = ROOT / "scripts/check_release.py"


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.record = json.loads((ROOT / "references/release-template.json").read_text())
        self.record.update(revision="abc", environment="test")
        for check in self.record["checks"].values():
            check.update(status="pass", evidence="fixture test passed")

    def check(self, expected, content=None):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "release record.json"
            path.write_text(content or json.dumps(self.record), encoding="utf-8")
            run = subprocess.run([sys.executable, str(SCRIPT), str(path), "--revision", "abc", "--environment", "test"],
                                 capture_output=True, text=True)
            self.assertEqual(run.returncode, expected, run.stdout + run.stderr)
            self.assertNotIn("private-marker", run.stdout + run.stderr)

    def test_complete(self):
        self.check(0)

    def test_incomplete(self):
        for state in ("unknown", "fail", "na", "pass"):
            self.record["checks"]["identity"] = {"status": state, "evidence": ""}
            self.check(1)
        del self.record["checks"]["identity"]
        self.check(1)

    def test_wrong_revision(self):
        self.record["revision"] = "old"
        self.check(1)

    def test_wrong_environment(self):
        self.record["environment"] = "another"
        self.check(1)

    def test_no_coverage(self):
        for check in self.record["checks"].values():
            check["status"] = "na"
        self.check(1)

    def test_findings(self):
        issue = dict(severity="critical", status="open", summary="private-marker",
                     evidence="fixture", owner="ops", follow_up="review")
        self.record["findings"].append(issue)
        self.check(1)
        issue["severity"] = "high"
        self.check(1)
        issue["status"] = "fixed"
        issue["evidence"] = ""
        self.check(1)
        issue["evidence"] = "regression passed"
        self.check(0)

    def test_invalid(self):
        self.check(2, '{"private-marker": 1, "private-marker": 2}')
        self.check(2, "private-marker")
        self.record["findings"] = [{"status": "unknown"}]
        self.check(2)
