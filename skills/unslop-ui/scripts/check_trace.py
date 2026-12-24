"""Check exported per-frame metrics against project-supplied inclusive limits."""
import argparse
import json
import math
from pathlib import Path
import sys

from check_actions import unique_keys


def numeric(value):
    return type(value) in (int, float) and math.isfinite(value)


def inspect_trace(data):
    if not isinstance(data, dict):
        raise ValueError("expected a trace object")
    limits = data.get("limits")
    frames = data.get("frames")
    start, end = data.get("start"), data.get("end")
    if type(start) is not int or type(end) is not int or end <= start:
        raise ValueError("declare integer start and end covering at least two samples")
    if not isinstance(limits, dict) or not limits or not isinstance(frames, list):
        raise ValueError("expected nonempty limits and a frames array")
    for name, bounds in limits.items():
        if not name.strip() or name == "frame" or not isinstance(bounds, list):
            raise ValueError(f"invalid metric {name}")
        if len(bounds) != 2 or not all(map(numeric, bounds)) or bounds[0] > bounds[1]:
            raise ValueError(f"{name}: expected finite [minimum, maximum]")
    if len(frames) != end - start + 1:
        raise ValueError("frame count does not match inclusive range")
    failures = []
    for index, row in enumerate(frames, start):
        if not isinstance(row, dict) or type(row.get("frame")) is not int or row["frame"] != index:
            raise ValueError(f"expected consecutive frame {index}")
        if set(row) != set(limits) | {"frame"}:
            raise ValueError(f"frame {index}: metric names must match limits")
        for name, (low, high) in limits.items():
            value = row[name]
            if not numeric(value):
                raise ValueError(f"frame {index}: invalid {name}")
            if not low <= value <= high:
                failures.append(f"frame {index}: {name}={value} outside [{low}, {high}]")
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.trace.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        failures = inspect_trace(data)
    except (ValueError, OSError, OverflowError) as error:
        print(error, file=sys.stderr)
        return 2
    if failures:
        print(*failures[:20], sep="\n", file=sys.stderr)
        print(f"{len(failures)} violations", file=sys.stderr)
        return 1
    print(f"{len(data['frames'])} samples within declared limits. Inspect matching captures.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
