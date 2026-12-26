"""Read evaluated Blender poses and mesh triangles. Run in Blender, see verification.md."""
import json
import math
import sys
from pathlib import Path

import bpy


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key}")
        result[key] = value
    return result


def finite(values):
    return all(type(v) in (int, float) and math.isfinite(v) for v in values)


def angle(a, b):
    x = a.rotation_difference(b)
    return math.degrees(2 * math.atan2(math.hypot(x.x, x.y, x.z), abs(x.w)))


def signed_twist(delta, axis):
    """Principal twist of a bind-relative quaternion about one local axis."""
    component = getattr(delta, axis.lower())
    if math.hypot(delta.w, component) < 1e-7:
        raise ValueError("undefined twist at perpendicular half-turn")
    angle_deg = math.degrees(2 * math.atan2(component, delta.w))
    return (angle_deg + 180) % 360 - 180


def snapshot(obj, topology=None):
    mesh = obj.to_mesh()
    try:
        vertices = [v.co.copy() for v in mesh.vertices]
        if not vertices or not all(finite(v) for v in vertices):
            raise ValueError(f"{obj.name}: missing or invalid geometry")
        # Keep the same reference triangulation even when a bending quad changes diagonal.
        if topology is None:
            mesh.calc_loop_triangles()
            triangles = [tuple(t.vertices) for t in mesh.loop_triangles]
            if not triangles:
                raise ValueError(f"{obj.name}: no triangles")
        else:
            triangles = topology[1]
        faces = [tuple(p.vertices) for p in mesh.polygons]
        if topology is not None and (len(vertices) != topology[0] or faces != topology[2]):
            raise ValueError(f"{obj.name}: topology changed")
        areas = []
        for i, j, k in triangles:
            areas.append((vertices[j]-vertices[i]).cross(vertices[k]-vertices[i]).length / 2)
        if not finite(areas):
            raise ValueError(f"{obj.name}: invalid surface")
        return len(vertices), triangles, faces, areas
    finally:
        obj.to_mesh_clear()


def run(cfg, scene):
    rig = bpy.data.objects[cfg["rig"]]
    mesh = bpy.data.objects[cfg["mesh"]]
    if rig.type != "ARMATURE" or mesh.type != "MESH":
        raise ValueError("expected an armature and a mesh")
    start, end, reference = cfg["start"], cfg["end"], cfg["reference"]
    if any(type(f) is not int for f in (start, end, reference)) or end <= start:
        raise ValueError("expected integer frames spanning at least two samples")
    limits = cfg["bones"]
    if not isinstance(limits, dict) or not limits:
        raise ValueError("provide per-bone limits")
    for name, bounds in limits.items():
        if name not in rig.pose.bones or not isinstance(bounds, list) or len(bounds) != 3 or not finite(bounds):
            raise ValueError(f"missing bone or invalid limits for {name}")
        if not (0 <= bounds[0] <= 180 and bounds[1] >= 0 and bounds[2] >= 0):
            raise ValueError(f"invalid angle, speed or length tolerance for {name}")
    signed = cfg.get("signed_deg", {})
    if not isinstance(signed, dict):
        raise ValueError("signed_deg must be a bone map")
    for name, axes in signed.items():
        if name not in limits or not isinstance(axes, dict) or not axes:
            raise ValueError(f"unknown bone or missing axes for {name}")
        for axis, bounds in axes.items():
            if (axis not in ("X", "Y", "Z") or not isinstance(bounds, list)
                    or len(bounds) != 2 or not finite(bounds) or not -180 <= bounds[0] <= bounds[1] <= 180):
                raise ValueError(f"invalid signed limit for {name} {axis}")
    low, high = cfg["area_ratio"]
    if not finite([low, high]) or not 0 < low <= 1 <= high:
        raise ValueError("area ratio bounds must include one")
    scene.frame_set(reference)
    graph = bpy.context.evaluated_depsgraph_get()
    base = snapshot(mesh.evaluated_get(graph))
    if min(base[3]) <= 0:
        raise ValueError("degenerate reference triangle")
    fps = scene.render.fps / scene.render.fps_base
    previous = {}
    count = 0
    for frame in range(start, end + 1):
        scene.frame_set(frame)
        graph = bpy.context.evaluated_depsgraph_get()
        pose = rig.evaluated_get(graph).pose
        for name, bounds in limits.items():
            b = pose.bones[name]
            mat, rest = b.matrix.copy(), b.bone.matrix_local.copy()
            if b.parent:
                mat = b.parent.matrix.inverted() @ mat
                rest = b.parent.bone.matrix_local.inverted() @ rest
            if not all(finite(row) for row in mat) or mat.to_3x3().determinant() <= 0:
                raise ValueError(f"frame {frame} {name}: invalid or reflected local transform")
            q = mat.to_quaternion()
            values = [angle(rest.to_quaternion(), q), angle(previous.get(name, q), q) * fps,
                      abs((b.tail-b.head).length / b.bone.length - 1)]
            if not finite(values):
                raise ValueError(f"frame {frame} {name}: nonfinite pose")
            if name in signed:
                delta = rest.to_quaternion().rotation_difference(q)
                for axis, (minimum, maximum) in signed[name].items():
                    try:
                        value = signed_twist(delta, axis)
                    except ValueError as exc:
                        raise ValueError(f"frame {frame} {name} {axis}: {exc}") from exc
                    if value < minimum - 1e-5 or value > maximum + 1e-5:
                        count += 1
                        if count <= 30:
                            print(f"frame {frame} {name} signed_{axis}={value:.6g} allowed=[{minimum},{maximum}]")
            previous[name] = q
            for label, value, limit in zip(("rest_deg", "deg_per_sec", "length_change"), values, bounds):
                if value > limit + 1e-5:
                    count += 1
                    if count <= 30:
                        print(f"frame {frame} {name} {label}={value:.6g} limit={limit}")
        areas = snapshot(mesh.evaluated_get(graph), base)[3]
        for i, (now, before) in enumerate(zip(areas, base[3])):
            ratio = now / before
            if not low <= ratio <= high:
                count += 1
                if count <= 30:
                    print(f"frame {frame} {mesh.name} triangle {i} vertices {base[1][i]} area_ratio={ratio:.6g}")
    print(f"Checked {end-start+1} frames, {len(limits)} bones and {len(areas)} triangles. Violations: {count}")
    if count:
        raise RuntimeError("Review flagged limb frames before approval")


if __name__ == "__main__":
    config = Path(sys.argv[sys.argv.index("--") + 1])
    scene = bpy.context.scene
    old_frame, old_sub = scene.frame_current, scene.frame_subframe
    try:
        run(json.loads(config.read_text(encoding="utf-8"), object_pairs_hook=unique), scene)
    finally:
        scene.frame_set(old_frame, subframe=old_sub)
