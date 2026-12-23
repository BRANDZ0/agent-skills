# Engineering decisions

Use this for consequential changes or a requested review. Keep the reasoning proportional. A small task needs no written plan unless requested.

## Choose a solution

1. Identify acceptance criteria and invariants. Include interfaces, data compatibility, failure states, resource limits, accessibility and the actual interaction. Locate one similar feature and follow its conventions.
2. Check whether the work is already done behind a setting, built-in behavior or existing helper. Confirm the option covers all required environments and edge cases before relying on it.
3. Compare the smallest viable alternatives by lifetime cost: code and dependencies added, maintenance, runtime, operational risk, migration, and testability. A tiny patch that duplicates policy or bypasses validation loses. Keep an abstraction when it isolates a real dependency, enforces an invariant or removes demonstrated drift.
4. Pick a direct implementation. Avoid extra modes, factories, wrappers, packages and configuration for imaginary callers. Prefer explicit readable branches to dense tricks. Use libraries for complex protocols and security. Check versions, existing dependencies, licensing and safety before adding anything.
5. Change related surfaces together. Preserve public names, data formats and behavior unless migration is part of the task. Confirm removal candidates against exports, templates, reflection, jobs, plugin registration, and external consumers. Leave unrelated cleanup alone.

Example: a CSV export needs correct quoting. First check the project's exporter, then a platform CSV writer that handles delimiters, quotes and newlines. A handwritten join fails the contract. For spreadsheet consumers assess formula handling separately. Verify the actual exported data.

## Review the diff automatically

For each changed behavior, trace the entry point to the outcome. Check success, failure and boundary cases. Compare the final patch against the request. Look for duplicate work, unused branches, hidden I/O, repeated queries, broken teardown, and new permissions. Retain checks protecting trust boundaries even if they add lines. Inspect full inputs where partial context could hide defects.

On a requested review report evidence, user impact, location and smallest correction in priority order. Separate blockers from optional cleanup. Avoid editing during a review-only request. If no issues are confirmed, name material coverage gaps.

## Broader audit or handoff

- For a requested repository audit, map entry points, hot paths and boundaries first. Partition the scope, track reviewed and remaining areas, and validate candidates against actual usage. A missing text match is insufficient evidence of dead code.
- For debt, distinguish deliberate tradeoffs from confirmed defects. Prioritize repeated friction, operational risk, and measured cost. Record a concrete trigger for revisiting deferred items. Avoid creating a permanent tracker without authorization.
- For a requested PR, check branch and local edits, isolate the requested changes, review the final diff, run affected tests, and summarize behavior and risk. Respect host rules and publication permissions. Do not repeat the whole patch in chat.
- For savings claims, compare equivalent outcomes across clean runs. Count skill and reference loads, model calls, tool results, rework and cached usage separately where available. Record failed runs. Do not infer provider quota savings from lines deleted or the length of a preview.
