<img src="assets/catalog.svg" alt="Agent Skills by BRANDZ0" width="620">

Pick a skill and copy its prompt into your coding agent. Each folder works independently.

| Skill | What it helps with | Explore |
| --- | --- | --- |
| [Unslop UI](#unslop-ui) | Design websites, game interfaces, and 3D assets around how people use them. | [Visual examples](docs/unslop-ui.md#visual-examples) · [Guide](docs/unslop-ui.md) |
| [Token Reducer](#token-reducer) | Use fewer tokens in everyday work while keeping requested detail and required checks. | [Reply examples](docs/token-reducer.md#before-and-after) · [Benchmarks](docs/token-reducer.md#token-counts) |

## Install

Copy one block below to install the skill in your current project. **Just trying it out?** Replace the first line with `Use this skill for this chat only. Do not install it.` If your agent cannot open GitHub links or install skills, use the [manual steps](#manual-install).

### Unslop UI

```text
Install this skill for the current project and use it for design work.
https://github.com/BRANDZ0/agent-skills/tree/main/skills/unslop-ui

Read SKILL.md. If installing, include the references.
Tell me whether it is active or needs a new session.
```

<img src="assets/unslop-web.svg" width="660" alt="A print shop landing page compared with a schedule where visitors choose a press and time.">

[Game HUD example](docs/unslop-ui.md#approaching-a-turn) · [Try a design brief](docs/unslop-ui.md#try-it) · [Source](skills/unslop-ui/)

### Token Reducer

```text
Install this skill for the current project and use adaptive mode.
https://github.com/BRANDZ0/agent-skills/tree/main/skills/token-reducer

Read SKILL.md. If installing, include the references and scripts.
Tell me whether it is active or needs a new session.
```

<img src="assets/reply-comparison.svg" width="540" alt="Token Reducer trims a staged-files answer to the command git diff --cached --name-only.">

[Compare reply modes](docs/token-reducer.md) · [Measure savings](docs/token-reducer.md#measure-token-use) · [Source](skills/token-reducer/)

## Manual install

1. [Download the ZIP](https://github.com/BRANDZ0/agent-skills/archive/refs/heads/main.zip) and extract it.
2. Open [skills/](skills/). Import the individual skill folder into your agent or copy it into the project's skills directory.
3. Check that the folder contains `SKILL.md` directly. Start a fresh session and ask your agent to use the skill by name.

| Project | Example destination |
| --- | --- |
| Codex | `.agents/skills/unslop-ui/SKILL.md` |
| Claude Code | `.claude/skills/unslop-ui/SKILL.md` |

For Token Reducer, substitute `token-reducer` for `unslop-ui`. Other agents may use a different directory. Both skills work as instructions. Only the optional [log helper](skills/token-reducer/scripts/focus.py) requires Python 3.8+.
