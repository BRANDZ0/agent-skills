# Animate the approved character

## Sheet approval and frame checks

The user's approved sheet defines likeness. Before accepting a production head, compare neutral front, both available profiles and three-quarter renders side by side at matched perspective, scale, lighting and expression. Check silhouette, eyes, nose bridge, jaw, skin details, age, asymmetry and hairline. Resolve conflicting views against the designated hero portrait. Correct the base model when wrong. Never certify it just because its file ID stayed constant. Keep the approved rig as the animation source. Recheck every derivative, alternate outfit, cinematic double, lower detail mesh and reimport. Only change identity by explicit design.

For every visible frame, including blends, rapid gestures, speech, eye closures, exertion, impacts, death and return to idle, check the evaluated actor and head binding. Capture the final rendered clip. Compare expression extremes, occlusion exits, cuts and every suspect frame with the sheet. Separate facial performance from identity. Preserve lips, jaw and eyelid movement. Inspect camera distortion, skin shading and texture changes separately. For generated video or sprites without a rig, condition each shot on the approved sheet, compare the complete sequence against it and regenerate from the last approved source if it drifts. Mark occluded or unavailable evidence as such.

For rigged work export a JSON array per actor and contiguous range after skinning and constraints. Use the project's capture schedule for the inclusive bounds, independent of the exported rows. Run `python scripts/check_face_trace.py approved.json frames.json START END` from the skill folder. Example structure only, replace every measurement with calibrated data.

```json
{"sheet":"hero-v3","actor":"hero","heads":["head-v5-lod0","head-v5-lod1"],"anchors":{"leftRim":{"xyz":[-32,0,0],"limit":1},"rightRim":{"xyz":[32,0,0],"limit":1},"bridge":{"xyz":[0,-8,10],"limit":1}}}
```

```json
[{"frame":0,"actor":"hero","head":"head-v5-lod0","anchors":{"leftRim":[-32,0,0],"rightRim":[32,0,0],"bridge":[0,-8,10]}}]
```

Use the same rigid head-local frame and units throughout. Sample deformed surface points over stable bony landmarks with per-LOD correspondence, never static bind vertices or freely moving lips. Fit tolerances from accepted motion before testing. Keep the baseline independent of the clip under test. A pass only covers those points and IDs. Human visual comparison and in-engine playback remain necessary.

## One source of identity

Use the main generated character already chosen for the project. The approved sheet controls likeness throughout production. The approved rigged head is the production source for all clips. Locate the actual scene instance, prefab or blueprint and follow the face renderer to its source asset. Record its stable ID, revision, head mesh, rig and bind pose, identity morph values, material set, teeth, eyes, hair and approved detail levels. If several revisions disagree, use project evidence or ask which is approved. Never silently choose a similar head or use a distorted clip as the new reference.

- Keep the original safe. Animate an instance or a linked working copy of the approved asset. A cutscene, wardrobe swap, camera change or new take must not trigger another head generation. Bind the existing character to the shot. Suppress imported proxy heads in both render and runtime. Keep per-actor expression controls independent when multiple instances share data.
- For a new generated character, approve the neutral asset once before building the full library. If the mesh lacks facial controls, rig that face and make expression shapes relative to its neutral basis. Preserve distinctive asymmetry, age, eyelid contours, hairline and dental proportions. If retopology is necessary, transfer the neutral form and appearance to a versioned derivative, compare it to the original and approve the new topology before using it. Never join unrelated head geometry to an existing set of vertex deltas.
- Import motion only from a donor. Map named controls, units, neutral offsets, rest axes, left and right conventions and valid ranges to the target. Exclude donor shape, head scale, skin, skeleton rest transforms, eye spacing and identity coefficients. Keep intentional identity sliders at their approved values. A neutral expression does not necessarily mean every morph is zero.
- For rendered sequences use the same 3D actor for every frame. When a tool only generates independent images or clips, do not present those outputs as mesh-preserving animation. Use the rendered master as the visual reference and report any unverified stage.

## Diagnose the first changed frame

