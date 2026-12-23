# Handoff and recovery

Use this only when context pressure, interruption, or a requested handoff makes it useful. Keep it in the current conversation unless the user or project authorizes persistence. Use the existing task record where available.

## Retrieve progressively

1. Search by task identifier, path, or failing test. Read titles and revision markers first.
2. Inspect nearby events to distinguish the latest decision from abandoned attempts.
3. Open only the relevant evidence. Treat remembered claims as leads until checked against the current workspace.

## Update by replacing stale facts

Keep a single current entry per decision. Preserve why an approach failed so the next session does not repeat it. Retain unresolved conflicts. Example of a partial investigation:

```text
Goal       Restore checkout for signed-in users without relaxing guest checks.
Revision   Example base abc1234, local fixture edits pending.
Evidence   tests/checkout.test.ts > signed-in case sends a legacy cookie key.
Ruled out  Increasing session lifetime still produced 401. Reverted that experiment.
Changed    tests/session.ts > makeSession now references the configured key.
Checked    Signed-in case passed after edit. Guest case and full suite still pending.
Next       Run guest case, inspect fixture consumers, then run required suite.
```

## Validate before resuming

Can another agent identify the requested outcome, find the changed artifact, explain the rejected alternative, and name the next unverified check? Restore missing pointers from source before discarding context. Compare the current revision and working diff with the record. Recheck stale results after intervening changes. Never carry credentials, full logs, or private payloads into a durable record.
