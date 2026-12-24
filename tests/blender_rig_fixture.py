"""Run with blender --background --factory-startup --python-exit-code 1 --python tests/blender_rig_fixture.py"""
import importlib.util
from pathlib import Path

import bpy

path = Path(__file__).resolve().parents[1] / "skills/unslop-ui/scripts/blender_rig_audit.py"
module = importlib.util.spec_from_file_location("audit_module", path)
checker = importlib.util.module_from_spec(module)
module.loader.exec_module(checker)

bpy.ops.object.armature_add(enter_editmode=True)
rig = bpy.context.object
bones = rig.data.edit_bones
mapping = {}
for chain in checker.chains():
    prev = None
    for role in chain:
        if role not in mapping:
            b = bones.new(role)
            b.parent = prev
            b.head = prev.tail if prev else (0, 0, 0)
            b.tail = (0, 0, b.head.z + 1)
            mapping[role] = b.name
        prev = bones[mapping[role]]
bpy.ops.object.mode_set(mode="OBJECT")
bpy.ops.mesh.primitive_cube_add()
mesh = bpy.context.object
modifier = mesh.modifiers.new("Skin", "ARMATURE")
modifier.object = rig
group = mesh.vertex_groups.new(name="pelvis")
group.add(list(range(len(mesh.data.vertices))), 1.0, "REPLACE")
mesh.shape_key_add(name="Basis")
mesh.shape_key_add(name="Blink")
spec = {"armature": rig.name, "meshes": [mesh.name], "bones": mapping,
        "shape_keys": {mesh.name: ["Blink"]}}
assert not checker.audit(spec), checker.audit(spec)
mapping["hand.R"] = mapping["hand.L"]
issues = checker.audit(spec)
assert any("share" in s for s in issues) and any("wrong ancestry" in s for s in issues)
mapping["hand.R"] = "hand.R"
spec["shape_keys"][mesh.name].append("Missing")
modifier.show_render = False
group.remove([0])
issues = checker.audit(spec)
assert any("missing shape key" in s for s in issues)
assert any("modifier" in s for s in issues)
assert any("1 vertices" in s for s in issues)
assert checker.audit(dict(spec, armature="Missing"))
print("Blender fixture passed")
