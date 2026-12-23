# Mega briefs

Use when the user asks for a big, creative or xQc-style prompt, or when work moves to a context that lacks what you know: another agent, a swarm, a scheduled run, an image or video model. Length is earned. Each line must remove a guess the executor would otherwise make. Delete any line that would leave the output unchanged.

## Read the rough prompt

- Dictation and rants: drop retracted ideas, fix misheard words (Astrid can mean Astra, get can mean git), and keep the energy only where it signals priority.
- Apply the shorthand in SKILL.md. For a swarm, write one workstream per agent.
- Find the one constraint that belongs to this project: who acts, under what pressure, on what device, with what material. Everything creative grows from it.

## Build the brief

Use only the sections that apply, in this order. A shown Run brief for a swarm or cook can skip Scope lock and Open questions when nothing is unclear. Stable sections go first so repeated runs share a cached prefix. Write each section in full sentences with real detail; a section of three vague words is worse than none.

1. **Mission**: the outcome, who it serves, and why it matters, in two to four sentences.
2. **Ambition**: the 10x version of the ask. Name a bar that feels slightly impossible, such as zero duplicates under 10,000 frame-perfect drags, not "make it better". Say to get as close as possible and report the gap. Ambition raises the quality bar, never the scope, permissions or spend.
3. **Ground truth and assumptions**: facts in the user's exact words, what the project shows (stack, files, versions, what was tried), and labeled assumptions, including any target you picked.
4. **Core loop first**: the one thing that must work, be reproduced or be measured before any polish.
5. **Direction**: the project constraint, closer to X, not Y, and the feel in observable terms: timing in ms or frames, density, material, light, sound, tone, pacing. Add a kill list. For open creative work, ask for two structurally different approaches first, then a choice with the deciding tradeoff.
6. **Terms**: the professional terms the user's rough words were pointing at, each with a one-line meaning so the user learns them. Use [vocabulary](vocabulary.md) for common patterns. Include only terms the stack supports.
7. **Likely causes** (bugs): candidates to confirm or rule out, never assumed.
8. **Scope lock**: Anchor (an existing file, asset or reference), Delta (the change plus one thing it must not become), Scope (what may change; everything else is read-only).
9. **Workstreams**: for a swarm, map files first, then one agent per independent slice with owner, files, inputs, what to return and who runs in parallel. Shared types, schemas and the final merge stay with the lead.
10. **Attack list** (giga cook): the concrete cases most likely to break it: timing, concurrency, bad input, interruption, devices, network, restart.
11. **Done**: numbered observable conditions a reviewer without context could confirm.
12. **Proof**: what the executor shows, such as test output before and after, captures at named sizes, frame data, logs or a recorded session.
13. **Checkpoint and handover**: commit a checkpoint before risky changes. After two failed fix loops, stop patching, write a handover with what was tried and failed, revert to the checkpoint and restart fresh.
14. **Stop**: pause before sending, publishing, deploying, deleting, spending, changing data formats or security settings, or exceeding scope. Keep every stop the user set.
15. **Report**: what changed, evidence, failures, the gap to the ambition, and what remains unverified.
16. **Open questions**: only real gaps, each with `When executing:` and the safe default.

## Make it creative without slop

- **Specific beats impressive.** Replace "stunning, immersive, modern" with the thing itself: "rain beading on a cracked visor, HUD glass fogging at the edges below 20% oxygen."
- **Constraint first.** One hard, project-born limit produces better ideas than a list of adjectives. Example: every UI element must be readable at 60 km/h on a phone mount.
- **Contrast pairs.** Closer to a field notebook, not a dashboard. Heavy like a vault door, not sluggish.
- **Inversion.** Ask what the obvious version is, then forbid it in one line.
- **Sensory and mechanical detail.** Name timing in milliseconds or frames, materials, light direction, sound, weight and failure states.
- **Ask 10x, land 70%.** A polite ask returns the average; a slightly impossible bar forces a redesign. Judge the result against the real need.
- **Kill list.** For the target, name the clichés the result must avoid: gradient blobs, glassmorphism cards, "unlock your potential" copy, generic fantasy fonts and stock-like smiling teams.
- **Voice.** Write the brief as plain instructions in the second person. No praise, role theater such as world-class expert, all-caps urgency or threats.

