"""Optional illustration. Run with Python and tiktoken from the repository root."""
from pathlib import Path

import tiktoken

ROOT = Path(__file__).resolve().parents[1]
encoding = tiktoken.get_encoding("o200k_base")


def count(path):
    return len(encoding.encode(path.read_text(encoding="utf-8")))


if __name__ == "__main__":
    skill = ROOT / "skills/remprompter"
    for path in [skill / "SKILL.md", *sorted((skill / "references").glob("*.md"))]:
        print(f"{path.relative_to(ROOT)}: {count(path)}")
    for mode in ("rough", "run", "draft", "mega"):
        print(f"{mode}: {count(ROOT / 'tests/fixtures/remprompter' / f'{mode}.txt')}")
