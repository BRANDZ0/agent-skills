# Agent Skills

Reusable instructions for Claude Code and Codex. Each skill lives in its own folder, so you can read it, install it, or adapt it independently.

[Install TokenFlow](#install-tokenflow) · [Try it](#try-it) · [How it works](#how-it-works) · [Measure token use](#measure-token-use)

![TokenFlow keeps the full log local, extracts the relevant failure, and returns to the original log if the agent needs more evidence.](assets/tokenflow.svg)

## TokenFlow

A failing test can bury a useful error in pages of output. **TokenFlow helps your coding agent find the evidence it needs without repeatedly loading the entire log or repository.** It guides the agent to expand its search when the first excerpt leaves questions unanswered.

[Read the skill](skills/tokenflow/SKILL.md) · [Inspect the PowerShell and Bash examples](skills/tokenflow/references/logs.md)

## Install TokenFlow

[Download the repository ZIP](https://github.com/BRANDZ0/agent-skills/archive/refs/heads/main.zip) and extract it. Copy the entire [tokenflow](skills/tokenflow) folder from inside `skills/` to **one** destination for your agent.

| Agent | Only this project | All your projects |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/tokenflow/` | `~/.claude/skills/tokenflow/` |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/tokenflow/` | `~/.agents/skills/tokenflow/` |

Project paths start at your repository root. On Windows, `~` means your user folder, usually `C:\Users\YourName`. Check that `SKILL.md` sits directly inside the destination, then start a fresh session.

No additional packages, API keys, or background services are required. To uninstall, remove the copied skill folder.

## Try it

Choose a failing test in your project and replace `checkout` with its name.

**Claude Code**

```text
/tokenflow Investigate the failing checkout test. Find the cause, fix it, and report which checks passed or failed.
```

**Codex**

```text
$tokenflow Investigate the failing checkout test. Find the cause, fix it, and report which checks passed or failed.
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

| Where tokens accumulate | What TokenFlow asks the agent to do |
| --- | --- |
| Repeated repository searches | Start from a symbol or failing line, then follow callers and tests. Refresh findings after relevant edits. |
| Long builds and test logs | Keep the original output available. Group repeated messages while retaining distinct failures, warnings, skipped checks, and exit status. |
| Long-running tasks | Preserve decisions, source locations, verified results, and open questions in an authorized handoff. |
| Final answers | Explain the result and remaining risks once. Provide full details when requested. |

TokenFlow is a Markdown skill. It guides agent decisions and can use tools already available in your environment. It does not intercept terminal output, create a code index, or save conversations automatically.

## Measure token use

**No savings percentage has been established.** Short tasks can cost more because the agent has to read the skill. Start with a task that involves noisy output or repeated searches.

1. Run the same prompt with and without TokenFlow in separate, fresh sessions. Use the same starting commit, model, tools, and test data.
2. Check both solutions against the same requirements and tests. Record missing work or new regressions.
3. Compare full-session input and output tokens. Record cached input separately if available, avoiding double counting. Repeat the comparison to see how much results vary.

For runs that meet the same requirements, calculate the percentage change using `100 × (baseline tokens − TokenFlow tokens) / baseline tokens`. A negative result means TokenFlow used more tokens.
