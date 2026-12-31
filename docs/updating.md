# Keeping skills up to date

## Unslop UI notices on use

Claude Code and Codex share one checker. It remembers previously matched revisions separately per installation and reports a confirmed host refresh once with change highlights. A first run, missing history or cleared cache may have no prior revision for comparison. Run the checker by absolute path using Python 3.9+ and `-I` (Windows supports `py -3 -I`).

Once this revision is installed, the agent is instructed to check for updates during relevant work where Python 3.9+, network access and local cache writes are available. This is separate from automatic installation. Leave host auto-update off if you want to review each change. Existing copies without the helper need a one-time refresh. A copied prompt alone cannot check. No background service runs between sessions.

From the installed Unslop UI directory, `python -I scripts/check_updates.py --now` requests a fresh check. Set `UNSLOP_UI_UPDATE_CHECK=off` to disable it. See [privacy and cache details](unslop-ui-trust.md#on-use-notices). The check never installs anything. For a Claude marketplace installation, after accepting a notice use `claude plugin update unslop-ui@brandz0-skills` and reload. Use the matching install scope. For other methods see below.

Maintainers should use descriptive commit subjects when pushing skill changes to main. No version bump is needed. The checker compares packaged guide, configuration and script text against GitHub snapshots for the skill directory. It checks the latest snapshot and up to four previous ones, or a previously matched revision in the last 30 skill commits. It ignores unrelated repository changes. Unmatched copies are reported as different, including some customized, older, pinned or repackaged installs. Recent commit titles are highlights, not a complete changelog. No signature or file integrity guarantee is implied.

Choose one method per skill and scope. Updating a GitHub repository does not change folders copied onto someone else's computer.

| How you installed | How you get changes |
| --- | --- |
| [Claude Code marketplace](#claude-code) | Turn on automatic updates or update one plugin manually |
| [Codex Git marketplace](#codex-git-marketplace) | Supported clients refresh configured Git plugins on startup |
| [Unslop UI standalone launcher](#standalone-unslop-ui-launcher) | Check a tracked personal install before each wrapped launch |
| [Skills CLI](#skills-cli) | Check for changes, inspect the diff, then update a named skill |
| [Copied folder or one-time prompt](#copied-folders) | Subscribe to changes and refresh the copy after review |

## Follow a skill

Paste a feed URL into an Atom reader to receive notifications when the folder changes on `main`. Feeds do not install or execute code.

- [Security](https://github.com/BRANDZ0/agent-skills/commits/main/skills/security.atom)
- [Token Reducer](https://github.com/BRANDZ0/agent-skills/commits/main/skills/token-reducer.atom)
- [Unslop UI](https://github.com/BRANDZ0/agent-skills/commits/main/skills/unslop-ui.atom)

## Claude Code

Register the [marketplace](../.claude-plugin/marketplace.json) once, then install only the plugins you want. Use the exact command from each [skill guide](../README.md). For example:

```text
/plugin marketplace add BRANDZ0/agent-skills
/plugin install token-reducer@brandz0-skills
```

In `unslop-ui@brandz0-skills`, `unslop-ui` is the individual plugin and `brandz0-skills` is the shared marketplace. Installing a plugin does not install its siblings. The Unslop UI marketplace entry includes a one-time startup tip for Claude Code. The tip is informational and does not check or change the toggle.

For automatic updates, open `/plugin`, select **Marketplaces**, choose **brandz0-skills**, and enable auto-update. This setting covers every plugin you installed from this marketplace. Only enable it if you trust future changes, including scripts. Leave it off where each revision needs review.

Claude Code checks enabled marketplaces in the background after session startup. Use `/reload-plugins` after an update or start a fresh session. To refresh a plugin manually, use your terminal:

```sh
claude plugin update token-reducer@brandz0-skills
```

See [Claude Code plugin updates](https://code.claude.com/docs/en/plugins/install). Each plugin points to one skill folder. The marketplace uses Git revisions for versioning. A repository commit may refresh a plugin even if its own files did not change.

## Codex Git marketplace

For automatic startup refresh, install from the Git marketplace once. Skip steps already completed. Do not install over a second copy from the Skills CLI.

```sh
codex plugin marketplace add BRANDZ0/agent-skills
codex plugin add unslop-ui@brandz0-skills
```

Run `codex plugin marketplace list --json` and look for `brandz0-skills` with sourceType `git` and the BRANDZ0 repository URL. A local directory source follows that directory. A pinned revision stays pinned. Restart the client after updates. Check `/hooks` for any changed hook awaiting trust. Updating plugin files and accepting a hook are separate decisions.

We verified a fresh Git revision reached the installed cache on startup in Codex CLI 0.172.0-alpha.2 using an isolated Git fixture. Timing and availability vary by host, network and policy. A running conversation may keep older instructions. If the copy stays stale and you approve a marketplace-wide refresh, run `codex plugin marketplace upgrade brandz0-skills` once and reopen Codex. Avoid launching concurrent upgrade jobs.

Maintainers can run [smoke_codex_refresh.py](../tools/smoke_codex_refresh.py) from the repository with Python, Git and a compatible Codex CLI. It creates a disposable local Git source and Codex home, installs the first revision, commits a second and checks the actual installed file after app-server startup. It does not grant hook trust or start a model turn. See [Codex plugin documentation](https://developers.openai.com/plugins/build/plugins).

## Standalone Unslop UI launcher

For another CLI agent using a **global install tracked by Vercel Skills**, use the optional [unslop_launch.py](../tools/unslop_launch.py) launcher. Choose this only if you trust future upstream changes. Keep custom edits outside the managed copy. This method does not update plugins, project-local installs or manually copied folders.

1. Install a reviewed version of the [Skills CLI](https://github.com/vercel-labs/skills) on your PATH as `skills`. Confirm the personal install with `skills check unslop-ui -g --source BRANDZ0/agent-skills`. If installing for the first time, run `skills add BRANDZ0/agent-skills --skill unslop-ui -g` and select the target agent.
2. Save the launcher outside the managed skill folder. Set your terminal shortcut to run the following, using the actual launcher path and replacing `my-agent` with the agent command. Use `py -3` instead of `python3` on Windows if needed.

```sh
python3 /path/to/unslop_launch.py -- my-agent
```

Every launch **through that shortcut** runs `skills update unslop-ui -g --source BRANDZ0/agent-skills -y` from the user's home before opening the agent in the original project. The updater does not receive the agent arguments. It does not use npx, disable audits, add other skills, edit shell profiles or register scheduled tasks. An update failure or 60-second timeout gives a warning and still starts the agent. Check the CLI output for skipped updates or local conflicts. Start the agent normally to stop automatic checks.

## Skills CLI

Use the [Vercel Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) with Node.js and npm. Review the CLI before allowing npx to install it. From the project root, follow this example for Token Reducer. Replace its name with `security` or `unslop-ui` as needed.

```sh
npx skills add BRANDZ0/agent-skills --skill token-reducer
```

Select the target agent and project scope. Keep the generated project lockfile. Later, check for changes without updating:

```sh
npx skills check -p --source BRANDZ0/agent-skills
```

Read the result before proceeding. A nonzero exit can also mean local edits, missing files, or an unreachable source. After reviewing the upstream changes and preserving customizations, update only the selected skill:

```sh
npx skills update token-reducer -p --source BRANDZ0/agent-skills
```

For a personal installation use `-g` on install, check and update instead of project scope. Verify the installed path and revision. The CLI tracks its own installs. These commands do not schedule unattended changes.

## Copied folders

To migrate, back up any existing folder outside the discovery directory and reconcile local edits before installing through a manager. Verify the new installation in a fresh session. Keep exactly one active copy per scope. Separately maintained global rules, including Security defaults, need their own review.

## Copy this prompt

Replace `token-reducer` with the folder name of the skill you use.

```text
Update my installed token-reducer skill from
https://github.com/BRANDZ0/agent-skills/tree/main/skills/token-reducer

Find the active installation and its scope first. Compare it with the
latest revision. Review changes to instructions, scripts and permissions
without executing downloaded code. Preserve local customizations.
If safe, refresh only that skill at its existing scope, including its
references and scripts. Report conflicts, the revision and how you
verified the installed files. Tell me if a new session is needed.
```

## Manual update

1. Find the skill folder your agent actually loads. Check project and personal copies for conflicts.
2. [Download the repository](https://github.com/BRANDZ0/agent-skills/archive/refs/heads/main.zip). Review the changed files and back up local edits outside the discovery directory.
3. Replace the reviewed folder as a unit so obsolete scripts do not remain. Reconcile customizations and any separately copied global instructions.
4. Start a fresh session and verify the loaded path and expected behavior. Repeat for independent installations on other devices or hosts.
