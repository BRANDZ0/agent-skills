"""Run only in a disposable Blender process with -b --factory-startup."""
import contextlib
import io
from pathlib import Path
import sys

import bpy
from mathutils import Quaternion

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inspect_limbs

if not bpy.app.background or bpy.data.filepath:
    raise RuntimeError("Use a new background Blender process without a file")

scene = bpy.context.scene
bpy.ops.mesh.primitive_cube_add()
mesh = bpy.context.object
bpy.ops.object.armature_add(enter_editmode=True)
rig = bpy.context.object
parent = rig.data.edit_bones[0]
child = rig.data.edit_bones.new("arm")
child.parent = parent
child.head, child.tail = (0, 0, 1), (1, 0, 1)
child.roll = .65
bpy.ops.object.mode_set(mode="POSE")
bone = rig.pose.bones["arm"]
bone.parent.rotation_quaternion = Quaternion((0, 0, 1), .7)
cfg = dict(rig=rig.name, mesh=mesh.name, reference=1, start=1, end=2,
           area_ratio=[.9, 1.1], bones={"arm": [60, 3000, .01]})
for frame, radians in [(1, .5), (2, -.5)]:
    bone.rotation_quaternion = Quaternion((0, 1, 0), radians)
    bone.keyframe_insert(data_path="rotation_quaternion", frame=frame)

# Same size bends both pass unsigned limits.
inspect_limbs.run(cfg, scene)
cfg["signed_deg"] = {"arm": {"Y": [-5, 40]}}
output = io.StringIO()
try:
    with contextlib.redirect_stdout(output):
        inspect_limbs.run(cfg, scene)
except RuntimeError:
    log = output.getvalue()
    print(log)
    if "frame 2 arm signed_Y=-28" not in log or "Violations: 1" not in log:
        raise
else:
    raise AssertionError("Reverse bend was missed")
cfg["signed_deg"]["arm"]["Y"] = [-40, 40]
inspect_limbs.run(cfg, scene)
print("Signed limb smoke test passed")
