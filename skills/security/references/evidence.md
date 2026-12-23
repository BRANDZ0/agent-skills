# Release evidence

Keep evidence outside public commits when it contains internal references. Use redacted test names, report IDs, or revision-specific references. A review can be recorded in the host's existing release system. For a local mechanical check, copy [the template](release-template.json) outside the skill and run from the skill folder:

```sh
python scripts/check_release.py /path/to/review.json --revision EXPECTED_BUILD_ID --environment TARGET_ENVIRONMENT
```

Requires Python 3.9+. Obtain the expected build ID and target environment independently from the release system. Keep staging results labeled as staging evidence. Verify production-specific configuration separately. Each area starts unverified. Record pass with evidence, na with a concrete scope reason, fail for a failed required check, or unknown for missing evidence. A broad area can pass only after every applicable control has evidence. Never hide uncertain coverage behind na.

Example open finding in the findings array:

```json
{"severity":"high","status":"open","summary":"Duplicate grant","evidence":"retry test failed","owner":"payments","follow_up":"Retest concurrent claims"}
```

List issues separately with severity, status, a redacted summary, and evidence. An open critical or high blocks. For open medium or low items name the owner and follow-up. Fixed means a regression check passed on this candidate. Preserve findings across retests. Reassess when the environment or revision changes.

The checker validates the record, not the truth, freshness, or completeness of its claims. It reads local JSON and never scans source, calls the network, or deploys. Exit 0 means eligible for human review. Exit 1 means HOLD. Exit 2 means invalid invocation or input. A CI pipeline must explicitly require the check to enforce it.

## Severity and reporting

Critical: immediate broad compromise, exposed privileged secrets, or uncontrolled financial impact. High: material unauthorized access, sensitive disclosure, or unauthorized state changes. Medium and low: narrower, mitigated risks and hardening. Use actual impact, exposure, and project policy. Distinguish suspected risk from confirmed findings.

Report candidate, environment, decision, verified coverage, fixes and retests, unresolved findings with owner, missing evidence and next step. For an isolated change a short summary suffices.
