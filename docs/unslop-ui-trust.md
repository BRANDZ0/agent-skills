# Unslop UI · Before you install

**You can read the [main instructions](../skills/unslop-ui/SKILL.md) and [guides](../skills/unslop-ui/references) on GitHub without installing anything.** To try one, paste a reviewed excerpt into a chat and ask for a design critique without tools or file edits. This adds no plugin, scripts, hooks or updater. Your chat provider still processes the conversation.

## What runs automatically?

**Separate from the hooks**, the agent can run an on-use update check during relevant tasks. See [what leaves the machine](#on-use-notices) and how to disable it.

| When enabled | What the command does | What it saves |
| --- | --- | --- |
| Claude Code and Codex plugin, every prompt including unrelated ones | Prints the same reminder for the agent to decide relevance. Adds a little context each turn. | Nothing |
| Claude Code marketplace plugin, fresh startup | Attempts to create the plugin data folder and a marker. Shows an optional update tip only when the marker is first created. | Empty `unslop-update-tip-v1` directory under `$CLAUDE_PLUGIN_DATA` |

The host can pass prompt or session data to a command on standard input. **These two commands ignore that input.** Neither makes a network request, reads project files, asks for credentials, grants permissions or changes update settings. The host may keep its own logs. Clearing plugin data can make the tip appear again.

## Inspect the commands

Compare these with the installed version in `/hooks`. If they differ, check the exact revision before trusting them. These are for inspection only.

[Prompt reminder](../skills/unslop-ui/hooks/hooks.json) · [Codex manifest](../skills/unslop-ui/.codex-plugin/plugin.json)

```sh
echo "For creative, game, UI, asset, animation or audio tasks and related follow-ups, use the installed unslop-ui skill now. Check its full guide catalog and apply all relevant practices through delivery. Preserve the requested scope and format. Skip unrelated work."
```

[Claude startup tip](../.claude-plugin/marketplace.json) under the `unslop-ui` entry

```sh
if [ -n "$CLAUDE_PLUGIN_DATA" ] && mkdir -p "$CLAUDE_PLUGIN_DATA" 2>/dev/null && mkdir "$CLAUDE_PLUGIN_DATA/unslop-update-tip-v1" 2>/dev/null; then printf '%s\n' '{"systemMessage":"Unslop UI update tip: Auto-update is optional. Review commands in /hooks. Open /plugin > Marketplaces > brandz0-skills > Auto-update. This updates all plugins you installed from that marketplace. It won’t install others."}'; fi
```

## Private project memory

On relevant tasks the agent can [check the local lesson index](../skills/unslop-ui/scripts/project_memory.py) without creating storage. Once enabled for a project, the agent can save concise corrections, preferences, decisions and regression checks as plain Markdown under ~/.unslop-ui/lessons/ outside the project. The directory name hashes the project path and profile. Files are not encrypted. The helper makes no network requests and reads no chat history. Notes read by the agent can enter the active model context and host logs. Keep sensitive information out of notes. Use a private account.

Set UNSLOP_UI_MEMORY=off to stop the helper without deleting notes. Ask the agent to forget a topic or clear that project's notes. [Workflow and limits](../skills/unslop-ui/references/learning.md). Neither prompt hook reads or writes these notes.

## What else can happen?

- **Agent work.** Instructions can influence which tools the agent uses. With your existing permissions it may inspect files, edit a project or run [Python and Blender helpers](../skills/unslop-ui/scripts). For example, [tree_blockout.py](../skills/unslop-ui/scripts/tree_blockout.py) can save a Blender file. Neither hook runs these helpers directly.
- **External services.** A connected service such as Meshy or ElevenLabs may receive supplied assets or text and spend credits when used. Keep approvals on, check the destination and files before uploads, and try a disposable project without secrets first.
- **Updates.** Installation and updates can contact GitHub and replace instructions or executable code. Claude's optional marketplace setting covers all installed plugins from `brandz0-skills`. Supported Codex Git installs can refresh at startup. For manual review, stick to copied excerpts from a specific commit. On GitHub press **y** on a file to save its permanent link. [Update options](updating.md) · [Repository changes](https://github.com/BRANDZ0/agent-skills/commits/main/)
- **Stop using it.** Disable or uninstall Unslop UI in the host plugin manager, start a fresh session and verify its entries are gone or inactive in `/hooks`. Remove any separately copied instructions or standalone installation too. Disabling a plugin does not undo earlier project edits or uploads.

## Verify the disclosure

After reviewing [the test](../tools/test_unslop_trust.py), run `python -I tools/test_unslop_trust.py` from a repository checkout. It compares the documented commands with the two hook definitions without executing them. This checks consistency only. It cannot certify future versions, third-party tools or agent behavior.

[Claude Code hooks](https://code.claude.com/docs/en/hooks) · [Codex hooks](https://developers.openai.com/codex/hooks) · [Installation guide](unslop-ui.md#install)

## On-use notices

[Inspect the Python checker](../skills/unslop-ui/scripts/check_updates.py). During relevant work the agent can run it once per session. It contacts the public GitHub API at most once per day per install for an automatic check, with up to six requests for commit and tree metadata. An explicit recheck bypasses the daily limit. GitHub sees ordinary request metadata including IP address, the fixed repository, skill path, public revisions and a fixed user agent. The helper never sends local fingerprints, prompts, project content or credentials. It reads selected installed skill files, compares normalized text locally and never executes fetched content.

The helper stores a timestamp, local payload fingerprint and matched or notified commit IDs under `~/.cache/unslop-ui/`, keyed by a hash of the installation path (managed plugin cache versions within a host profile share one key). Delete the cache to reset reminders. Set `UNSLOP_UI_UPDATE_CHECK=off` in the agent environment to disable these checks. This does not change the host's independent plugin update settings. No installed file is modified by the checker.
