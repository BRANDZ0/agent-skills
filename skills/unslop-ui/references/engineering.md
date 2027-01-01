# Engineering decisions during normal work

Apply the relevant steps automatically inside the current task. Keep small fixes small. For investigation, teaching or planning only, explain the issue, evidence and next test without editing. For a catch-up, lead with what changed, what passed, remaining uncertainty and any decision with its consequences.

## Decide

- Read existing design principles, project goals and research notes if available. Extract tradeoffs and hard limits, the user outcome and metric, and how evidence is collected. Use existing conventions. If asked to establish these guides, write three short pages using confirmed answers, one decision per example. Leave unknowns open.
- Translate informal requests into a player or user action. For substantial work state the goal in one plain sentence. Identify missing inputs, decision criteria, trusted sources, review steps and escalation points. Resolve from the project first. Ask one consequential question at a time when needed. Use a concrete example if the user lacks terminology. For process automation walk through a normal case and an exception first.
- Triage suggestions against the goal. Convert a promising claim into a prediction, budget and check. Compare two small prototypes on identical inputs when the direction is uncertain. For explicitly exploratory work, list conventional solutions, then try up to five genuinely different temporary variants under one switch. Remove discarded prototypes from delivery.
- Example for a slow inventory opening: fix the save, hardware, viewport and build type. Measure input to first usable item, cold and warm separately. Set a target with the project owner or use an existing budget. Check keyboard focus and item counts as well as latency.

## Enforce and simplify

- Trace an action through actual callers and state transitions. List invariants and find counterexamples at boundaries, on cancellation, retry, offline recovery and repeated actions. Encode reproducible fixes as regression tests. Generalize to a property where useful, such as preserving item totals across interrupted transfers.
- Move mechanical rules into types, lint or tests early. Remove duplicate instructions only after verifying equivalent coverage and retaining intent. For suite audits, try five independent faults on disposable copies, one per run. Examples include flipping a boundary, skipping a reset, double crediting, ignoring cancellation and losing focus. Record which check caught each, restore and rerun clean. Never ship seeded faults. Use deterministic replay for races and formal models for critical state machines when appropriate.
- Treat aggressive speed and deletion requests as goals to measure. Profile first. Remove proven dead paths, redundant adapters or repeated work incrementally. Check dynamic calls, serialized data, public APIs and plugins. Compare user behavior and diff size. Stop cutting when behavior or maintainability would suffer.
- For repeatable latency measurements use the project's profiler. Optionally pass a JSON array of paired positive milliseconds such as [[12,8],[13,9],[12,8],[14,10],[12,8]] to [compare_runs.py](../scripts/compare_runs.py) on standard input. Alternate execution order but store baseline first. Report sample count, median, p95, speedup and regressions. Small samples are exploratory. Preserve raw data and report noise. A speed gain cannot excuse a wrong output.

## Verify and integrate

- Exercise the real feature with fresh inputs. Inspect the actual output, diff and state. Check the observation method when evidence conflicts. After two failed fixes sharing an assumption, challenge that assumption and test an alternative. For visual work capture before and after at identical scale and state. For motion record the complete interaction, inspect contact and transition frames, and link evidence when possible. Exclude secrets. State what could not run.
- For authorized, substantial parallel work follow [team review](evidence.md). Give two isolated builders the same frozen brief and tests. Strip author and variant labels before two independent reviews, using different models where available. Require reproduction steps or a demonstrated unmet requirement. Limit to two review rounds, then report unresolved risks. In solo mode rerun from a clean state and label it solo.
- Only for authorized integration, use a single writer and the existing merge queue. Batch at most three compatible changes. Test the exact candidate on supported targets including Linux, macOS and Windows where configured. If red, split the batch, reproduce failures and check interactions if each passes alone. Return failing work with evidence. Retest the remaining combined candidate against the current base before landing. Never bypass required checks. Report untested targets.
- For long tasks track decisions, progress, blockers and remaining budget. Honor stop conditions. Scheduling, external messages, private history access, installations and publishing each require actual authorization and available tooling.

## Improve

After a correction, repeated failure or slow run, apply [project learning](learning.md). Retain high-impact, frequent or easily missed lessons. Convert one friction point into one proposed change. Compare old and new on the same tasks, including a fresh case, with equal budgets, randomized labels and independent blind judging where available. Define the score before testing. Keep a change only with repeatable benefit and no critical regression. Document ties and untested claims. Apply shared edits only within authorized scope.

Optional references by task, never automatic dependencies

- Investigation and workflow design — [pstack](https://github.com/cursor/plugins/tree/main/pstack), [how](https://github.com/poteto/how)
- Checks — [Oxc](https://github.com/oxc-project/oxc), [Stryker](https://github.com/stryker-mutator/stryker-js), [Turmoil](https://github.com/tokio-rs/turmoil), [TLA+](https://github.com/tlaplus/tlaplus), [Lean](https://github.com/leanprover/lean4)
- Coordination and interaction tests — [Noodle](https://github.com/poteto/noodle), [verification example](https://github.com/poteto/verification-skill-example), [Playwright](https://github.com/microsoft/playwright), [Bombadil](https://github.com/antithesishq/bombadil)
- Integration and evaluation — [bors](https://github.com/rust-lang/bors), [hyperfine](https://github.com/sharkdp/hyperfine), [promptfoo](https://github.com/promptfoo/promptfoo), [Brainmaxxing](https://github.com/poteto/brainmaxxing)
