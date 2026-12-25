# Grounded motion and physical reactions

## Movement set

Prepare idle and weight shifts, start, walk, run, brake, pivot, reverse, strafe, crouch down, low movement and rise. Include jumps, landing, prone, crawl, vault and climbing where supported. Cover entry, loop, exit and interrupted transitions. Synchronize stride phase to travel speed. Select root motion or controller displacement per state and avoid applying both.

Plant the foot in support-local space until toe-off. Adjust pelvis and leg reach to stairs and slopes. Release a lock when contact breaks. Test uneven ground, moving platforms, ledges, sudden reversal and landing under load. Coordinate crouch capsule, pelvis, eyes and gear clearance. Keep the base grounded and sweep standing space before rising. Stay low if blocked.

## Animation ownership

Inventory clip entry and exit support, direction, root displacement, duration, hand occupancy and event markers. Author missing anticipation, action, follow-through and interrupted variants. Match contacts and velocity at transitions. For motion matching score predicted trajectory, current pose and joint velocities after filtering impossible stances and occupied-hand conflicts. Keep a transition cost to avoid rapid clip switching. A small clip set can use phase-synced blend trees and explicit start, turn and stop clips.

1. Read intent, ground-relative velocity, predicted path, current foot phase and committed actions. Give root displacement to the controller or clip for each interval. Reconcile intended travel with the swept movement actually accepted.
2. Sample the base pose. Blend upper-body actions with a spine mask that preserves supporting hips. Apply additive look, recoil and breath once. Resolve pelvis, feet, hands and props in dependency order. Do not read last frame's prop as the driver of its own hand.
3. Emit gameplay markers only for the accepted action instance. Handle skipped frames by visiting every marker crossed since the previous tick. On interruption cancel unused markers and carry forward pose velocity while blending. Run cosmetic simulations after contacts. Restore ownership on cancellation, ragdoll, respawn and detail changes.
4. In Unreal inspect montage slots, sync markers, root motion and final Control Rig transforms. In Unity inspect layer masks, Animator root handling and rig constraint order. Compare Blender source, baked clip and compressed runtime curves for wrist flips, missing keys and foot drift. Retest on short and tall rigs at low and high render rates.

## Sprint and track running

