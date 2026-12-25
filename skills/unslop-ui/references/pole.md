# Adult pole dance and stage animation

Plan timing and style with [dance direction](dance.md). Use this guide for adult game characters performing requested pole choreography. Scope the motion to the scene. A decorative pole or an unrelated character needs no routine. For a floor-only dance use [dance and secondary motion](characters.md#secondary-body-motion) and the relevant stage interactions below. These are animation and simulation instructions for virtual rigs.

## Rig the stage

Measure the visible pole radius, usable height, floor, ceiling, base and surrounding clearance. Match collision to the cylinder. Define a rigid local frame with +Z along the shaft and a stable angular reference. Keep a separate rotating frame for a spinning shaft. Store each contact's limb, phase, height, angle, surface offset, mode and weight. Define targets per performer after retargeting. Use palm pads and actual leg surface markers, not wrist or knee bone centers.

Author the root, pelvis, spine and timing first. Warp the approach to a reachable start. Blend hand and leg constraints into that motion. Prioritize load-bearing contacts over free-limb style. Solve pelvis and torso reach before elbow and knee hints, then wrists, fingers and toes. Stabilize bend directions through upside-down poses. If anchors conflict, adjust root placement or the choreography before stretching a limb. Check the silhouette from both sides at the shortest and tallest supported proportions.

## Contact and movement phases

| Beat | Author and inspect |
| --- | --- |
| Approach and pivot | Plant the floor foot, align the palm tangent to the cylinder and wrap fingers to its radius. Match the current pose when changing parent space. Verify that the wrist does not snap. |
| Climb and descend | Sequence reach, contact, weight transfer and release. Vary height using measured reach. Lock planted contacts in shaft space while the pelvis travels. Give a sliding contact an explicit path instead of reducing IK until it drifts. |
| Leg raise and lower | Animate bent-knee tuck, single-leg extension, opening, crossing and controlled return as separate curves. Sweep thigh, shin and heel volumes between frames. Adjust pelvic rotation before correcting the knee. Preserve ankle lines and ease the reversal at the top. |
| Hook and inversion | Use contact patches for inner thigh, knee crease or calf as appropriate. Hold the patch while the leg bends. Check that a support is active before unloading another. Interpolate orientation continuously through vertical without Euler flips. Use a phase-specific collision proxy so the upright capsule cannot shove the pose off the pole. |
| Slide and floorwork | Mark unlock and relock times. Limit travel to the authored arc and height curve. Transfer support to feet, knees or palms before floor turns, kneeling, body rolls or standing. Match foot height to the shoe sole. |
| Cancel and exit | Branch from each phase to an appropriate recovery clip. If elevated, retain valid support through descent. Restore locomotion, capsule, camera, input and prop ownership at the matching grounded pose. Clear stale constraints on reset. |

## Rotation and deformation

- On a stationary pole a dancer can orbit the axis. Allow the intended grip pivot or sliding path while keeping the pole fixed. On a spinning pole transform locked targets with the shaft every tick. Do not rotate the actor twice through both parenting and root motion.
- For a dynamic coupled spin estimate axial inertia from the pole and body segments, using each segment's own axial inertia plus mass times squared distance to the axis. Integrate angular momentum with external torque and bearing drag at fixed steps. Divide by the current positive inertia to obtain spin rate. Tucking should increase speed and extension should slow it during a free spin. For authored motion derive speed from its curve instead. Preserve tangent velocity at a physical release and stop transferring shaft motion after detachment.
- For physics-driven contact cap tangential support by friction times normal force. Transition from hold to slide with hysteresis. Avoid toggling friction and hard IK against each other. For animation-driven scenes use the phase track as authority and measure unintended slip separately.
- Apply [body response](characters.md#secondary-body-motion) after the support solve. Rotate gravity into the chest and pelvis frames through inversion. Use local compression at actual contact patches. Test thigh release, hair, fabric and footwear clearance during fast turns. Keep hair and cloth simulation off the gameplay root.

## Stage wardrobe and props

Use only the requested adult costume states. For a jacket, glove or detachable layer, track worn, grasped, detached, released and recovered states. Attach the hand to a garment marker before detaching the layer. Match world transforms when switching the garment to the hand. Preserve grip ownership on the other hand. Transfer release velocity to a dropped prop, restore underlying clothing and rebind cloth collision once. Check cancellation, replay, save and skip on both sides of each event. Do not leave duplicate items, invisible body sections or a prop locked to the pole.

## Verification

Run `python3 path/to/scripts/game_scope.py init pole` and follow [the planning workflow](gameplay.md#automatic-scope). Capture both spin modes when supported. Replay mirrored routines, changing pole radii, opposite directions, transitions across the loop seam and interruption at each transfer. Compare two render rates at one simulation step. Use [motion traces](verification.md) for joint limits, support gaps, clearance, spin and release continuity.

For each uninterrupted contact use [check_pole.py](../scripts/check_pole.py) with one JSON file per marker. Transform the final deformed surface marker into shaft-local millimeters. For lock mode supply one independent reference target. For slide mode supply a target on each frame from authored choreography, never from the measured marker. Split traces at releases and check continuity separately. Choose limits from character scale and approved capture. This short example illustrates the schema only.

```json
{
  "mode": "slide", "radius_mm": 22, "start": 8, "end": 9,
  "limits_mm": {"radial": 2, "arc": 3, "height": 4},
  "frames": [
    {"frame": 8, "marker": [22, 0, 950], "target": [22, 0, 950]},
    {"frame": 9, "marker": [22, 1, 901], "target": [22, 0, 900]}
  ]
}
```

For a lock set `"mode": "lock"`, move one `target` to the top level and omit frame targets. Run `python3 path/to/scripts/check_pole.py contact.json`. Exit 0 means the submitted samples meet limits, 1 reports deviations and 2 rejects invalid data. The checker measures radial error, shortest arc error and vertical drift. Inspect motion between samples and full turns separately. A passing contact does not validate the whole routine.

## Implementation references

- [Pole-Arina](https://github.com/di-marin/pole-arina-code) supplies research on static trick phases and 2D pose analysis. Use phase labels as a review aid. Depth, forces and 3D timing require separate evidence.
- [Poledance.xyz](https://github.com/kayesokua/poledance.xyz) illustrates choreography notation and sequence planning.
- [ClimbingSystem](https://github.com/DanialKama/ClimbingSystem) and [FBIK](https://github.com/Vaei/FBIK) illustrate Unreal limb contacts and full-body effectors. Adapt targets to the curved shaft.
- [Unity procedural animation](https://github.com/anoushmistry/Procedural-Animation-in-Unity) demonstrates arm IK. For leg holds add pelvis compensation and surface constraints. In Blender preview with animated target empties and keyed constraint weights, then verify exported poses in the engine.
