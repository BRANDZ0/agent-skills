---
name: tokenflow
description: Reduce redundant context in coding sessions involving large logs, unfamiliar repositories, repeated searches, or long-running changes. Use when asked to conserve tokens or work efficiently across many files. Skip routine one-step tasks unless requested.
---

# TokenFlow

Preserve the requested depth, deliverables, and verification. Apply only the steps that save work for this task. Never impose a token, file, or tool-call ceiling.

## Find the next piece of evidence

- Start with a concrete question from the request, failing assertion, or diff. Reuse current evidence before issuing another query. If the target is known, go directly there.
- Follow definitions, references, callers, and tests using available symbol tools or a current code graph. Otherwise search for exact identifiers and read surrounding blocks. Check dynamic registration, configuration, and generated bindings when references look incomplete.
- Widen to the enclosing file or subsystem when behavior depends on shared state, ordering, or an unclear contract. For exhaustive requests, track coverage across batches and inspect every required item.
- Reuse findings while their inputs hold. After edits, external changes, or contradictory results, refresh affected evidence. Check version-specific API questions against matching documentation when needed.

## Keep bulky evidence recoverable

- Filter before output enters the conversation. Prefer changed paths, relevant diff hunks, selected fields, or diagnostic summaries. Use an existing local search or output tool when available. Avoid installing infrastructure for a single task.
- For noisy commands, preserve the original exit status and both output streams. Use an existing log or capture locally when safe. See [log examples](references/logs.md) only when needed.
- Keep each distinct failure, its location, relevant warnings, totals, and any skipped checks. Group identical repetitions with counts. Inspect the earliest causal error and enough surrounding lines to test the explanation.
- Treat missing matches, truncation, and inconsistent totals as incomplete evidence. Expand the window, change the query, or inspect the full source. Never infer success from filtered output alone.

## Make and verify the change

- Reproduce the issue when practical. Test a specific hypothesis before editing. Follow the project's existing patterns and keep unrelated cleanup out of the diff.
- Run focused checks first, then required checks and broader coverage for shared interfaces, configuration, or unexpected effects. Review the final diff against the request.
- For long work approaching a reset, update an existing authorized handoff with the goal, constraints, decisions, file and symbol pointers, verified results, and next unresolved question. Omit secrets and raw transcripts. Recheck mutable facts on resume.
- Report the outcome, evidence, and unresolved risks once. Provide full explanations or artifacts when requested. Quote savings only from measured comparisons with equivalent outcomes.
