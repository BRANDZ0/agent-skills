"""Check exported cloth marker movement and settling in a motion-to-rest replay."""
import argparse
import json
from pathlib import Path
import sys

from check_actions import unique_keys
from check_trace import inspect_trace, numeric


def evaluate(data):
    errors = inspect_trace(data)
    deadline, free = data.get("settle_by"), data.get("free")
    if type(deadline) is not int or not data["start"] + 2 <= deadline < data["end"]:
        raise ValueError("need at least two movement and two settled samples")
    if not isinstance(free, dict) or not free:
        raise ValueError("supply named free markers or use check_trace for fitted clothing")
    split = deadline - data["start"]
    for name, bounds in free.items():
        if name not in data["limits"] or not isinstance(bounds, list) or len(bounds) != 2:
            raise ValueError(f"{name}: expected a measured marker and two bounds")
        if not all(map(numeric, bounds)) or bounds[0] <= 0 or bounds[1] < 0:
            raise ValueError(f"{name}: require positive movement and nonnegative rest bounds")
        values = [row[name] for row in data["frames"]]
        active, rest = values[:split], values[split:]
        excursion = max(active) - min(active)
        variation = max(rest) - min(rest)
        if excursion < bounds[0]:
            errors.append(f"{name}: movement range {excursion:.6g} below {bounds[0]} before frame {deadline}")
        if variation > bounds[1]:
            errors.append(f"{name}: rest range {variation:.6g} exceeds {bounds[1]} from frame {deadline}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.trace.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        errors = evaluate(data)
    except (ValueError, OSError, OverflowError) as exc:
        print(exc, file=sys.stderr)
        return 2
    if errors:
        print(*errors[:20], sep="\n", file=sys.stderr)
        return 1
    print("Cloth sample limits met. Inspect the matching video for intersections and silhouette.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