## Generative models

Return only the model-ready prompt in one code block, with assumptions in one line above it. Skip the agent sections: Core loop, Terms, Workstreams, Attack list, Proof, Checkpoint, Stop and Report, and the two-approach comparison. Describe the feeling to land, the moment, and foreground, middle ground and background. Put exclusions on an `Exclude:` line, or in a separate negative prompt field if the target model has one. If the model is unknown, use plain labeled lines.

- **Image**: subject and action, setting, composition and camera with lens and height, light source and time of day, materials and wear, palette, era or medium, text to render exactly, and exclusions.
- **Video**: the image fields plus shot length, camera move, subject motion over time, cut points and sound.
- **Writing**: reader, situation, what the reader must do next, voice from a real sample, facts to keep verbatim, length range, and clichés to avoid.
- Keep the model's documented prompt format and limits. Do not imitate a living artist's style or reproduce a protected character, logo or franchise.

## Example

Rough: `swarm it, the racing hud is ugly and add drift scoring, make it feel like a real rally game`

The ground truth was read from the project before writing the brief.

```text
Mission
Rebuild the racing HUD and add drift scoring so a player at speed can read the next turn and their score without taking their eyes off the road. It is for a playtest, so it must feel like a real rally game on the first lap, not a prototype with numbers on top.

Ambition
A player who has never seen the game should drive a full stage reading only the HUD's turn calls, never missing a hairpin, and know their drift score at a glance. Get as close as you can and report where testers still hesitate.

Ground truth (read from the project)
Unity 6. The HUD lives in Assets/UI/RaceHud/. Assets/Vehicles/CarController.cs exposes slip angle and speed. No scoring system exists yet.

Core loop first
Turn direction and severity must read correctly at full speed before any score styling.

Direction
Closer to a rally co-driver's pace notes, not an arcade score explosion. Turn calls are the loudest thing on screen; score sits at the edge and only grows while a drift is live. Readable at 1080p on a 24-inch monitor at arm's length. Calls appear about 2 seconds before the turn and fade after it. Kill list: neon glow, chrome bevels, full-screen flashes, score text over the road.

Terms (one line each)
- Pace notes: short coded calls such as "4 left tightens" that tell the driver what the next turn does.
- Slip angle: the angle between where the car points and where it travels; drifting means a large one held on purpose.
- Combo multiplier with decay: chained drifts raise the score rate, which falls back if the player stops drifting.
- Safe area: the inner region of the screen that stays visible on every display.

Scope lock
Anchor RaceHud.uxml. Delta: new layout plus drift score; it must not cover the road's centre third. Scope: Assets/UI/RaceHud/** and a new Assets/Gameplay/DriftScore/**. CarController.cs is read-only; read values through its public properties.

Workstreams (swarm)
- Lead first: define the interface between scoring and HUD.
- Agent A owns Assets/Gameplay/DriftScore/: score from slip angle and speed, multiplier, decay and crash reset, with edit-mode tests. Returns the API and test output.
- Agent B owns Assets/UI/RaceHud/, in parallel with A: pace-note turn calls, speed and score widget bound to the interface through a stub. Returns captures at 16:9 and 21:9.
- Lead: merges, plays laps, tunes thresholds.

Attack list
Drift through a chicane, spin out mid-drift, crash into a wall at the end of a long combo, reverse, pause during a drift, 21:9 and 16:10 screens, a frame-rate drop to 30.

Done when
1. Drift scores only above the slip threshold, decays when the drift ends, and resets on collision.
2. Turn calls stay legible at 16:9 and 21:9 and never overlap the road's centre third.
3. Tests pass, and a recorded lap shows scoring, decay and reset.

Proof
Test output, one clean-lap and one crash-lap recording, and cropped HUD captures at actual size for both aspect ratios.

Checkpoint and handover
Commit before the merge. After two failed tuning loops, write a handover with the values tried and restart from the checkpoint.

Stop before adding packages or changing physics.

Report: changes, test output, recordings, tuning values, the gap to the ambition, and anything unverified.
```

A fresh swarm needs this much because it starts without the project context. If you run the request yourself in a session that already knows the project, Run mode uses the same brief internally.
