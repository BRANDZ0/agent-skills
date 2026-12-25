"""Check one uninterrupted pole contact in shaft-local millimeters."""
import argparse
import json
import math
from pathlib import Path
import sys

from check_actions import unique_keys
from check_trace import numeric


def cylindrical(point):
    if not isinstance(point, list) or len(point) != 3 or not all(map(numeric, point)):
        raise ValueError("expected a finite [x, y, z] marker or target")
    x, y, z = point
    r = math.hypot(x, y)
    if not r or not math.isfinite(r):
        raise ValueError("invalid radius or point on shaft axis")
    return r, math.atan2(y, x), z


def evaluate(data):
    if not isinstance(data, dict) or data.get("mode") not in ("lock", "slide"):
        raise ValueError("expected lock or slide mode")
    lock = data["mode"] == "lock"
    radius, limits = data.get("radius_mm"), data.get("limits_mm")
    if not numeric(radius) or radius <= 0:
        raise ValueError("radius must be positive")
    if not isinstance(limits, dict) or set(limits) != {"radial", "arc", "height"} or not all(
        numeric(v) and v >= 0 for v in limits.values()
    ):
        raise ValueError("expected nonnegative radial, arc and height limits")
    start, end, frames = data.get("start"), data.get("end"), data.get("frames")
    if type(start) is not int or type(end) is not int or end <= start or not isinstance(
        frames, list
    ) or len(frames) != end - start + 1:
        raise ValueError("expected at least two samples covering the declared range")
    if lock != ("target" in data):
        raise ValueError("only locks use a shared target")
    failures = []
    for i, row in enumerate(frames, start):
        if not isinstance(row, dict) or type(row.get("frame")) is not int or row["frame"] != i:
            raise ValueError(f"missing or invalid frame {i}")
        if lock == ("target" in row):
            raise ValueError("only slides use per-frame targets")
        rt, angle, height = cylindrical(data["target"] if lock else row["target"])
        if not math.isclose(rt, radius, abs_tol=0.01):
            raise ValueError(f"frame {i}: target must lie on the pole surface")
        r, a, z = cylindrical(row.get("marker"))
        errors = {"radial": abs(r - radius), "arc": radius * abs(math.remainder(a - angle, math.tau)),
                  "height": abs(z - height)}
        for key, value in errors.items():
            if value > limits[key] + 1e-9:
                failures.append(f"frame {i}: {key} error {value:.4g} mm exceeds {limits[key]} mm")
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    args = parser.parse_args()
    try:
        errors = evaluate(json.loads(args.trace.read_text(encoding="utf-8"), object_pairs_hook=unique_keys))
    except (OSError, ValueError, OverflowError) as exc:
        print(exc, file=sys.stderr)
        return 2
    if errors:
        print(*errors[:20], sep="\n", file=sys.stderr)
        return 1
    print("Contact samples within limits. Review the full motion.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
