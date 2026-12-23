![Agent Skills by BRANDZ0](assets/catalog.svg)

Portable skills for agents that support [SKILL.md](https://agentskills.io). Pick a skill, inspect its instructions, and install just that folder.

[Browse skills](#skills) · [Install](#install) · [See measurements](#what-token-reducer-saves) · [Download ZIP](https://github.com/BRANDZ0/agent-skills/archive/refs/heads/main.zip)

## Skills

| Skill | Use it when | Requirements |
| --- | --- | --- |
| **[Token Reducer](docs/token-reducer.md)** | Replies run long, the agent keeps reading the same files, or build logs crowd out the useful details. | Instructions work on their own. Optional Python 3.8+ log helper. |

**Token Reducer saved 90.2% of the tokens in a simulated build log and 98.5% in a log dominated by repeated warnings.** These figures compare raw logs with previews. Full-session savings depend on how much of your work involves noisy output.

## Install

1. [Download the ZIP](https://github.com/BRANDZ0/agent-skills/archive/refs/heads/main.zip) and extract it, or clone this repository.
2. Import the individual folder under [skills/](skills/) into your agent. For manual installation, copy that folder to your agent's skills directory. Keep its scripts and references together.
3. Start a fresh session and select the skill. [Example installation paths for Claude Code and Codex](docs/token-reducer.md#install-token-reducer).

## Try Token Reducer

> Use Token Reducer in terse mode for this session. Investigate the failing checkout test, fix the cause, and tell me what you verified.

A concise result might read like this.

> Expired session fixture. Refreshed it. Checkout passed. Full suite pending.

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

Loading the full instructions once takes **798 tokens** with the `o200k_base` tokenizer. Each mixed build log above saves 580 tokens. In this example, the second log covers the cost of loading the skill.

| Mixed logs read | Raw logs | One skill load + previews | Change |
| ---: | ---: | ---: | ---: |
| 1 | 643 | 861 | 33.9% more |
| 2 | 1,286 | 924 | 28.1% less |
| 5 | 3,215 | 1,113 | 65.4% less |
| 10 | 6,430 | 1,428 | 77.8% less |

This projection counts only log text and one skill load. It assumes each preview answers the question without further reads. Tool calls, other messages, reasoning, and cache behavior can change the result.

Using fewer tokens per task may help a usage allowance last longer. The skill cannot raise account limits. Loading instructions, running tools, and retrieving more details also cost context. These examples measure text only. [Reproduce the counts](docs/token-reducer.md#what-the-measurements-mean) or [compare full sessions](docs/token-reducer.md#measure-token-use).

## Adding a skill

Keep each skill self-contained in `skills/<name>/` with a `SKILL.md` entry point. Put longer examples and benchmarks in `docs/<name>.md`. Add one row to the catalog with the use case, guide, and any dependencies. Keep runtime requirements separate from development tools.

Run the current tests from the repository root with `python -B -m unittest discover -s tests`.