Choose standing or block start, drive, rise, top speed, bend, finish and run-out clips for an actual race. For gameplay use supported phases and include sudden turns, load changes and interrupted acceleration. Blend forward lean from acceleration and posture. Transition from short forceful contacts to upright travel. Coordinate [arm swing](characters.md#hands-in-motion) with the opposite leg. Keep elbows active and hands relaxed. Vary cadence and step length before resorting to large playback speed changes.

Measure planar speed from displacement relative to the supporting surface divided by elapsed simulation time. Use the contact point velocity on rotating platforms. Compare meters per second against step frequency times mean step length over the same steady interval. A full left-to-left stride contains two steps. Track contact and flight intervals separately. Avoid forcing both feet to stay on the ground during running.

For a track sample the runner's own lane by distance along the curve. Predict tangent and curvature ahead, steer smoothly and use inward lean appropriate to speed and turn radius. Reduce pace for tight corners. Time splits from actual line crossings with interpolation between ticks. Keep the runner moving beyond the finish. Use a braking distance estimate of speed squared divided by twice the available positive deceleration, then adapt to traction, stamina and constraints.

Replay standing start, straight sprint, bend, blocked path, shoulder bump, finish and recovery. Record actual speed, cadence, split time, lateral lane error and planted foot drift. Exclude teleports and correction frames from velocity estimates and flag them separately. Compare across simulation steps and render rates.

Study [OpenSports Sprint Core](https://github.com/jimmyxu-code/opensports-sprint-core) for stance and flight timing, [Motion Matching](https://github.com/orangeduck/Motion-Matching) for matching and transitions and [Unity MotionMatching](https://github.com/JLPM22/MotionMatching) for engine integration.

## Example impact response

Consume the project’s resolved impact event. Read its unique ID, time, hit point, direction, strength, affected bone, support and current action. Respect shielding and damage decisions already made by gameplay. If only a blast origin is supplied, derive the outward direction from origin to body with a safe fallback at zero distance. Transform to the character’s facing for pose selection. Tune thresholds against the rig’s mass and recorded examples.

| Situation | Prepare | Runtime response |
| --- | --- | --- |
| Warning with time to react | Duck, tuck chin, shield head, bend trunk, low hold | Check space and occupied hands. Blend from current stance. No anticipation before a surprise hit. |
| Light hit | Directional flinch, recoil and settle | Layer on affected region while preserving planted feet and valid grips. |
| Balance lost | Brace, backstep, side step, knee drop | Shift weight toward a reachable support. Fall if a step is blocked or insufficient. |
| Heavy hit | Forward, backward and side falls, protective arms, physical bodies and limits | Release incompatible targets. Transfer pose and velocity, then apply the resolved impulse once at contact if not already applied. |
| Settled | Face-up and face-down recovery, roll, kneel and rise | Check gameplay permission, support, headroom and swept capsule. Align to pelvis, blend to the matching clip, then restore control. |

For a frontal blast test backward displacement and a back landing. For a rear hit test a forward catch. Never force the same fall regardless of obstacles or impulse. Use constrained seated reactions while belted. For airborne characters retain momentum and defer foot locks. For unsupported ragdolls use collision-aware directional clips.

## State ownership

On takeover cancel conflicting root motion, unlock feet, resolve held gear and switch collision authority without a frame of double movement. Avoid self-collision explosions between adjacent bodies. Suppress duplicate event IDs, handle a second distinct hit during recovery and prevent dead or incapacitated actors from standing automatically. In multiplayer let the authoritative simulation resolve outcomes and item drops. Reconcile proxies without replaying impulses.

Replay each severity from four sides while standing, crouched and carrying. Include a wall, stairs, low ceiling and interrupted recovery. Compare fixed-step traces at different display rates. Check for tunneling, jitter, sliding, stuck inputs, repeated drops and teleports.

## Feet, running and jumping

Test heel strike, foot roll, toe-off, swing and recovery on each side where appropriate to gait. During a sprint include flight intervals without false ground locks. Match contact timing to actual travel speed. Verify shoe soles against stairs, slopes and moving supports.

Prepare anticipation, push-off, airborne rise, apex, descent, landing compression and recovery. Drive airborne state from the controller’s actual support and velocity. Release foot IK at takeoff. Blend toward reachable support on descent and plant only at contact. Test a low ceiling, ledge fall without a jump, uneven landing, sprint jump, interrupted jump and a moving platform. Route landing severity through [damage](damage.md) once.

## Ragdoll setup and recovery

For articulated characters with physical falls, fit collision bodies to pelvis, torso, head and limb segments on the final scaled skeleton. Use simple shapes, align joint frames to anatomical pivots, limit swing and twist and check shoulder, elbow, hip and knee directions. Set mass distribution, damping and solver settings in the target engine. Filter adjacent overlaps while retaining world contacts. Keep fine finger and facial motion under pose control unless the project specifically simulates them.

Capture animated pose and velocities at takeover. Disable competing root motion, capsule response and limb IK before dynamic simulation controls the same body. Test an impulse during sprint, jump and crouch, glancing contact at a wall, stairs and a second hit before settling. Check for explosive separation, tunneling, stretched limbs, neck flips, clothing failure and dropped props appearing twice.

Require stable support and a settling window before selecting a face-up or face-down recovery. Sweep for capsule clearance, align root to pelvis, blend back through a matched pose and restore collision, input and camera once. Test blocked recovery and a permanently incapacitated state. Record target-engine evidence. A Blender preview or baked fall alone cannot verify runtime ragdolls.

## Connect the gait to impacts

Use stride distance and actual ground-relative speed to select a gait. On a moving support store each plant in the support frame. Adjust pelvis height for both reachable legs before solving knees and ankles. Release the heel into toe-off and clear stale anchors on jump, teleport or support loss. Blend upper-body actions above the spine while preserving root travel. Inspect turns, stops and stair descents with a carried item.

At impact cache successive evaluated bone transforms. Transfer per-body linear and angular velocities into the physics pose and apply each accepted impulse once. For active bracing sweep toward nearby support within arm reach, fade drives as contact takes over and release on loss of support. Recover from a supported orientation with a clear capsule. Verify a side fall against a wall and a slope fall with a moving platform. Measure pose discontinuity across handoff, foot slide after recovery and time until input works.

Study [ALS Refactored](https://github.com/Sixze/ALS-Refactored) for foot locks and pelvis offsets, [Bloodwake](https://github.com/BaeJongHo/Bloodwake) for directional hits, [ModArena](https://github.com/lommaj/ModArena) for bracing, [Spellrot](https://github.com/ibrews/spellrot-ue) for recovery and [Cinder Wardens animation tools](https://github.com/Legendo-1/ZSurvivalGame/tree/HEAD/SourceArt/AnimationTools) for skeleton preparation.
