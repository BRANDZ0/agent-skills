# Token Reducer

[Copy the install prompt](#install) · [Examples](#before-and-after) · [Token counts](#token-counts)

<img src="../assets/token-reducer.svg" alt="An expired session fixture was refreshed. Checkout passed. Full suite pending." width="580">

Choose a reply style in ordinary language. The default adapts to the task. Your agent decides how long instructions stay active.

| Mode | Example request | Expected behavior |
| --- | --- | --- |
| Adaptive | Use Token Reducer to fix checkout. | Result, evidence, remaining risk |
| Terse | Keep Token Reducer terse for this session. | Short clauses and exact commands |
| Detailed | Explain the cause in detail. | Full explanation with focused tool reads |

Say `normal replies` to restore your usual style or `stop Token Reducer` to stop the workflow. These are conversational instructions, not registered commands.

A failing test can bury a useful error in pages of output. **Token Reducer helps your coding agent find the evidence it needs without repeatedly loading the entire log or repository.** It guides the agent to expand its search when the first excerpt leaves questions unanswered.

[Read the skill](../skills/token-reducer/SKILL.md) · [Inspect the PowerShell and Bash examples](../skills/token-reducer/references/logs.md)

## Install

[Update options](updating.md) | [Follow this skill in an Atom reader](https://github.com/BRANDZ0/agent-skills/commits/main/skills/token-reducer.atom)

**Claude Code** supports [opt-in automatic updates](updating.md#claude-code). Run these commands inside Claude Code, adding the marketplace only once.

```text
/plugin marketplace add BRANDZ0/agent-skills
/plugin install token-reducer@brandz0-skills
```

**Other compatible agents** can use the [Skills CLI](updating.md#skills-cli) for tracked project installs.

```sh
npx skills add BRANDZ0/agent-skills --skill token-reducer
```

### Install by prompt

Choose one install method to avoid duplicate copies. For managed updates, use the options above.


Copy this prompt into your agent. For a single chat, replace the first line with `Use this skill for this chat only. Do not install it.`

```text
Install this skill for the current project and use adaptive mode.
https://github.com/BRANDZ0/agent-skills/tree/main/skills/token-reducer

Read SKILL.md. If installing, include the references and scripts.
Tell me whether it is active or needs a new session.
```

### Manual setup

[Download the repository ZIP](https://github.com/BRANDZ0/agent-skills/archive/refs/heads/main.zip) and extract it. Use your agent's skill importer or copy the entire [token-reducer](../skills/token-reducer/) folder from inside `skills/` to your agent's skill discovery directory. Keep the references and scripts alongside the skill. Follow your host's instructions for discovery and activation.

These are two example layouts. Other agents may use different directories or import a folder directly.

| Agent | Only this project | All your projects |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/token-reducer/` | `~/.claude/skills/token-reducer/` |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/token-reducer/` | `~/.agents/skills/token-reducer/` |

Project paths start at your repository root. On Windows, `~` means your user folder, usually `C:\Users\YourName`. Check that `SKILL.md` sits directly inside the destination, then start a fresh session.

The core instructions work without Python, an MCP server, or API keys. The optional log helper requires Python 3.8+ and permission to run local scripts. To uninstall, remove the copied skill folder.

## Try it

Select Token Reducer in your agent and try this prompt. Replace `checkout` with the name of a failing test in your project.

> Use Token Reducer to trace the first incorrect value in the checkout test. Compare it with a passing case, fix the cause, and verify the affected paths.

If your agent supports explicit shortcuts, here are two examples.

**Claude Code**

```text
/token-reducer Investigate the failing checkout test. Find the cause, fix it, and report which checks passed or failed.
```

**Codex**

```text
$token-reducer Investigate the failing checkout test. Find the cause, fix it, and report which checks passed or failed.
```

## How it works

Suppose a checkout test expects HTTP 200 and receives 401. The status code tells you where to start. It doesn't tell you whether the session expired, the test fixture changed, or the route now requires a different permission.

```mermaid
flowchart TD
    A["Checkout test returns 401"] --> B["Read the failing assertion and setup"]
    B --> C{"Can we explain the 401?"}
    C -- No --> D["Trace the session fixture and auth checks"]
    D --> E["Read the relevant source or wider log excerpt"]
    E --> C
    C -- Yes --> F["Test the explanation and fix the cause"]
    F --> G["Rerun checkout and affected checks"]
    G --> H{"Results match expectations?"}
    H -- No --> B
    H -- Yes --> I["Report the change and verification"]
```

The agent should also report any blocker or unresolved failure if it cannot finish the investigation.

| Where tokens accumulate | What Token Reducer asks the agent to do |
| --- | --- |
| Repeated repository searches | Start from a symbol or failing line, then follow callers and tests. Refresh findings after relevant edits. |
| Long builds and test logs | Keep the original output available. Group repeated messages while retaining distinct failures, warnings, skipped checks, and exit status. |
| Long-running tasks | Preserve decisions, source locations, verified results, and open questions in an authorized handoff. |
| Final answers | Explain the result and remaining risks once. Provide full details when requested. |

## Keep implementations small

Token Reducer checks for existing behavior, project helpers, platform features and installed packages before adding code. It reviews the final diff for speculative options, wrappers, and dependencies. Required security, accessibility, compatibility, and tests take priority over reducing line count.

For example, when adding a CSV download, check for a supported exporter that handles quotes and newlines before writing one. A shorter implementation that corrupts a field fails the task.

[Engineering decisions and review](../skills/token-reducer/references/engineering.md) also covers technical debt, repository audits and PR handoffs. Ask for those explicitly when needed.

## Inspect a log locally

The optional [focus helper](../skills/token-reducer/scripts/focus.py) reads an existing file without modifying it. From the Token Reducer folder, run these commands against a log you can safely inspect.

```sh
python scripts/focus.py run.log
python scripts/focus.py run.log --rank checkout timeout --limit 3
python scripts/focus.py run.log --find "checkout" --limit 5
python scripts/focus.py run.log --lines 40 65
```

Ranked search returns lines matching the most distinct terms first, with earlier lines winning ties. It scans the file once and keeps only the requested number of matches. Short summaries can pass through directly. The preview groups repeated diagnostics and shows their first and last line numbers. Search returns matching lines and a continuation when more remain. Range mode recovers the original text around a match. The helper does not intercept commands or decide whether a test passed.

## Before and after

These three hand-written examples use **53% fewer reply tokens** in total, from 98 to 46. Actual replies vary by agent.

<img src="../assets/reply-comparison.svg" alt="Token Reducer removes the introduction and keeps the exact command, git diff --cached --name-only." width="580">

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

<img src="../assets/measurements.svg" alt="Reply tokens saved in the three examples. Git command 73.1%, checkout fix 60%, release decision 28.1%." width="560">

Reply text only, measured with `o200k_base`. The bars show the percentage removed.

| Reply | Before | After | Tokens saved |
| --- | ---: | ---: | --- |
| Git command | 26 | 7 | 73.1% |
| Checkout fix | 40 | 16 | 60.0% |
| Release decision | 32 | 23 | 28.1% |

### Log previews

<img src="../assets/log-savings.svg" width="560" alt="Synthetic log preview savings. One-line error 0%, mixed build log 94.2%, repeated warnings 99.1%.">

The helper keeps the full log available locally. The bars measure only the text removed from these synthetic logs. For a one-line error, reading it directly saves a tool call.

| Input | Original | Preview | Change |
| --- | ---: | ---: | ---: |
| One-line failure | 3 | 3 | No change |
| Mixed build log | 643 | 37 | 94.2% fewer |
| 1,000 repeated warnings and a failure | 5,003 | 44 | 99.1% fewer |

<details>
<summary>How much does loading the skill cost?</summary>

Loading the full instructions once takes **569 tokens** with the `o200k_base` tokenizer. Each mixed build log above saves 606 tokens. The first example saves 37 tokens after one instruction load, before other costs.

| Mixed logs read | Raw logs | One skill load + previews | Change |
| ---: | ---: | ---: | ---: |
| 1 | 643 | 606 | 5.8% less |
| 2 | 1,286 | 643 | 50.0% less |
| 5 | 3,215 | 754 | 76.5% less |
| 10 | 6,430 | 939 | 85.4% less |

This projection counts only log text and one skill load. It assumes each preview answers the question without further reads. Tool calls, other messages, reasoning, and cache behavior can change the result.

Using fewer tokens per task may help a usage allowance last longer. The skill cannot raise account limits. Loading instructions, running tools, and retrieving more details also cost context. These examples measure text only. [Reproduce the counts](#what-the-measurements-mean) or [compare full sessions](#measure-token-use).

</details>

## What the measurements mean

[See the reply comparisons and measured token counts](#before-and-after). The examples count the reply text without the diff markers or line wrapping.

The log measurements use synthetic inputs. The short input is one failure. The mixed log contains 120 build messages, ten identical warnings, and a failure. The repeated log contains 1,000 identical warnings and a failure. Each preview retained the failure. Individual build messages remain in the original file.

**Read small results directly.** Even a short preview takes a tool call. Loading the full skill also costs 569 tokens in this snapshot. Whether the agent loads it once or repeatedly depends on the host. Follow-up reads, tool calls, and reasoning are excluded from the chart.

Reproduce from the repository root with Python and optional benchmark dependency `tiktoken==0.8.0`. Run `python -B tests/measure.py` using [this script](../tests/measure.py). The first run may download the tokenizer vocabulary.

### Where the techniques come from

These projects informed the design. Token Reducer uses its own instructions and implementation. No linked project is required.

| Technique | Token Reducer implementation | References |
| --- | --- | --- |
| Rank local matches | [Single-pass retrieval by distinct search terms](../skills/token-reducer/scripts/focus.py) | [Token Reducer](https://github.com/Madhan230205/token-reducer), [Context Mode](https://github.com/mksglu/context-mode) |
| Reuse current project facts | [Working maps and version-aware retrieval](../skills/token-reducer/references/navigation.md) | [TokenSaver](https://github.com/thinkofuture/TokenSaver), [Graphify](https://github.com/Graphify-Labs/graphify), [Codebase Memory](https://github.com/DeusData/codebase-memory-mcp), [Context7](https://github.com/upstash/context7) |
| Adapt detail to the request | [Reply modes and verification](../skills/token-reducer/SKILL.md) | [Token Saver](https://github.com/SiruGao/token-saver), [Token Efficient](https://github.com/get-zeked/token-efficient) |
| Filter and retrieve | [Local previews, literal search, full ranges](../skills/token-reducer/references/logs.md) | [RTK](https://github.com/rtk-ai/rtk), [Context Mode](https://github.com/mksglu/context-mode) |
| Follow dependencies | [Trace definitions, callers, and runtime bindings](../skills/token-reducer/references/navigation.md) | [Serena](https://github.com/oraios/serena), [CodeGraph](https://github.com/colbymchenry/codegraph) |
| Resume work | [Recover decisions, rejected approaches, and pending checks](../skills/token-reducer/references/handoff.md) | [Claude Mem](https://github.com/thedotmack/claude-mem), [Planning with Files](https://github.com/OthmanAdi/planning-with-files), [Context Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) |
| Select and review the smallest complete solution | [Reuse, dependency decisions, diff review and debt triage](../skills/token-reducer/references/engineering.md) | [Ponytail](https://github.com/DietrichGebert/ponytail), [Karpathy Guidelines](https://github.com/multica-ai/andrej-karpathy-skills) |
| Keep edits and replies focused | [Compare a working case, test a hypothesis, and preserve exact details](../skills/token-reducer/SKILL.md) | [Superpowers](https://github.com/obra/superpowers), [Caveman](https://github.com/JuliusBrussee/caveman) |

Token Reducer can use an existing symbol index or memory service. It does not build a graph or store conversations automatically.

Run the [helper tests](../tests/test_focus.py) from the repository root with `python -B -m unittest discover -s tests`.

## Measure token use

**Full-session savings have not been measured.** See the [preview results and overhead calculations](#token-counts). Short tasks can cost more because the agent has to read the skill. Start with a task that involves noisy output or repeated searches.

1. Run the same prompt with and without Token Reducer in separate, fresh sessions. Use the same starting commit, model, tools, and test data.
2. Check both solutions against the same requirements and tests. Record missing work or new regressions.
3. Compare full-session input and output tokens. Record cached input separately if available, avoiding double counting. Repeat the comparison to see how much results vary.

For runs that meet the same requirements, calculate the percentage change using `100 × (baseline tokens − Token Reducer tokens) / baseline tokens`. A negative result means Token Reducer used more tokens.
