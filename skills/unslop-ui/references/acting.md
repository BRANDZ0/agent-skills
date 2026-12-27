# Acting and animation coverage

## Decide what to animate

For a build, inspect input bindings, action states, dialogue, camera, props, AI and gameplay events. Compare them with clips, transitions, rig layers and runtime bindings. For each visible change record trigger, purpose, actor or object, entry pose, important contact or accent, exit, interruption, owner and verification. Fill missing in-scope motion automatically. Inspect the final export. If tools or assets are missing, distinguish an authored plan from working animation.

- A player needs anticipation or immediate response, readable commitment and recovery. Include starts, stops, turns, pivots, landings, uneven surfaces and blocked actions where supported. Preserve responsive input. Do not delay every action for a windup.
- An NPC needs rest, attention, approach, interaction, interruption and return when visible. Include the listener in a conversation. An unavailable shopkeeper can glance at the closed sign. A focused guard might barely move.
- For a prop follow the whole interaction. A vending machine accepts input, confirms selection, moves a product, lets it settle and resets. A failed purchase needs distinctive feedback without dispensing. Connect hands, moving parts, sound and inventory to the same event.
- For clothing, carried gear, hair, cables and liquids decide what lags, collides and settles. Use simulation only when the variation matters. Preserve a fixed attachment and damp residual motion. Reset on teleport and seek. Do not stack baked and simulated motion on the same channel.
- For UI animate change of focus, ownership or result when it helps tracking. Avoid forced waits, scrolling text for essential labels or motion on every idle element. Support reduced motion. Preserve explicit stills, deliberate holds, static diagrams and reference poses.

For every interaction map the initiator, receiver, witnesses and environment to a shared result. Include miss, partial, blocked, interrupted, repeated and recovered states. Pick only responses the target can perceive or physically receive. Keep a held hand occupied until a release actually happens. Tie expression, posture, sound, props and input changes to the same resolved event. A repeated effect must not restart an entire reaction on every particle or frame. Follow [sprays](spray.md), [animal acting](wildlife.md#animal-acting) and [fighting styles](brawl.md#fighting-styles) when relevant.

## Give a character a reason to move

Start with the character's objective, current support, occupied limbs, energy and attention target. Block strong poses first. Check silhouette and balance before polishing fingers. Place the important action beat, then adjust spacing, acceleration, arcs, overlap and settling. Adjust stylization to the game. Preserve personality across actions.

| Situation | Motion to author | Common repair |
| --- | --- | --- |
| Waiting | Settled weight, breath through ribs and torso, relaxed fingers, gaze toward a real stimulus, occasional posture adjustment | Offset crowd phases and vary meaningful beats. Leave quiet intervals. Avoid looping fidgets or independent bone noise. |
| Listening | Track speaker, pause, react to a particular word, prepare to reply | Let the eyes redirect before a larger head or trunk turn when appropriate. Avoid constant nodding or mirrored speech. |
| Speaking | Mark thought changes in the final line. Prepare, accent, hold and withdraw a gesture. Coordinate breath, jaw, cheeks, brows and torso. | Give one meaningful phrase a clear gesture. Avoid flapping arms on every syllable. Use gaze or posture when hands are occupied. |
| Walking and talking | Preserve gait and foot locks. Layer chest and head intention, blend a free hand from swing into gesture then return on phase. | Check masks and update order if only the jaw moves. Protect grip and sightlines. Turn the body when head limits are reached. |
| Seated or braced | Anchor seat, feet or leaning hand. Shift around those supports, distributing motion across pelvis and spine. | Keep elbows and knees clear of surfaces. Release the hand before moving away. |
| Surprised, hurt or fatigued | React to the event direction, catch balance, recover breath, resume the prior task where appropriate | Preserve state after interruptions. Avoid the same recoil for every intensity. |

For instance, a cashier hears a bell, looks up, pauses the sorting hand, turns the shoulders and answers. The other hand stays on the counter. If the customer leaves early, cancel the unsaid response and resume sorting from the current reach. Do not repeat this sequence while the customer remains in range.

## Own the layers

For an actor with a visible face, check [face continuity](face.md) at the first pose, expression extremes, interruptions and return. Reuse the same approved head when the speaker, camera, clothing or clip changes.

Use [locomotion](movement.md) for root and planted feet, [facial acting](performance.md) for speech and [contact](characters.md) for hands. Start with authored movement. Add masked posture and gestures, solve support and reach in dependency order, then secondary motion. Choose a single owner per channel. Use a consistent reference pose for additive clips. Clamp attention targets, blend on target loss and avoid head snaps. Vary idle timing per actor using stable seeds and cooldowns.

Check transition interruption, layer masks, clip speed, avatar mapping, overwritten IK, compressed curves, offscreen culling, LOD changes and network smoothing. Inspect the final pose at the actual gameplay camera as well as close up. Test quiet idle for several loops, turn during speech, switch speaker mid-gesture and return after a cut. Compare silent playback with the final mix. Fix frozen channels and excess motion at the earliest broken layer.

## Detect missing or excessive motion

Run `python3 scripts/check_motion.py motion.json` from the skill folder. Export consecutive final-pose samples in one intentional beat. Use local measurements such as chest pitch in degrees, a signed arm angle or eyelid weight. Unwrap angles first. For each channel set the permitted minimum and maximum excursion (largest minus smallest value) from a matching approved performance. Optional window length is in frames. Use shorter windows only for channels expected to move throughout. Split holds, gestures and recovery into distinct checks.

```json
{
  "limits": {"chest_deg": [0.1, 3], "grip_local_cm": [0, 0.5]},
  "frames": [
    {"frame": 8, "chest_deg": 2, "grip_local_cm": 0},
    {"frame": 9, "chest_deg": 2.2, "grip_local_cm": 0.1}
  ]
}
```

These are format examples, not universal targets. Set a zero minimum for a braced or intentionally still channel. A passing range cannot establish good acting or catch every jitter. Verify contacts with [walking review](movement.md#walking-review) and inspect frame deltas and joint bounds with [motion verification](verification.md).

References include [VHProject](https://github.com/GeoffreyGorisse/VHProject) for procedural gaze and expression priorities, [StreamTalk](https://github.com/Xiangyue-Zhang/StreamTalk) for anchoring speech gestures, [trimodal gesture research](https://github.com/ai4r/Gesture-Generation-from-Trimodal-Context) for context, and [ozz-animation](https://github.com/guillaumeblanc/ozz-animation) for runtime blending. Study the techniques. Check licenses separately for code, motion data and models.
