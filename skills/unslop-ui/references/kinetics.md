# Motion research and corrections

Use with [movement](movement.md), [acting](acting.md) and [verification](verification.md).

## Before keying motion

- Identify the exact activity, speed, load, anatomy, support, terrain, style and camera. Study real footage from suitable views, reliable biomechanics and practical rig tutorials where accessible. Assign a research role only if delegation is authorized. Save a project motion note in Markdown with links, timestamps, observed phases, inferred mechanics, uncertainties, intended changes and test views. If sources are unavailable mark estimates and use available references.
- On the actual model preview contact, maximum compression, extension and recovery as still poses from gameplay and side cameras. Show for alignment ahead of full animation. Preserve approved proportions and the original rig. Respect existing approvals and requested output.
- Measure cadence, step and stride lengths, lean, center of mass, joint arcs, elbow flexion and wrist deviation. Check speed equals step length times steps per second. Plant sole with IK during support, blend to FK for recovery. Offset shoulder, elbow and wrist with relaxed finger follow-through. Balance pelvis against chest and stabilize gaze without freezing the head.
- Sample world-space sole drift during support, signed joint angles, angular velocity spikes, object-relative grip distance, silhouette volume and loop position/velocity seams. Set tolerances per character scale and clip rate. Review flagged frames plus neighbors and reimported playback. Compare acceleration, braking, turning, landing, interruption and resumption.

## Preserve volume

Inspect normalized weights in isolation down to individual toes and fingers. Test three distributed forearm twist helpers and three elbow helpers tracking a quarter, half and three quarters of bend relative to the upper arm. Blend neighboring weights. Avoid compounding rotations on nested helpers. Preserve shoulder roundness overhead and knuckle planes in a fist. Compare cross sections before and after compression.

Use observed compression, bulge, lag and recovery to drive correctives or damped soft tissue. Tune support and damping for the garment and activity. [NatuPy](https://github.com/mino-minomushi/NatuPy) is a research lead for secondary motion. Check license and behavior first. Avoid preemptively pushing mesh faces apart. Inspect actual contact, fix weighting, constraints or collision proxies at source, and retest close poses for penetration and lost volume.

For existing hem or hair chains, inspect [Flow](https://github.com/festivities/Flow) against the installed Blender version. Show bones and direction, compare side view to fabric. Batch-select chains, tune amplitude and frequency, offset whole chains in phase and use delay for root-to-tip wave separation. Where available set General → Batch Offset then Main for successive panels. Save a preset, bake on a duplicate action and compare loop, collisions and export. Rigging, weights and collision handling remain separate tasks.

## Eyes and blink

Aim each eye independently at the same world point using measured centers. Verify near convergence, far alignment, rapid saccades and smooth diagonal tracking from front and profile. Review medial/lateral rectus for horizontal action, superior/inferior rectus and obliques for combined vertical and torsional motion. Avoid equal Euler offsets on both eyes. Scale IPD and pupils to this character and light, never copy a sample’s dimensions blindly.

At closure c in [0,1], test open + c × shutDelta + 4c(1−c) × halfCorrective. Sculpt halfCorrective as the desired midpoint minus the linear midpoint. Check lid clearance across the corneal arc at 0, 25, 50, 75 and 100% and on reopening. Include subtle nasal lower-lid travel, brow and cheek coupling. Preserve moist contact, corneal glints and gaze continuity. Compare both eyes during wink, blink and expression blends.

[Doane](https://pubmed.ncbi.nlm.nih.gov/7369314/) and [blink MRI](https://www.biorxiv.org/content/10.1101/2022.05.11.491482v5) inform review. The slow-blink MRI task reported mean retraction around 0.79 mm and lift around 1.35 mm. Test subtle globe motion only if supported by the shot. Do not impose slow-task averages or extremes on spontaneous blinks.
