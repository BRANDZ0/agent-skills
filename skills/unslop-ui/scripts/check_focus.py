"""Check exported menu focus paths from entry and back to a declared exit."""
import json
from pathlib import Path
import sys

from check_actions import unique_keys


def reachable(graph, seeds):
    seen, stack = set(seeds), list(seeds)
    while stack:
        for node in graph[stack.pop()]:
            if node not in seen:
                seen.add(node)
                stack.append(node)
    return seen


def check(menu):
    if not isinstance(menu, dict):
        raise ValueError("Expected a menu object")
    controls, entry, exits = (menu.get(k) for k in ("controls", "entry", "exits"))
    if not isinstance(controls, dict) or not isinstance(entry, str) or entry not in controls:
        raise ValueError("Expected controls and valid entry")
    if not isinstance(exits, list) or not exits or any(
            not isinstance(x, str) or x not in controls for x in exits):
        raise ValueError("Declare one or more valid exits")
    forward = {key: set() for key in controls}
    reverse = {key: set() for key in controls}
    issues = []
    for key, actions in controls.items():
        if not key.strip() or not isinstance(actions, dict):
            raise ValueError("Expected named controls with action maps")
        for action, target in actions.items():
            if not action.strip() or not isinstance(target, str):
                raise ValueError("Expected named actions and target IDs")
            if target not in controls:
                issues.append(f"{key} {action} has missing target {target}")
            else:
                forward[key].add(target)
                reverse[target].add(key)
    for name in sorted(set(controls) - reachable(forward, [entry])):
        issues.append(f"unreachable: {name}")
    for name in sorted(set(controls) - reachable(reverse, exits)):
        issues.append(f"no exit path: {name}")
    return issues


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: check_focus.py menu.json", file=sys.stderr)
        sys.exit(2)
    try:
        issues = check(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"),
                                  object_pairs_hook=unique_keys))
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        sys.exit(2)
    for issue in issues:
        print(issue)
    sys.exit(int(bool(issues)))
