"""Check one actor's continuous runtime trace against an independently approved rig."""
import argparse
import json
import math
from pathlib import Path


def point(value):
    if not isinstance(value, list) or len(value) != 3 or not all(
        type(x) in (int, float) and math.isfinite(x) for x in value
    ):
        raise ValueError("expected finite XYZ coordinates")
    return value


def label(value):
    return isinstance(value, str) and bool(value.strip())


def check(master, frames, start, end):
    if start > end or not isinstance(frames, list) or len(frames) != end - start + 1:
        raise ValueError("incomplete frame range")
    if not label(master["sheet"]) or not label(master["actor"]):
        raise ValueError("missing sheet or actor")
    anchors = master["anchors"]
    if not isinstance(anchors, dict) or len(anchors) < 3:
        raise ValueError("need at least three independent stable landmarks")
    for name, spec in anchors.items():
        point(spec["xyz"])
        limit = spec["limit"]
        if not label(name) or type(limit) not in (int, float) or not math.isfinite(limit) or limit <= 0:
            raise ValueError("invalid anchor or tolerance")
    heads = master["heads"]
    if not isinstance(heads, list) or not heads or not all(map(label, heads)):
        raise ValueError("missing approved head revisions")
    for i, row in enumerate(frames, start):
        if type(row["frame"]) is not int or row["frame"] != i:
            raise ValueError(f"frame {i}: missing or out of order")
        if row["actor"] != master["actor"] or row["head"] not in heads:
            raise ValueError(f"frame {i}: wrong actor or unapproved head")
        for name, spec in anchors.items():
            if name not in row["anchors"]:
                raise ValueError(f"frame {i}: missing {name}")
            distance = math.dist(point(row["anchors"][name]), spec["xyz"])
            if distance > spec["limit"]:
                raise ValueError(f"frame {i}: {name} drift {distance:g} exceeds {spec['limit']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("master", type=Path)
    parser.add_argument("frames", type=Path)
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    args = parser.parse_args()
    try:
        check(json.loads(args.master.read_text(encoding="utf-8")),
              json.loads(args.frames.read_text(encoding="utf-8")), args.start, args.end)
    except (OSError, ValueError, TypeError, KeyError, OverflowError) as error:
        parser.error(str(error))
    print("Head bindings and sampled landmarks passed. Visual sheet review still required.")
