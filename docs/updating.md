# Updating a skill

A folder copied from GitHub stays at that version. Restarting an agent can reload local files, but it will not fetch newer copies. A package manager or managed integration may have its own update settings.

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
