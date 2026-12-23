![Agent Skills by BRANDZ0](assets/catalog.svg)

Portable skills for agents that support [SKILL.md](https://agentskills.io). Pick a skill, inspect its instructions, and install just that folder.

[Browse skills](#skills) · [Install](#install) · [See measurements](#what-token-reducer-saves) · [Download ZIP](https://github.com/BRANDZ0/agent-skills/archive/refs/heads/main.zip)

## Skills

| Skill | What it does | Requirements |
| --- | --- | --- |
| **[Token Reducer](docs/token-reducer.md)** | Reduces unnecessary tokens throughout everyday work, from quick questions to complex changes. Keeps requested detail, evidence, and verification intact. | Instructions work on their own. Optional Python 3.8+ log helper. |

Use **Adaptive** as your everyday default in any compatible agent. It trims repetitive answers, reuses current findings, and filters noisy output. Ask for a full explanation whenever you need one.

[Compare example replies](#before-and-after) or [install the skill](#install).

## Before and after

![Three example replies. The Git command drops from 26 to 7 tokens, the test report from 40 to 16, and the deployment decision from 32 to 23.](assets/reply-comparison.svg)

**53% fewer reply tokens across these three examples** (98 to 46). These are hand-written comparisons. Actual replies vary by agent and task. The deployment example keeps the reason to wait and the next check.

**Token Reducer saved 90.2% of the tokens in a simulated build log and 98.5% in a log dominated by repeated warnings.** These figures compare raw logs with previews. Full-session savings depend on how much of your work involves noisy output.

## Install

1. [Download the ZIP](https://github.com/BRANDZ0/agent-skills/archive/refs/heads/main.zip) and extract it, or clone this repository.
2. Import the individual folder under [skills/](skills/) into your agent. For manual installation, copy that folder to your agent's skills directory. Keep its scripts and references together.
3. Start a fresh session and select the skill. [Example installation paths for Claude Code and Codex](docs/token-reducer.md#install-token-reducer).

## Try Token Reducer

> Use Token Reducer in adaptive mode throughout this session. Keep answers concise, avoid repeated reads, and preserve all required checks.

If your agent supports persistent instructions, add that preference there to use it across sessions.

**Adaptive** chooses the level of detail for each task. **Terse** keeps replies short. **Detailed** explains decisions while still filtering irrelevant tool output. Switch in plain language whenever you like.

[Read the instructions](skills/token-reducer/SKILL.md) · [See the debugging workflow](docs/token-reducer.md#how-it-works) · [Inspect the helper](skills/token-reducer/scripts/focus.py)

## What Token Reducer saves

![Token counts before and after. Written reply 40 to 16. One-line failure 3 to 37. Mixed build log 643 to 63. Repeated warning 5003 to 74.](assets/measurements.svg)

| Example | Original | Preview or rewrite | Token savings |
| --- | ---: | ---: | ---: |
| Written reply | 40 | 16 | 24 (60.0%) |
| Mixed build log | 643 | 63 | 580 (90.2%) |
| 1,000 repeated warnings and a failure | 5,003 | 74 | 4,929 (98.5%) |
| One-line failure | 3 | 37 | 34 extra tokens |

The first pair compares two hand-written replies. The others measure the local helper on synthetic logs. **A one-line failure is cheaper to read directly.** On larger logs, the helper can show the failure and group repeated warnings while leaving the original file available.

### When does the skill pay for itself?

Loading the full instructions once takes **799 tokens** with the `o200k_base` tokenizer. Each mixed build log above saves 580 tokens. In this example, the second log covers the cost of loading the skill.

| Mixed logs read | Raw logs | One skill load + previews | Change |
| ---: | ---: | ---: | ---: |
| 1 | 643 | 862 | 34.1% more |
| 2 | 1,286 | 925 | 28.1% less |
| 5 | 3,215 | 1,114 | 65.3% less |
| 10 | 6,430 | 1,429 | 77.8% less |

This projection counts only log text and one skill load. It assumes each preview answers the question without further reads. Tool calls, other messages, reasoning, and cache behavior can change the result.

Using fewer tokens per task may help a usage allowance last longer. The skill cannot raise account limits. Loading instructions, running tools, and retrieving more details also cost context. These examples measure text only. [Reproduce the counts](docs/token-reducer.md#what-the-measurements-mean) or [compare full sessions](docs/token-reducer.md#measure-token-use).

## Adding a skill

Keep each skill self-contained in `skills/<name>/` with a `SKILL.md` entry point. Put longer examples and benchmarks in `docs/<name>.md`. Add one row to the catalog with the use case, guide, and any dependencies. Keep runtime requirements separate from development tools.

Run the current tests from the repository root with `python -B -m unittest discover -s tests`.
