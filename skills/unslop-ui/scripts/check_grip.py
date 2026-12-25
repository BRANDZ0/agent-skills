"""Measure rigid hand-to-prop socket drift during an uninterrupted hold."""
import argparse
import json
import math
from pathlib import Path
import sys

from check_actions import unique_keys
from check_trace import numeric


def pose(values):
    if not isinstance(values, list) or len(values) != 7 or not all(map(numeric, values)):
        raise ValueError("expected position plus quaternion, seven finite numbers")
    length = math.hypot(*values[3:])
    if abs(length - 1) > 0.01:
        raise ValueError("expected a unit quaternion")
    return values[:3], [x / length for x in values[3:]]


def evaluate(data):
    if not isinstance(data, dict):
        raise ValueError("expected a hold interval")
    start, end, rows = (data.get(k) for k in ("start", "end", "frames"))
    if type(start) is not int or type(end) is not int or start >= end or not isinstance(
        rows, list
    ) or len(rows) != end - start + 1:
        raise ValueError("expected consecutive samples covering at least two frames")
    mm, deg = data.get("max_mm"), data.get("max_deg")
    if not numeric(mm) or mm < 0 or not numeric(deg) or not 0 <= deg <= 180:
        raise ValueError("invalid max_mm or max_deg")
    errors = []
    for i, row in enumerate(rows, start):
        if not isinstance(row, dict) or type(row.get("frame")) is not int or row["frame"] != i:
            raise ValueError(f"expected frame {i}")
        p, q = pose(row.get("palm"))
        r, s = pose(row.get("grip"))
        distance = 1000 * math.dist(p, r)
        # q and -q are the same rotation. Chord distance stays stable near zero.
        chord = min(math.dist(q, s), math.dist(q, [-x for x in s]))
        angle = math.degrees(4 * math.asin(min(1, chord / 2)))
        if distance > mm + 1e-9 or angle > deg + 1e-9:
            errors.append(f"frame {i}: {distance:.5g} mm, {angle:.5g} degrees")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("interval", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.interval.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        errors = evaluate(data)
    except (OSError, ValueError, OverflowError) as exc:
        print(exc, file=sys.stderr)
        return 2
    if errors:
        print(*errors[:20], sep="\n", file=sys.stderr)
        return 1
    print("Grip samples within bounds. Inspect finger contacts and release.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
