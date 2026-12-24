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
