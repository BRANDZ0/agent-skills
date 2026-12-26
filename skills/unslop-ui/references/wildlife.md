# Wildlife with evidence-based behavior

Start with one species and its actual habitat. Define body size, diet, social group, activity windows, resting areas, water access, preferred cover, traversal limits and responses to people. Avoid a universal human controller in an animal mesh.

## Movement and senses

- Fit spine, shoulder blades, pelvis, limb axes, hooves or paws, neck, ears, tail, jaw and eyes to reference. Author gait-specific footfall order, stride, ground contact and head stabilization. Test grazing, drinking at a bank, turning, uphill travel, sudden flight and settling. Keep horns clear of branches and feet on slopes.
- Update sight with field of view, range, occlusion, light and movement. Use noise events with distance, surface and obstruction. For scent, move evidence with the shared wind, age and disperse it. Calm air needs a defined fallback. Remember last perceived location and confidence. Never follow an unseen player’s exact live position.
- Balance hunger, thirst, rest, group cohesion and perceived danger. Move through calm, curious, alert, fleeing, regrouping and returning with distinct thresholds. Select reachable cover, avoid obstacles, retry failed paths and expire stale threats. Preserve alternate behaviors for different species.
- At distance reduce update frequency and use coarse simulation. Preserve identity, needs, tracks and recent alerts across streaming. Cap population and path queries. Keep spawning out of obvious view and avoid duplicate animals on reload.

## Tracking loop

In a hunting game, seed a route and emit prints at real foot contacts with species, direction, timestamp and substrate. Add displaced foliage, calls, disturbed snow and optional injury signs from resolved events. Weather softens or covers older evidence. Offer non-blood clues when effects are disabled. Connect observation, identification, approach, disturbance, escape, investigation and objective completion to actual state. Award a persistent objective only once.

Replay the same seed from different wind directions, behind a solid barrier, with loud and quiet movement, in rain and in snow. Compare detection reason, alert time, path, track age and recovery. Check a blocked river crossing, herd separation, disappearance at a streaming boundary and re-entry. Visual foliage settings must not change authoritative sensing.

## Match the rig to the animal

Choose a specific species before selecting gait, senses, habitat or temperature response. Use observed behavior for that species. Preserve distinctive silhouettes, proportions, joint placement, scale or feather direction and contact points across detail levels. Avoid forcing every species into a four-legged walk or the same alert behavior.

| Body plan | Asset and behavior checks |
| --- | --- |
| Mammals | Distinguish hoof, paw and flat-foot support. Match spine flex, lead changes, ear motion, gait transitions, coat and whiskers. Check small burrowers and large herd animals at different scales. |
| Lizards and crocodilians | Fit lateral spine bend, shoulder sweep, toe spread and tail counterbalance. Test belly clearance, turning, basking and water entry where appropriate. Anchor climbing feet to the actual wall. |
| Snakes | Preserve segment spacing and bend limits along a body path. Select species-appropriate travel on sand, branches or water. Check head clearance, coiling, tail follow, ground contact and self-intersections. |
| Turtles and tortoises | Keep the shell rigid with anatomically placed limb openings. Fit neck range and retraction to species. Distinguish flipper strokes from planted walking. |
| Amphibians | Coordinate hind-leg compression, jump, forelimb landing and swimming. Model shelter and moisture preference where relevant. |
| Birds and bats | Distinguish feathers from membranes. Test launch, wing clearance, glide, banking, landing and folded rest. Match feet to perch shape. Account for flightless species. |
| Fish and aquatic mammals | Select appropriate tail plane, fins, buoyancy and turning radius. Keep fish in connected water. Give air breathers a reachable surfacing route. |
| Insects, arachnids and crustaceans | Match segment and limb count, alternating support groups, antennae or claws and surface orientation. Check wall transitions and leg reach. |
| Soft-bodied animals | Use appropriate contraction, adhesion or jet motion. Preserve volume and tentacle attachment during turns. |

For temperature-dependent behavior sample local warmth, shade, time and available refuge. Use species-specific activity bands, gradual transitions and fallback shelter. For groups combine separation, alignment and destination with obstacle avoidance. Test a shaded rock after sunset, a blocked perch, drying pond, steep bank and newly dug hole. Review appropriate cases at full speed and frame by frame.

## Animal acting

For every visible animal establish species, individual temperament, immediate goal, perceived evidence, posture and available movement. Use reference footage appropriate to that species and rig before assigning facial signals. Keep uncertain interpretations provisional. Read the whole posture in context. A single ear or tail position cannot establish intent.

1. **Rest and attention.** Maintain breathing, load on actual supports and quiet intervals. Orient the available sensing structures toward a perceived stimulus. Let the eyes, ears, head and body respond in an order consistent with that animal. Do not rotate an owl, snake, horse and dog through one human look-at rig.
2. **Expression.** Author compatible eyelids, gaze, muzzle, jaw, nostrils, mobile ears, neck, feathers or tail only where the anatomy supports them. For example, a dog can interrupt sniffing and turn an ear before shifting weight. A bird can pause, tilt and reorient its body. Use a reptile's orientation and posture where facial motion is limited. Match vocalization to jaw and chest without human speech shapes.
3. **Decisions.** Track confidence, alertness, current action, distance to cover, social roles and escape paths. Use different entry and exit thresholds and a minimum dwell for nonurgent changes. Give an individual a consistent response bias. Break for credible emergencies. Vary herd delays and keep followers from piling onto one point.
4. **Encounters.** Select investigation, warning, avoidance, defense or pursuit according to the game and species. Never make universal aggression the default. For a supported charge, bite, swat, kick or pounce author orientation, anticipation, committed travel, actual contact, miss, braking and recovery. Keep feet, jaw, body and tail clear of terrain. Test the target moving away and a barrier closing. Sweep the correct body part during the authored window. Apply one result per intended contact. A miss needs follow-through without a hit reaction.
5. **Aftermath.** Reassess the last perceived location, escape options, fatigue and group. Stop pursuit when conditions expire. Restore the interrupted behavior only when still appropriate. Keep persistent conditions through offscreen simulation. Avoid replaying an old threat animation on visibility change.

Review front, side and distant silhouettes with sound muted. Replay blocked pursuit, return to rest, crowd separation, startled flight on uneven ground and a lost target. Use [contact verification](verification.md) with species-specific joint limits. For noncombat animals explicitly exclude attack-only actions.

Study [LimboAI](https://github.com/limbonaut/limboai) and [Beehave](https://github.com/bitbrain/beehave) for behavior selection, [AI4Animation](https://github.com/sebastianstarke/AI4Animation) for quadruped movement research and [Unity animation jobs](https://github.com/Unity-Technologies/animation-jobs-samples) for quadruped look-at examples. Check license terms before using any assets or data.
