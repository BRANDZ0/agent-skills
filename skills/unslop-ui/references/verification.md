# Verify the moving result

For implemented features add reproducible tests in the project's existing runner. Record revision, scene, seed, device, input sequence, simulation step, camera, loadout and expected outcome. Use actual runtime events and evaluated poses. Test normal use, limits, interruption, failure, recovery, save/load and repeated use. Include all requested actions in [coverage](gameplay.md), adding custom actions for project-specific interactions. Never count an unavailable test as passed.

## Catch defects between poses

1. Run the whole clip including loops, transitions and detail changes. Capture gameplay and inspection cameras. For a human include face, palm, side, back and full body. Check every relevant frame with measurements, then review motion at speed, contact sheets and flagged frames with neighboring frames. Inspect the imported game mesh as well as the source.
2. Read evaluated transforms after animation, physics and IK. Reject nonfinite values. Compare bone lengths with the calibrated rest rig excluding intentional stretch. Measure joint angles against rig limits, angular speed with shortest rotation and elapsed time, skin stretch on selected edges, triangle collapse, garment penetration and nail attachment. Check actual deformed vertices where bone positions could mask a broken mesh.
3. During a foot plant compare the same contact point to its initial support-local anchor. During a grip compare a palm marker against its expected prop-local target with the authored offset. Check fingertips independently. Measure eyelid gaps on blinks and lip separation during intended closures. Split the trace at intentional releases or switches. Check transition continuity separately. Record units in names.
4. Export one JSON trace per interval. Derive limits from approved motion, scale and target camera before testing. Keep expected frame range from the test plan. The following numbers only illustrate the format.

```json
{
  "start": 42, "end": 43,
  "limits": {"palm_error_mm": [0, 4], "foot_slip_mm": [0, 6]},
  "frames": [
    {"frame": 42, "palm_error_mm": 1, "foot_slip_mm": 0},
    {"frame": 43, "palm_error_mm": 2, "foot_slip_mm": 3}
  ]
}
```

Run `python3 path/to/check_trace.py trace.json` using [check_trace.py](../scripts/check_trace.py) beside [check_actions.py](../scripts/check_actions.py). Exit 0 means supplied measurements were in range, 1 reports violations, 2 means malformed or incomplete input. The script does not capture frames, detect anatomy from pixels or determine its own limits. Save the trace, output and matching video with the action record. Fix the first bad frame and replay the entire sequence. Do not relax tolerances to hide a regression.

## Cross-system tests

| Replay | Observe |
| --- | --- |
| Walk, draw phone, talk, blink, turn, slip on ice, drop phone | No foot drift during planted intervals, no stretched fingers or teeth clipping, one release, no stuck input or stale captions |
| Storm, power loss, backup charge, restore, reload | One outage per transition, correct battery budget, unchanged switch positions and no duplicate notifications |
| Land on moving lift, shallow water and deep water at equal approach speed | Correct support-relative impact, one result, consistent health with blood on and off |
| Animal crosses snow in changing wind, foliage preset changes | Footprints match gait, credible detection source and same authoritative state across graphics presets |
| Change display mode, lose focus, timeout, restart with controller | Safe rollback, readable menus, no stuck focus or gameplay input leakage |

For relevant features compare low and high display rates at fixed simulation step, low and high quality, different supported bodies, near and far cameras and server versus client. Repeat spawn, interaction and unload cycles. Inspect frame-time spikes, memory growth, duplicate events and orphaned constraints. Report untested combinations explicitly.

## Equipment and world regressions

Select only relevant groups from the action checker and use extra for individual variants. Capture baseline, interrupted action, completed action and reload with stable object IDs. For numeric traces log per-frame residuals against expected values, including explicit zero bounds for discrete invariants. Verify event order with the project test runner.

| Replay | Failure to catch |
| --- | --- |
| Swap during reload, replay the same event and pick up the dropped item | Duplicated resource, detached hand or a late callback firing on the new item |
| Install turbo, change ECU map, lift throttle, restore stock and reload | Stacked modifier, gauge ahead of simulation, mismatched payment or changed stock output |
| Dig at a terrain seam and tip a partial load | Soil imbalance, stale collision or floating wildlife |
| Aim a flashlight through a dirty window, break it and extinguish a nearby campfire | Invisible barrier, duplicated shards, stale light or lost grime on the surviving frame |
| Track a reptile across a shaded rock into a newly dug hollow | Tail penetration, missing support or an impossible route after the edit |

## Completeness review

