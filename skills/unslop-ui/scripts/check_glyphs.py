"""Inspect UTF-8 corpus coverage in ordered standalone font files."""
import argparse
import json
from pathlib import Path
import sys
import unicodedata


def coverage(text, maps):
    # Inspect visible code points only. Shaping, sequences and writing direction
    # require a separate engine review.
    points = sorted({ord(c) for c in text
                     if unicodedata.category(c) not in ("Cc", "Cf", "Zl", "Zp")
                     and not 0xFE00 <= ord(c) <= 0xFE0F
                     and not 0xE0100 <= ord(c) <= 0xE01EF})
    if not points:
        raise ValueError("No testable code points")
    used = [[] for _ in maps]
    missing = []
    for point in points:
        label = f"U+{point:04X} {chr(point)}"
        for i, available in enumerate(maps):
            if point in available:
                used[i].append(label)
                break
        else:
            missing.append(label)
    return dict(checked=len(points), primary_count=len(used[0]), fallback=used[1:], missing=missing)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("corpus", type=Path)
    parser.add_argument("fonts", type=Path, nargs="+")
    args = parser.parse_args()
    try:
        from fontTools.ttLib import TTFont, TTLibError
    except ImportError:
        parser.error("fontTools is required for font inspection")
    try:
        text = args.corpus.read_text(encoding="utf-8-sig")
        maps = []
        for path in args.fonts:
            with TTFont(path, lazy=True) as font:
                cmap = font.getBestCmap()
                if not cmap:
                    parser.error(f"No Unicode character map in {path}")
                maps.append({cp for cp, name in cmap.items() if font.getGlyphID(name) != 0})
        report = coverage(text, maps)
        report["fonts"] = [str(path) for path in args.fonts]
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return int(bool(report["missing"]))
    except (OSError, ValueError, TTLibError, KeyError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
