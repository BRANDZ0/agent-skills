# Character anatomy, rigging and contact

## Build the body to move

- Match the intended age, build and stylization using front, side and three-quarter references at one scale. Check shoulder width, elbow and wrist landmarks, rib cage over pelvis, knee direction, heel contact, facial planes, eyelids over eyes and jaw motion. Preserve deliberate anatomical differences.
- Fit the rest pose to the target skeleton. Align bone axes, elbow and knee bend guides, clavicles, forearm twist and thumb opposition. Keep controls separate from exported deform bones. Check mirrored axes and bind transforms before painting weights.
- Place loops around fingers, shoulders, elbows, groin and knees. Normalize weights within engine influence limits. Remove stray influences. Test overhead reach, crossed arms, deep squat, seated twist, backward fall and push to stand. Fix volume loss with revised topology, weights, twist distribution or corrective shapes. Verify baked constraints and correctives survive reimport.

## Hands are visible deliverables

For a typical human inspect five distinct digits per hand, thumb base and opposition, varied finger lengths, knuckle arc, webbing, palm pads and nails. Check palm, back, silhouette and fingertip views with and without gloves. Reject fused or duplicate digits, inversions, broken bends and skin stretching between fingers. Rebuild bad geometry before posing. Never hide a required hand through cropping or camera changes.

Author relaxed, spread, fist, cylinder, pinch, handle, wheel and two-hand support poses as needed. Each prop specifies local left/right grip transforms, palm normal, finger stops, clearance and release direction. Match contact pads to shape and weight. A pinch needs explicit thumb and fingertip targets. Test small keys separately from thick handles.

1. Reach with the shoulder and elbow, align the palm, close individual fingers at contact and transfer ownership once. Keep the wrist within the rig’s tested range.
2. For two hands, choose a primary driver and solve the support arm to a secondary socket. Avoid circular constraints. Reposition the torso or prop when out of reach.
3. Play lift, turn, crouch, use, handoff, drop and interruption. Open fingers before separation. Fade targets out and restore the previous pose even if the prop disappears.
4. Scrub approach, first touch, peak load and release from both gameplay and close inspection cameras. Track palm-to-target drift, penetration, joint flips and one-frame pops across the entire interval. Compare against project tolerances in physical units. Repeat after export and at reduced detail.

Use [facial animation](performance.md) for dialogue, gaze and close-up detail. Review [device use](devices.md) during locomotion and [measure moving contacts](verification.md) after export.

## Secondary body motion

For adult characters select each region independently from the reference mesh, skeleton, movement and garment support. Preserve the original proportions. A gender label alone cannot determine mass, movement or visibility. Keep the response subtle at rest. Use the requested style and reference footage to tune the range. For a rigid shell or absent region, record why deformation there is unnecessary. Keep dance emotes opt-in.

### Build the deformation

1. Inspect the imported bind pose with simulation off. Repair fused surfaces, stretched topology and asymmetric axes. Reuse existing helpers where possible. Anchor left and right breast helpers to the rib cage and glute helpers to the pelvis, with thigh flexion driving separate pose correctives. Preserve the sternum, spine, sacrum and hip crease. Paint a gradual falloff, normalize weights and check mirrored tests. Avoid moving the root, hitboxes or gameplay skeleton with cosmetic bones.
2. Evaluate locomotion, pelvis animation, IK and any ragdoll pose first. Cache the unsimulated target each tick. Track a bounded, damped offset in the anchor frame using fixed simulation steps. For a spring, use relative acceleration `-omega² * offset - 2 * dampingRatio * omega * velocity - anchorAcceleration` in consistent units. Transform world acceleration into local axes and remove gravity if already baked into the pose. Use a stable solver or substeps, limit travel per axis and cancel outward velocity at a limit. Avoid stacking a plugin, custom spring and baked bounce on the same channel.
3. For squish, sample the uncompressed surface against seat, thigh, arm or garment proxies. Use positive contact depth divided by the fitted compression range, clamped to 0–1, to drive a local corrective. Flatten along the contact normal and redistribute volume laterally within the free silhouette. Keep separate left/right masks for uneven support. Ease out on release. Reject pinching, inverted triangles, sharp clothing seams or persistent dents. Do not feed the deformed surface back into its own depth measurement.
4. Bind fitted clothing to matching helpers and corrective shapes. Reduce excursion under firm support and keep rigid plates independent. Resolve loose cloth against the resulting body once. Blend to simpler deformation at distance. Reset offsets and velocity on spawn, teleport or discontinuous pose changes. On a continuous ragdoll handoff preserve sensible momentum without applying the impact twice.

### Animate and verify

For a requested adult dance or twerk, author the rhythm with pelvis tilt and translation, alternating knee flexion, hip rotation and torso counterbalance. Plant the supporting feet and move the center of mass over the stance. Let secondary motion follow pelvis acceleration with a short delay. Do not key a second independent bounce over the solver. Match pose and velocity across the loop, preroll the simulation, then test entry, several cycles, cancellation and recovery to idle.

Compare simulation off and on for idle, walk, run, sudden stop, jump landing, squat, asymmetric sitting and standing. Replay the actual outfit at two render rates with the same fixed step. Inspect side and rear silhouettes, garment clearance and the closest gameplay view. Use [motion traces](verification.md) for local displacement, penetration depth, contact compression, time to settle and planted foot drift. Calibrate limits against approved reference motion. Fail sustained idle oscillation, abrupt snaps, clipping, accumulated drift, a visible loop seam or loss of volume. Retest after engine import and detail switches.

### Engine references

- **Blender** — [Wiggle 2](https://github.com/shteeve3d/blender-wiggle-2) provides bone previews, collision targets and baking. Bake a loop for fixed playback or export the base animation and helpers for runtime simulation.
- **Unity** — [JigglePhysics](https://github.com/naelstrof/JigglePhysics) illustrates bone settings and local colliders. Use blend shapes for predictable compression. For more demanding interactions study [XPBD soft bodies](https://github.com/lunargator/xpbd-soft-body-physics) for volume constraints on a closed proxy and profile the cost.
- **Unreal** — [KawaiiPhysics](https://github.com/pafuhana1213/KawaiiPhysics) illustrates constrained secondary bones and sphere, capsule and plane limits. Use pose-driven morph targets for compression and validate the final Animation Blueprint order.
