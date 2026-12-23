# Operations and launch

## Secrets and incident handling

Keep secret values in environment-specific secret stores or server-only environment variables. Ignore local environment files while tracking a placeholder-only example. Check tracked files, build artifacts, logs, CI outputs, and reachable Git history with approved local redacting tools. Record only location, category and remediation status. State any history gaps. Never print secrets, copy them to chat, or test them against a service.

Treat a disclosed private credential as compromised. Escalate immediately. Within explicit authority, revoke or rotate, update dependent services, verify replacement behavior and retirement of the old credential via approved controls, and review usage and access logs. Prioritize containment during active exposure. Coordinate cleanup of artifacts and history separately. Deleting a file does not revoke a key.

## Before deployment

- Bind evidence to build, environment, and date. Check infrastructure and environment differences, least-privilege service identities, private network boundaries, TLS, storage exposure, debugging, preview access, cache isolation, and separate production credentials. Constrain CI token permissions, pin third-party actions, and keep untrusted builds away from secrets and privileged runners.
- Review dependencies and secret history. Confirm server controls for each applicable guide. Include scheduled jobs, queues, exports, and older endpoints. Verify distributed limits for costly or anonymous actions. Use edge protections, bounded queues and overload handling as appropriate.
- Check schema constraints, pagination, N+1 queries, indexes against query plans, pool limits, timeouts, and cache scope. Rehearse migrations on staging with representative data. Prefer backward-compatible expand, backfill, contract sequencing. Estimate lock time. Verify automated encrypted backups, a dated isolated restore exercise, recovery time and recovery point targets.
- Record who can stop rollout, trigger rollback, and restore data. Check artifact compatibility and a safe forward fix for irreversible changes. Apply migrations to the intended production target only as part of an explicitly authorized release after checks pass. Verify version, smoke checks, and monitoring afterward. Never run production migrations as an audit step.
- Exercise fresh signup, verification, login, expiry, logout, reset, checkout, refund, and cancellation where relevant. Include anonymous and wrong-owner cases. Check real or accurately identified simulated mobile Safari and low-end Android coverage, slow networks, long AI waits, retries, loading, empty, error and recovery states. Verify image sizing, compression, lazy loading of offscreen assets, accessibility, and performance regressions.
- Map collected fields, purpose, storage region, subprocessors, retention, deletion, export, and backup expiry. Verify account removal across derived stores, sessions, files and search indexes. Document retention exceptions. Check applicable privacy notices, terms, consent and tracking with responsible owners. Do not certify legal compliance.
- Confirm public page titles, descriptions, social previews, support channel, transactional email domain alignment, SPF, DKIM, DMARC, bounce handling, delivery and spam placement using authorized test inboxes. Check signup, activation, and payment event accuracy without unnecessary identifiers.
- Confirm redacted structured logs, request IDs, admin audit trail, error tracking, health checks, uptime alerts, latency percentiles, database saturation, queue depth, payment lag, unusual login denials and AI cost alarms. Verify alert delivery to the responsible operator. Review traffic growth, scaling costs and service quotas.

## After release

Use an authorized staged rollout. Compare expected and actual error, latency, resource, billing, and business metrics. Stop expansion on regressions. Follow the approved rollback or containment plan. Record outstanding work, owner, and next verification. A successful build alone is insufficient.
