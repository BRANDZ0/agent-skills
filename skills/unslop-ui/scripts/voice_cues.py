"""Translate agent-selected performance beats offline. No provider calls."""
import json
import sys

from check_actions import unique_keys

FISH = {"fish-s2", "fish-s3", "fish-drama3"}
ELEVEN = {"eleven-v3", "eleven-v4"}
AMBIENCE = {"crowd laughing", "background laughter", "audience laughing"}
PAUSES = {"pause": "break", "long pause": "long-break"}
DIRECTION = {"angry", "sad", "embarrassed", "emphasis", "whispering",
             "soft", "breathy", "excited"}
EFFORT = {"laughing", "chuckling", "moaning", "clear throat", "sobbing",
          "crying loudly", "sighing", "panting", "groaning", "gasping",
          "coughing", "yawning", "sniffle", "shivering", "whistling"}
CUES = DIRECTION | EFFORT | AMBIENCE | set(PAUSES)
ELEVEN_TAGS = {"whispering": "whispers", "laughing": "laughs",
               "sighing": "sighs", "excited": "excited"}
SCOPED = {"soft": "soft", "emphasis": "emphasis", "whispering": "whisper"}


def render_text(model, cue, text):
    result = {"track": "voice", "text": text}
    if any(c in text for c in "[]<>"):
        result["review"] = "Literal markup. Resolve with the provider before synthesis."
        if cue:
            result["direction"] = cue
        return result
    leading = text[:len(text)-len(text.lstrip())]
    trailing = text[len(text.rstrip()):]
    words = text.strip()
    if not cue:
        result["synthesis"] = text
    elif model in {"fish-s3", "fish-drama3"} and cue in SCOPED:
        tag = SCOPED[cue]
        result["synthesis"] = f"{leading}<{tag}>{words}</{tag}>{trailing}"
    elif model in FISH:
        tag = "soft tone" if cue == "soft" else cue
        result["synthesis"] = f"{leading}[{tag}] {words}{trailing}"
    elif model in ELEVEN and cue in ELEVEN_TAGS:
        result["synthesis"] = f"{leading}[{ELEVEN_TAGS[cue]}] {words}{trailing}"
    else:
        result.update(synthesis=text, direction=cue)
    return result


def plan(data):
    if not isinstance(data, dict) or set(data) != {"model", "beats"}:
        raise ValueError("Expected model and beats")
    model, beats = data["model"], data["beats"]
    if not isinstance(model, str) or model not in FISH | ELEVEN | {"plain"}:
        raise ValueError("Unknown model. Use plain for unverified tools.")
    if not isinstance(beats, list) or not beats:
        raise ValueError("Expected a nonempty list of beats")
    events, dialogue = [], []
    for i, beat in enumerate(beats):
        if not isinstance(beat, dict) or set(beat) - {"cue", "text", "duration_ms"}:
            raise ValueError(f"Unexpected fields at beat {i}")
        cue, text = beat.get("cue", ""), beat.get("text", "")
        if not isinstance(cue, str) or (cue and cue not in CUES) or not isinstance(text, str):
            raise ValueError(f"Invalid text or cue at beat {i}")
        if "duration_ms" in beat and cue not in PAUSES:
            raise ValueError("duration_ms is only for pauses")
        if cue in PAUSES or cue in AMBIENCE:
            if text:
                raise ValueError("Keep pauses and crowds separate from dialogue")
            if cue in AMBIENCE:
                event = dict(track="ambience", cue=cue)
            elif "duration_ms" in beat:
                duration = beat["duration_ms"]
                if type(duration) is not int or duration <= 0:
                    raise ValueError("Use a positive integer duration_ms")
                event = dict(track="timeline", cue=cue, duration_ms=duration)
            elif model in FISH:
                event = dict(track="voice", synthesis=f"[{PAUSES[cue]}]")
            else:
                event = dict(track="timeline", cue=cue)
        elif text.strip():
            event = render_text(model, cue, text)
            dialogue.append(text)
        elif cue in EFFORT and not text:
            event = dict(track="effort", cue=cue)
        else:
            raise ValueError(f"Supply speech text or a standalone reaction at beat {i}")
        events.append(dict(index=i, **event))
    return dict(model=model, dialogue="".join(dialogue), events=events)


if __name__ == "__main__":
    try:
        print(json.dumps(plan(json.load(sys.stdin, object_pairs_hook=unique_keys)),
                         indent=2, ensure_ascii=False))
    except ValueError as exc:
        print(exc, file=sys.stderr)
        sys.exit(2)
