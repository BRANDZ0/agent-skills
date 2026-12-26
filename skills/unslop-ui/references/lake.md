# Lakes, swimming and watercraft

Use lake for bodies of water, swim for character transitions, watercraft for hulls, jet_ski for personal watercraft and rowboat for rowing. Add swim for playable dismounts into water. Combine with [trees](forest.md) for shore vegetation and floating sticks.

## A shared water surface

Build the basin, depth profile, bank slope, shallows, channels, submerged terrain, inflows and outlets before dressing the surface. Sample water body ID, height, normal, flow velocity, bottom depth and material at a world point and simulation time. Distinguish water volumes from bridges, voids and separate lakes at different elevations. Physics, camera, audio, navigation, shore wetness and effects must agree on the same surface. Keep fine shader ripples cosmetic.

- Match wind direction, open-water distance and shelter. Keep protected coves calmer. Use local current near inlets and outlets. Avoid making a still lake flow uniformly or repeating ocean surf around its perimeter.
- Render depth-dependent color and transmission, view-dependent reflection, submerged visibility and contact ripples. Match sky, shore and boat reflections. Check missing offscreen objects, screen-edge artifacts, water inside sealed hulls and the split view at the waterline. Mask hull interiors without hiding water beside them.
- Tie reeds, mud, rocks, wet bands and stranded debris to elevation and water history. Blend ripples from rain, oars, swimming, falling branches and wakes. Orient wave trails by travel relative to water. Spread and decay them after the source stops. Do not feed simulation disturbances back into their emitter twice.
- Submerged props use displaced volume, gravity and drag against local flow. Test floating, sinking, partial flooding, bottom contact, snagging, sleeping and reactivation. Light sticks can ride the surface, while dense or saturated assets can sit lower. Use [wildlife](wildlife.md) for depth-aware movement, avoidance and surfacing. Avoid swimming through docks or exposed banks.

## Swimming

Use foot support and depth to select dry, shallow step, wade, push-off, tread, stroke, dive, surface and exit. Use separate entry and exit thresholds to prevent state chatter. Sample mouth or nose immersion for breathing, camera immersion for view and acoustics, and torso immersion for buoyancy. Preserve their differences on a wave crest.

Transfer momentum from land, falling or vessel motion exactly once. Vary entry splash with relative velocity and displaced size. Clear grounded foot locks when floating. Blend body pitch, shoulder roll, hand catch, pull, recovery, kick and head turn with intent and stroke phase. Keep drift with the current during a pause. Use bubbles only for outgoing air. Interrupt safely under a dock or on a blocked ladder. Reacquire stable support and clearance before standing. Restore wet clothing, dripping audio and changed equipment state on exit.

## Hulls and boarding

Set scale, mass, center of mass, load positions, hull clearance and propulsion points. Sample nonoverlapping displacement across bow, stern and both sides. At each point use immersed volume times water density times gravity for upward force. Apply at the sample, preserving pitch and roll. Compute drag against local flow using point velocity including angular motion. Tune longitudinal, lateral and angular resistance separately. Model planing lift only when needed. Do not force the craft level every frame.

In a fixed step apply forces once using the engine's force convention. For impulse APIs convert by the step time. Keep rider mass in one system. Check displacement against loaded mass at rest, off-center passenger trim, drift with current, wave crossing, grounding, collision, mooring and disabled propulsion. For motorboats align thrust to the drive and vary rudder authority with flow. For paddles use free-hand grips and alternating immersed strokes without a fixed oarlock.

Validate dock height, seat availability, approach side, local wave motion and clearance. Reserve one seat, reach the handle, transfer weight and bind to the moving deck. On cancellation restore the previous controller. On exit inherit deck velocity once. Validate reboarding, blocked exits, overturn and passenger disconnect. Keep simulation authoritative. Replicate inputs or resolved motion according to the project and keep cosmetic spray local.

### Jet skis

Drive the craft from the jet's thrust line and steering angle. Model intake availability, engine response, speed-dependent drag and hull trim. Reduce powered steering as available thrust falls unless the design has steering assist. When airborne remove water thrust and buoyant support from dry samples. Preserve momentum. On reentry resume forces as contact returns and drive spray, sound and rider compression from actual impact. Use the specific craft's brake or reverse behavior.

Bind both grips to the turning bars, keep elbows flexible, feet planted and hips supported. Blend seated, standing, banking, throttle release and bracing. Prevent the camera from copying every small hull oscillation. Test accelerations, tight turns, wake crossing, beaching, rider separation, engine cutoff and remount. Leave a fading wake rather than a permanent foam stripe.

### Rowboats

Pivot each oar about its actual oarlock. Solve the handle and blade from the same shaft. Match the seat design. Keep a fixed bench fixed. On a sliding seat synchronize leg drive, torso swing and hand path. Protect wrists and handle clearance at crossover.

At catch immerse the blade, then build resistance during drive. Apply water reaction at the immersed blade center based on blade velocity relative to water, area and blade angle. At extraction remove submerged force and release a small drip. Feather for recovery. A dry stroke provides no water propulsion. A blade left in the water can still brake. Equal strokes should track straight on calm water. One-sided or reverse strokes should turn or brake the hull. A pier strike must limit the shaft path, interrupt the stroke and preserve arm reach. Do not add a second scripted push on top of blade forces.

## Reference calculations and verification

[water_forces.py](../scripts/water_forces.py) provides small engine-independent examples for upward force, blade drag, jet thrust and torque. Inputs use meters, seconds, kilograms and normalized immersion or supply. Pass the hull push direction, not the jet exhaust direction. Apply forces at their points or use the equivalent center force and moment once. For articulated oars let constraints transmit forces. These examples do not model full hydrodynamics, collisions or an engine time step.

Replay a climb fall into water, floating stick near a jet wake, rower crossing a wake, and exit onto a sloped bank. Compare fixed time steps and low/high display rates. Inspect waterline, oar and hand anchors, hull drift, dropped frames, network corrections and sound transitions. Budget wake emitters and distant buoyancy without changing near-player contacts.

Study [Crest](https://github.com/wave-harmonic/crest), [interactive wavelets](https://github.com/seandillon92/WaterSurfaceWavelets-Unity), [Unity boat physics](https://github.com/Habrador/Unity-Boat-physics-Tutorial), [Unreal buoyancy](https://dev.epicgames.com/documentation/unreal-engine/water-buoyancy-component-in-unreal-engine), [Godot buoyancy](https://github.com/saurus/Buoyancy) and a [Unity jet ski example](https://github.com/Rokokoknik/jetSki-Game-Unity). Match the project's engine and version before adopting a technique.
