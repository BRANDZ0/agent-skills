# Light comes from a source

Block the scene with neutral materials. Choose a reference exposure and compare a gray surface, skin, dark cloth and bright metal under the same camera. Establish sky and key light before filling shadows. Check readability without bloom, fog or grading. Every important light needs a plausible source, position, color, range, occlusion rule and off state.

## Connect light to state

- **Sun and moon:** drive direction, sky color, ambient contribution, cloud attenuation and shadows from the [world clock](world.md). Keep reflections and probes consistent indoors and outdoors. Check sunrise, overhead sun, dusk, midnight and fast travel. Avoid duplicate baked and dynamic sunlight. Test roof leaks, shadow acne, detached feet and horizon popping.
- **Flashlights and headlamps:** attach a cone to the actual lens or a calibrated mount. Shape the bright center, spill and falloff. Align the hand pose, beam and shadow from both camera views. Check the nearest wall, camera clipping, a moving door and glass. Drive output, dimming, indicator and shutdown from [battery state](devices.md). Switching, stowing, changing cells and dropping must leave one light on the correct object.
- **Campfires, torches and embers:** use a shared fuel and burn state for ignition, flame, coals, smoke, warmth and extinction. Anchor light within the flame volume, vary intensity smoothly and use wind for smoke and sparks. Shelter modifies rain exposure. Keep warmth, remaining heat and visible flame separate. Test fuel exhaustion, refueling, immersion and reload while smoldering.
- **Vehicles and buildings:** bind beams, brake lights, signals, reverse lamps, cabin switches, emergency lights and street lights to actual controls and delivered power. Test both the visible emitter and the surfaces it lights. Keep the beam out of the passenger's face unless geometry warrants it.

## Verify

Walk from noon into a dark shed, switch on a flashlight, look through a dirty pane, step outside at dusk and approach a fire. Capture identical checkpoints at fixed exposure for comparison and again with player exposure enabled. Check adaptation speed, readable silhouettes, translucent shadows and light leaking through thin walls. Inspect reduced flashes and low settings.

Budget overlapping shadow casters, reflection updates, particles and fog by screen coverage and measured frame cost. Fade transitions smoothly. If stealth uses illumination, query a stable gameplay model with occlusion. Cosmetic shadow quality and local brightness settings must not change detection.

## Laser behavior

Identify the design first. A sight shows aim, a tripwire reports crossings, a puzzle powers a receiver, a continuous fictional beam applies time-based effects and a traveling bolt has finite speed. Keep those rules separate.

1. Sample the final animated emitter socket and direction after aim and recoil. For camera targeting find the intended point, then test the actual emitter-to-point path. A near wall wins. Use a scene query with explicit filters, valid source ownership and a maximum range. Sweep fast moving blockers when a single sample could miss them.
2. Build one ordered segment list per simulation step. End each segment at the nearest valid surface or remaining range. Use material rules for absorption, transmission or reflection. For unit direction d and unit normal n, reflected direction is d − 2(d · n)n. Offset the next origin slightly along the outgoing side to avoid self-hits. Decrease remaining range and energy, cap bounces and stop on degenerate segments. Test mutually facing mirrors. Use refraction only where the game models it.
3. Use that list for receivers, impact point, decal orientation and visuals. Clear receivers no longer reached and combine multiple emitters before deciding power. Trigger one crossing event per entry. Integrate continuous effects with elapsed simulation time. Suppress duplicate predicted outcomes. On disable, remove stale dots, loops, particles and lights in the same update.
4. In clear air favor a surface dot unless the fiction calls for a visible beam. In haze use restrained scattering, depth-tested geometry and limited bloom. Keep the core thin and legible without changing hit width with distance. Avoid a row of expensive point lights. Align reflections and sparks to the actual hit surface. Test camera near plane, grazing angles, glass, animated doors, fog, fast rotation and reduced effects mode.

Study [LaserSim](https://github.com/lightningstudios126/LaserSim) for optical paths and receivers and [Raycast Laser](https://github.com/Pokeyi/VRC-Raycast-Laser) for segment rendering.

## Lighting review in motion

Name what the player should see first, then identify the source that reveals it. For an arena use overhead coverage for the mat, controlled edge separation on gloves and lower crowd contrast. Keep scoreboard digits stable and readable. For a maintenance corridor let a failed fixture change the route's value pattern while emergency markings preserve navigation. Avoid applying the same colored rim or fog everywhere.

Compare matched frames with exposure locked, auto exposure restored, effects off and the final grade. Check skin, metal, dark fabric, neutral gray, emissive signs and UI against the brightest and darkest backgrounds. Fix clipped sources, detached contact shadows, light leaking through walls, bias artifacts, shadow shimmer, probe seams and reflection mismatch at their source. Keep UI text clear of scene bloom. Sweep the camera across doorways and shadow boundaries. Check adaptation time, temporal trails and volumetric ghosting. Respect reduced flash settings, avoid uncontrolled flicker and test low presets for lost gameplay cues. Profile transparent overdraw, overlapping shadow casters and fog separately.

Study [Filament](https://github.com/google/filament) for physically based rendering and [URP Fog Volumes](https://github.com/sinnwrig/URP-Fog-Volumes) for localized scattering. Confirm pipeline compatibility before using any sample.
