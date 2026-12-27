"""Run in a fresh Blender background process. Builds disposable test geometry."""
import json
from pathlib import Path
import sys

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inspect_face as audit

if not bpy.app.background or bpy.data.filepath:
    raise RuntimeError("Use fresh background Blender without a file")
scene = bpy.context.scene
bpy.ops.object.armature_add()
rig = bpy.context.object
bone = rig.pose.bones[0]
bpy.ops.mesh.primitive_monkey_add()
face = bpy.context.object
face.parent = rig
face.parent_type = 'BONE'
face.parent_bone = bone.name
face.shape_key_add(name="Basis")
smile = face.shape_key_add(name="Test expression")
smile.data[2].co.x += .2
for frame, strength in [(1, 0), (2, .1), (3, 0), (4, 1)]:
    smile.value = strength
    smile.keyframe_insert("value", frame=frame)
    rig.location.x = frame
    rig.keyframe_insert("location", frame=frame)
    bone.rotation_mode = "XYZ"
    bone.rotation_euler.y = frame*.5
    bone.keyframe_insert("rotation_euler", frame=frame)

cfg = dict(mesh=face.name, head=rig.name, bone=bone.name, asset="test-v1",
           neutral_frame=1, start=1, end=3, neutral_frames=[1, 3],
           regions={"anchors": dict(ids=[0,1], max=.001, neutral_max=.001),
                    "expression": dict(ids=[2], max=.05, neutral_max=.001)})
base = json.loads(json.dumps(audit.capture(scene, cfg)))
if audit.inspect(scene, cfg, base):
    raise AssertionError("Rigid travel or valid expression false positive")
errors = audit.inspect(scene, dict(cfg, end=4), base)
if len(errors) != 1 or "frame 4 expression" not in errors[0]:
    raise AssertionError(errors)
print(errors[0])
if not audit.inspect(scene, dict(cfg, neutral_frames=[2]), base):
    raise AssertionError("Failed to flag residual expression")
face.data = face.data.copy()
face.data.shape_keys.reference_key.data[10].co.x += .01
try:
    audit.inspect(scene, cfg, base)
except ValueError as error:
    if "Base geometry" not in str(error):
        raise
    print(error)
else:
    raise AssertionError("Changed basis went undetected")
print("Face continuity smoke test passed")
