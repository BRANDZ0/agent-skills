"""Compare private, user-confirmed scope records locally. Never performs an action."""
import argparse
import json
from pathlib import Path
import sys

from check_actions import unique_keys


def label(value):
    return isinstance(value, str) and bool(value) and value == value.strip() and "*" not in value


def evaluate(data):
    if not isinstance(data, dict) or set(data) != {"project", "sheets", "action", "records"}:
        raise ValueError("expected project, sheets, action and records")
    project, action, sheets = data["project"], data["action"], data["sheets"]
    if not label(project) or not label(action):
        raise ValueError("expected specific project and action")
    if not isinstance(sheets, list) or not sheets or not all(map(label, sheets)) or len(set(sheets)) != len(sheets):
        raise ValueError("expected distinct source sheet IDs")
    if not isinstance(data["records"], list):
        raise ValueError("expected chronological records")
    state = dict.fromkeys(sheets, "missing")
    for row in data["records"]:
        if not isinstance(row, dict) or set(row) != {"project", "sheet", "action", "decision", "source"}:
            raise ValueError("invalid record fields")
        if not all(label(row[k]) for k in ("project", "action", "source")):
            raise ValueError("invalid scope or missing statement source")
        key, decision = row["sheet"], row["decision"]
        if not (label(key) or key == "*") or decision not in ("allow", "withdraw"):
            raise ValueError("invalid sheet or decision")
        if row["project"] != project or row["action"] != action:
            continue
        for sheet in state:
            if key != "*" and key != sheet:
                continue
            if decision == "withdraw":
                state[sheet] = "withdrawn"
            elif key == sheet or state[sheet] != "withdrawn":
                state[sheet] = "covered"
    return list(state.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="private JSON path or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
        results = evaluate(json.loads(raw, object_pairs_hook=unique_keys))
    except (ValueError, OSError):
        print("Invalid or unreadable scope records. Check the private input.", file=sys.stderr)
        return 2
    # Output positions only so shared logs do not expose private identifiers.
    print(json.dumps(results))
    return int(any(result != "covered" for result in results))


if __name__ == "__main__":
    sys.exit(main())
