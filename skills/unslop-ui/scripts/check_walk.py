"""Measure support-relative foot drift and optional paired grip error."""
import json
import math
from pathlib import Path
import sys

from check_actions import unique_keys


def number(x):
    return type(x) in (int, float) and math.isfinite(x)


def point(x):
    if not isinstance(x, list) or len(x) != 3 or not all(map(number, x)):
        raise ValueError("Expected finite XYZ coordinates")
    return x


def check(data):
    if not isinstance(data, dict):
        raise ValueError("Expected a capture object")
    slide, gap = data.get("max_slide_m"), data.get("max_gap_m")
    paired = "max_gap_m" in data
    if not number(slide) or slide < 0 or (paired and (not number(gap) or gap < 0)):
        raise ValueError("Expected finite nonnegative limits")
    frames = data.get("frames")
    if not isinstance(frames, list) or len(frames) < 2:
        raise ValueError("Expected consecutive frames")
    starts, active, failures = {}, set(), []
    previous = None
    checks = holds = 0
    for row in frames:
        if not isinstance(row, dict) or type(row.get("frame")) is not int:
            raise ValueError("Expected a frame number")
        frame = row["frame"]
        if previous is not None and frame != previous + 1:
            raise ValueError(f"Missing or unordered sample before frame {frame}")
        previous = frame
        feet = row.get("feet")
        if not isinstance(feet, dict):
            raise ValueError(f"Frame {frame} needs a feet object")
        for key, pos in feet.items():
            point(pos)
            if not key.strip() or (key in starts and key not in active):
                raise ValueError(f"Frame {frame} needs a unique contact ID")
            if key in active:
                checks += 1
                drift = math.dist(starts[key], pos)
                if drift > slide:
                    failures.append(f"frame {frame} {key} drift {drift:.5f} m")
            else:
                starts[key] = pos
        active = set(feet)
        if paired != ("grip" in row):
            raise ValueError("Supply max_gap_m and grip on every frame together")
        if paired and row["grip"] is not None:
            pair = row["grip"]
            if not isinstance(pair, list) or len(pair) != 2:
                raise ValueError("Expected two grip anchors")
            holds += 1
            distance = math.dist(point(pair[0]), point(pair[1]))
            if distance > gap:
                failures.append(f"frame {frame} grip gap {distance:.5f} m")
    if not checks or (paired and holds < 2):
        raise ValueError("Insufficient sustained foot or grip samples")
    return failures


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: check_walk.py walk.json", file=sys.stderr)
        sys.exit(2)
    try:
        result = check(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"),
                                  object_pairs_hook=unique_keys))
    except (ValueError, OverflowError, OSError) as exc:
        print(exc, file=sys.stderr)
        sys.exit(2)
    for message in result[:20]:
        print(message)
    print(f"{len(result)} contact violations. Inspect the matching playback.")
    sys.exit(int(bool(result)))
