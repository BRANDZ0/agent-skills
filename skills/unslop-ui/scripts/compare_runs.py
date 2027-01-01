"""Compare paired latency observations supplied as JSON on stdin."""
import json
import math
import statistics
import sys


def compare(rows):
    if not isinstance(rows, list) or len(rows) < 2:
        raise ValueError("Provide at least two paired observations")
    for row in rows:
        if not isinstance(row, list) or len(row) != 2 or any(
            type(x) not in (float, int) or not math.isfinite(x) or x <= 0 for x in row
        ):
            raise ValueError("Each pair needs positive finite milliseconds")

    def stats(values):
        return {"median_ms": statistics.median(values),
                "p95_ms": sorted(values)[math.ceil(len(values) * .95) - 1]}

    old, new = map(stats, zip(*rows))
    return {"pairs": len(rows), "baseline": old, "candidate": new,
            "median_speedup": old["median_ms"] / new["median_ms"],
            "slower_metrics": [k for k in old if new[k] > old[k]],
            "slower_pairs": sum(b > a for a, b in rows)}


if __name__ == "__main__":
    try:
        print(json.dumps(compare(json.load(sys.stdin)), allow_nan=False))
    except (ValueError, OverflowError) as error:
        sys.exit(str(error))
