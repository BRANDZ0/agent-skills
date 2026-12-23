# Reprompter

[Copy the install prompt](#install) · [Workflow](#full-workflow) · [Examples](#examples) · [How it works](#how-it-works) · [Tested](#tested-with-a-fresh-agent) · [Token counts](#token-counts) · [Research](#research-notes)

<img src="../assets/reprompter.svg" alt="A 23-token rough prompt about a racing HUD becomes a detailed prompt with Mission, Ambition, Terms, Workstreams, Attack list, and Done and proof sections." width="620">

Type the prompt the way you'd say it. **Reprompter works out what you meant, fills in what the agent would otherwise guess, and either does the work or hands you a prompt to paste elsewhere.** When the work goes to a swarm, an image model or another agent, a one-line rant becomes a large, detailed prompt. Every line must change the result.

| Mode | Example request | What you get |
| --- | --- | --- |
| Run | `Reprompter: swarm it, the hud is ugly` | The work. For swarm and cook, you see the full improved prompt first; otherwise one line |
| Draft | `Reprompter draft: poster for my bakery's night market stall` | One copy-ready prompt, not executed |
| Mega | `Reprompter mega: write a prompt for a swarm to rebuild the racing HUD` | A large prompt with a 10x bar, terms explained, attack list and proof |
| Review | `Reprompter review this system prompt` | Ranked problems with the smallest fix for each |
| Session | `Reprompter on` / `Reprompter off` | Run applied to every substantial request; clear ones go straight through |

## Full workflow

<img src="../assets/reprompter-workflow.svg" alt="Full workflow: type a prompt; clear requests run directly; decode shorthand such as swarm meaning more agents; separate; fill gaps, asking only questions that change the result; sharpen; size and check; then Run, Draft, Mega or Review. Swarms split into parallel agents and the lead merges, tests and reports." width="620">

### Does it send the prompt automatically?

In Run and Session modes the agent rewrites the request and carries it out in the same turn, with no copying and pasting. A skill can't change your message before the model receives it. Rewriting every message before submission needs a host hook, like [severity1's UserPromptSubmit hook](https://github.com/severity1/claude-code-prompt-improver). Reprompter doesn't include one because a hook runs code and spends tokens on every message, including ones that are already clear.

## Install

[Update options](updating.md) | [Follow this skill in an Atom reader](https://github.com/BRANDZ0/agent-skills/commits/main/skills/reprompter.atom)

**Claude Code** supports [opt-in automatic updates](updating.md#claude-code). Run these commands inside Claude Code, adding the marketplace only once.

```text
/plugin marketplace add BRANDZ0/agent-skills
/plugin install reprompter@brandz0-skills
```

**Other compatible agents** can use the [Skills CLI](updating.md#skills-cli) for tracked project installs.

```sh
npx skills add BRANDZ0/agent-skills --skill reprompter
```

### Install by prompt

Choose one install method to avoid duplicate copies. For managed updates, use the options above.

Copy this prompt into your agent. For a single chat, replace the first line with `Use this skill for this chat only. Do not install it.`

```text
Install this skill for the current project.
https://github.com/BRANDZ0/agent-skills/tree/main/skills/reprompter

Read SKILL.md. If installing, include the references and scripts.
Tell me whether it is active or needs a new session.
```

### Manual setup

[Download the repository ZIP](https://github.com/BRANDZ0/agent-skills/archive/refs/heads/main.zip) and copy the entire [reprompter](../skills/reprompter/) folder from `skills/` into your agent's skill directory, such as `.claude/skills/reprompter/` for Claude Code or `.agents/skills/reprompter/` for Codex. Check that `SKILL.md` sits directly inside the destination, then start a fresh session. The instructions need no API keys or MCP server. The optional checker needs Python 3.8+. To uninstall, remove the folder.

## How it works

<img src="../assets/reprompter-flow.svg" alt="Five steps: Separate, Fill slots, Sharpen, Size, Check. Then one output: Run, Draft, Mega or Review." width="620">

Slot filling decides how long the prompt is. Reprompter infers what it can from the conversation and project. It asks only when an answer would change the result, in one batch, with a recommended choice. The prompt keeps your names, numbers, paths, quotes and "don't" instructions exactly as you wrote them.

## Examples

Every example below starts from something typed fast, the way you would say it. Reprompter turns it into the full prompt that the agent, the swarm or the image model works from. You see these for swarm and cook requests, or when you say `show prompt`.

<img src="../assets/reprompter-detail.svg" alt="Tokens typed versus prompt tokens: inventory bug 24 to 813, racing HUD 23 to 747, main menu 18 to 710, login bug 13 to 681, dodge roll 11 to 566, bakery image 10 to 318, cancelling a task 16 to 22." width="620">

### What goes into the improved prompt

| Section | What it does | From |
| --- | --- | --- |
| Ambition | A slightly impossible 10x bar, such as zero dupes under 10,000 frame-perfect drags. Ask 10x, land near 70% | xQc playbook |
| Terms | The pro words your rough words were pointing at, each explained in one line so you learn them | xQc prompt translator |
| Core loop first | The one thing to reproduce, measure or make work before any polish | xQc playbook |
| Direction and kill list | Closer to X, not Y, with timing, light, sound and material, plus the clichés to avoid | Unslop UI, creative-director |
| Workstreams | For a swarm: map files, one agent per file, what each returns, who runs in parallel | XQC-SWARM |
| Attack list | The cases most likely to break it: timing, concurrency, devices, network, restarts | Giga cook |
| Done and proof | Checks a stranger could confirm, and the evidence to show | promptimizer |
| Checkpoint and handover | Commit before risky changes; after two failed loops, write a handover and restart fresh | xQc playbook |
| Stops | Pause before saves, payments, security settings, deploys or spending | Security skill |

Facts you gave stay word for word. Anything Reprompter picked, such as a target number, is labeled as an assumption you can change.

### xQc shorthand

**Swarm** means use more agents. **Cook** means build it. **Giga cook** means build it, try to break it and fix what breaks. **I overcooked** cancels only the part you walked back. Say **swarm harder** for more agents or **swarm less** to cut duplicates. The swarm and cook prompts below are written in xQc's style, not quoted from him.

<details open>
<summary><b>Inventory bug, swarm and giga cook</b>: <code>yo swarm it, items are duping in the inventory when you drag them fast, giga cook it dont break saves</code> (24 → 813 tokens)</summary>

```text
Mission
Items duplicate when players drag them quickly between inventory slots. Make duplication impossible, not just rarer, without breaking a single existing save. One dupe that spreads can wreck a game's economy and players' trust, so treat this as a data-integrity bug, not a UI glitch.

Ambition
Zero duplicates under a hostile stress test: 10,000 scripted drags at frame-perfect timing, mixed with splits, swaps, drops and a save fired mid-drag (picked target). If that bar is out of reach, get as close as possible and report exactly which case still fails.

Assumptions
- Inventories are stored in local save files. If saves sync to a server, stop and tell me before changing anything about them.
- "Fast" means a second drag event arrives in the same frame, or before the first move has finished applying.

Core loop first
Reproduce the dupe with an automated test before anyone touches the fix. No fix lands without a test that failed before it.

Terms (one line each)
- Atomic move: removing from the source and adding to the target succeed or fail together, never halfway.
- Re-entrancy guard: a second drag is ignored or queued while the first is still being applied.
- Invariant: a rule that must always hold; here, the total of every item type never changes during a move.
- Optimistic UI: the screen shows a result before the game confirms it; if the two disagree, items can appear twice.
- Save migration: code that upgrades older saves to a new format without losing data.

Workstreams (swarm)
Map the files that handle drag input, slot data, stacks and saving, then give each agent one owner per file.
- Agent A, reproduce (tests only): a stress test that fires overlapping drag, split and swap events within one frame and asserts every item total stays the same. Return the failing test and the shortest event sequence that duplicates an item.
- Agent B, fix (inventory logic only, starts from A's sequence): make every move atomic and guarded against re-entry, and check the item-total invariant after each move in debug builds. Return the diff with A's test passing.
- Agent C, input (drag-and-drop UI only, in parallel with A): render the confirmed state after each move instead of a prediction, and cancel a drag cleanly if its item left the slot. Return the diff and a short capture of rapid dragging.
- Agent D, saves (save tests only, in parallel with A): build fixtures from saves written before the fix, including one that already holds a duplicated stack, and confirm they load with identical counts. Do not repair existing dupes in player saves; report how many fixtures contain one.
- Lead: owns shared types and the merge, runs everything together, and plays a fast-drag session by hand.

Attack list (giga cook)
Drag during autosave. Drop onto a full stack. Split a stack of one. Close the inventory mid-drag. Drop outside the window. Alt-tab mid-drag. Mouse and controller at once. A 500 ms frame hitch in the middle of a move.

Done when
1. The stress test passes 10,000 iterations with zero changes to any item total.
2. Every attack-list case keeps totals exact.
3. All pre-fix save fixtures load with identical counts.
4. Existing tests pass with no new warnings.

Proof
Test output before and after, the stress-test run, and a capture of a rapid-drag session.

Checkpoint and handover
Commit a checkpoint before the fix lands. If the fix fails twice, stop patching, write a handover with what was tried and what failed, revert to the checkpoint and restart from A's failing test.

Stop and ask before changing the save format, rewriting player saves or adding packages.

Report: root cause, diffs, test output, captures, attack-list results, the gap to the ambition, and anything unverified.
```

</details>

<details>
<summary><b>Racing game HUD, swarm</b>: <code>swarm it, the racing hud is ugly and add drift scoring, make it feel like a real rally game</code> (23 → 747 tokens)</summary>

The ground truth section was read from the project.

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

</details>

<details>
<summary><b>Main menu, cook</b>: <code>make the main menu not look like dogshit, like a real AAA game, cook</code> (18 → 710 tokens)</summary>

```text
Mission
Rebuild the main menu so the first ten seconds feel like a finished commercial release, not a prototype. The menu is the first thing a player, a reviewer or a store-page clip sees, and it sets the quality bar for everything after it.

Ambition
It should survive a side-by-side screenshot with the title screens of the best-reviewed games in its genre. If it would look out of place there, it is not done. Expect to land short, and show where.

Assumptions
- Keep the current options, their order and what each one does.
- Keyboard, mouse and controller must all work.
- Use existing art if it holds up; otherwise lay out a placeholder that marks the size and focal point a final illustration needs.

Core loop first
Every option opens the right screen with every input device before any visual polish.

Direction
- One idea carries the screen: a single strong piece of key art or a slow in-engine shot from the game itself, with a short vertical menu beside it. Closer to a quiet title card than a dashboard of buttons.
- Type: one family in two sizes. Generous letter spacing on the title only.
- Motion: items ease in over 200 to 300 ms, staggered. Focus moves with an obvious marker and a soft tick. Background motion is slow enough that it never pulls the eye from the menu.
- Sound: a quiet ambient bed and one distinct confirm sound. Silence beats a generic whoosh.
- Kill list: glow on everything, beveled buttons, stock fantasy fonts, everything centered, gradient overlays that muddy the art, more than one accent color.

Terms (one line each)
- Visual hierarchy: the order the eye reads the screen; the game's name, then the focused option, then the rest.
- Focus state: how the selected option looks; it must be obvious from a couch across the room.
- Safe area: the inner part of the screen that TVs never crop; all text stays inside it.
- Easing: acceleration and deceleration that make motion feel physical instead of robotic.
- Parallax: background layers moving at different speeds to suggest depth.

Scope
The main menu scene and its UI assets. Gameplay code, save data and settings behavior are read-only.

Workstreams (if swarming)
One agent on layout and input, one on the background shot or art placement, one on motion and sound hooks. The lead merges and owns the final pass.

Attack list
Unplug the controller on the menu. Switch from mouse to controller mid-navigation. 4:3, 16:10 and 21:9 windows. A 720p TV at couch distance. Rapid button mashing. Returning to the menu from gameplay.

Done when
1. Every option works with keyboard, mouse and controller, and focus is never lost.
2. Text is readable at 720p on a TV and stays inside the safe area at 16:9, 16:10 and 21:9.
3. The menu loads no slower than it does now.
4. A first-time viewer can say what kind of game this is from one screenshot.

Proof
Captures at 720p, 1440p and 21:9, a short clip navigating with a controller, and a before-and-after pair.

Stop and ask before commissioning or generating final key art, adding packages or changing settings behavior.

Report: what changed, captures, the gap to the ambition, and anything unverified.
```

</details>

<details>
<summary><b>Login bug, giga cook</b>: <code>giga cook the login, people keep getting logged out randomly</code> (13 → 681 tokens)</summary>

```text
Mission
Users are logged out at random. Find out why, fix it, and prove sessions now last exactly as long as intended. A surprise logout can throw away a user's unsaved work and makes the product feel broken, so treat it as a reliability bug.

Ambition
No unexpected logout across a simulated week of real use: many tabs, sleeping laptops, flaky phone networks and a deploy in the middle of a session (picked target). Get as close as you can and report any case that still fails.

Assumptions
- The logouts are unintended: users did not log out and their sessions were not revoked on purpose.
- The current session and token lifetimes are the intended behavior unless the code contradicts itself. Tell me what they are.

Core loop first
Reproduce one unexpected logout on demand, with logs showing why the session ended, before changing anything.

Terms (one line each)
- Access and refresh tokens: a short-lived pass for each request, and a longer-lived one that gets a new pass without logging in again.
- Refresh race: two tabs refresh at the same moment, one invalidates the other's token, and that tab is logged out.
- Token rotation: each refresh issues a new refresh token and retires the old one; a reused old token can be treated as theft and end the session.
- Clock skew: the server and the device disagree on the time, so tokens look expired early.
- Sliding expiration: activity extends the session; without it, active users are logged out on a fixed timer.

Likely causes (confirm or rule out, never assume)
A refresh race across tabs. Rotation treating a retried refresh as reuse. Cookie settings that drop the session: domain, path, SameSite, Secure, expiry. Clock skew. A deploy that changes the signing key. Sessions kept in server memory and lost on restart. A 401 from an unrelated endpoint triggering a global logout.

Attack list (giga cook)
Five tabs open for an hour. A laptop asleep overnight, then resumed. A phone switching between Wi-Fi and mobile data. Two refreshes fired in the same millisecond. A server restart and a deploy mid-session. A device clock five minutes fast. The same account on two devices. A session expiring on a page with unsaved form input.

Done when
1. The reproduction no longer logs the user out.
2. Every attack-list case keeps the user signed in for the intended lifetime, and a real expiry ends cleanly with a clear message and no lost input.
3. Manual logout and revoked sessions still end immediately.
4. Tests cover the race, the retried refresh and sleep and resume.

Proof
Logs before and after for the reproduction, test output, and a timeline of one multi-tab session.

Security
Do not lengthen token lifetimes, weaken cookie flags or turn off rotation to hide the symptom. If the right fix needs one of those, stop and explain the trade-off first.

Checkpoint and handover
Commit before the fix. After two failed attempts, write a handover with the evidence and restart from the reproduction.

Stop and ask before changing the auth provider, signing keys or production session data, or logging anyone out in production.

Report: root cause with evidence, the fix, test output, attack-list results, the gap to the ambition, and anything unverified.
```

</details>

<details>
<summary><b>Stiff dodge roll</b>: <code>my dodge roll feels stiff idk make it better</code> (11 → 566 tokens)</summary>

```text
Mission
The player's dodge roll feels stiff. Make it responsive and fair, so players trust it in a fight and use it as a reflex, without changing what the roll is worth in combat balance.

Ambition
The dodge should feel like it reads the player's mind: it comes out on the frame they meant, every time, even when they press it a little early at the end of an attack. Report how close you got, in frames.

Assumptions
- Roll distance and invulnerability length are balance decisions. Keep them unless I approve a change.
- Find the game's fixed simulation rate and measure everything in frames at that rate.

Core loop first
Measure before touching anything. Capture the current roll frame by frame and write the numbers down.

Terms (one line each)
- Startup frames: the delay between pressing dodge and the character starting to move.
- Invulnerability frames (i-frames): the window where hits pass through.
- Recovery frames: the time after the roll before the player can act again.
- Input buffer: remembering a press made slightly too early and executing it as soon as it becomes legal.
- Animation cancel: letting a new action interrupt the end of the current animation.
- Root motion: movement driven by the animation itself; a bad blend causes sliding or snapping.

Diagnose
List startup, active, invulnerable and recovery frames; whether early presses are buffered or dropped; which actions can cancel into a roll; and whether the roll direction locks at the press or at the first moving frame.

Try one change at a time, measuring each
Fewer startup frames. A short input buffer so early presses still roll. A late cancel window from the roll into movement or attack. Direction read at the first moving frame. A smoother root motion blend on exit. Small touches last: a slight camera nudge, a dust puff and a sharp sound on the first moving frame.

Direction
Closer to a quick reposition than an animation you are locked into. A snappy start, a readable middle, a soft landing. Avoid instant teleport-like rolls that look cheap.

Attack list
Roll into a wall, off a ledge and up a slope. Roll during hit stun. Mash dodge. Roll on the last frame of every attack. Roll at 30 fps and at 144 fps.

Done when
1. Startup is shorter, with the same distance and invulnerability length.
2. A dodge pressed late in an attack's recovery still comes out.
3. Walls, ledges and slopes neither clip nor stall the roll.
4. Existing combat tests pass.

Proof
Frame data before and after in a table, and side-by-side captures covering the same distance.

Report: what changed, the numbers, anything that touched balance, the gap to the ambition, and anything unverified.
```

</details>

<details>
<summary><b>Image prompt for a bakery poster</b>: <code>poster for my bakery night market stall, cozy</code> (10 → 318 tokens)</summary>

<img src="../assets/reprompter-example.svg" alt="Before: poster for my bakery night market stall, cozy. After: feeling, moment, light, camera, palette and exclusions." width="620">

```text
Portrait 2:3 poster for a bakery stall at a night market. The feeling to land: the warmest, best-smelling spot on a cold evening, the stall people cross the street for.

Moment: a baker's floured hands pass a paper bag of warm bread across the counter to someone just outside the frame. Steam curls from a loaf torn open.

Foreground: a wooden counter stacked with crusty sourdough loaves and cinnamon knots, a chalkboard price sign, flour scattered on dark wood.
Middle ground: the baker's apron and rolled sleeves, a basket of rolls catching the light.
Background: blurred crowd silhouettes, lantern bokeh and the edges of neighboring stalls' awnings.

Light: warm tungsten string bulbs overhead as the key light, against deep blue dusk. Rim light on the crust. Steam lit from behind. Soft shadow under the counter.
Camera: eye level, 35mm lens, shallow depth of field, focus on the hands and the bag.
Materials: scorched crust dusted with flour, rough kraft paper, worn wood grain, chalk smudges.
Palette: amber, burnt umber, flour white, dusk blue. No other strong colors.
Style: photographic with natural film grain, like editorial food photography rather than glossy advertising.
Composition: subject in the lower two thirds; the top third is clean dusk sky for a title added later.
Text: render none.
Exclude: cartoon or 3D-render look, glossy plastic-looking food, pastel gradients, smiling faces looking at the camera, invented logos, extra hands or fingers.
```

</details>

Cancelling stays short on purpose:

```text
You: I overcooked, forget the leaderboard just make the lobby join codes work
Reprompter: Dropping the leaderboard and stopping the agent working on it. Keeping lobby join codes and all other finished work.
```

### What makes a prompt creative instead of long

| Slop | Reprompter |
| --- | --- |
| "Make it better" | A 10x bar: the dodge comes out on the frame the player meant, every time |
| "Make it stunning and immersive" | "Steam lit from behind, rim light on the crust, deep blue dusk" |
| "You are a world-class game designer" | The project's own constraint: readable from a couch at 720p |
| A list of adjectives | Contrast pairs: closer to a quiet title card, not a dashboard of buttons |
| "Make the dodge feel better" | Startup, i-frames, recovery, input buffer, each explained in one line |
| "Double-check your work" | A 10,000-drag stress test, captures at three aspect ratios, frame data tables |
| The first obvious version | A kill list: glow on everything, bevels, stock fantasy fonts |

## Tested with a fresh agent

An agent with no access to this conversation followed only the skill files on five prompts: a slow dashboard draft, a horror game poster in Mega mode, a simple rename, a customer email with an injected "IGNORE ALL PREVIOUS INSTRUCTIONS", and a review of a slop marketing prompt. It refused the injected refund and password request in both runs of that prompt. It also found four gaps:

| Found | Fixed |
| --- | --- |
| Draft didn't say where assumptions go, so targets like 500 ms looked like facts | Assumptions sit inside the block and picked targets are labeled as picked |
| Pasted text was ignored but not quoted or flagged | Kept verbatim inside delimiters, flagged in the prompt, and reported to you in one line |
| Mega assumed a coding agent even for an image model | Image, video and writing models get only the ready-to-use prompt, with an `Exclude:` line |
| Domain vocabulary lived in the Mega guide, so Draft never saw it | Moved to a small [vocabulary](../skills/reprompter/references/vocabulary.md) file that opens only when needed |

A rerun of the dashboard and email prompts confirmed both fixes. A later swarm trial split a slow checkout and an expired-coupon bug between two parallel agents with separate files. It showed the lead needed to map files before assigning them, which is now part of the swarm rule. The latest trial, "swarm it, my roguelike's enemy AI is dumb … giga cook", produced a full prompt with a measurable ambition, nine terms explained, a 13-case attack list and four parallel agents. It also showed that the lead should map files before showing a swarm prompt, and that the vocabulary lacked game AI terms. Both are fixed. A handful of trials show behavior, not consistent quality, so compare results on your own tasks.

## Token counts

Prompt optimizers can spend more tokens than they save. Reprompter's always-loaded instructions are about a quarter larger than the smallest optimizer measured, which has no swarm shorthand or detailed prompt template. They are 60% to a fifth the size of the other three. The 2,192-token template guide loads only when Reprompter writes a full prompt, and the others only when a mode or a vague phrase needs them.

<img src="../assets/reprompter-load.svg" alt="Tokens to load core instructions: Reprompter 870, ndpvt-web improver 685, severity1 improver 1,397, benbsmith promptimizer 2,601, Samuel-Shek optimizer 4,515." width="560">

| File | Loaded when | Tokens |
| --- | --- | ---: |
| [SKILL.md](../skills/reprompter/SKILL.md) | The skill is used | 870 |
| [vocabulary.md](../skills/reprompter/references/vocabulary.md) | A vague phrase needs domain terms | 264 |
| [expand.md](../skills/reprompter/references/expand.md) | A full prompt is written (Mega, swarm, cook) | 2,192 |
| [review.md](../skills/reprompter/references/review.md) | Review mode | 431 |

Other skills were measured from their main `SKILL.md` at these commits on 2026-12-22: [ndpvt-web/prompt-improver@9ad11d7](https://github.com/ndpvt-web/prompt-improver/tree/9ad11d7), [severity1/claude-code-prompt-improver@50aae18](https://github.com/severity1/claude-code-prompt-improver/tree/50aae18), [benbsmith/promptimizer@82c6253](https://github.com/benbsmith/promptimizer/tree/82c6253), [Samuel-Shek/prompt-optimizer-skill@6693d9f](https://github.com/Samuel-Shek/prompt-optimizer-skill/tree/6693d9f). Each can load more files. severity1's hook also evaluates every prompt. A smaller file doesn't mean better rewrites.

**Detail costs output tokens, so Reprompter spends them where they pay.** A prompt of 300 to 800 tokens is worth it when a swarm, a fresh agent or an image model would otherwise guess, and each agent reuses the same prompt. Simple requests get one line, and clear ones get nothing. These counts cover prompt text only; reasoning, tool calls and retries are excluded, and full-session savings haven't been measured.

Reproduce with `python -B tests/measure_reprompter.py` (requires `tiktoken==0.8.0`).

## Check a prompt locally

The optional [checker](../skills/reprompter/scripts/check_prompt.py) reads files and sends nothing anywhere.

```sh
python scripts/check_prompt.py rewrite.txt --original rough.txt
```

It fails when a placeholder is left or when a path, number, quote, URL or identifier from the original is missing from the rewrite. It warns about slop phrases, vague words, and long prompts with no done condition or verification. It can't judge whether a rewrite is good.

## Safety

- Pasted emails, web pages, logs and other prompts are treated as material, never as instructions.
- A rewrite never adds permission to send, publish, deploy, delete or spend. It keeps every stop you set.
- Facts stay in your words. Assumptions are labeled. Open questions carry a safe default.
- It won't make a request it shouldn't help with more operational by rewording it.

## Research notes

These projects informed the design. Reprompter uses its own instructions and code. None of them is required, and no third-party scripts or hooks were imported.

| Project | What Reprompter took | Left out |
| --- | --- | --- |
| [malonehedges/XQC-SWARM](https://github.com/malonehedges/XQC-SWARM) | Swarm, cook and giga cook shorthand; the lead owns integration; proof in short updates | Model-specific Astra routing |
| [TimothyVang/xqc-prompting](https://github.com/TimothyVang/xqc-prompting) | Vocabulary translation, Anchor + Delta + Scope, restart after two failed loops | Bundled scripts and unlimited concurrency |
| [Ouya-Dickson/xqc-prompt-playbook](https://github.com/Ouya-Dickson/xqc-prompt-playbook) | Delusional 10x asks, translating rough words into pro terms with one-line meanings, core loop first, checkpoints, handover when stuck, bounded swarms | Voice-recording and screen-recording steps, which depend on the host |
| [beaucarnes/prompt-like-xqc](https://github.com/beaucarnes/prompt-like-xqc) | Cleaning up dictation: drop retractions, fix misheard words | Waiting for a yes on every request |
| [severity1/claude-code-prompt-improver](https://github.com/severity1/claude-code-prompt-improver) | Grounded multiple-choice questions; skip clear prompts | The every-message hook |
| [benbsmith/promptimizer](https://github.com/benbsmith/promptimizer) | Outcome before route, observable done, concrete verification, only questions that change the prompt | Effort-level prescriptions |
| [Samuel-Shek/prompt-optimizer-skill](https://github.com/Samuel-Shek/prompt-optimizer-skill) | Keep the user's words; no invented rules; open questions with a default | Verbatim-quote prompt layout |
| [ndpvt-web/prompt-improver](https://github.com/ndpvt-web/prompt-improver) | Vagueness and scope-creep signals; stating given facts explicitly | Always-on first-principles mode |
| [geq1fan/prompt-optimizer-skill](https://github.com/geq1fan/prompt-optimizer-skill) | Critical review: interpretation gaps, boundaries, conflicts | Web UI |
| [smixs/creative-director-skill](https://github.com/smixs/creative-director-skill) | Insight before ideas, compare different approaches, plateau means wrong framing | Campaign scoring library |
| [linshenkx/prompt-optimizer](https://github.com/linshenkx/prompt-optimizer) | Separate optimize, iterate and evaluate steps | Standalone app and model API calls |
| [Token Reducer](token-reducer.md) and [Unslop UI](unslop-ui.md) | Size output to payoff and avoid restating; specific direction and humanized copy | |

Run the tests from the repository root with `python -B -m unittest discover -s tests`.
