# Unslop UI · Before you install

**You can read the [main instructions](../skills/unslop-ui/SKILL.md) and [guides](../skills/unslop-ui/references) on GitHub without installing anything.** To try one, paste a reviewed excerpt into a chat and ask for a design critique without tools or file edits. This adds no plugin, scripts, hooks or updater. Your chat provider still processes the conversation.

## What runs automatically?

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

## What else can happen?

- **Agent work.** Instructions can influence which tools the agent uses. With your existing permissions it may inspect files, edit a project or run [Python and Blender helpers](../skills/unslop-ui/scripts). For example, [tree_blockout.py](../skills/unslop-ui/scripts/tree_blockout.py) can save a Blender file. Neither hook runs these helpers directly.
- **External services.** A connected service such as Meshy or ElevenLabs may receive supplied assets or text and spend credits when used. Keep approvals on, check the destination and files before uploads, and try a disposable project without secrets first.
- **Updates.** Installation and updates can contact GitHub and replace instructions or executable code. Claude's optional marketplace setting covers all installed plugins from `brandz0-skills`. Supported Codex Git installs can refresh at startup. For manual review, stick to copied excerpts from a specific commit. On GitHub press **y** on a file to save its permanent link. [Update options](updating.md) · [Repository changes](https://github.com/BRANDZ0/agent-skills/commits/main/)
- **Stop using it.** Disable or uninstall Unslop UI in the host plugin manager, start a fresh session and verify its entries are gone or inactive in `/hooks`. Remove any separately copied instructions or standalone installation too. Disabling a plugin does not undo earlier project edits or uploads.

## Verify the disclosure

After reviewing [the test](../tools/test_unslop_trust.py), run `python -I tools/test_unslop_trust.py` from a repository checkout. It compares the documented commands with the two hook definitions without executing them. This checks consistency only. It cannot certify future versions, third-party tools or agent behavior.

[Claude Code hooks](https://code.claude.com/docs/en/hooks) · [Codex hooks](https://developers.openai.com/codex/hooks) · [Installation guide](unslop-ui.md#install)
