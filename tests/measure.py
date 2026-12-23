"""Optional illustration. Run with Python and tiktoken from the repository root."""
import subprocess
import sys
import tempfile
from pathlib import Path

import tiktoken

encoding = tiktoken.get_encoding("o200k_base")
skill = Path(__file__).resolve().parents[1] / "skills/tokenflow"


def count(text):
    return len(encoding.encode(text))


def compare(label, original, shorter):
    print(label, count(original), count(shorter))


def preview(log):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "run.log"
        path.write_bytes(log.encode())
        return subprocess.check_output(
            [sys.executable, str(skill / "scripts/focus.py"), str(path)],
            encoding="utf-8",
        )


if __name__ == "__main__":
    print("Skill body including metadata", count((skill / "SKILL.md").read_text(encoding="utf-8")))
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
