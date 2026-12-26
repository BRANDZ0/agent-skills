"""Check one ordered physical reward trace, including retries, for a single giver life."""
import argparse
import json
from pathlib import Path
import sys

from check_actions import unique_keys


# Normalized events are gameplay outcomes, not raw requests or animation samples.
EDGES = {
    "reserve": ("stored", "reserved"),
    "retrieve": ("reserved", "held"),
    "offer": ("held", "offered"),
    "contact": ("offered", "contact"),
    "commit": ("contact", "received"),
    "stow": ("received", "stowed"),
}
PRE = {"stored", "reserved", "held", "offered", "contact"}


def check(data):
    if not isinstance(data, dict):
        raise ValueError("Expected a trace object")
    for key in ("item", "source", "transfer"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f"Missing {key}")
    events = data.get("events")
    if not isinstance(events, list) or not events:
        raise ValueError("Expected ordered events")
    if data.get("outcome") not in ("granted", "retained", "dropped"):
        raise ValueError("Expected granted, retained or dropped outcome")
    state, dead, grants, last = "stored", False, 0, -1
    for index, row in enumerate(events):
        if not isinstance(row, dict):
            raise ValueError("Malformed event")
        tick, event = row.get("tick"), row.get("event")
        if type(tick) is not int or tick < last or not isinstance(event, str):
            raise ValueError("Expected ordered nonnegative ticks and named events")
        last = tick
        label = f"event {index} tick {tick} {event}"
        if row.get("item") != data["item"] or row.get("transfer") != data["transfer"]:
            return [f"{label}: item or transfer identity changed"]
        if type(row.get("copies")) is not int or row["copies"] != 1:
            return [f"{label}: expected exactly one logical item"]
        if event in EDGES:
            expected, target = EDGES[event]
            if dead and event != "stow":
                return [f"{label}: giver action after death"]
            if state != expected:
                return [f"{label}: expected {expected}, found {state}"]
            if event == "retrieve" and row.get("source") != data["source"]:
                return [f"{label}: retrieval source mismatch"]
            if event == "commit":
                if row.get("capacity_ok") is not True:
                    return [f"{label}: missing capacity confirmation"]
                grants += 1
            state = target
        elif event == "return":
            if dead or state not in PRE - {"stored"}:
                return [f"{label}: invalid cancellation"]
            state = "stored"
        elif event == "drop":
            if dead or state not in {"held", "offered", "contact"}:
                return [f"{label}: invalid drop"]
            state = "dropped"
        elif event == "giver_death":
            if dead:
                return [f"{label}: duplicate life termination"]
            dead = True
            if state in PRE:
                if row.get("disposition") not in ("stored", "dropped"):
                    return [f"{label}: unresolved disposition"]
                state = row["disposition"]
        elif event not in ("snapshot", "reload", "duplicate_ignored"):
            raise ValueError(f"{label}: unknown event")
        owner = "world" if state == "dropped" else "receiver" if grants else "giver"
        if row.get("owner") != owner or type(row.get("grants")) is not int or row["grants"] != grants:
            return [f"{label}: expected owner {owner} and {grants} grants"]
    final = {"granted": {"received", "stowed"}, "retained": {"stored"}, "dropped": {"dropped"}}
    if state not in final[data["outcome"]]:
        return [f"Unexpected final state {state}"]
    return []


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    args = parser.parse_args()
    try:
        failures = check(json.loads(args.trace.read_text(encoding="utf-8"), object_pairs_hook=unique_keys))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(failures[0] if failures else "Observed reward events are consistent. Review playback.")
    sys.exit(int(bool(failures)))
