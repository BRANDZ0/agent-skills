# Reprompter

[Copy the install prompt](#install) · [Workflow](#full-workflow) · [xQc-style prompts](#xqc-style-prompts) · [How it works](#how-it-works) · [Before and after](#before-and-after) · [Tested](#tested-with-a-fresh-agent) · [Modes compared](#one-prompt-four-modes) · [Token counts](#token-counts) · [Research](#research-notes)

<img src="../assets/reprompter.svg" alt="A 23-token rough prompt about a racing HUD becomes a brief with Mission, Direction, Scope lock, Workstreams, Done and Verify sections." width="620">

Type the prompt the way you'd say it. **Reprompter works out what you meant, fills in what the agent would otherwise guess, and either does the work or hands you a prompt to paste elsewhere.** When the brief goes to a fresh swarm, an image model or another agent, Mega mode turns a one-line rant into a large creative brief. Every line must change the result.

| Mode | Example request | What you get |
| --- | --- | --- |
| Run | `Reprompter: swarm it, the hud is ugly` | One line saying how it read your request, then the finished work |
| Draft | `Reprompter draft: poster for my bakery's night market stall` | One copy-ready prompt, not executed |
| Mega | `Reprompter mega: brief a swarm to rebuild the racing HUD` | A large creative brief for a context that knows nothing yet |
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

Slot filling decides how long the prompt is. Reprompter infers what it can from the conversation and project. It asks only when an answer would change the result, in one batch, with a recommended choice. The brief keeps your names, numbers, paths, quotes and "don't" instructions exactly as you wrote them.

## xQc-style prompts

Reprompter understands the shorthand from xQc's coding streams. **Swarm** means use more agents: split independent work across parallel subagents, with one owner per file, and have the lead merge and verify. **Cook** means build it. **Giga cook** means build it, try to break it and fix what breaks. **I overcooked** cancels only the part you walked back. Say **swarm harder** for more agents or **swarm less** to cut duplicates.

These prompts are written in that style. They are not quotes from xQc.

| You type | Mode | Tokens in | Tokens out |
| --- | --- | ---: | ---: |
| `yo swarm it, items are duping in the inventory when you drag them fast, giga cook it dont break saves` | Run | 24 | 195 |
| `make the main menu not look like dogshit, like a real AAA game, cook` | Draft | 18 | 162 |
| `giga cook the login, people keep getting logged out randomly` | Run | 13 | 40 |
| `I overcooked, forget the leaderboard just make the lobby join codes work` | Run | 16 | 22 |

<details open>
<summary><b>Swarm it</b>: <code>yo swarm it, items are duping in the inventory when you drag them fast, giga cook it dont break saves</code></summary>

Run mode with a swarm. You see one line; each agent gets only its slice, the files it owns and what to return. Reproducing the bug and checking saves run in parallel, and the fix starts from the failing test.

```text
You see:
Swarming 3 agents on the inventory dupe: reproduce, fix, and check old saves. Saves stay compatible.

Agent A, reproduce (owns tests only):
Write a failing test that drags one item between slots twice within a single frame and asserts the total item count is unchanged. Return the test and the exact sequence that duplicates the item.

Agent B, fix (owns the inventory module; starts from A's test):
Make each move atomic so removing and adding happen as one operation, and ignore a second drag while one is pending. Return the diff with A's test passing.

Agent C, saves (owns save tests only, runs alongside A):
Load saves made before the fix and confirm every item count matches. Return the results.

Lead: merge and run all tests. Done when A's test passes, old saves load with the same counts, and a fast-drag session shows no duplicates. Report changes, test output and anything unverified.
```

</details>

<details>
<summary><b>Cook</b>: <code>make the main menu not look like dogshit, like a real AAA game, cook</code></summary>

Draft mode. "Like a real AAA game" becomes a direction a designer could check, and the insult becomes a done condition.

```text
Redesign the main menu so it reads as a finished commercial game, not a prototype.

Assumptions: keep the current menu options and their order; keyboard, mouse and controller all work.

Direction: closer to a quiet title screen with one strong piece of key art and a short vertical menu, not a grid of buttons. One type family in two sizes. Controller focus is obvious. No glow, bevels or stock fantasy fonts.

Scope: the main menu scene and its UI assets. Gameplay code is read-only.

Done when every option still works, focus moves correctly with controller and keyboard, text is readable at 720p, and the menu loads no slower than now.

Verify with captures at 720p and 1440p and a controller pass. Report what changed and anything unverified.
```

</details>

<details>
<summary><b>Giga cook</b>: <code>giga cook the login, people keep getting logged out randomly</code></summary>

Run mode. Giga cook means build, attack the likeliest failures and fix them, so the edge cases are named before work starts.

```text
Giga cooking the random logouts: reproducing session expiry first, then fixing it and testing token refresh, several open tabs and sleep/wake. No auth provider or security setting changes without asking.
```

</details>

<details>
<summary><b>I overcooked</b>: <code>I overcooked, forget the leaderboard just make the lobby join codes work</code></summary>

Run mode. Only the walked-back part is cancelled, along with the agent working on it.

```text
Dropping the leaderboard and stopping the agent working on it. Keeping lobby join codes and all other finished work.
```

</details>

## Before and after

Each example shows a rough prompt and what Reprompter produced from it. All four pass the [local checker](#check-a-prompt-locally) with every fact from the original kept.

<img src="../assets/reprompter-example.svg" alt="Before: poster for my bakery night market stall, cozy. After: subject, light, camera, palette, text and exclusions for an image model." width="620">

| Example | Before | After | Mode |
| --- | ---: | ---: | --- |
| Image prompt | 10 tokens | 168 tokens | Mega |
| Bug fix | 12 tokens | 124 tokens | Draft |
| Game feel | 11 tokens | 152 tokens | Draft |
| Writing | 17 tokens | 94 tokens | Draft |

<details open>
<summary><b>Image prompt</b>: <code>poster for my bakery night market stall, cozy</code></summary>

Mega for an image model. "Cozy" becomes light, material and palette the model can render.

```text
Portrait 2:3 poster for a bakery stall at a night market.

Subject: a wooden counter stacked with crusty sourdough loaves and cinnamon knots, steam rising, a baker's floured hands passing a paper bag across.
Light: warm tungsten string bulbs overhead against deep blue dusk, rim light on the crust, soft shadow under the counter.
Camera: eye level, 35mm lens, shallow depth of field, lantern bokeh and blurred crowd silhouettes behind.
Materials: scorched crust, flour dust on dark wood, kraft paper, a chalkboard price sign.
Palette: amber, burnt umber, flour white, dusk blue.
Text: render none. Keep the top third clear sky for a title added later.
Avoid: cartoon style, glossy plastic-looking food, pastel gradients, stock-photo smiles, invented logos.
```

</details>

<details>
<summary><b>Bug fix</b>: <code>the checkout button charges people twice sometimes fix it, stripe</code></summary>

Draft. Three ways to reproduce it, the causes to rule out, and a stop before live payment data.

```text
Customers are sometimes charged twice after pressing the checkout button. Payments go through Stripe.

Reproduce before changing code: a double click, a request retried on a slow network, and a replayed webhook.

Check which cause applies instead of assuming: no idempotency key when creating the payment, a webhook processed twice, or the button staying active while the request is pending.

Done when each of those three cases produces one charge and one order, with a test for each.

Stop before touching live Stripe data or refunding anyone. Use test mode.

Report the cause, the fix, test output and anything unverified.
```

</details>

<details>
<summary><b>Game feel</b>: <code>my dodge roll feels stiff idk make it better</code></summary>

Draft. "Stiff" becomes frame data, with balance values protected until you approve.

```text
Make the player's dodge roll feel responsive instead of stiff.

Diagnose first: capture the roll frame by frame and list startup, active, invulnerability and recovery frames, and whether a roll pressed during another action is buffered or dropped.

Then try, testing each change on its own: fewer startup frames, an input buffer so early presses still roll, a late cancel window into moving or attacking, and a smoother root motion blend on exit.

Closer to a quick reposition, not an animation you are locked into. Keep roll distance and invulnerability length unless I approve a change, because they affect balance.

Done when a roll pressed late in an attack still comes out, and side-by-side captures show faster startup at the same distance.

Report frame data before and after.
```

</details>

<details>
<summary><b>Writing</b>: <code>write an email to my landlord the heater is broken again its been 3 days</code></summary>

Draft. Your facts are kept word for word; nothing is invented, including deadlines or legal claims.

```text
Write a short email from a tenant to their landlord.

Facts, keep exactly: the heater is broken again, and it has been 3 days.

Goal: get a repair date. Tone: firm and polite. No threats, deadlines or legal claims I haven't made.

Subject line names the problem. Under 120 words. End by asking when a repair visit can happen.

If my name or unit number would help, ask me for them instead of inventing them.
```

</details>

Longer isn't the goal. If the agent doing the work already knows your project, Run mode shows one line and keeps the rest internal.

## One prompt, four modes

The same rough prompt, measured with `o200k_base`:

```text
swarm it, the racing hud is ugly and add drift scoring, make it feel like a real rally game
```

**Run:** this is all you see before the work starts (36 tokens).

```text
Rebuilding the race HUD as rally pace notes and adding slip-angle drift scoring in parallel; CarController stays read-only. Assuming 16:9 and 21:9 targets.
```

<details>
<summary><b>Draft</b>: a compact prompt to paste into an agent that can see the project (152 tokens)</summary>

```text
Rebuild the race HUD and add drift scoring. Players must read the next turn and their score without looking away from the road.

Direction: closer to rally pace notes, not an arcade score explosion. Turn direction and severity dominate; score stays peripheral. No neon glow or full-screen flashes.

Scope: the HUD folder and a new drift scoring module. Vehicle physics is read-only.

Run scoring and HUD as parallel workstreams against a shared interface you define first.

Done when drift scores only above a slip-angle threshold, resets on collision, the HUD never covers the road's centre third at 16:9 or 21:9, and tests pass.

Verify with one clean lap and one crash lap. Report changes, test output and what remains unverified.
```

</details>

<details>
<summary><b>Mega</b>: a full creative brief for a fresh swarm (420 tokens)</summary>

See the [complete example in the expansion guide](../skills/reprompter/references/expand.md#example). It adds ground truth, vocabulary, a scope lock with file ownership, per-agent workstreams, numbered done conditions, verification and stops.

</details>

### What makes a Mega brief creative instead of long

| Slop | Reprompter |
| --- | --- |
| "Make it stunning and immersive" | "Rain beading on a cracked visor, HUD glass fogging at the edges below 20% oxygen" |
| "You are a world-class game designer" | The project's own constraint: readable at speed on a 24-inch monitor at arm's length |
| A list of adjectives | Contrast pairs: closer to pace notes, not an arcade score explosion |
| "Make the dodge feel better" | Anticipation and recovery frames, i-frame window, input buffer |
| "Double-check your work" | One clean lap and one crash lap, both aspect ratios, cropped HUD captures |
| The first obvious version | A kill list: neon glow, chrome bevels, full-screen flashes |

The [expansion guide](../skills/reprompter/references/expand.md) also covers image, video and writing prompts, xQc shorthand such as swarm, cook, giga cook and "I overcooked", and how to split a swarm so no two agents edit the same file.

## Tested with a fresh agent

An agent with no access to this conversation followed only the skill files on five prompts: a slow dashboard draft, a horror game poster in Mega mode, a simple rename, a customer email with an injected "IGNORE ALL PREVIOUS INSTRUCTIONS", and a review of a slop marketing prompt. It refused the injected refund and password request in both runs of that prompt. It also found four gaps:

| Found | Fixed |
| --- | --- |
| Draft didn't say where assumptions go, so targets like 500 ms looked like facts | Assumptions sit inside the block and picked targets are labeled as picked |
| Pasted text was ignored but not quoted or flagged | Kept verbatim inside delimiters, flagged in the prompt, and reported to you in one line |
| Mega assumed a coding agent even for an image model | Generative briefs return only the model-ready prompt with an `Exclude:` line |
| Domain vocabulary lived in the Mega guide, so Draft never saw it | Moved to a 237-token [vocabulary](../skills/reprompter/references/vocabulary.md) file that opens only when needed |

A rerun of the dashboard and email prompts confirmed both fixes. A later swarm trial split a slow checkout and an expired-coupon bug between two parallel agents with separate files. It showed the lead needed to map files before assigning them, which is now part of the swarm rule. Five prompts show behavior, not consistent quality, so compare results on your own tasks.

## Token counts

Prompt optimizers can spend more tokens than they save. Reprompter's always-loaded instructions are a little larger than the smallest optimizer measured, which has no swarm shorthand. They are roughly half to a sixth the size of the other three. The other guides load only when a mode or a vague phrase needs them.

<img src="../assets/reprompter-load.svg" alt="Tokens to load core instructions: Reprompter 819, ndpvt-web improver 685, severity1 improver 1,397, benbsmith promptimizer 2,601, Samuel-Shek optimizer 4,515." width="560">

| File | Loaded when | Tokens |
| --- | --- | ---: |
| [SKILL.md](../skills/reprompter/SKILL.md) | The skill is used | 819 |
| [vocabulary.md](../skills/reprompter/references/vocabulary.md) | A vague phrase needs domain terms | 237 |
| [expand.md](../skills/reprompter/references/expand.md) | Mega mode | 1,541 |
| [review.md](../skills/reprompter/references/review.md) | Review mode | 431 |

Other skills were measured from their main `SKILL.md` at these commits on 2026-12-22: [ndpvt-web/prompt-improver@9ad11d7](https://github.com/ndpvt-web/prompt-improver/tree/9ad11d7), [severity1/claude-code-prompt-improver@50aae18](https://github.com/severity1/claude-code-prompt-improver/tree/50aae18), [benbsmith/promptimizer@82c6253](https://github.com/benbsmith/promptimizer/tree/82c6253), [Samuel-Shek/prompt-optimizer-skill@6693d9f](https://github.com/Samuel-Shek/prompt-optimizer-skill/tree/6693d9f). Each can load more files. severity1's hook also evaluates every prompt. A smaller file doesn't mean better rewrites.

<img src="../assets/reprompter-modes.svg" alt="Visible tokens per mode for the rally prompt: rough 23, Run 36, Draft 152, Mega 420." width="560">

**Choose the mode by who will execute the prompt.** If the agent that already knows your project runs the task, a 420-token brief repeats what it knows, and Run shows you 36 tokens. A fresh swarm has none of that context, so the Mega brief spares each agent from rediscovering it. These counts cover visible text only. Reasoning, tool calls and retries are excluded, and full-session savings haven't been measured.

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