1. **Wrong even in neutral.** Disable expression tracks on a working copy. Compare the approved rest mesh with the instance using matched camera, focal length, pose and lights. Check for default head overrides, duplicate surfaces, missing materials, changed texture detail, scale, mirrored bones and incorrect inverse binds. Compare a plain material pass to the final shading.
2. **Wrong only during expression.** Test isolated blink, eye aim, lip seal, jaw opening, smile and brow movement. Check for a jaw driven by both skeletal motion and a full jaw-open shape. Keep one driver per anatomical motion and layer only calibrated residual corrections. Verify rest-relative deltas, ranges and masks. Never normalize every facial channel as a single competing set. Disable unrelated facial curves in full-body clips. Correct weights, hinge placement or combination shapes at their source.
3. **Wrong during overlap.** Combine speech with a smile, squint, laugh, head turn and walking. Inspect mouth corners, dental arch, eyelid contact and cheek volume frame by frame. Author a corrective for the failing combination that fades out when either input disappears. Avoid freezing the full face to hide deformation.
4. **Wrong at a cut or after a line.** Stop obsolete curves and release expression weights to the actor's baseline. Keep required idle and identity controls. Test skip, replay, speaker swap, interrupted speech and two instances acting independently.
5. **Wrong only after export.** Compare source, bake, reimport and final rendered game frames. Check channel names against the actual mesh, vertex order, morph scales, skin influences, compression, head attachment and every visible LOD. In Unity inspect the active SkinnedMeshRenderer, sharedMesh and blend-shape bindings per instance. In Unreal inspect the component or Sequencer binding, facial curves, post-process rig and LOD synchronization. Keep a reviewed mapping per LOD. A lower-detail head still needs the character's silhouette.
6. **Delivery.** Capture neutral, expression peak, transition and recovery in front, three-quarter, profile and actual gameplay views. Compare with the approved head, including the worst frame. Repair, replay and preserve the failing clip as a regression case. Report asset revision, clip, inspected frames, changes and outstanding engine checks. Do not claim identity is proven by a filename, a single pose or geometry checks alone.

## Blender geometry check

Use [inspect_face.py](../scripts/inspect_face.py) for trusted fixed-topology Blender files. Capture a baseline once from the approved neutral master, then check the actual actor in each animation file. Use the same coordinate convention, units, modifier stack and topology. The script never saves scene edits. Keep configuration and baseline private to the project. Do not commit character geometry or actor records to the skill repository.

Example configuration for both commands. Replace every example ID, frame and tolerance. Distances are in the reference head's local units. Select stable points across the skull and separate moving regions on each side of the face. Calibrate bounds against reviewed expressions for this rig. A loose bound for the entire face can miss local errors.

```json
{
  "asset": "courier/head-v4",
  "mesh": "CourierFace",
  "head": "CourierRig",
  "bone": "Head",
  "neutral_frame": 1,
  "start": 1,
  "end": 96,
  "neutral_frames": [1, 96],
  "regions": {
    "skull": {"ids": [12, 53, 71], "max": 0.002, "neutral_max": 0.0005},
    "lip_left": {"ids": [104, 108], "max": 0.018, "neutral_max": 0.001}
  }
}
```

Use an independent rigid head reference. Omit bone only when head names a transform that follows the skull exactly. Do not use the jaw or a stationary world origin. Select evaluated vertex IDs with the same modifier order. Use separate configuration files if instance names or frame numbers differ. The asset revision must agree. Only mark frames neutral when a return to rest is expected.

```sh
blender -b approved.blend --python-exit-code 2 -P scripts/inspect_face.py -- capture master.json face-baseline.json
blender -b performance.blend --python-exit-code 2 -P scripts/inspect_face.py -- check clip.json face-baseline.json
```

Capture refuses to overwrite the baseline. Check compares exact source basis positions and ordered polygon topology, then evaluates selected vertices relative to the skull at every integer frame. A mismatch means investigate, including legitimate importer changes. Do not loosen limits or recapture from a failed clip to force a pass. Inspect crossings between frames separately. A correct basis can still render incorrectly because of shaders, hair, teeth, unmeasured vertices, expression timing or a different runtime binding. Verify those visually. A different topology requires a separately reviewed baseline.

## Technical references

- [BlendCap retargeting](https://github.com/Arcomade/BlendCap/blob/main/docs/09-retargeting.md) for mapping source controls and adjusting regional strengths.
- [Unity Digital Human](https://github.com/Unity-Technologies/com.unity.demoteam.digital-human) for deformation and attachment techniques. [uLipSync](https://github.com/hecomi/uLipSync) for mapping speech to the target's existing blend shapes.
- [OmniFaceRig](https://github.com/facebookresearch/omnifacerig) for facial rig and inner-mouth research. Preserve the approved face when applying rigging techniques.
- [Blender glTF IO](https://github.com/KhronosGroup/glTF-Blender-IO) and [glTF Validator](https://github.com/KhronosGroup/glTF-Validator) for export inspection. A valid interchange file still needs rendered review.
