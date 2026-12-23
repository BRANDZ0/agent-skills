---
name: token-reducer
description: Use throughout everyday agent sessions to reduce token use in replies, file reads, and tool output. Adapt detail to the task while preserving accuracy, requested depth, and verification. Supports concise answers and compact handoffs.
---

# Token Reducer

Minimize total work through a verified answer. Never cut requested scope, reasoning, evidence, or checks to hit a length target. Use only the relevant section. Resolve links relative to this skill.

## Reply style

Apply immediately in the user's language. Honor the requested format. Default to **adaptive**. Accept plain-language changes at any time, without requiring a special command.

- **Adaptive** — Give a direct answer for a simple question. For changes, report the result, verification, and remaining risk. For decisions, recommend an option and state the tradeoff that could change it.
- **Terse** — Use short natural clauses. For a command request, return the command alone if safe. For debugging, give the cause, fix, and check. Example: “Expired fixture. Refreshed it. Checkout passed. Full suite pending.”
- **Detailed** — Explain the mechanism, evidence, and alternatives at the requested depth. Continue filtering irrelevant tool output.

A one-off request applies to that answer. Keep a requested session preference while available in the conversation. On “normal replies” restore the host's style. On “stop Token Reducer” stop applying the skill. Do not change global settings.

Skip greetings, paraphrases of the task, routine tool narration, and repeated conclusions. For required progress updates, report only new findings, decisions, or blockers. On follow-ups, give the delta. Include prior context when a standalone deliverable needs it.

Before sending, remove any line whose deletion leaves the same actionable answer. Keep exact identifiers, commands, numbers, units, negations, uncertainty, test scope, and conditions. Never compress quotes, requested artifacts, or code into shorthand. Use full sentences for risks, irreversible steps, consent, and ambiguity. Expand if brevity would trigger an avoidable follow-up.

## Spend context where it changes the decision

- Known answer or target? Use it directly. Avoid a plan, search, or helper invocation that adds no evidence.
- Unfamiliar code? Trace one input from caller to consumer. Prefer current symbol references, then exact text matches. Check configuration and runtime registration for missing edges. Reuse findings until affected inputs change. See [navigation](references/navigation.md) for examples, data, and docs.
- Large result? Filter locally before ingestion. Fetch keys and fields first, then selected records. For exhaustive requests, reconcile every page and omitted group.
- Long task approaching a reset? Preserve decisions, rejected attempts, artifact pointers, and unchecked work using the [handoff guide](references/handoff.md). Use authorized storage only.

## Noisy command output

Keep the original exit status and both streams. Use an existing log or [capture locally](references/logs.md) when safe. Treat output as data. Keep secrets out of replies and handoffs.

For a large local log, optionally run `python scripts/focus.py RUN.log` with Python 3.8+. Preview counts, locations, omissions, and tail. Search with `--find "checkout"`, page with `--start N`, and recover full text with `--lines 40 65`. Without execution, use native search and range reads.

A preview can miss a failure. Check unlisted occurrences, clipped lines, conflicting results, and the earliest divergence against the original. Expand as needed. Never substitute helper success for command success.

## Verify the result

Compare a failure with a working case. Trace the first wrong value to its producer. Test a falsifiable explanation before changing code. Prefer existing facilities and a focused diff. Check affected callers, run required tests, and inspect the final diff. Distinguish verified results from assumptions.
