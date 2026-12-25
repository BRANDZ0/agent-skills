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
