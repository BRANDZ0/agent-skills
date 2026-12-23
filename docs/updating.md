# Keeping skills up to date

Choose one method per skill and scope. Updating a GitHub repository does not change folders copied onto someone else's computer.

| How you installed | How you get changes |
| --- | --- |
| [Claude Code marketplace](#claude-code) | Turn on automatic updates or update one plugin manually |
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

For automatic updates, open `/plugin`, select **Marketplaces**, choose **brandz0-skills**, and enable auto-update. This setting covers every plugin you installed from this marketplace. Only enable it if you trust future changes, including scripts. Leave it off where each revision needs review.

Claude Code checks enabled marketplaces in the background after session startup. Use `/reload-plugins` after an update or start a fresh session. To refresh a plugin manually, use your terminal:

```sh
claude plugin marketplace update brandz0-skills
claude plugin update token-reducer@brandz0-skills
```

See [Claude Code plugin updates](https://code.claude.com/docs/en/plugins/install). Each plugin points to one skill folder. The marketplace uses Git revisions for versioning. A repository commit may refresh a plugin even if its own files did not change.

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
