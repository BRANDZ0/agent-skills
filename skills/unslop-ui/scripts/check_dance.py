"""Compare independently authored dance cues with evaluated motion events."""
import argparse
import json
import sys
from pathlib import Path

from check_actions import unique_keys
from check_trace import numeric


def index(rows, expected):
    fields = {"id", "ms"}
    if expected:
        fields.add("tolerance_ms")
    if not isinstance(rows, list) or (expected and not rows):
        raise ValueError("expected a list of events and at least one reference cue")
    result = {}
    for i, row in enumerate(rows):
        if not isinstance(row, dict) or set(row) != fields:
            raise ValueError(f"event {i} needs exactly {sorted(fields)}")
        name = row["id"]
        if not isinstance(name, str) or not name.strip() or name in result:
            raise ValueError(f"missing or repeated event ID at {i}")
        if not numeric(row["ms"]):
            raise ValueError(f"{name}: invalid event time")
        if expected and (not numeric(row["tolerance_ms"]) or row["tolerance_ms"] < 0):
            raise ValueError(f"{name}: invalid tolerance")
        result[name] = row
    return result


def compare(cues, captured):
    planned = index(cues, True)
    actual = index(captured, False)
    errors = []
    for name, cue in planned.items():
        if name not in actual:
            errors.append(f"{name}: missing")
            continue
        delta = actual[name]["ms"] - cue["ms"]
        if abs(delta) > cue["tolerance_ms"]:
            errors.append(f"{name}: {delta:+.3f} ms from target (allowed ±{cue['tolerance_ms']} ms)")
    errors.extend(f"{name}: unexpected" for name in sorted(actual.keys() - planned.keys()))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cues", type=Path)
    parser.add_argument("captured", type=Path)
    args = parser.parse_args()
    try:
        cues, captured = [json.loads(p.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
                          for p in (args.cues, args.captured)]
        failures = compare(cues, captured)
    except (OSError, ValueError, OverflowError) as exc:
        print(exc, file=sys.stderr)
        return 2
    if failures:
        print(*failures[:20], sep="\n", file=sys.stderr)
        return 1
    print(f"{len(cues)} timing cues matched. Review contact and style in the capture.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
