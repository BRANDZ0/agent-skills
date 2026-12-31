# Direct a performance with a rig

Use for an original character or authorized material. Rig keyframes set the intended clock. A generated clip can drift, miss gestures or change identity. Keep the editable rig as ground truth. Separate creative direction, performance and finishing. Never infer generation access, exact timing, real-time speed or available credit from a demo.

## Motion

1. Save the source, verify the Blender executable and inspect actual head, rest pose, ARKit-style names, units, frame rate and camera. Follow [motion research](kinetics.md). Match an approved portrait at a neutral first frame. Verify chin height, eye line, shoulders and negative space for hands.
2. Copy [the example](performance-example.json) into the project as timeline.json. Use seconds for t and hold. Frame 1 represents t=0. Pose weights are 0–1. Start and finish empty. Try 0.4–0.6 s transitions, at least 0.5 s holds and 0.8–1 s for tongue or coordinated gaze. Tune amplitude against this rig. A broad expression might start at 0.8, while natural speech needs subtler shapes.
3. On a dedicated unused shape-key mesh, run the [local helper](../scripts/rig_timeline.py). Use absolute installed script paths for all commands below. Examples assume the shell is in the project folder with SKILL_DIR set to the absolute installed skill directory.

~~~sh
blender -b scene.blend --python-exit-code 1 --python "$SKILL_DIR/scripts/rig_timeline.py" -- timeline.json scene_out.blend
~~~

The helper keys the union of named channels, resetting omitted managed channels to zero. Other channels retain their values. It rejects shared meshes, existing animation data, unknown or muted keys, unsupported beat fields, overlapping frames and existing output paths. Map names explicitly on a copy. For driver-based rigs use their native controls. Inspect easing between keys. Edit only requested beats, list changes, preview the changed interval plus both transitions and keep revisions separate.

## Contact and preview

Animate head, hands and body on the same clock in a separate project-specific pass. Do not add hand data to the face-only helper. Map the actual wrist space, thumb opposition, independent finger axes and curl limits. Key approach, contact, hold, release and return. Lock the fingertip relative to the cheek during a pull and ramp the corrective with pressure. Check palm occlusion, temples, eyelids, lip corner, teeth, tongue, jaw, neck, hair and skin recovery from profile as well as front. Avoid floating contact and sudden penetration.

Render actual stills at first, one-third, two-thirds and last frames plus expression peaks and contact transitions. Open and describe them. Keep evidence in checks/. If the host supports a project command, a rig preview can take a timeline and optional beat number. No command is installed automatically. Use prior approval or show previews for alignment before long final renders. Limit each repair to three attempts before presenting the mismatch.

## Reference and appearance

- Use a clean Workbench studio pass, cavity detail, plain gray background, locked eye-level 50–85 mm camera and face about 50–70% of frame height. Use the active version’s render options. Render a lossless sequence for recovery. Keep a separate display copy for wires and controller curves. Verify wire contrast in material or object color mode, keep overlays out of the clean generation input.
- Match the portrait and motion reference crop. Two panels use 720×640 each. For three, protect the center 426 pixels of height or compose to final panel aspects from the start. Check fingers and forehead after cropping.
- If generation is requested and authorized, verify the selected provider accepts both identity image and motion video. Check data handling, limits and price first. Use an original neutral adult portrait with closed lips. Example appearance direction: “Follow the supplied performance and framing. Keep identity, outfit, setting and lens stable. Let folds form with compression. No cuts, zoom, captions or added gestures.”
- Split long performances at neutral landmarks into 5–15 s chunks, shortening to ~8 s if identity drifts. Compare overlap frames for gaze, lighting and pose before joining. Increase separation for fused beats and improve rig deformation for bad contact. Repair a constant offset in editing. A different delay at each peak needs local retiming or another take.
- Optional simulated behind-the-scenes footage can use a separate studio view with a tablet. Mark it simulated and match the largest gesture by hand. A moving camera can dominate motion correlation. Do not present a synthetic crew as documentary evidence.

## Compare and assemble

Run [panel_sync](../scripts/panel_sync.py) with trusted local clips up to 60 s, Python 3.9+ and FFmpeg. It samples a central face region at a common fps and compares frame differences over shifts up to one second or a quarter clip. A positive delay means the result is late. Review distinctive landmarks near start, center and end. Treat correlation as a candidate offset only. Check even high scores for identity, expression strength and hand alignment. Inspect ambiguous, repetitive or static footage manually.

~~~sh
python -I "$SKILL_DIR/scripts/panel_sync.py" rig.mp4 result.mp4 --fps 24
# Example only, result five frames late and optional BTS two frames early
python -I "$SKILL_DIR/scripts/stack_panels.py" rig.mp4 result.mp4 pair.mp4 --delay 5
python -I "$SKILL_DIR/scripts/stack_panels.py" rig.mp4 result.mp4 triple.mp4 --delay 5 --bts set.mp4 --bts-delay -2
~~~

[Stack panels](../scripts/stack_panels.py) requires FFmpeg drawtext, an available font and libx264. It writes a new silent 720×1280 review MP4, trimming to shared time with even heights for chroma alignment. Add handles when the full duration must survive trimming. Check output dimensions, duration, labels, crop, motion peaks, seam and final frame. Keep any approved audio on the same trimmed clock in a separate mix.

The same separation works for a product turntable, vehicle curve, creature gait or a blockout camera walk. For example seed a 60 m street, vary frontages 6–14 m, keep 2 m sidewalks and move a 1.7 m camera for 8 s. Check perspective and collisions before surface work.
