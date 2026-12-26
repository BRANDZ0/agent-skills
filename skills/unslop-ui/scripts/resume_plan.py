"""Read a checkpoint from stdin and report independent work without running it."""
import json
import sys


def plan(tasks):
    if not isinstance(tasks, dict) or not tasks:
        raise ValueError("Expected a nonempty task object")
    remaining = {}
    for name, task in tasks.items():
        if not name.strip() or not isinstance(task, dict):
            raise ValueError("Expected named task objects")
        state = task.get("state")
        if state not in ("done", "pending", "verify", "blocked"):
            raise ValueError(f"Invalid state for {name}")
        key = {"done": "evidence", "blocked": "reason", "verify": "reason"}.get(state)
        if key and (not isinstance(task.get(key), str) or not task[key].strip()):
            raise ValueError(f"Missing {key} for {name}")
        deps = task.get("needs", [])
        if not isinstance(deps, list) or any(
            not isinstance(dep, str) or dep not in tasks for dep in deps
        ):
            raise ValueError(f"Invalid dependency for {name}")
        remaining[name] = deps

    result = {key: [] for key in ("ready", "verify", "waiting", "blocked", "done")}
    checked = {}
    while remaining:
        batch = [n for n, deps in remaining.items() if all(d in checked for d in deps)]
        if not batch:
            raise ValueError("Dependency cycle in remaining tasks")
        for name in batch:
            task = tasks[name].copy()
            waiting = [d for d in remaining.pop(name) if checked[d]["state"] != "done"]
            if waiting and task["state"] == "done":
                task.update(state="verify", reason="Recheck after " + ", ".join(waiting))
                task.pop("evidence")
            group = task["state"]
            if group != "blocked" and waiting:
                group = "waiting"
            elif group == "pending":
                group = "ready"
            result[group].append(name)
            checked[name] = task
    return dict(result, tasks=checked)


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"Duplicate key {key}")
        obj[key] = value
    return obj


if __name__ == "__main__":
    try:
        print(json.dumps(plan(json.load(sys.stdin, object_pairs_hook=unique)), indent=2))
    except ValueError as error:
        sys.exit(str(error))
