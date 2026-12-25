"""Check an evaluated support marker or free-flight mass center in meters."""
import argparse
import json
import math
from pathlib import Path
import sys

from check_actions import unique_keys
from check_trace import numeric


def vector(value):
    if not isinstance(value, list) or len(value) != 3 or not all(map(numeric, value)):
        raise ValueError("expected three finite coordinates")
    return value


def evaluate(data):
    if not isinstance(data, dict):
        raise ValueError("expected an interval object")
    mode = data.get("mode")
    key = {"plant": "target", "glide": "targets", "flight": "gravity"}.get(mode) if isinstance(mode, str) else None
    if not key or set(data) != {"mode", "start", "end", "fps", "tolerance_m", "frames", key}:
        raise ValueError("expected plant with target, glide with targets or flight with gravity")
    fps, tol = data["fps"], data["tolerance_m"]
    if not numeric(fps) or fps <= 0 or not numeric(tol) or tol < 0:
        raise ValueError("expected positive fps and nonnegative tolerance_m")
    start, end, rows = data["start"], data["end"], data["frames"]
    if type(start) is not int or type(end) is not int or not isinstance(rows, list) or (
        len(rows) != end - start + 1 or len(rows) < (3 if mode == "flight" else 2)
    ):
        raise ValueError("incomplete range or too few samples")
    points = []
    for i, row in enumerate(rows, start):
        if not isinstance(row, list) or len(row) != 4 or type(row[0]) is not int or row[0] != i:
            raise ValueError(f"expected frame {i} with three coordinates")
        points.append(vector(row[1:]))
    if mode == "plant":
        expected = [vector(data[key])] * len(rows)
    elif mode == "glide":
        if not isinstance(data[key], list) or len(data[key]) != len(rows):
            raise ValueError("expected one glide target per frame")
        expected = list(map(vector, data[key]))
    else:
        gravity = vector(data[key])
        duration = (end - start) / fps
        if not math.isfinite(duration) or duration <= 0:
            raise ValueError("invalid duration")
        expected = []
        for index in range(len(rows)):
            u = index / (end - start)
            t = index / fps
            expected.append(vector([(1-u)*a + u*b + 0.5*g*t*(t-duration)
                                    for a, b, g in zip(points[0], points[-1], gravity)]))
    errors = []
    for i, (observed, target) in enumerate(zip(points, expected), start):
        distance = math.dist(observed, target)
        if distance > tol + 1e-12:
            errors.append(f"frame {i}: {mode} error {distance:.6g} m exceeds {tol} m")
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
    print("Interval within bounds. Inspect support changes and adjacent frames.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
