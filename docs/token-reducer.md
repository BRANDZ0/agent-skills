# Token Reducer

Choose a reply style in ordinary language. The default adapts to the task. Your agent decides how long instructions stay active.

| Mode | Example request | Expected behavior |
| --- | --- | --- |
| Adaptive | Use Token Reducer to fix checkout. | Result, evidence, remaining risk |
| Terse | Keep Token Reducer terse for this session. | Short clauses and exact commands |
| Detailed | Explain the cause in detail. | Full explanation with focused tool reads |

Say `normal replies` to restore your usual style or `stop Token Reducer` to stop the workflow. These are conversational instructions, not registered commands.

![From a full log to a verified fix](../assets/token-reducer.svg)

A failing test can bury a useful error in pages of output. **Token Reducer helps your coding agent find the evidence it needs without repeatedly loading the entire log or repository.** It guides the agent to expand its search when the first excerpt leaves questions unanswered.

[Read the skill](../skills/token-reducer/SKILL.md) · [Inspect the PowerShell and Bash examples](../skills/token-reducer/references/logs.md)

## Install Token Reducer

[Download the repository ZIP](https://github.com/BRANDZ0/agent-skills/archive/refs/heads/main.zip) and extract it. Use your agent's skill importer or copy the entire [token-reducer](../skills/token-reducer/) folder from inside `skills/` to your agent's skill discovery directory. Keep the references and scripts alongside the skill. Follow your host's instructions for discovery and activation.

These are two example layouts. Other agents may use different directories or import a folder directly.

| Agent | Only this project | All your projects |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/` | `~/.claude/` |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/` | `~/.agents/` |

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

## Inspect a log locally

The optional [focus helper](../skills/token-reducer/scripts/focus.py) reads an existing file without modifying it. From the Token Reducer folder, run these commands against a log you can safely inspect.

```sh
python scripts/focus.py run.log
python scripts/focus.py run.log --find "checkout" --limit 5
python scripts/focus.py run.log --lines 40 65
```

The preview groups repeated diagnostics and shows their first and last line numbers. Search returns matching lines and a continuation when more remain. Range mode recovers the original text around a match. The helper does not intercept commands or decide whether a test passed.

## What the measurements mean

![Token counts for a written example and three synthetic log previews](../assets/measurements.svg)

The first row compares two hand-written answers to the same fictional incident.

> I found that the checkout test was failing because the session fixture had expired. I refreshed the fixture and ran the checkout test again. It passed, but I have not run the full test suite yet.

> Expired session fixture. Refreshed it. Checkout passed. Full suite pending.

The other rows measure helper output. The short input is one failure. The mixed log contains 120 build messages, ten identical warnings, and a failure. The repeated log contains 1,000 identical warnings and a failure. Each preview retained the failure. Individual build messages remain in the original file.

**Read small results directly.** The helper adds counts and locations. Loading the full skill also costs 798 tokens in this snapshot. Whether the agent loads it once or repeatedly depends on the host. Follow-up reads, tool calls, and reasoning are excluded from the chart.

Reproduce from the repository root with Python and optional benchmark dependency `tiktoken==0.8.0`. Run `python -B tests/measure.py` using [this script](../tests/measure.py). The first run may download the tokenizer vocabulary.

### Where the techniques come from

These projects informed the design. Token Reducer uses its own instructions and implementation. No linked project is required.

| Technique | Token Reducer implementation | References |
| --- | --- | --- |
| Filter and retrieve | [Local previews, literal search, full ranges](../skills/token-reducer/references/logs.md) | [RTK](https://github.com/rtk-ai/rtk), [Context Mode](https://github.com/mksglu/context-mode) |
| Follow dependencies | [Trace definitions, callers, and runtime bindings](../skills/token-reducer/references/navigation.md) | [Serena](https://github.com/oraios/serena), [CodeGraph](https://github.com/colbymchenry/codegraph) |
| Resume work | [Recover decisions, rejected approaches, and pending checks](../skills/token-reducer/references/handoff.md) | [Claude Mem](https://github.com/thedotmack/claude-mem), [Planning with Files](https://github.com/OthmanAdi/planning-with-files), [Context Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) |
| Keep edits and replies focused | [Compare a working case, test a hypothesis, and preserve exact details](../skills/token-reducer/SKILL.md) | [Superpowers](https://github.com/obra/superpowers), [Karpathy Guidelines](https://github.com/multica-ai/andrej-karpathy-skills), [Ponytail](https://github.com/DietrichGebert/ponytail), [Caveman](https://github.com/JuliusBrussee/caveman) |

Token Reducer can use an existing symbol index or memory service. It does not build a graph or store conversations automatically.

Run the [helper tests](../tests/test_focus.py) from the repository root with `python -B -m unittest discover -s tests`.

## Measure token use

**Full-session savings have not been measured.** See the [preview results and overhead calculations](../README.md#what-token-reducer-saves). Short tasks can cost more because the agent has to read the skill. Start with a task that involves noisy output or repeated searches.

1. Run the same prompt with and without Token Reducer in separate, fresh sessions. Use the same starting commit, model, tools, and test data.
2. Check both solutions against the same requirements and tests. Record missing work or new regressions.
3. Compare full-session input and output tokens. Record cached input separately if available, avoiding double counting. Repeat the comparison to see how much results vary.

For runs that meet the same requirements, calculate the percentage change using `100 × (baseline tokens − Token Reducer tokens) / baseline tokens`. A negative result means Token Reducer used more tokens.
