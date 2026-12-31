# Character anatomy, rigging and contact

## Build the body to move

- Match the intended age, build and stylization using front, side and three-quarter references at one scale. Check shoulder width, elbow and wrist landmarks, rib cage over pelvis, knee direction, heel contact, facial planes, eyelids over eyes and jaw motion. Preserve deliberate anatomical differences.
- Fit the rest pose to the target skeleton. Align bone axes, elbow and knee bend guides, clavicles, forearm twist and thumb opposition. Keep controls separate from exported deform bones. Check mirrored axes and bind transforms before painting weights.
- Place loops around fingers, shoulders, elbows, groin and knees. Normalize weights within engine influence limits. Remove stray influences. Test overhead reach, crossed arms, deep squat, seated twist, backward fall and push to stand. Fix volume loss with revised topology, weights, twist distribution or corrective shapes. Verify baked constraints and correctives survive reimport.

## Limb integrity

Apply on every moving rig. Match actual anatomy, including stylized, nonhuman, prosthetic or intentionally different limbs. Never force a generic human skeleton onto a different design. Do not conceal a failure by cropping the camera, baking a single attractive pose or hiding the affected limb under clothing.

### Prevent the defect

1. **Bind and import.** Compare source and target rest poses, handedness, twist axes, bone roll, scaling and inverse binds. Inspect each side independently. Confirm one transform path per joint, no unintended negative or nonuniform scales and no lost intermediate bones. Check skin weights after export influence limits and normalization. Look for finger vertices pulled by an adjacent digit, thigh weights on the opposite leg and stray garment influences.
2. **Fingers and thumbs.** Trace each digit from palm to tip. Preserve thumb opposition on its own axis and independent knuckle spread and curl. Define relaxed, open, wide, fist, pinch and object-specific poses. Close fingers to successive surface contacts instead of driving every joint with the same angle. Limit curl at contact, blend release per digit and test the spaces between fingers. Inspect fingertips, nails and the palm web from both sides. Reject fused silhouettes caused by geometry, crossed fingers, reverse bends and tips inside handles.
3. **Wrist and elbow.** Decompose rotation about the calibrated forearm axis into swing and twist. Distribute axial rotation across available twist helpers with normalized weights. Keep wrist flexion on the wrist and avoid applying the same twist again through the hand target. For near-straight reaches preserve the previous stable elbow bend plane. Move shoulder or grip targets into reach before increasing chain length.
4. **Hip, knee and ankle.** Align the knee hint to the rig's preferred bend plane. Carry the last stable direction through near-extension, resetting after a teleport. Use a soft reach limit and pelvis compensation to avoid knee pops. If a step cannot reach, release the plant and re-step. Solve ankle pitch and roll from heel, ball and toe contacts with rig-specific limits. Pivot around the loaded patch and release the heel at toe-off. Inspect toe folding in shoes and both knees on stairs, crouch, skating turns and landing.
5. **Transitions.** Sample on both sides of IK weight changes, mirrors, held item switches and ragdoll recovery. Use consistent quaternion signs for shortest-path blends while preserving intentional turns through intermediate keys. Blend the incoming target from the outgoing evaluated pose. Check rig execution order for duplicated constraints, stale targets or additive layers that rotate the same joint twice.
6. **Surface correction.** If poses look correct in wireframe but the skin pinches, inspect topology and weight transfer first. Distribute bend across loops and use pose-driven correctives for folds at knuckles, elbows, wrists, knees and ankles. Test combined flexion and twist under plain light. Verify the destination deformer supports the chosen solution. Bake or recreate drivers when they do not export.

### Held-object reach and twist

For every held object fit per-side grip sockets with a palm normal, finger direction, thumb side and scale. Transform the socket into the solver's space exactly once. Check axis signs on mirrored imports. Keep a single transform owner per interval. For two hands use a primary grip and constrained support target. Never solve a prop from a hand that is simultaneously solving from that prop.

