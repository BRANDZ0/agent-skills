"""Blender-only, read-only inspection of an approved fixed-topology facial mesh."""
import argparse
from array import array
import hashlib
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector


def digest(mesh, basis=False):
    """Fingerprint ordered faces and optionally the original basis positions."""
    h = hashlib.sha256()
    h.update(f"{len(mesh.vertices)}/{len(mesh.polygons)}/{len(mesh.loops)}".encode())
    for items, attr in ((mesh.polygons, "loop_total"), (mesh.loops, "vertex_index")):
        buf = array("i", [0]) * len(items)
        items.foreach_get(attr, buf)
        h.update(buf.tobytes())
    if basis:
        points = mesh.shape_keys.reference_key.data if mesh.shape_keys else mesh.vertices
        buf = array("f", [0]) * (3 * len(points))
        points.foreach_get("co", buf)
        if not all(math.isfinite(x) for x in buf):
            raise ValueError("Nonfinite basis positions")
        h.update(buf.tobytes())
    return h.hexdigest()


def limit(x):
    if type(x) not in (int, float) or not math.isfinite(x) or x < 0:
        raise ValueError("Expected finite nonnegative distance")
    return x


def select(cfg):
    face = bpy.context.scene.objects[cfg["mesh"]]
    head = bpy.context.scene.objects[cfg["head"]]
    if face.type != "MESH" or face == head or not len(face.data.vertices):
        raise ValueError("Use a mesh and a separate rigid head reference")
    if cfg.get("bone") and (head.type != "ARMATURE" or cfg["bone"] not in head.pose.bones):
        raise ValueError("Invalid head bone")
    if not isinstance(cfg.get("asset"), str) or not cfg["asset"].strip():
        raise ValueError("Supply the approved asset revision")
    return face, head


def sample(scene, face, head, bone, frame, indices):
    scene.frame_set(frame)
    graph = bpy.context.evaluated_depsgraph_get()
    ref = head.evaluated_get(graph)
    transform = ref.matrix_world.copy()
    if bone:
        transform = transform @ ref.pose.bones[bone].matrix
    obj = face.evaluated_get(graph)
    relative = transform.inverted() @ obj.matrix_world
    mesh = obj.to_mesh()
    try:
        positions = {}
        for index in indices:
            if type(index) is not int or not 0 <= index < len(mesh.vertices):
                raise ValueError(f"Invalid evaluated vertex {index}")
            point = relative @ mesh.vertices[index].co
            if not all(math.isfinite(v) for v in point):
                raise ValueError(f"Nonfinite vertex {index} frame {frame}")
            positions[str(index)] = list(point)
        return digest(mesh), positions
    finally:
        obj.to_mesh_clear()


def capture(scene, cfg):
    face, head = select(cfg)
    if type(cfg["neutral_frame"]) is not int:
        raise ValueError("Supply an integer neutral frame")
    regions = cfg["regions"]
    if not isinstance(regions, dict) or not regions:
        raise ValueError("Missing reviewed facial regions")
    ids = set()
    for name, region in regions.items():
        limit(region["max"])
        limit(region["neutral_max"])
        if not name.strip() or not isinstance(region["ids"], list) or not region["ids"]:
            raise ValueError("Name each region and supply vertex indices")
        ids.update(region["ids"])
    if len(ids) < 3:
        raise ValueError("Select at least three distinct facial vertices")
    topology, points = sample(scene, face, head, cfg.get("bone"), cfg["neutral_frame"], ids)
    return dict(schema=1, asset=cfg["asset"], basis=digest(face.data, True),
                topology=topology, regions=regions, points=points)


def inspect(scene, cfg, baseline):
    face, head = select(cfg)
    if baseline["schema"] != 1 or cfg["asset"] != baseline["asset"]:
        raise ValueError("Wrong baseline or asset revision")
    if digest(face.data, True) != baseline["basis"]:
        raise ValueError("Base geometry or ordered topology differs from approved head")
    start, end = cfg["start"], cfg["end"]
    if type(start) is not int or type(end) is not int or end < start:
        raise ValueError("Invalid frame range")
    neutral = cfg.get("neutral_frames", [])
    if not isinstance(neutral, list) or any(type(f) is not int or not start <= f <= end for f in neutral):
        raise ValueError("Neutral frames must be inside the sampled range")
    if not neutral:
        print("No neutral frames declared. Neutral return remains unverified.")
    refs = {int(k): Vector(v) for k, v in baseline["points"].items()}
    if len(refs) < 3 or not baseline["regions"] or not all(
            math.isfinite(x) for v in refs.values() for x in v):
        raise ValueError("Invalid baseline data")
    errors = []
    for frame in range(start, end + 1):
        topology, points = sample(scene, face, head, cfg.get("bone"), frame, refs)
        if topology != baseline["topology"]:
            raise ValueError(f"Frame {frame}: evaluated topology changed")
        for name, region in baseline["regions"].items():
            bound = limit(region["neutral_max" if frame in neutral else "max"])
            distance, vertex = max(((Vector(points[str(i)]) - refs[i]).length, i)
                                   for i in region["ids"])
            if distance > bound + 1e-7:
                errors.append(f"frame {frame} {name} vertex {vertex} drift {distance:.7g} limit {bound}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["capture", "check"])
    parser.add_argument("config", type=Path)
    parser.add_argument("baseline", type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    cfg = json.loads(args.config.read_text(encoding="utf-8"))
    scene = bpy.context.scene
    frame, sub = scene.frame_current, scene.frame_subframe
    try:
        if args.mode == "capture":
            result = capture(scene, cfg)
            with args.baseline.open("x", encoding="utf-8") as output:
                json.dump(result, output, allow_nan=False, indent=2)
            print("Captured approved reference", result["asset"])
        else:
            baseline = json.loads(args.baseline.read_text(encoding="utf-8"))
            errors = inspect(scene, cfg, baseline)
            for message in errors[:30]:
                print(message)
            if errors:
                raise RuntimeError(f"{len(errors)} face region violations")
            print("Sampled facial geometry within supplied bounds. Review playback.")
    finally:
        scene.frame_set(frame, subframe=sub)


if __name__ == "__main__":
    main()
