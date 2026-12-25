"""Evaluate a single release-to-rest interval per region using a check_trace export."""
import argparse
import json
import sys
from pathlib import Path

from check_actions import unique_keys
from check_trace import inspect_trace, numeric


def evaluate(data):
    failures = inspect_trace(data)
    release = data.get("release")
    deadline = data.get("settle_by")
    if not (type(release) is int and type(deadline) is int
            and data["start"] <= release < deadline < data["end"]):
        raise ValueError("need release < settle_by and at least two settled samples")
    regions = data.get("regions")
    if not isinstance(regions, dict) or not regions:
        raise ValueError("supply a regions object")
    for metric, target in regions.items():
        if metric not in data["limits"] or not isinstance(target, list) or len(target) != 3:
            raise ValueError(f"{metric}: expected [min_peak, max_peak, rest_tolerance]")
        if not all(map(numeric, target)) or not 0 <= target[2] < target[0] <= target[1]:
            raise ValueError(f"{metric}: need 0 <= rest_tolerance < min_peak <= max_peak")
        low, high, rest = target
        active = [r for r in data["frames"] if release <= r["frame"] < deadline]
        peak = max(active, key=lambda r: abs(r[metric]))
        if not low <= abs(peak[metric]) <= high:
            failures.append(f"{metric}: peak {abs(peak[metric])} at frame {peak['frame']} outside [{low}, {high}]")
        for row in data["frames"]:
            if row["frame"] >= deadline and abs(row[metric]) > rest:
                failures.append(f"{metric}: residual {row[metric]} at frame {row['frame']} exceeds ±{rest}")
                break
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    args = parser.parse_args()
    try:
        failures = evaluate(json.loads(args.trace.read_text(encoding="utf-8"), object_pairs_hook=unique_keys))
    except (ValueError, OSError, OverflowError) as error:
        print(error, file=sys.stderr)
        return 2
    if failures:
        print(*failures[:20], sep="\n", file=sys.stderr)
        return 1
    print("Supplied motion and rest limits met. Inspect the matching clip.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
