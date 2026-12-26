"""Convert one ordered JSON cue array into cosmetic spawn decisions."""
import json
import math
import sys


def number(cue, key, low, high):
    value = cue.get(key)
    if type(value) not in (int, float) or not low <= value <= high or not math.isfinite(value):
        raise ValueError(f"Invalid {key}")
    return value


def plan(cues):
    if not isinstance(cues, list):
        raise ValueError("Expected an array")
    seen, result, last = {}, [], 0
    for cue in cues:
        if not isinstance(cue, dict) or not isinstance(cue.get("id"), str) or not cue["id"].strip():
            raise ValueError("Expected a cue with an ID")
        key = cue["id"]
        if key in seen:
            if cue != seen[key]:
                raise ValueError(f"Conflicting cue {key}")
            continue
        seen[key] = cue
        last = number(cue, "time", last, math.inf)
        temp = number(cue, "temp_c", -273.15, math.inf)
        humidity = number(cue, "humidity", 0, 1)
        flow = number(cue, "flow", 0, 1)
        phase = cue.get("phase")
        cover = cue.get("cover", "open")
        release = cue.get("release", "none")
        if phase not in ("inhale", "hold", "mouth", "nose"):
            raise ValueError("Invalid phase")
        if cover not in ("open", "scarf", "sealed", "valve"):
            raise ValueError("Invalid cover")
        if release not in ("none", "accent", "spit"):
            raise ValueError("Invalid release")
        if not flow or phase in ("inhale", "hold") or cover == "sealed":
            continue
        # Art direction curve, not a thermodynamic model.
        x = min(1, max(0, (5 + 10 * humidity - temp) / 18))
        mist = x*x*(3-2*x) * flow * (0.35 if cover == "scarf" else 1)
        drops = release if phase == "mouth" and cover == "open" else "none"
        if mist > 0 or drops != "none":
            result.append(dict(id=key, time=last, mist=mist, droplets=drops,
                               outlet=phase if cover == "open" else cover))
    return result


if __name__ == "__main__":
    try:
        print(json.dumps(plan(json.load(sys.stdin)), indent=2))
    except (ValueError, OverflowError) as error:
        sys.exit(str(error))
