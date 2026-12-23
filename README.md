<img src="assets/catalog.svg" alt="Agent Skills by BRANDZ0" width="620">

A collection of [SKILL.md](https://agentskills.io) folders you can install individually in any compatible agent.

| Skill | What it does | Links |
| --- | --- | --- |
| **[Token Reducer](skills/token-reducer/)** | Saves tokens throughout everyday work by trimming replies, reusing file reads, and filtering long logs. Keeps required checks and requested detail. | [Guide](docs/token-reducer.md) · [Benchmarks](#token-counts) |
| **[Unslop UI](skills/unslop-ui/)** | Designs interfaces and game assets around the task, world, and hardware. Covers web layouts, HUDs, Blender, real-time rendering, and performance reviews. | [Guide](docs/unslop-ui.md) · [Examples](docs/unslop-ui.md#try-it) |

## Install

[Download the ZIP](https://github.com/BRANDZ0/agent-skills/archive/refs/heads/main.zip) and extract it, or clone this repository. Import the individual folder you want from [`skills/`](skills/) into your agent. For manual setup, copy the whole folder to your agent's skills directory. For example, use `.agents/skills/unslop-ui/` in a Codex project or `.claude/skills/unslop-ui/` in a Claude Code project.

Keep the folder name and its contents together. Both skills work as instructions. Token Reducer's optional [log helper](skills/token-reducer/scripts/focus.py) requires Python 3.8+.

## Use Unslop UI

> Use Unslop UI to redesign the inventory around what players compare before equipping an item. Preserve controller navigation, test long item names, and show the result over a busy scene.

[Website, game, and 3D examples](docs/unslop-ui.md#try-it) · [Review criteria](skills/unslop-ui/references/review.md) · [Research notes](docs/unslop-ui.md#research-notes)

## Use Token Reducer

Select the skill in a new session and try this prompt.

```text
Use Token Reducer in adaptive mode throughout this session.
Keep answers concise, avoid repeated reads, and run all required checks.
```

**Adaptive** adjusts to the task. Ask for **terse** when you want just the answer or **detailed** when you want the reasoning behind a fix. If your agent supports persistent preferences, save the prompt there.

## Before and after

These three hand-written examples use **53% fewer reply tokens** in total, from 98 to 46. Actual replies vary by agent.

<img src="assets/reply-comparison.svg" alt="Token Reducer removes the introduction and keeps the exact command, git diff --cached --name-only." width="580">

<details>
<summary>Read all three examples as text</summary>

### How do I list staged files?

```diff
- To see which files you have staged for your next commit,
- you can run the following command: git diff --cached --name-only
+ git diff --cached --name-only
```

### Did you fix the checkout test?

```diff
- I found that the checkout test was failing because the session fixture had expired.
- I refreshed the fixture and ran the checkout test again. It passed, but I have not
- run the full test suite yet.
+ Expired session fixture. Refreshed it. Checkout passed. Full suite pending.
```

### Should we deploy?

```diff
- I would hold off on deploying this release. Although all 42 unit tests passed,
- the payment integration test timed out. I recommend rerunning it before deploying.
+ Hold deployment. 42 unit tests passed, but the payment integration test timed out.
+ Rerun it first.
```

</details>

## Token counts

<img src="assets/measurements.svg" alt="Reply tokens saved in the three examples. Git command 73.1%, checkout fix 60%, release decision 28.1%." width="560">

Reply text only, measured with `o200k_base`. The bars show the percentage removed.

| Reply | Before | After | Tokens saved |
| --- | ---: | ---: | --- |
| Git command | 26 | 7 | 73.1% |
| Checkout fix | 40 | 16 | 60.0% |
| Release decision | 32 | 23 | 28.1% |

### Log previews

The helper keeps the full file available locally. These synthetic examples show why it makes sense to preview a long build log and read a short error directly.

| Input | Original | Preview | Change |
| --- | ---: | ---: | ---: |
| One-line failure | 3 | 37 | 34 extra tokens |
| Mixed build log | 643 | 63 | 90.2% fewer |
| 1,000 repeated warnings and a failure | 5,003 | 74 | 98.5% fewer |

<details>
<summary>How much does loading the skill cost?</summary>

Loading the full instructions once takes **799 tokens** with the `o200k_base` tokenizer. Each mixed build log above saves 580 tokens. In this example, the second log covers the cost of loading the skill.

| Mixed logs read | Raw logs | One skill load + previews | Change |
| ---: | ---: | ---: | ---: |
| 1 | 643 | 862 | 34.1% more |
| 2 | 1,286 | 925 | 28.1% less |
| 5 | 3,215 | 1,114 | 65.3% less |
| 10 | 6,430 | 1,429 | 77.8% less |

This projection counts only log text and one skill load. It assumes each preview answers the question without further reads. Tool calls, other messages, reasoning, and cache behavior can change the result.

Using fewer tokens per task may help a usage allowance last longer. The skill cannot raise account limits. Loading instructions, running tools, and retrieving more details also cost context. These examples measure text only. [Reproduce the counts](docs/token-reducer.md#what-the-measurements-mean) or [compare full sessions](docs/token-reducer.md#measure-token-use).

</details>

## Adding a skill

Keep each skill self-contained in `skills/<name>/` with a `SKILL.md` entry point. Put longer examples and benchmarks in `docs/<name>.md`. Add one row to the catalog with the use case, guide, and any dependencies. Keep runtime requirements separate from development tools.

Run the current tests from the repository root with `python -B -m unittest discover -s tests`.
