"""Check declared action coverage and local supporting files. Python 3.9+."""
import argparse
import json
from pathlib import Path
import sys

GROUPS = {
    "movement": "idle walk run stop turn crouch crouch_move rise",
    "impact": "flinch brace stagger fall_back fall_front fall_side recover_back recover_front",
    "hands": "reach grip carry use release drop cancel_grip",
    "driving": "enter seated steer_left steer_right regrip brake seated_hit exit blocked_exit",
    "gear": "equip stow swap drop pickup interrupt_equip",
    "clothing": "fit reach_fit crouch_fit seated_fit fall_fit lod_fit",
}


def filled(value):
    return isinstance(value, str) and value.strip().lower() not in {
        "", "todo", "tbd", "pending", "unknown", "?"
    }


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key}")
        result[key] = value
    return result


def files_present(root, paths):
    if not isinstance(paths, list) or not paths:
        return False
    for name in paths:
        if not filled(name) or Path(name).is_absolute():
            return False
        path = (root / name).resolve()
        if not path.is_relative_to(root) or not path.is_file() or not path.stat().st_size:
            return False
    return True


def check(data, root):
    if not isinstance(data, dict) or not isinstance(data.get("actions"), dict):
        raise ValueError("expected an object with an actions object")
    groups, extra = data.get("groups", []), data.get("extra", [])
    for names in (groups, extra):
        if not isinstance(names, list) or not all(map(filled, names)):
            raise ValueError("groups and extra must be lists of names")
    required = set(extra)
    for group in groups:
        if group not in GROUPS:
            raise ValueError(f"unknown group {group}")
        required.update(GROUPS[group].split())
    if not required:
        raise ValueError("select groups or extra actions")
    errors = []
    for name in sorted(required.union(data["actions"])):
        row = data["actions"].get(name)
        if not filled(name) or not isinstance(row, dict):
            errors.append(f"{name}: missing or malformed action")
            continue
        for key in ("event", "driver", "contact", "exit", "test"):
            if not filled(row.get(key)):
                errors.append(f"{name}: incomplete {key}")
        for key in ("assets", "evidence"):
            if not files_present(root, row.get(key)):
                errors.append(f"{name}: missing, empty or invalid {key}")
        if row.get("status") != "pass":
            errors.append(f"{name}: status {row.get('status', 'missing')}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="show available action groups")
    parser.add_argument("record", nargs="?", type=Path)
    args = parser.parse_args()
    if args.list:
        for group, actions in GROUPS.items():
            print(f"{group}: {actions}")
        return 0
    if not args.record:
        parser.error("provide a JSON record or --list")
    try:
        data = json.loads(args.record.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        errors = check(data, args.record.resolve().parent)
    except (ValueError, OSError, RuntimeError) as error:
        print(error, file=sys.stderr)
        return 2
    if errors:
        print(*errors, sep="\n", file=sys.stderr)
        return 1
    print(f"{len(data['actions'])} records complete. Inspect the evidence before approval.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
