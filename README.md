# Agent Skills by BRANDZ0

Portable coding skills for Claude Code and Codex.

## [TokenFlow](skills/tokenflow/SKILL.md)

Keep long coding sessions focused. TokenFlow guides the agent to trace relevant symbols, inspect large logs in excerpts, and reuse verified findings. It can expand to the full source whenever needed.

**[Read the skill](skills/tokenflow/SKILL.md)** · **[See log examples](skills/tokenflow/references/logs.md)**

### Install

Copy the entire [tokenflow folder](skills/tokenflow) into the location for your agent. Choose one scope per agent. Preserve any existing customizations.

| Agent | Project only | Personal |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/tokenflow/` | `~/.agents/skills/tokenflow/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/tokenflow/` | `~/.claude/skills/tokenflow/` |

The destination should contain `SKILL.md` directly. Start a fresh session. No dependencies, environment variables, or API keys are required by the skill.

### Try it

**Codex** · `$tokenflow Trace the failing checkout test, fix the cause, and verify the change.`

**Claude Code** · `/tokenflow Trace the failing checkout test, fix the cause, and verify the change.`

### Measure the effect

Run the same task in fresh sessions with and without the skill, starting from the same revision and using the same model and tools. Compare total input and output tokens, cached usage, and test results. Check that both runs meet the same acceptance criteria.

TokenFlow provides instructions. It does not intercept commands, build an index, or store session history automatically. Savings vary by task and have not been benchmarked.
