# NPC routes, movement and lifecycle

## Intent to arrival

Start with the reason to move. Choose a reachable place from which the next action is possible. For a conversation reserve a spot facing the listener with personal space. For a handoff check arm reach, hand occupancy, height, line of sight and room for the bag. Never path to an occupied character center, the wrong side of a counter or a point on another floor.

1. **Represent the body.** Use a navigation mesh, grid or authored graph matching the level. Account for radius, height, slope, step height, clearance and carried load. Mark stairs, doors, lifts, jumps, ladders and moving platforms with their real entry, cost, capability and exit conditions. A valid point near the target may still be disconnected.
2. **Find a legal route.** Plan around furniture, fences, vehicles, restricted areas, drops and closed passages. Price terrain, exposure or crowding according to role. Validate the endpoint and distinguish a partial path from success. Shorten the route only when a swept body and carried prop can traverse the shortcut with floor support. Check corners on both sides. A clear straight walkway can be walked straight. Avoid random zigzags.
3. **Handle changing conditions.** Use local steering for moving neighbors and transient obstacles. Replan around persistent blockages and changed links. Invalidate stale asynchronous results when the goal, agent or navigation revision changes. Predict crossings, keep a stable passing side and let a lower-priority actor yield. Use reservations and a fair queue for narrow doors or seats. Release the slot on timeout, reroute, interruption or death. A player may not cooperate with reciprocal steering.
4. **Turn intent into motion.** Look ahead within the safe corridor according to speed. Ease speed before sharp turns, crowds and arrival. Limit acceleration and turn rate. Anticipate a turn with gaze, then chest and hips. Use explicit pivots for reversals and side steps for tight passes. Vary pace and attention by purpose, fatigue and load. Blend [walking](movement.md#walking-review) from accepted ground-relative movement. On a moving platform subtract the support motion once. Let one system own displacement. Do not drive the transform independently from animation and navigation.
5. **Resolve collisions.** Sweep the capsule and significant carried geometry, slide along valid surfaces, retest support and clamp to reachable space. A head-height ray alone misses low obstacles. Slow or turn a wide load through a door. If it cannot fit, choose a wider route or a supported stow action. Do not push immovable props, walk through players or step into water without the corresponding traversal state.
6. **Detect stalls.** Monitor remaining corridor distance and accepted progress over a time window. Exclude intended waits, dialogue and traversal clips. On loss of progress stop the walking loop, check the obstruction, try a reachable passing point, then replan with bounded backoff. After a bounded number of attempts choose a reachable alternative or report the blocked task. Avoid perpetual retries, repeated bumping, snapping through geometry and completing interactions remotely.
7. **Arrive.** Slow into a reachable stopping zone, plant feet, settle the load, turn toward the actual target and revalidate the interaction. Use different thresholds for entering and leaving the zone. When the target moves far enough, cancel the stale reach and reacquire. Transition to [listening or acting](acting.md) instead of staring straight ahead.

For crowds vary stable traits, avoid synchronized waits and permit individuals to stop for a reason. Schedule replans across frames. Keep important contacts and reservations valid through simulation detail changes, streaming, save/load and network corrections.

## Death and interruption

Use the project's existing rules. Distinguish stagger, downed, unconscious, recoverable ragdoll, dead and despawned. Do not silently add death to a nonlethal game.

- Resolve the terminal event once per life ID on the authority. Order simultaneous mission commits and lethal events deterministically. Invalidate old AI tasks, queued actions, callbacks, path requests, attacks, dialogue, use prompts and IK targets. Release reservations and notify dependents. A delayed animation marker must not complete a gift or restart walking after death.
- Start from the current posture and velocity. Select an authored collapse, a physical fall or their blend for support, contacts and surrounding space. Test standing, running, seated, stairs, water and moving vehicles. Handle a held rail or vehicle restraint with explicit constraints. Preserve existing momentum, avoid a second impulse and transfer collision ownership once. See [ragdoll setup](movement.md#ragdoll-setup-and-recovery).
- Manage face, gaze, breath, speech, clothing, audio and gear along the transition. Stop living idle loops. Keep supported passive cloth and environmental motion. Prevent a stand-up blend or active gait on terminal states. Check wall penetration, twisted joints, jitter and motion after settling. Apply the game's body persistence, collision and cleanup policy.
- Resolve each attached item according to [ownership](objects.md#mission-handoff). A dropped prop starts at its current transform with release velocity. Inventory that stays on a body must not also spawn as loose loot. Keep essential mission progress recoverable through the game's designated fallback. Do not issue a duplicate reward.
- On respawn use a new life ID, valid spawn space and clean controller, collision, camera and animation state. Ignore callbacks from the old life. Verify a second death, remote clients and loading a save made during the transition.

## Regression route

Run the same path before and after fixes. Include a clear baseline, L-shaped wall, thin fence with a gate, offset door, moving cart, two people at a pinch point, an unreachable goal and a target that moves during approach. Test a held box, a full bag and death while waiting, walking and offering an item. Capture path, projected destination, proposed versus accepted velocity, collision contacts, queue state and animation. Check at several frame rates and under simulated latency. Use [trace checks](verification.md) for corridor deviation, penetration, foot drift, unexpected stalls and stale actions. Tune tolerances to the project. Report unavailable runtime checks.

For one bounded interaction route run `python3 scripts/check_route.py route.json`. Export stall_s and progress_m as positive project thresholds and samples as an ordered array. Each sample needs increasing time in seconds and a state. Include two booleans, walking for an active gait loop and penetrating for a swept body or prop violating a solid blocker. Use move with remaining_m measured along the current route. Emit wait for deliberate pauses or replan when the corridor changes. End once with blocked, dead or arrive. Arrival requires within_reach and clear both true. Example:

```json
{"stall_s":2,"progress_m":0.1,"samples":[
  {"time":0,"state":"move","walking":true,"penetrating":false,"remaining_m":1},
  {"time":1,"state":"arrive","walking":false,"penetrating":false,"within_reach":true,"clear":true}
]}
```

Use actual engine queries and enough samples to capture turns and blockage. The checker reports observed stalls and inconsistent results. It cannot reconstruct missing geometry or verify an unrecorded detour. Inspect waits and repeated replans separately. Exit codes are 0 for clean observations, 1 for issues and 2 for invalid input.

Implementation references include [Recast and Detour](https://github.com/recastnavigation/recastnavigation) for route planning and crowds, [RVO2](https://github.com/snape/RVO2) for reciprocal avoidance, [Yuka](https://github.com/Mugen87/yuka) and [gdx-ai](https://github.com/libgdx/gdx-ai) for steering, [Active Ragdolls](https://github.com/sergioabreu-g/active-ragdolls) and [Jolt](https://github.com/jrouwe/JoltPhysics) for physical motion. Use the existing engine's compatible systems first.
