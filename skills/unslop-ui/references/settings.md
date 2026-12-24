# Options that work from title and pause

For a full game, provide Settings before play and during play. Use the same profile service in both. Preserve the current game state, route inputs to the menu and restore focus and pointer capture on return. In shared sessions clarify when the world continues. Match the game’s visual identity and show the selected category, focused row, current value, default and short consequence. Support keyboard, pointer and controller navigation, scrolling, back and clear focus at large text sizes.

## Build from capabilities

Inventory the actual renderer, mixer, input actions, languages, platform and accessibility hooks. For every exposed row define stable ID, type, units, valid values, default, scope (device or player), preview, apply, readback, undo, save and restart needs. Hide irrelevant features or explain unavailability. Never ship a working-looking slider that changes only its label.

| Page | Controls to consider when supported | Verify |
| --- | --- | --- |
| Display | Monitor, window mode, supported resolution and refresh pairs, aspect, render scale, frame cap, VSync, HDR calibration, brightness and safe area | Hot unplug a display, change mode, cancel and relaunch |
| Graphics | Auto, Low through Ultra, Custom, textures, shadows, view distance, foliage, effects, reflections, water, lighting, anti-aliasing, upscaling, sharpening, blur, grain and depth of field | Compare the same route, frame times and memory. Editing one preset field selects Custom. Preserve overrides across unrelated changes. |
| Sound | Master, effects, dialogue, music, ambience, UI and voice where present, output device, dynamic range, mute on focus loss, voice input and push-to-talk | Isolate each mixer bus, check silence at zero, preview without sudden jumps and recover from device loss |
| Controls | Bindings by device, secondary binds, mouse and aim sensitivity, invert axes, stick dead zones, vibration, toggle or hold for crouch, sprint and aim | Resolve conflicts, reserve a way back, test reconnect and refresh all prompts |
| Gameplay and access | FOV, camera shake and bob, reduced motion and flashes, HUD scale, reticle, color-independent cues, contrast, difficulty, assists, blood level, text and voice languages | Test combined settings, small screens and a full restart. Respect host-owned rules. |

## Apply safely

1. Load validated versioned preferences. Migrate known keys, clamp invalid values and recover unavailable devices. Keep last known working display settings.
2. Edit a draft. Preview reversible changes against an original snapshot. Back offers apply or discard when needed. Reset a category or all with a clear scope. Undo previews on cancellation.
3. For risky display changes, use a visible confirmation countdown on an unpaused clock. Revert on timeout, failed apply or abandoned confirmation. Recover from interrupted startup. Only persist confirmed, read-back values. Distinguish changes waiting for restart.
4. Save atomically where possible. On write failure keep the previous valid profile and report unsaved changes. Test first boot, corrupt data, profile switch, rejected mode, restart and repeated menu opens. Lower visual quality must preserve collisions, damage and detection rules.

## Subtitles and sound captions

Offer spoken subtitles and meaningful non-speech captions separately when relevant. Use localized cue IDs, start and end times, speaker identity when known and optional direction where fair. Offer size, contrast, background opacity, safe position and speaker labels. Do not reveal hidden enemies through captions. Preserve information available to hearing players.

Drive cues from the dialogue or event clock even when volume is zero. Handle overlaps, fast-forward, pause, skip, interruption and language changes without stale lines. Reserve space for objectives and prompts. Test a long translation, multiline speaker exchange, silent playback, overlapping footsteps and a ringing phone. Pair with [facial timing](performance.md).
