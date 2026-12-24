"""Read-only structural checks for an explicitly mapped Blender humanoid."""
import json
import sys
from pathlib import Path

import bpy


def chains():
    yield ["pelvis", "spine", "head"]
    for side in ("L", "R"):
        yield ["spine", f"upper_arm.{side}", f"forearm.{side}", f"hand.{side}"]
        yield ["pelvis", f"thigh.{side}", f"shin.{side}", f"foot.{side}"]


def audit(spec):
    rig = bpy.data.objects.get(spec["armature"])
    if not rig or rig.type != "ARMATURE":
        return ["missing armature"]
    mapping = spec["bones"]
    bones = rig.data.bones
    errors = []
    seen = {}
    required = {role for chain in chains() for role in chain}
    for role in sorted(required | set(mapping)):
        name = mapping.get(role)
        if not name or name not in bones:
            errors.append(f"missing bone for {role}")
            continue
        if name in seen:
            errors.append(f"{role} and {seen[name]} share {name}")
        seen[name] = role
        if bones[name].length <= 0:
            errors.append(f"zero length: {name}")
    for chain in list(chains()) + spec.get("extra_chains", []):
        for parent, child in zip(chain, chain[1:]):
            upper = bones.get(mapping.get(parent, ""))
            lower = bones.get(mapping.get(child, ""))
            if not upper or not lower:
                if parent not in mapping or child not in mapping:
                    errors.append(f"incomplete chain: {parent} -> {child}")
                continue
            if upper.name not in {b.name for b in lower.parent_recursive}:
                errors.append(f"wrong ancestry: {parent} -> {child}")
    if not spec["meshes"]:
        errors.append("no skinned meshes specified")
    for name in spec["meshes"]:
        obj = bpy.data.objects.get(name)
        if not obj or obj.type != "MESH" or not len(obj.data.vertices):
            errors.append(f"missing or empty mesh: {name}")
            continue
        active = [m for m in obj.modifiers if m.type == "ARMATURE" and m.object == rig
                  and m.show_viewport and m.show_render and m.use_vertex_groups]
        if len(active) != 1:
            errors.append(f"{name}: expected one enabled vertex-group modifier for {rig.name}")
        deform = {g.index for g in obj.vertex_groups if g.name in bones and bones[g.name].use_deform}
        unweighted = sum(not any(g.group in deform and g.weight > 0 for g in v.groups)
                         for v in obj.data.vertices)
        if unweighted:
            errors.append(f"{name}: {unweighted} vertices without deform weights")
    for name, keys in spec.get("shape_keys", {}).items():
        obj = bpy.data.objects.get(name)
        shapes = getattr(getattr(obj, "data", None), "shape_keys", None)
        for key in keys:
            if not shapes or key not in shapes.key_blocks:
                errors.append(f"{name}: missing shape key {key}")
    return errors


if __name__ == "__main__":
    path = Path(sys.argv[sys.argv.index("--") + 1])
    issues = audit(json.loads(path.read_text(encoding="utf-8")))
    print(json.dumps({"structural_errors": issues}, indent=2))
    if issues:
        raise RuntimeError("rig checks failed")