1. Test reachable space with actual segment lengths, elbow or knee bend direction and shoulder or hip clearance. Before full extension shift the stance, turn the torso, move the prop or change grips. If no pose works, interrupt or release. Preserve segment length.
2. Use a stable pole in character space. Near a straight limb, project the last valid bend direction onto the new bend plane with a rig-specific fallback. Preserve continuity across the body midline. Blend back into the authored pose without a sudden elbow flip. Distribute forearm roll along calibrated twist bones. Avoid double roll from constraints and baked keys.
3. Inspect thumb opposition, knuckle clearance, wrist bend, upper-arm volume, shoulder lift and palm contact during pickup, movement, aiming, camera changes, handoff, release and cancel. For a braced load check foot locks, knees over the support path, hips and shoe clearance. Never solve a hand error by stretching the leg.
4. Run [signed limb checks](verification.md#inspect-animated-limbs) for both sides at rest, across center, overhead, behind cover, while crouching and through interrupted blends. Review the final skinned mesh at each supported detail level. Missing calibration or runtime evidence remains pending. Fix violations before marking the asset ready.

Study [Unity animation jobs](https://github.com/Unity-Technologies/animation-jobs-samples) for two-bone and full-body examples and [Jolt Physics](https://github.com/jrouwe/JoltPhysics) for physical constraints. Match the target rig instead of importing generic limits.

### Repair from the first bad frame

Compare rest mesh, raw animation, retarget, IK, secondary motion, skinning and runtime compression in order. Disable one stage at a time on a copy. Repair the earliest stage that introduces the error. For an isolated bad key compare its neighbors and tangents. For recurring errors across clips fix the shared rig, mapping or solver. Re-run the same action, neighboring transitions, opposite side, different proportions and reduced detail. Save the failing clip and frame as a regression case. If still broken, retain the last verified asset and report the unresolved interval.

Use [Blender and runtime inspection](verification.md#inspect-animated-limbs). See [Unreal IK rig solvers](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-solvers-in-unreal-engine) for preferred angles and limits, [Unity two-bone IK](https://docs.unity3d.com/Packages/com.unity.animation.rigging@1.2/manual/constraints/TwoBoneIKConstraint.html) for hints and [twist correction](https://docs.unity3d.com/Packages/com.unity.animation.rigging@1.2/manual/constraints/TwistCorrection.html) for distributed rotation. Study [MetaHuman pose editing](https://github.com/Mesh-Wrights/MetaHumanForBlender/blob/main/docs/pose-editor.md) and [Blender corrective drivers](https://github.com/TrevorHumble/corrective-shape-key-driver) for deformation workflows.

## Hands are visible deliverables

For a typical human inspect five distinct digits per hand, thumb base and opposition, varied finger lengths, knuckle arc, webbing, palm pads and nails. Check palm, back, silhouette and fingertip views with and without gloves. Reject fused or duplicate digits, inversions, broken bends and skin stretching between fingers. Rebuild bad geometry before posing. Never hide a required hand through cropping or camera changes.

Author relaxed, spread, fist, cylinder, pinch, handle, wheel and two-hand support poses as needed. Each prop specifies local left/right grip transforms, palm normal, finger stops, clearance and release direction. Match contact pads to shape and weight. A pinch needs explicit thumb and fingertip targets. Test small keys separately from thick handles.

1. Reach with the shoulder and elbow, align the palm, close individual fingers at contact and transfer ownership once. Keep the wrist within the rig’s tested range.
2. For two hands, choose a primary driver and solve the support arm to a secondary socket. Avoid circular constraints. Reposition the torso or prop when out of reach.
3. Play lift, turn, crouch, use, handoff, drop and interruption. Open fingers before separation. Fade targets out and restore the previous pose even if the prop disappears.
4. Scrub approach, first touch, peak load and release from both gameplay and close inspection cameras. Track palm-to-target drift, penetration, joint flips and one-frame pops across the entire interval. Compare against project tolerances in physical units. Repeat after export and at reduced detail.

Use [facial animation](performance.md) for dialogue, gaze and close-up detail. Review [device use](devices.md) during locomotion and [measure moving contacts](verification.md) after export.

## Hands in motion

Run this pass during locomotion, even with no prop. Track each hand as free, reaching, holding, supporting, interacting or recovering. Give the current action one owner per channel. Resolve conflicts explicitly. A hand holding a cup cannot simultaneously grab a rail or throw a punch. Choose the available hand, defer the action or play a visible stow or release.

- **Free gait.** Use contralateral swing from the gait phase. As the left leg advances the right arm usually comes forward. Let clavicle, upper arm, elbow, wrist and relaxed fingers follow with diminishing lag. Match the character's posture and mobility. Blend amplitude with actual travel, acceleration and turns. Avoid adding swing over a clip that already has it. Test the walk-to-stop settle and a reversal mid-stride.
- **Awareness.** Predict the swept volume of the wrist, knuckles and carried mesh over the next motion segment. Near a wall or another actor, reduce the swing, tuck the elbow or redirect the reach within joint limits. If a large object will not fit, slow or stop and reorient. Use different enter and exit distances to avoid flickering. Keep gaze and shoulder anticipation for perceived obstacles only.
- **Carry.** Author a grip frame on the prop and a palm socket on the final rig. At attachment set `worldProp = worldPalm * inverse(propLocalGrip)` using consistent rigid units and axes. Evaluate after the final hand pose, including IK. Follow the socket every update. Do not parent and independently simulate the same rigid prop. For a physical carry drive a bounded joint to the target on the physics clock and use the actual prop for contact. Let compliant parts such as a bag strap simulate separately.
- **Load.** Keep a cup upright by adjusting the forearm and wrist before attachment. Let a bag swing from its handle. Bring a heavy box near the torso, damp shoulder travel and shorten strides. For two hands drive one frame and solve the supporting palm to the second grip. Preserve natural swing on any free arm.
- **Transfer.** On handoff keep the existing world pose, acquire the receiving contact, switch owner once and release the old constraint. On drop restore collision and simulation once. Use measured object center velocity and angular velocity, or derive center velocity from socket velocity plus angular velocity crossed with the offset to the center. Never add character speed twice. Clear velocity history after teleport. On network correction reconcile object ID, hand and event sequence together.

Replay reach, walk, sprint, squeeze past a doorway, turn, handoff, shove interruption and drop on a moving platform. Export [grip measurements](verification.md#held-object-replay). Check both hands from spectator and first-person views. Use [Unity XR examples](https://github.com/Unity-Technologies/XR-Interaction-Toolkit-Examples) for interaction lifecycle and [MinimalHandPhysics](https://github.com/jorgejgnz/MinimalHandPhysics) for friction-based alternatives. Adapt the contacts to animated characters without requiring VR hardware.

## Secondary body motion

For adult characters select each region independently from the reference mesh, skeleton, movement and garment support. Preserve the original proportions. A gender label alone cannot determine mass, movement or visibility. Keep the response subtle at rest. Use the requested style and reference footage to tune the range. For a rigid shell or absent region, record why deformation there is unnecessary. Keep dance emotes opt-in.

### Build the deformation

1. Inspect the imported bind pose with simulation off. Repair fused surfaces, stretched topology and asymmetric axes. Reuse existing helpers where possible. Anchor left and right breast helpers to the rib cage and glute helpers to the pelvis, with thigh flexion driving separate pose correctives. Preserve the sternum, spine, sacrum and hip crease. Paint a gradual falloff, normalize weights and check mirrored tests. Avoid moving the root, hitboxes or gameplay skeleton with cosmetic bones.
2. Evaluate locomotion, pelvis animation, IK and any ragdoll pose first. Cache the unsimulated target each tick. Track a bounded, damped offset in the anchor frame using fixed simulation steps. For a spring, use relative acceleration `-omega² * offset - 2 * dampingRatio * omega * velocity - anchorAcceleration` in consistent units. Transform world acceleration into local axes and remove gravity if already baked into the pose. Use a stable solver or substeps, limit travel per axis and cancel outward velocity at a limit. Avoid stacking a plugin, custom spring and baked bounce on the same channel.
3. For squish, sample the uncompressed surface against seat, thigh, arm or garment proxies. Use positive contact depth divided by the fitted compression range, clamped to 0–1, to drive a local corrective. Flatten along the contact normal and redistribute volume laterally within the free silhouette. Keep separate left/right masks for uneven support. Ease out on release. Reject pinching, inverted triangles, sharp clothing seams or persistent dents. Do not feed the deformed surface back into its own depth measurement.
4. Bind fitted clothing to matching helpers and corrective shapes. Reduce excursion under firm support and keep rigid plates independent. Resolve loose cloth against the resulting body once. Blend to simpler deformation at distance. Reset offsets and velocity on spawn, teleport or discontinuous pose changes. On a continuous ragdoll handoff preserve sensible momentum without applying the impact twice.

### Calibrate realistic deformation

Use an approved clothed movement clip at matching scale and speed. Compare markers in the rib cage or pelvis frame with the same animated pose captured with simulation off. Fit the resting silhouette first, then peak displacement, lag and decay separately. Tune vertical, lateral and front-to-back response independently. Use the same base settings on mirrored anatomy unless the reference or loading differs. Avoid random phase noise and synchronized looping offsets.

- **Breasts** — Pin the chest-wall boundary and grade mobility toward the outer tissue. Give each side an independent deformation region with a shared rib cage anchor. Test a turn, step down, reach across the body and stop. For a torso lean, rotate gravity into the current anchor frame and apply only the change from the authored rest load. Keep the attachment stable and allow contact with an upper arm to redirect motion. Compare loose and supportive outfits on identical input.
- **Glutes** — Separate hip flexion and muscle shape from delayed surface motion. Sculpt standing, deep flexion and seated correctives before adding dynamics. During a single-leg step, load the stance side and check the opposite side independently. In a seat transfer, distribute compression across the actual support area, move the bulge toward free edges and unload each side as the character rises. Check a tilted seat and a weight shift. Reject collapse into the thigh or pressure that persists after standing.
- **Close shots** — Bind the render mesh to a coarse cage with firmer deep elements and a more compliant outer layer. Pin the cage perimeter with a graded transition. Compare enclosed volume per closed region, silhouette and the local contact patch. A correct total volume can hide an implausible bulge. For open surfaces compare cross sections instead. Bake approved deformation to pose shapes or helpers when the target device cannot afford live simulation. Match live and baked poses at the handoff.
- **Calibration** — For a clean underdamped release, measure two successive same-direction peak magnitudes A and B above the resting baseline and their spacing T in seconds. If A > B > 0, estimate decay rate as `ln(A/B)/T` and natural frequency in radians per second as `sqrt((2*pi/T)^2 + decayRate^2)`. Divide decay rate by natural frequency for the damping ratio. Use only as an initial fit for that axis. For a monotone return fit time to settle directly. Never fit across a new footfall, active contact or camera cut.

### Animate and verify

For a requested adult dance or twerk, author the rhythm with pelvis tilt and translation, alternating knee flexion, hip rotation and torso counterbalance. Plant the supporting feet and move the center of mass over the stance. Let secondary motion follow pelvis acceleration with a short delay. Do not key a second independent bounce over the solver. Match pose and velocity across the loop, preroll the simulation, then test entry, several cycles, cancellation and recovery to idle.

Compare simulation off and on for idle, walk, run, sudden stop, jump landing, squat, asymmetric sitting and standing. Replay the actual outfit at two render rates with the same fixed step. Inspect side and rear silhouettes, garment clearance and the closest gameplay view. Use [motion traces](verification.md) for local displacement, penetration depth, contact compression, time to settle and planted foot drift. Calibrate limits against approved reference motion. Fail sustained idle oscillation, abrupt snaps, clipping, accumulated drift, a visible loop seam or loss of volume. Retest after engine import and detail switches.

### Check the release in motion

Run [check_tissue.py](../scripts/check_tissue.py) on one release followed by uninterrupted rest. Use a separate capture for each action and load. Select a signed axis or distance with measurable response per active region. Measure offsets from the expected settled pose in the same anchor frame. Keep hidden or rigid regions out of the dynamic peak test and check their position bounds with [check_trace.py](../scripts/check_trace.py). Add collision depth or volume error as ordinary bounded metrics. Derive limits from the approved clip before looking at test output. Convert the deadline and observation window from seconds to frames at each sample rate. Include enough rest to catch a late rebound.

Run `python3 path/to/scripts/check_tissue.py release.json`. Each regions entry is [minimum absolute peak, maximum absolute peak, maximum absolute residual]. The peak window starts at release and ends before settle_by. Every remaining sample must stay within the residual tolerance. Values below illustrate the schema only.

```json
{
  "start": 0, "end": 4, "release": 0, "settle_by": 3,
  "limits": {"left_glute_mm": [-10, 10], "seat_overlap_mm": [0, 1]},
  "regions": {"left_glute_mm": [3, 8, 0.5]},
  "frames": [
    {"frame": 0, "left_glute_mm": -4, "seat_overlap_mm": 0.2},
    {"frame": 1, "left_glute_mm": 2, "seat_overlap_mm": 0},
    {"frame": 2, "left_glute_mm": 1, "seat_overlap_mm": 0},
    {"frame": 3, "left_glute_mm": 0.3, "seat_overlap_mm": 0},
    {"frame": 4, "left_glute_mm": 0, "seat_overlap_mm": 0}
  ]
}
```

Exit 0 means the supplied samples meet bounds, 1 indicates a violation and 2 means invalid input. Pair the results with visual evidence. This helper cannot extract motion from a video or assess the shape of a mesh.

### Engine references

- [NeDO Character Physics](https://github.com/sanjiayi314/nedo-character-physics) — Blender reference for layered breast and glute cages, contact and garment followers. Review v0.8.1. Use local examples first and keep project assets private.
- [Wiggy](https://github.com/RoboDrozd/wiggy) — Blender reference for independent connected regions and localized volume response. Verify available releases before relying on a blend file.
- [GalateaSim](https://github.com/Xlucidator/GalateaSim) — Human leg research prototype for heterogeneous volumetric constraints and comparison with skinning. Treat self-collision as experimental.

- **Blender** — [Wiggle 2](https://github.com/shteeve3d/blender-wiggle-2) provides bone previews, collision targets and baking. Bake a loop for fixed playback or export the base animation and helpers for runtime simulation.
- **Unity** — [JigglePhysics](https://github.com/naelstrof/JigglePhysics) illustrates bone settings and local colliders. Use blend shapes for predictable compression. For more demanding interactions study [XPBD soft bodies](https://github.com/lunargator/xpbd-soft-body-physics) for volume constraints on a closed proxy and profile the cost.
- **Unreal** — [KawaiiPhysics](https://github.com/pafuhana1213/KawaiiPhysics) illustrates constrained secondary bones and sphere, capsule and plane limits. Use pose-driven morph targets for compression and validate the final Animation Blueprint order.

### Shoulder-assisted wrist IK and finger posing

For first-person arms and all grips, author approach, first touch, finger closure, load, opening and final separation by hand. Store a local palm socket, wrist offset and finger pose per hand and object. Make one transform authoritative per phase. When the prop drives both arms, solve each wrist from its own socket and never drive the prop back from the solved wrist. For a hand-driven prop solve the other arm against the resulting prop pose.

Apply authored torso motion first. When reach approaches full extension, smoothly recruit the clavicle and shoulder within calibrated limits before solving upper arm, forearm and hand. Keep elbow flexion reserve and a torso-local pole target with continuity near straight poses. Distribute twist across forearm helpers. Preserve palm orientation independently of elbow bend. If unreachable, adjust stance or prop placement, or fail the reach naturally. Never stretch bones to force contact.

In Unity use ordered rig constraints with a Two Bone IK target, elbow hint and separately keyed position and rotation weights. In other engines use equivalent constraints. Blend into contact and key release before free motion. Pose thumb opposition and each finger joint against the actual handle, preserving intended trigger and lever travel. Test both hands, different body sizes, camera FOVs, quick turns, interrupted grabs, swaps and falling. Measure palm drift, wrist twist, elbow flips, fingertip penetration and release timing in both gameplay and external views.

### Gravity and finite elements for secondary motion

For an adult character with deformable breast tissue, evaluate gravity relative to the current torso orientation and garment support. Use the same principles for other supported soft volumes. For high fidelity, fit a coarse tetrahedral simulation cage to the volume, constrain the attachment to the moving chest wall, taper boundary weights and embed the render skin by barycentric weights. Model elasticity with shear and volume resistance, damping and collision against torso, arms and garments. Apply gravity once in consistent coordinates. If upright sag is baked in, calibrate a gravity-free rest state or equivalent prestress before enabling gravity. Do not simulate over a baked secondary track.

Use fixed steps and convergence tests. Monitor signed element volumes, inversion, excessive strain, contact leakage, settling and frame cost. Compare standing, leaning, lying on back and side, acceleration, sudden stops, landing, outfit changes and reset after teleport. Gravity should still point down in world space. Compare the same action at multiple render rates. Reject unstable or perpetual oscillation. For constrained budgets use a validated coarse XPBD proxy, baked corrective shapes or supported helpers and compare them to reference motion. Record the actual method and costs. Avoid calling a spring rig FEM.

Implementation references only. Check versions, performance and licensing before integrating dependencies.

- [SOFA framework](https://github.com/sofa-framework/sofa) for tetrahedral FEM and offline reference scenes.
- [PositionBasedDynamics](https://github.com/InteractiveComputerGraphics/PositionBasedDynamics) for XPBD tetrahedral constraints.
- [Unity two-bone IK](https://docs.unity3d.com/Packages/com.unity.animation.rigging@1.2/manual/constraints/TwoBoneIKConstraint.html) for wrist targets and hints.
