# Spray tools and reactions

Interpret the object from context. “Mace spray” is a fictional irritant effect. A medieval mace uses melee rules. A hose, sprinkler, extinguisher, paint sprayer, perfume bottle and aerosol have different motion, sound and surface outcomes. Choose the spray profile plus spray_reaction for affected characters and spray_surface for wetness, paint or cleaning. Keep the simulation in game units.

## Animate the source

Define ready, press, onset, sustained or pulsed emission, stop, residual drops, empty and stow. Read the final nozzle socket after [grip constraints](characters.md#held-object-reach-and-twist). Animate finger pressure and wrist response with the valve. For a hose give the line slack, bend limits, obstacle contact and a reachable anchored end. Preserve the second hand's support during turns. If the line catches, slow or reposition the actor before stretching the arm. Use a rigid bottle, flexible hose or fixed sprinkler according to the object.

Separate authoritative contact from cosmetic particle counts. Query the visible path from the source each simulation step. Resolve the nearest blocker first, sweep moving contacts and reject effects behind walls. Use a short expanding plume for mist, a connected arc breaking into droplets for a stream, or clinging foam for an extinguisher. Sample wind for suspended mist, gravity for drops and surface normal for secondary splashes. Test first person, spectators and low particle settings. Suppress emission when empty, paused, holstered or interrupted. Existing droplets finish naturally.

## Resolve the receiver

Emit one event with action ID, receiver, contact region, effect family, intensity category, obstruction and simulation time. Update a sustained contact with elapsed game time. Separate initial reaction, continued response, recovery and normal control. Repeated particles must not restart the initial flinch, stack camera effects endlessly or duplicate sounds. Use the same authoritative outcome for multiplayer prediction, animation, sound and save state.

| Actual result | Acting and feedback |
| --- | --- |
| Miss or blocked | No contact reaction. A witness who notices the sound can glance or step back. Keep residue on the blocker. |
| Water on a sleeve | Local flinch, wet fabric, brief look and optional shake. Preserve an occupied grip. |
| Face splash | Time a blink, head turn and slight shoulder rise to contact. Release into a wipe only with an available hand. |
| Fictional irritant contact | Coordinate a sharp lid closure, tightened brow, turned head, interrupted line, recoil and guarded posture. Layer optional watering eyes, cough and tentative reopening through recovery. Keep balance and avoid repeating the whole performance per tick. |
| Visor or shield | Put beads or film on the actual barrier. Apply only exposure allowed by the game's coverage rule. Clear the lens effect on wiping or equipment removal. |
| Animal | Resolve through [species behavior](wildlife.md#animal-acting). Use a startled orientation, retreat or shake where appropriate. Never copy a human face wipe to a quadruped. |

Choose direction and intensity from the resolved event. Respect active restraints, seated poses and carried props. If both hands are busy, turn away or explicitly set down an item before raising a hand. Blend jaw, eyelids, gaze, breathing and body through [acting](acting.md) and [performance](performance.md). Cancel obsolete dialogue cues. Provide reduced camera motion, captions and legible feedback without forcing a flashing full-screen overlay. Restore temporary state once on recovery, respawn or scene exit.

## Resolve materials

- A hose on a house hits facing surfaces only. Deposit wetness in local surface coordinates. Darken and change roughness according to material. Run rivulets down sloped siding, collect beneath ledges and drip from edges. Keep the dry side of a closed door dry. Avoid mirrored UV leakage.
- Track removable grime separately from moisture. Water may evaporate without restoring washed dirt. Paint persists independently. Foam can cling and decay. Do not let generic splash decals change underlying game state.
- Bound mask resolution, emitter counts and decals. Keep updates local to affected surfaces. Test porous wood, sealed glass, skinned cloth and moving props. Compare reload and streaming cell transitions with the intended persistence model.

Replay press, sweep, release, empty, tool swap, covered face, repeated contact, mixed surfaces, a door closing and a receiver leaving range. Verify the first and last affected frames, hand ownership, residue and cleanup.

Implementation references include [RMC OC Spray](https://github.com/RMC-Developments/RMC-OC-SPRAY) for held input and temporary game feedback, [Car Wash](https://github.com/ayelfce/car-wash) for mesh cleaning masks and [Godot runtime painting](https://github.com/alfredbaudisch/GodotRuntimeTextureSplatMapPainting) for mapping surface hits. Adapt concepts within the project's permissions and engine.
