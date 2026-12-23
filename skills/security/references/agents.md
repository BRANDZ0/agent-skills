# AI services, tools, and supply chain

## Before adding or updating a skill, package, script, or MCP

Treat its instructions and executable behavior as separate review surfaces. Read the exact pinned revision as inert text before installing. Never paste an installer into a shell from a README.

1. Confirm origin, owner, version, integrity, license, and maintenance. Inspect the entire skill package including nested references, symlinks, hidden configuration, lifecycle hooks, transitive changes, binary downloads, and generated commands. Look for unrequested access, instruction overrides, persistence, data transmission, and opaque execution.
2. Map requested permissions to the job. Identify filesystem roots, secrets, subprocesses, tools, external destinations, write actions, and retention. Reject unexpected access or unreviewable executable content. Prefer a smaller reviewed alternative. If evaluation needs execution, use an authorized isolated environment with disposable data and minimal network and credentials.
3. Check lockfiles against trusted advisories with existing approved tooling. Review package identity, registry, install scripts and provenance as well as known vulnerabilities. Do not transmit private manifests or source without authorization. Pin reviewed revisions and reassess updates. Record reviewed version, residual risk, and install decision.

## Model and tool boundary

- Authenticate and authorize the caller before retrieving context. Scope search, embeddings, memory, tool results, and caches by tenant and permissions. Minimize sensitive history and redact confidential material. Never rely on a hidden prompt to protect a credential.
- Treat user text, retrieved files, web content, emails, tool responses and model output as untrusted data. Keep policy separate. Enforce tool allowlists, argument schemas, resource ownership, and egress outside the model. Bind sensitive actions to an authorized, specific operation and confirmation when needed. Do not grant unrestricted shell or database access.
- Validate structured output and business rules. Handle empty, refused, malformed, partial, or truncated responses. Never execute a partial tool call. Set time, step, token, concurrency, and retry limits. Cancel abandoned work. Allow fallbacks only when privacy, permissions, cost, and data residency remain compatible.

## Prevent surprise spend

Apply distributed server-side limits for account, tenant, endpoint, and global load. Add network signals where useful. Bound requests, fan-out, file sizes, output tokens, streams, and costly tools. Reject over-limit requests before paid work. Configure provider limits and alerts where supported. An alert alone cannot enforce a hard cap.

Before dispatch, reserve a conservative maximum cost atomically against outstanding reservations and settled spend. Include retries and tool calls. Use current provider rates for the model, cached and uncached input, output, images, audio and other units. Settle actual usage once per operation. Reconcile unknown outcomes before releasing reservations. Avoid double-counting cached input. If a required hard budget cannot be checked, pause paid work safely.

Track per-user and aggregate usage, latency, retries, failures, and cost without recording private prompts. Forecast expected and peak traffic. Alert on anomalies and provide a paid-work kill switch.

Test with a fake provider: denied tool request from retrieved text, cross-tenant retrieval, timeout after dispatch, malformed stream, retry, missing usage, and two simultaneous requests competing for the last allowance. Assert no unauthorized call or unbounded charge.
