"""Optional illustration. Run with Python and tiktoken from the repository root."""
from pathlib import Path

import tiktoken

ROOT = Path(__file__).resolve().parents[1]
encoding = tiktoken.get_encoding("o200k_base")


def count(path):
    return len(encoding.encode(path.read_text(encoding="utf-8")))


if __name__ == "__main__":
    skill = ROOT / "skills/reprompter"
    for path in [skill / "SKILL.md", *sorted((skill / "references").glob("*.md"))]:
        print(f"{path.relative_to(ROOT)}: {count(path)}")
    fixtures = ROOT / "tests/fixtures/reprompter"
    print(f"rally: {count(fixtures / 'rough.txt')} -> {count(fixtures / 'mega.txt')}")
    for before in sorted((fixtures / "examples").glob("*.before.txt")):
        after = before.with_name(before.name.replace(".before", ".after"))
        print(f"{before.name.split('.')[0]}: {count(before)} -> {count(after)}")