Before approval, run the [scope check](gameplay.md#automatic-scope) on the final revision. Re-read exclusions against the actual scenes and controls. Look for implied dependencies missing from the prompt, untested variants and silent placeholders. Trace each applicable guide to working output and inspect evidence from the target camera. Reopen the plan if a discovered action, item state or failure path is absent. Distinguish measured passes, failed checks, unverified work and intentionally excluded features.

## Capture the combined action

For a game with these systems, record an uninterrupted approach, stow, enter, steer, speak, brake, exit and re-equip sequence. Give each hand one target owner per phase. Log the transition event and the evaluated pose on both sides. Compare a normal run with a cancelled entry, a blocked exit and an interrupted line. Keep narrower requests to their relevant intervals.

- Sample the same frame after final constraints. In Unreal use evaluated socket transforms after the skeletal mesh finishes updating. In Unity sample after the rig and animation jobs. In Blender use the evaluated armature at the corresponding frame. Convert to consistent units before comparison.
- For a moving anchor transform the palm marker into socket space each frame and measure distance from its calibrated grip offset. Apply the same method to planted feet on moving supports and lower teeth relative to the jaw. Include angular error separately when rotation matters.
- Use the existing trace format above for stable intervals. For releases compare pose and velocity across the boundary instead of counting free motion as drift. Pair trace failures with the frame, camera and active state. A clean trace cannot prove finger placement or visual quality.

## Held object replay

Use [check_grip.py](../scripts/check_grip.py) for one rigid hold between completed attachment and release. Capture the evaluated palm socket and the prop's actual grip socket in the same world space and same frame after all constraints. Align their authoring axes first. Export independent transforms from the character and prop. A socket reconstructed from the other socket would hide drift. For compliant grips allow the approved deflection. Use separate intervals for handoffs. Inspect finger pads, pose continuity and release speed outside this check.

Run `python3 path/to/scripts/check_grip.py grip.json`. Each pose is [x,y,z] in meters followed by quaternion [x,y,z,w]. The example uses a translation and rotation. Set limits from your rig and camera before testing.

```json
{"start":20,"end":21,"max_mm":3,"max_deg":2,"frames":[
  {"frame":20,"palm":[0,1,0,0,0,0,1],"grip":[0,1,0,0,0,0,1]},
  {"frame":21,"palm":[0.1,1,0,0,0.6,0,0.8],"grip":[0.101,1,0,0,0.6,0,0.8]}
]}
```

Exit 0 means the provided socket errors met the bounds, 1 reports drift and 2 rejects malformed or incomplete data. Check that the actor actually moved during a walking test. Stationary captures alone cannot establish follow behavior.

## Inspect animated limbs

For Blender clips use [inspect_limbs.py](../scripts/inspect_limbs.py) on a trusted working copy with the intended action or NLA sequence active. It does not save changes. Run once per action, mesh and fixed-topology detail level. Prepare the configuration yourself using real rig names and an approved reference. The example shows the schema only. Expand the bone map to every affected deform chain on both sides, including finger segments, wrists, forearms, legs, ankles and toes. Never use example thresholds as universal anatomy limits.

```json
{
  "rig":"Armature","mesh":"Body","reference":0,"start":1,"end":60,
  "area_ratio":[0.25,3],
  "signed_deg":{"hand.L":{"Y":[-25,35]},"shin.R":{"X":[-5,140]}},
  "bones":{"hand.L":[75,800,0.03],"index_01.L":[95,900,0.03],"shin.R":[145,950,0.03]}
}
```

Run `blender -b character.blend --python-exit-code 2 -P path/to/scripts/inspect_limbs.py -- limits.json`. Each bone entry specifies the maximum angular distance from its parent-relative rest orientation in degrees, maximum degrees per second between samples, and maximum fractional length change from bind. Use the actual scene frame rate. The area bounds compare each evaluated triangle with the same vertex triplet on an approved reference frame. Use a stable mesh with nondegenerate faces. Split topology changes into separate checks and review the switch independently.

Inspect the log for a completed frame count. Nonzero exit, missing measurements, invalid data or an unexecuted check prevent sign-off. The script samples every integer frame and lists the first 30 violations. For snaps between samples increase sampling density in a retimed copy that preserves duration. Test explicit loop transitions, both directions of blend and cancellation during contact.

A scalar rotation magnitude cannot detect an equal-angle bend in the wrong direction. For a moving limb with calibrated axes include the optional signed_deg map. The inspector measures principal swing-twist projections around each selected bind-local axis after removing parent rotation, in degrees from −180 inclusive to 180 exclusive. These are separate projections, not Euler angles. Calibrate a neutral pose, positive bend and reverse bend on each side independently. A perpendicular half-turn makes that projection undefined and stops inspection. Avoid ranges crossing the wrap boundary. For multi-turn motion unwrap sampled angles separately. Unlisted axes receive no directional checks. Export signed flexion and twist in the calibrated local axes, bend-plane deviation while flexed, nonadjacent finger overlap and mesh penetration through [check_trace.py](../scripts/check_trace.py). Compare against the rig's approved ranges. Inspect a normal or tangent-frame overlay for folded or inverted triangles with unchanged area. Compare the deformed mesh after runtime compression, including any reduced bone set. For Unity or Unreal sample the equivalent post-constraint transforms and skinned geometry in the target engine. A clean Blender result does not certify a different runtime rig.

Review uncropped front, side, palm, back-of-hand and full-body clips at speed and around each flagged frame. Use [the repair sequence](characters.md#repair-from-the-first-bad-frame). Record action, side, bone or vertex IDs, frame, detail level and before/after evidence. Leave unsupported tests pending.
