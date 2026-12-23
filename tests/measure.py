"""Optional illustration. Run with Python and tiktoken from the repository root."""
import subprocess
import sys
import tempfile
from pathlib import Path

import tiktoken

encoding = tiktoken.get_encoding("o200k_base")
skill = Path(__file__).resolve().parents[1] / "skills/token-reducer"


def count(text):
    return len(encoding.encode(text))


def compare(label, original, shorter):
    before, after = count(original), count(shorter)
    print(f"{label}: {before} -> {after} | saved {before-after} ({1-after/before:.1%})")


def preview(log):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "run.log"
        path.write_bytes(log.encode())
        return subprocess.check_output(
            [sys.executable, str(skill / "scripts/focus.py"), str(path)],
            encoding="utf-8",
        )


if __name__ == "__main__":
    overhead = count((skill / "SKILL.md").read_text(encoding="utf-8"))
    print("Skill body including metadata", overhead)
    compare("Command",
            "To see which files you have staged for your next commit, you can run the following command: git diff --cached --name-only",
            "git diff --cached --name-only")
    compare("Release decision",
            "I would hold off on deploying this release. Although all 42 unit tests passed, "
            "the payment integration test timed out. I recommend rerunning it before deploying.",
            "Hold deployment. 42 unit tests passed, but the payment integration test timed out. Rerun it first.")
    compare("Written example",
            "I found that the checkout test was failing because the session fixture had expired. "
            "I refreshed the fixture and ran the checkout test again. It passed, but I have not "
            "run the full test suite yet.",
            "Expired session fixture. Refreshed it. Checkout passed. Full suite pending.")
    for label, log in [
        ("Short", "FAIL checkout\n"),
        ("Mixed", "".join(f"building module {i}\n" for i in range(120))
         + "warning: retry\n" * 10 + "FAIL checkout\n"),
        ("Repeated", "warning: duplicate resource\n" * 1000 + "FAIL checkout\n"),
    ]:
        output = preview(log)
        assert "FAIL checkout" in output
        compare(label, log, output)
        if label == "Mixed":
            for runs in (1, 2, 5, 10):
                before = count(log) * runs
                after = overhead + count(output) * runs
                print(f"{runs} mixed logs + one skill load: {before} -> {after} ({1-after/before:.1%} saved)")
