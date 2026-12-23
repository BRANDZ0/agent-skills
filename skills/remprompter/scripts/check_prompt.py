"""Check a rewritten prompt locally. Reads files only; sends nothing anywhere.

Usage: python check_prompt.py REWRITE [--original ROUGH]
Exit 1 when placeholders remain or exact facts from the original are missing.
"""
import argparse
import re
import sys
from pathlib import Path

PLACEHOLDER = re.compile(r"\[(?:TODO|TBD|insert[^\]]*|placeholder[^\]]*)\]|\{\{[^}]*\}\}|<(?:insert|your)[^>]*>|\bTODO\b", re.I)
SLOP = [
    "world-class", "world class", "you are an expert", "delve", "unleash", "unlock your", "elevate",
    "cutting-edge", "cutting edge", "seamless", "game-changer", "game changer", "tapestry",
    "it's not just", "it’s not just", "take a deep breath", "your career depends", "best in class",
    "stunning", "next-level", "next level", "revolutionary", "synergy",
]
VAGUE = ["make it better", "make it pop", "nice", "good looking", "modern look", "clean ui", "etc.", "and so on", "whatever works"]
DONE = re.compile(r"\b(done when|complete when|definition of done|acceptance|success criteria|done:)", re.I)
VERIFY = re.compile(r"\b(verify|verification|tests?|check|inspect|confirm|captures?|compare|measure|reproduce|run)\b", re.I)
FACTS = [
    re.compile(r"https?://\S+[^\s.,;)]"),
    re.compile(r"`([^`\n]+)`"),
    re.compile(r"\"([^\"\n]{2,})\"|“([^”\n]{2,})”"),
    re.compile(r"(?<![\w/\\])(?:[\w.-]+[/\\])+[\w.*-]+"),
    re.compile(r"\b[\w-]+\.(?:py|js|ts|tsx|jsx|cs|go|rs|java|json|ya?ml|md|html|css|sql|uxml|txt|png|svg)\b"),
    re.compile(r"\b[a-z]+[A-Z]\w*\b|\b[A-Z][a-z]+[A-Z]\w*\b|\b\w+_\w+\b"),
    re.compile(r"(?<![\w.])\d+(?:[.,:]\d+)*(?:%|px|ms|s|fps|k|m|gb|mb)?(?!\w|\.\d)", re.I),
]


def read(path):
    return Path(path).read_text(encoding="utf-8", errors="replace")


def count_tokens(text):
    try:
        import tiktoken
        return str(len(tiktoken.get_encoding("o200k_base").encode(text)))
    except Exception:
        return f"~{max(1, len(text) // 4)}"


def facts(text):
    found = []
    for pattern in FACTS:
        for match in pattern.finditer(text):
            value = next((g for g in match.groups() if g), match.group(0)) if match.groups() else match.group(0)
            value = value.strip()
            if value and value not in found:
                found.append(value)
    return found


def present(value, text):
    if re.fullmatch(r"[\d.,:]+\w*%?", value):
        return re.search(rf"(?<![\w.]){re.escape(value)}(?![\w])", text) is not None
    return value in text


def check(rewrite, original=None):
    errors, warnings = [], []
    lower = rewrite.lower()
    for match in PLACEHOLDER.finditer(rewrite):
        errors.append(f"placeholder left: {match.group(0)}")
    if original is not None:
        for value in facts(original):
            if not present(value, rewrite):
                errors.append(f"missing from original: {value}")
    warnings += [f"slop phrase: {p}" for p in SLOP if p in lower]
    warnings += [f"vague phrase: {p}" for p in VAGUE if re.search(rf"(?<!\w){re.escape(p)}(?!\w)", lower)]
    if len(rewrite.split()) > 40:
        if not DONE.search(rewrite):
            warnings.append("no observable done condition")
        if not VERIFY.search(rewrite):
            warnings.append("no verification step")
    return errors, warnings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("rewrite")
    parser.add_argument("--original")
    args = parser.parse_args(argv)
    rewrite = read(args.rewrite)
    original = read(args.original) if args.original else None
    errors, warnings = check(rewrite, original)
    size = f"tokens: {count_tokens(rewrite)}"
    if original is not None:
        size = f"tokens: {count_tokens(original)} -> {count_tokens(rewrite)}"
    print(size)
    for line in errors:
        print("ERROR", line)
    for line in warnings:
        print("WARN", line)
    if not errors and not warnings:
        print("OK")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
