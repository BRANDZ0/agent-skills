"""Key an unused relative shape-key rig in a new Blender file. Local, explicit use."""
import json
import math
from pathlib import Path
import sys


def number(value, minimum, maximum):
    if type(value) not in (int, float) or not math.isfinite(value) or not minimum <= value <= maximum:
        raise ValueError(f"Expected number in [{minimum}, {maximum}], got {value!r}")
    return value


def compile_beats(data):
    fps = number(data.get("fps", 24), 1, 240)
    if type(fps) is not int:
        raise ValueError("Use integer fps")
    duration = number(data["duration"], 1 / fps, 3600)
    count = round(duration * fps)
    keys, names = {}, set()
    for beat in data["beats"]:
        extras = set(beat) - {"t", "hold", "pose"}
        if extras:
            raise ValueError(f"Unsupported channels {extras}. Bake rig-specific controls separately.")
        t = number(beat["t"], 0, duration)
        hold = number(beat["hold"], 0, duration)
        start = 1 + round(t * fps)
        end = min(count, 1 + round((t + hold) * fps))
        if start <= max(keys, default=0) or start > count or t + hold > duration + 1e-9:
            raise ValueError(f"Overlapping or out-of-range beat at {t}s")
        pose = {k: number(v, 0, 1) for k, v in beat["pose"].items()}
        names.update(pose)
        keys[start] = keys[end] = pose
    if not names or 1 not in keys or keys[1] or keys[max(keys)]:
        raise ValueError("Start and finish neutral with at least one expression")
    if not any(v for pose in keys.values() for v in pose.values()):
        raise ValueError("No motion")
    return fps, count, sorted(names), keys


def bake(source, destination):
    import bpy
    output = Path(destination).resolve()
    if output.exists() or output.suffix != ".blend" or not bpy.data.filepath:
        raise ValueError("Use a saved input and a fresh .blend destination")
    data = json.loads(Path(source).read_text(encoding="utf-8"))
    fps, count, names, keys = compile_beats(data)
    head = bpy.context.scene.objects[data["head_object"]]
    shape = head.data.shape_keys
    if not shape or not shape.use_relative or head.data.users > 1:
        raise ValueError("Use single-user mesh data with relative shape keys")
    if shape.animation_data:
        raise ValueError("Preserve actions and drivers. Use a dedicated reference rig.")
    for name in names:
        block = shape.key_blocks.get(name)
        if not block or block == shape.reference_key or block.mute:
            raise ValueError(f"Missing or unavailable shape key {name!r}. Check case.")
        if block.slider_min > 0 or block.slider_max < max(p.get(name, 0) for p in keys.values()):
            raise ValueError(f"Slider range would clip {name}")
    scene = bpy.context.scene
    scene.render.fps, scene.render.fps_base = fps, 1
    scene.frame_start, scene.frame_end = 1, count
    pref = bpy.context.preferences.edit
    previous = pref.keyframe_new_interpolation_type
    try:
        pref.keyframe_new_interpolation_type = "BEZIER"
        for frame, pose in keys.items():
            for name in names:
                block = shape.key_blocks[name]
                block.value = pose.get(name, 0.0)
                if not block.keyframe_insert(data_path="value", frame=frame):
                    raise RuntimeError(f"Key insertion failed for {name} at {frame}")
    finally:
        pref.keyframe_new_interpolation_type = previous
    scene.frame_set(1)
    if "FINISHED" not in bpy.ops.wm.save_as_mainfile(filepath=str(output), copy=True):
        raise RuntimeError("Could not save output")
    print(f"{len(names)} channels, {len(keys)} keyed frames over {count} frames at {fps} fps")


if __name__ == "__main__":
    bake(*sys.argv[sys.argv.index("--") + 1:])
