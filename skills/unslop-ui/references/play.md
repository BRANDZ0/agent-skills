# Game interfaces and feel

For game lettering use [typography](typography.md) to choose and test type by role, language, distance and scene.

For menu layouts, backpack interactions, quick access and icon families use [game menus and inventory](inventory.md).

## Design from the decision window

List what the player must know now, what can wait until the next safe moment, and what belongs in a menu. Name the input device, viewing distance, most cluttered background, and region the player must see. Freeze gameplay at peak pressure. An unfamiliar viewer should be able to identify the imminent threat and available response.

- Keep persistent information stable. Bind contextual prompts to actual actions and current input mappings. Reserve protected space around aim, hazards, and upcoming turns. Move decorative fiction behind the decision.
- Use diegetic displays when camera distance and lighting make them reliable. Provide a readable alternative when a wrist display, cockpit gauge, or world marker can leave view. Pair urgent colors with shape, text, audio, or rhythm. Ensure a silent path works.
- For menus, map entry focus, directional neighbors, back, confirmation, cancellation, and return focus. Test a removed inventory item, disconnected controller, device switch, and interrupted transition. Enforce gameplay input ownership while menus are active.
- Test safe areas, couch distance, narrow and ultrawide screens, remapping, enlarged type, long translations, captions, color vision differences, reduced motion, and flashing effects. Preserve text clarity through upscaling and post-processing.

## Tune one interaction at a time

| Player report | Experiment | Guardrail |
| --- | --- | --- |
| Jump sometimes disappears | Record press, grounded state, and takeoff. Compare jump buffering before landing against coyote time after departure | Consume each press once. Check low and high frame rates |
| Attacks feel weightless | Align anticipation, hit frame, contact sound, recoil, and recovery. Toggle hitstop separately | Preserve damage timing and animation cancel windows |
| Steering feels late | Trace input sampling, dead zone, response curve, simulation, camera damping, and presentation | Compare input-to-photon latency. Avoid masking a slow simulation with shake |
| Enemies blend together | Differentiate silhouette, windup direction, timing, and audio by threat | Test in shadow, at range, and with audio muted |
| Network UI lies about rewards | Separate predicted feedback from server-confirmed results | Simulate jitter, duplicates, late rejection, and reconnect. Never grant twice |

Test changes to mechanics only within scope. Preserve authoritative state and fixed-step simulation. Check controller vibration and camera motion independently. Offer reduced effects and interrupt long transitions safely.

## Worked example: coast to night city

At sunset, route markings read against a bright horizon. At night, commercial signs compete with the turn cue. Use a consistent asymmetric cut in the route marker and matching roadside objects across both districts. Keep the driving line clear. Teach the cue on an easy bend before a fork.

Prefetch the next district before the tunnel. Stage an atomic transition when collision, route, audio, and lighting are ready. Keep the prior road available if streaming stalls. Test reversing, respawning, pausing, and crossing twice. Compare steering, checkpoint order, exposure recovery, frame spikes, and memory before and after each lap. Never hide a broken transition behind a forced camera cut.

For full games, title screens, pause menus and localization use [settings and captions](settings.md). Verify preferences against runtime readback and test menu return during active play.
