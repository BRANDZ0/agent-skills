# Mega briefs

Use when the user asks for a big, creative or xQc-style prompt, or when work moves to a context that lacks what you know: another agent, a swarm, a scheduled run, an image or video model. Length is earned. Each line must remove a guess the executor would otherwise make. Delete any line that would leave the output unchanged.

## Read the rough prompt

- Dictation and rants: drop retracted ideas, fix misheard words (Astrid can mean Astra, get can mean git), and keep the energy only where it signals priority.
- Shorthand: **swarm** means split independent slices across agents with one owner per file, with the lead integrating and verifying. **Cook** means implement. **Giga cook** means implement, attack the likely failures, fix them and check the result in use. **I overcooked** cancels only the part walked back.
- Find the one constraint that belongs to this project: who acts, under what pressure, on what device, with what material. Everything creative grows from it.

## Build the brief

Use only the sections that apply, in this order. Stable sections go first so repeated runs share a cached prefix.

1. **Mission**: the outcome, who it serves and why now, in two to four sentences.
2. **Ground truth**: given facts in the user's exact words, environment, tools, files, versions, and what has already been tried. Label assumptions.
3. **Direction**: the project constraint, one or two references framed as closer to X, not Y, and the feel in observable terms such as timing, density, material, sound, tone or pacing. For open creative work, ask for two structurally different approaches first, then a choice with the deciding tradeoff.
4. **Vocabulary**: domain terms that pin production patterns. Include only terms the stack supports. See [vocabulary](vocabulary.md).
5. **Scope lock**: Anchor (an existing file, asset or reference), Delta (the change plus one thing it must not become), Scope (what may change; everything else is read-only).
6. **Workstreams**: independent slices, each with owner, files, inputs, and what to return. Shared types, schemas and the final merge stay with the lead. After two failed fix loops, stop, return to the last good checkpoint, tighten the brief and restart fresh.
7. **Done**: numbered observable conditions a reviewer without context could confirm.
8. **Verify**: the checks a capable reviewer would run. Code: build, tests, exercise the path, read the diff. Visuals: render at actual size, crop and inspect details, check states. Writing: read against the brief and the facts. Research: open sources and check dates.
9. **Stop**: pause before sending, publishing, deploying, deleting, spending or exceeding scope. Keep every stop the user set.
10. **Report**: what changed, evidence, failures, and what remains unverified, in short lines.
11. **Open questions**: only real gaps, each with `When executing:` and the safe default.

## Make it creative without slop

- **Specific beats impressive.** Replace "stunning, immersive, modern" with the thing itself: "rain beading on a cracked visor, HUD glass fogging at the edges below 20% oxygen."
- **Constraint first.** One hard, project-born limit produces better ideas than a list of adjectives. Example: every UI element must be readable at 60 km/h on a phone mount.
- **Contrast pairs.** Closer to a field notebook, not a dashboard. Heavy like a vault door, not sluggish.
- **Inversion.** Ask what the obvious version is, then forbid it in one line.
- **Sensory and mechanical detail.** Name timing in milliseconds or frames, materials, light direction, sound, weight and failure states.
- **Kill list.** For the target, name the clichés the result must avoid: gradient blobs, glassmorphism cards, "unlock your potential" copy, generic fantasy fonts and stock-like smiling teams.
- **Voice.** Write the brief as plain instructions in the second person. No praise, role theater such as world-class expert, all-caps urgency or threats.

## Generative models

Return only the model-ready prompt in one code block, with assumptions in one line above it. Skip Workstreams, Verify, Stop and Report, and the two-approach comparison. Put exclusions on an `Exclude:` line, or in a separate negative prompt field if the target model has one. If the model is unknown, use plain labeled lines.

- **Image**: subject and action, setting, composition and camera with lens and height, light source and time of day, materials and wear, palette, era or medium, text to render exactly, and exclusions.
- **Video**: the image fields plus shot length, camera move, subject motion over time, cut points and sound.
- **Writing**: reader, situation, what the reader must do next, voice from a real sample, facts to keep verbatim, length range, and clichés to avoid.
- Keep the model's documented prompt format and limits. Do not imitate a living artist's style or reproduce a protected character, logo or franchise.

## Example

Rough: `swarm it, the racing hud is ugly and add drift scoring, make it feel like a real rally game`

```text
Mission: Rebuild the racing HUD and add drift scoring so a player at speed can read the next turn and their score without looking away from the road. This is for playtesting next week.

Ground truth: Unity 6 project. HUD lives in Assets/UI/RaceHud/. Vehicle physics in Assets/Vehicles/CarController.cs exposes slip angle and speed. No scoring system exists.

Direction: Closer to a rally co-driver's pace notes, not an arcade score explosion. Turn direction and severity stay dominant. Score is secondary and peripheral. Readable at 1080p on a 24-inch monitor at arm's length. Avoid neon glow, chrome bevels and full-screen flashes.

Vocabulary: slip angle threshold, combo multiplier with decay timer, safe area, anchor presets, TextMeshPro, UI Toolkit.

Scope lock: Anchor RaceHud.uxml. Delta: new layout plus drift score; must not cover the road's centre third. Scope: Assets/UI/RaceHud/** and a new Assets/Gameplay/DriftScore/**. CarController.cs is read-only; read values through its public properties.

Workstreams:
- A owns Assets/Gameplay/DriftScore/: scoring from slip angle and speed, multiplier, decay and crash reset, with edit-mode tests. Returns the API and test results.
- B owns Assets/UI/RaceHud/: pace-note style turn indicator, speed and score widget bound to A's API through an interface stub.
- Lead: defines the interface first, merges, plays a lap, tunes thresholds.

Done:
1. Drift scores only above the slip threshold and resets on collision.
2. Turn indicator remains legible at 16:9 and 21:9 and never overlaps the road's centre third.
3. Tests pass and a recorded lap shows scoring and reset.

Verify: run tests, play one clean lap and one crash lap, capture both aspect ratios, and inspect cropped HUD regions at actual size.

Stop: before adding packages or changing physics.

Report: changes, test output, captures, tuning values, and anything unverified.
```

This brief is long because a fresh swarm lacks the project context. If you execute the same request yourself in a session that already knows the project, Run mode needs only the interpretation line.
