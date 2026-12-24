"""Compare recorded watch and skip outcomes for a single cutscene branch."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

from check_actions import filled, unique_keys


def outcome(row, name):
    if not isinstance(row, dict) or not isinstance(row.get("state"), dict) or not row["state"]:
        raise ValueError(f"{name}: provide nonempty state")
    events = row.get("events")
    if not isinstance(events, list) or not all(map(filled, events)):
        raise ValueError(f"{name}: provide event IDs as a list")
    return json.dumps(row["state"], sort_keys=True, allow_nan=False), Counter(events)


def compare(data):
    if not isinstance(data, dict) or not all(filled(data.get(k)) for k in ("scene", "branch")):
        raise ValueError("identify the scene and branch")
    state, events = outcome(data.get("expected"), "expected")
    if any(count != 1 for count in events.values()):
        raise ValueError("expected event IDs must be unique")
    runs = data.get("runs")
    if not isinstance(runs, dict) or not {"watch", "skip"} <= runs.keys():
        raise ValueError("provide watch and skip runs")
    errors = []
    for name, run in runs.items():
        actual, applied = outcome(run, name)
        if actual != state:
            errors.append(f"{name}: persistent state differs from expected")
        if applied != events:
            errors.append(f"{name}: missing {dict(events - applied)}, extra {dict(applied - events)}")
        for key in ("controls_ok", "camera_ok"):
            if run.get(key) is not True:
                errors.append(f"{name}: {key} did not pass")
        if run.get("locks") != []:
            errors.append(f"{name}: unresolved or unreported scene locks")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.record.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        errors = compare(data)
    except (ValueError, OSError) as error:
        print(error, file=sys.stderr)
        return 2
    if errors:
        print(*errors, sep="\n", file=sys.stderr)
        return 1
    print("Recorded outcomes match. Inspect the shots and gameplay handoff separately.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
