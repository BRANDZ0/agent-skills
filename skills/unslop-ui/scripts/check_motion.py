"""Check rolling channel excursion in a single final-pose beat."""
import json
import math
from collections import deque
from pathlib import Path
import sys

from check_actions import unique_keys


def number(value):
    return type(value) in (int, float) and math.isfinite(value)


def ranges(values, width):
    low, high = deque(), deque()
    for i, value in enumerate(values):
        for q in (low, high):
            if q and q[0] <= i - width:
                q.popleft()
        while low and values[low[-1]] >= value:
            low.pop()
        while high and values[high[-1]] <= value:
            high.pop()
        low.append(i)
        high.append(i)
        if i + 1 >= width:
            yield i, values[high[0]] - values[low[0]]


def check(data):
    if not isinstance(data, dict):
        raise ValueError("Expected a trace object")
    limits, frames = data.get("limits"), data.get("frames")
    if not isinstance(limits, dict) or not limits or "frame" in limits:
        raise ValueError("Expected channel limits")
    if not isinstance(frames, list) or len(frames) < 2:
        raise ValueError("Expected at least two frames")
    width = data.get("window", len(frames))
    if type(width) is not int or not 2 <= width <= len(frames):
        raise ValueError("Invalid window length")
    for i, row in enumerate(frames):
        if not isinstance(row, dict) or type(row.get("frame")) is not int:
            raise ValueError("Missing integer frame number")
        if row["frame"] != frames[0]["frame"] + i:
            raise ValueError("Nonconsecutive frames")
    failures = []
    for name, bounds in limits.items():
        if (not name.strip() or not isinstance(bounds, list) or len(bounds) != 2
                or not all(map(number, bounds)) or not 0 <= bounds[0] <= bounds[1]):
            raise ValueError(f"Invalid range for {name}")
        values = [row.get(name) for row in frames]
        if not all(map(number, values)):
            raise ValueError(f"Missing or invalid channel {name}")
        reported = set()
        for i, span in ranges(values, width):
            if bounds[0] <= span <= bounds[1]:
                continue
            kind = "too little" if span < bounds[0] else "too much"
            if kind not in reported:
                start = frames[i+1-width]["frame"]
                failures.append(f"{name} frames {start}-{frames[i]['frame']}: {kind} motion ({span:g})")
                reported.add(kind)
    return failures


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: check_motion.py motion.json")
    try:
        results = check(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"),
                                   object_pairs_hook=unique_keys))
    except (OSError, ValueError, OverflowError) as exc:
        print(exc, file=sys.stderr)
        sys.exit(2)
    for result in results:
        print(result)
    print(f"{len(results)} channel warnings. Review the actual animation.")
    sys.exit(int(bool(results)))
