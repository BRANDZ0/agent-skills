"""Inspect one ordered NPC navigation trace in seconds and meters."""
import argparse
import json
import math
from pathlib import Path
import sys

from check_actions import unique_keys


def measure(record, key):
    x = record.get(key)
    if type(x) not in (float, int) or not math.isfinite(x) or x < 0:
        raise ValueError(f"Expected finite nonnegative {key}")
    return x


def check(data):
    if not isinstance(data, dict):
        raise ValueError("Expected route object")
    rows = data.get("samples")
    if not isinstance(rows, list) or len(rows) < 2:
        raise ValueError("Expected at least two samples")
    timeout = measure(data, "stall_s")
    progress = measure(data, "progress_m")
    if not timeout or not progress:
        raise ValueError("Positive stall_s and progress_m required")
    issues = []
    previous = -1
    anchor = None
    start = 0
    terminal = False
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Expected a sample object")
        t = measure(row, "time")
        state = row.get("state")
        if t <= previous or state not in ("move", "wait", "replan", "arrive", "blocked", "dead"):
            raise ValueError("Expected increasing time and known state")
        previous = t
        if type(row.get("penetrating")) is not bool or type(row.get("walking")) is not bool:
            raise ValueError("Expected penetration and walking flags")
        if terminal:
            issues.append(f"{t}s: route continued after terminal result")
        if row["penetrating"]:
            issues.append(f"{t}s: crossed a blocker")
        if state == "move":
            left = measure(row, "remaining_m")
            if anchor is None or anchor - left >= progress:
                anchor, start = left, t
            elif t - start >= timeout:
                issues.append(f"{t}s: no meaningful progress since {start}s")
                anchor, start = left, t
        else:
            anchor = None
            if row["walking"]:
                issues.append(f"{t}s: walk cycle active during {state}")
        if state == "arrive":
            if row.get("within_reach") is not True or row.get("clear") is not True:
                issues.append(f"{t}s: invalid arrival")
        terminal = state in ("arrive", "blocked", "dead")
    if not terminal:
        issues.append("Missing terminal result")
    return issues


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    args = parser.parse_args()
    try:
        issues = check(json.loads(args.trace.read_text(encoding="utf-8"), object_pairs_hook=unique_keys))
    except (ValueError, OSError, OverflowError) as exc:
        parser.error(str(exc))
    for message in issues[:20]:
        print(message)
    print(f"{len(issues)} route issues")
    sys.exit(int(bool(issues)))
