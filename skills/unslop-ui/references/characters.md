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
