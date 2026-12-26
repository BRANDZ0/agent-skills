# Contact combat for game characters

Use the brawl profile for unarmed encounters. Start with the existing faction rules, movement controller, [hand ownership](characters.md#hands-in-motion), [impact response](movement.md) and [damage resolution](damage.md). Keep incidental pedestrian bumps, intentional game shoves and damaging attacks distinct. NPC affiliation comes from explicit game data.

## Resolve physical contact

| Action | Pose and collision | Outcome |
| --- | --- | --- |
| Crowd bump | Predict crossing paths. Use local avoidance first. For residual overlap sweep the accepted motion, separate within available space and layer a shoulder reaction. | No damage or hostility unless the game's rules explicitly require it. Avoid alternating correction impulses. |
| Shove | Reserve the necessary free hand or hands. Animate approach, weight shift, palm contact, extension and release. Sweep palm proxies during the active interval. Verify actual reach and line of contact. | Apply one bounded movement response per accepted event. A second palm is part of the same shove. If blocked by a wall play compression or a brace. If out of reach finish a miss. |
| Punch | Author windup, active arc, recoil and recovery. Sync the fist pose and supporting foot. Sweep a fist proxy between consecutive evaluated poses during the active interval, subdividing curved motion when needed. | Resolve nearest guard, blocker or eligible target in contact order. Use a miss clip on evasion. Trigger a directional reaction, optional effects and hit pause only from the accepted result. |

Give each attack instance a stable ID and each authored combo contact its own beat ID. Deduplicate by instance, beat and target. Check the whole elapsed window on a slow tick. On interrupt stop future hit windows and preserve already committed results. Avoid aligning a miss by teleporting the target. For animated contacts blend small reach corrections before the contact marker, then release the IK target. Test both mirrored sides and a hand carrying an object.

For physical targets apply the game impulse once at the accepted contact. For kinematic targets send one bounded response through the movement controller and check available travel. Avoid adding root knockback and physics displacement twice. Select a recovery step, stagger or ragdoll according to current support, authored stability and available clearance. Restore input only after the controlling state releases it. Keep the authoritative event, animation and replay aligned.

## Coordinate groups

1. Maintain an encounter roster with team, target, intent, reserved position, action state and expiry. Filter allies, spectators, downed actors and unreachable targets. Respect the project's friendly-fire and disengagement settings. Reevaluate on meaningful changes with hysteresis to prevent constant target switching.
2. Sample approach slots around each target. Score navigability, occupancy, path cost, line of sight, swing clearance and separation. Reserve reachable slots atomically. Use local avoidance while moving. Replan if the target moves beyond tolerance. In a doorway shrink the active set instead of stacking actors.
3. Separate a position reservation from permission to attack. Allocate tunable per-target and encounter-wide budgets. Grant by readiness and waiting time, with stable tie breaks. Validate reach again before committing. Waiting actors can circle, guard, react, back away or seek a different available opponent. Vary their timing without synchronizing all attacks.
4. Release reservations on timeout, interruption, target loss, faction change, incapacitation, despawn and encounter end. Reserve and expire on the authority clock. Replicate accepted attack IDs and resolve prediction without duplicate damage. Restore normal pedestrian behavior when combat ends.

## Replay cases

- Run 1v1, 3v1 and two opposing groups with unequal counts. Include a narrow corridor, blocked exit, moving target, uninvolved passerby, dropped prop and a late join.
- Assert unique slot owners, active grants within both budgets, one result per intended hit, zero active windows after cancellation and zero stale reservations at teardown. Log time waiting and detect starvation among continuously eligible actors.
- Replay a shove against a wall, a blocked punch, a deliberate miss, two simultaneous contacts and a mid-swing frame hitch. Compare event counts and final states at two render rates. Review both the contact frame and recovery in the engine.

Study [Recast Navigation](https://github.com/recastnavigation/recastnavigation) for paths and local crowd avoidance, [Unreal AI Token System](https://github.com/Lim-Young/UnrealAITokenSystem) for attack budgets and [Akuma group combat](https://github.com/AkumaVenom/Akuma-RPG-Framework-Plugin-UE5/blob/HEAD/Docs/GROUP_COMBAT.md) for distributed positions. Compare [Unity melee demo](https://github.com/7TanZ/Melee-Combat-Game-Demo) for hit detection and [Boxing Proof of Concept](https://github.com/mounirziad/BoxingProofOfConcept) for animation staging. Evaluate project suitability and licenses before reuse.

## Mixed martial arts

Use the mma profile for an original mixed martial arts game. Define the project's round clock, division, allowed moves, score events, referee decisions, stamina, recovery and finish conditions. Keep sporting rules configurable. Use original fighters, branding and authored animations. Treat this as game choreography.

- **Distance and stance.** Track stance, facing, guard, balance, stamina, arena edge and available space. Preserve breathing and gaze while waiting. Blend feints, guarded steps, pivots and evasions with a planted base. Route each attack through startup, active, recover and interrupt states with an action ID. Test left and right stances and unequal reaches.
- **Contact.** Author both sides of punches, kicks and defensive reactions. For a kick check the support foot, pelvis turn, counterbalance, returning leg and guarded recovery. Sweep between physics samples during active windows. Resolve miss, evade, block, glancing or clean contact once per intended hit. A near miss must not trigger impact audio or score. Drive reaction, balance, stamina and feedback from the same resolved event. Avoid a full ragdoll after every touch.
- **Clinch and ground.** Reserve both actors before starting a paired clip. Validate relative transform and floor or fence clearance. Use a shared reference frame, role-specific hand targets and limited motion warping. Preserve planted supports. Branch into defended entry, break, takedown, ground control, escape or stand-up only from compatible poses. Keep hips and limbs above the mat and avoid pulling either fighter through the fence. If alignment fails choose an authored failed attempt. Never force a teleport.
- **Recovery and stoppage.** Keep a single owner for root movement and each physical body. Match velocities entering physical reaction and blend out through the correct face-up or face-down recovery. On submission signal, referee stop, disconnect or bell, resolve the game's priority rule once. Cancel pending scoring, clear constraints on both rigs and preserve safe landing motion. Restore controls only in valid states.
- **Test.** Replay an interrupted kick, blocked entry, wall contact, simultaneous hits, a bell during takedown, a ground escape and a rematch at multiple frame rates. Verify server and replay agree on contact IDs, results and score. Check fighter silhouettes from both sides, glove contact, camera collision, cloth and HUD clock under bright lighting. Keep fatigue variation readable without random joint shaking.

References include [NCP simulated boxing](https://github.com/Tencent-RoboticsX/NCP/blob/master/ncp/env/tasks/humanoid_boxing.py), [PHC recovery](https://github.com/ZhengyiLuo/PHC) and [Jolt Physics](https://github.com/jrouwe/JoltPhysics). These inform separate pieces. Verify model, motion and engine rights before reuse.

## Fighting styles

Select a style from character training, rules and the requested tone. Define stance silhouette, travel rhythm, preferred distance, allowed moves, contact regions, defensive choices, recovery, fatigue and interruption windows as data. Keep the resolution rules consistent across styles. These are animation directions for fictional performers. For a new style study an appropriate movement reference and build its own transitions.

| Style family | Distinctive animation decisions | Common defect to check |
| --- | --- | --- |
| Boxing | Guarded movement, compact torso shifts, glove returns and weight changes | Both arms snapping to a mirrored pose |
| Kickboxing and Muay Thai | Differentiate stance rhythm, leg checks, kicks, close contact and recovery according to rules | Unsupported pivot foot or sliding clinch |
| Karate and taekwondo | Distinguish angular entries, distance changes, chamber and retraction poses | Feet spinning independently of hip travel |
| Wrestling and judo | Level changes, stable grips, paired balance shifts and authored falls | Pulling a partner into range or clipping through the floor |
| Ground grappling | Distinct top and bottom roles, contact changes, escapes, release and stand-up | Extra limb ownership, trapped wrists and floating hips |
| Capoeira and acrobatic styles | Continuous rhythm, controlled weight transfers and supported hand plants | Wrist inversion or rotating through a wall |
| Fictional brawler | Character-specific hesitation, uneven recovery, environmental awareness | Identical looping attacks for every NPC |
| Mixed style | Transition through compatible feet, hand availability and range | Changing stance mid-contact with no release |

Choose a legal action based on current state and opponent cues. Respect anticipation, active and recovery windows, resource costs, misses and cancellation. Preserve distinct left and right variants. For a style switch release any incompatible contact, transfer weight and adopt the new guard before accepting the next commitment. Route paired work through [MMA](#mixed-martial-arts). Test fatigue, interruptions, boundaries, multiplayer replay and a rematch. Use [signed limb checks](verification.md#inspect-animated-limbs) on striking and supporting limbs. Check both actors after retargeting.

See [Sakuga Engine](https://github.com/NoisyChain/Sakuga-Engine) for fighting game implementation ideas and [Tencent NCP](https://github.com/Tencent-RoboticsX/NCP) for physics-driven character research. Keep style data, original clips and game-specific scoring separate.
