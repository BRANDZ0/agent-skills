# Identity and data isolation

## Account lifecycle

- Prefer maintained identity providers and framework controls. For local passwords use a maintained Argon2id implementation with per-password salts and deployment-tested work factors. Support legacy bcrypt migration on successful login. Never log credentials or implement custom cryptography.
- Limit signup, login, verification, reset, and recovery by account and network with backoff, safe retry, and generic responses. Require appropriate MFA and recent authentication for admin, payout, recovery, and credential changes.
- Validate token signature, issuer, audience, expiry, and token purpose with the supported SDK. Constrain algorithms via server configuration. Reject revoked, disabled, and wrong-environment sessions. Rotate the session identifier at login and privilege changes. Bound idle and absolute lifetimes. Rotate refresh tokens with reuse detection and revoke sessions on relevant account changes.
- Prefer host-scoped Secure, HttpOnly cookies with a SameSite setting compatible with the flow. Pair cookie-authenticated writes with framework CSRF protection. Never put bearer credentials in URLs or browser-readable persistent storage when a server session is available.
- Generate reset links with a trusted origin and a high-entropy, purpose-bound, short-lived token. Store a digest, consume atomically on successful reset, invalidate prior tokens, and notify the owner. Prevent referrer and log leakage. Opening an email link alone must not change the password.

## Access rules

Inventory methods, handlers, server actions, RPCs, jobs, exports, search, and file access. Mark intentionally public routes explicitly. Authenticate before loading private objects. Authorize the action, tenant membership, row, and fields server-side on each path. Recheck membership when deferred work executes. Require server-side admin permission even when the UI hides a button.

Scope reads and writes at the query boundary. Allowlist writable fields and response projections. Derive owner, role, plan, and balances from trusted state. Never merge an arbitrary request object into a stored model. Isolate caches, signed URLs, and background results by principal and tenant. Use explicit sharing policies for collaborative records.

For client-accessible Postgres tables enable RLS where applicable. Review grants, read predicates and write checks separately. Test with actual low-privilege roles. Inspect views, functions, storage policies, and privileged bypass paths. Keep service credentials server-only. For Firebase review database and storage rules with emulator tests and constrain administrative SDK paths independently. Default object storage to private and authorize every download before issuing short-lived scoped links.

## Regression matrix

Use synthetic accounts A and B in separate tenants, a permitted collaborator, an admin, and a revoked member. Exercise the project test harness with these identities.

| Fixture | Expected |
| --- | --- |
| Fresh signup, verified login, refresh, logout | Intended access works and the prior session stops working |
| Anonymous, expired, disabled, revoked | No private response, stale cache hit, or side effect |
| A requests B's record through detail, list, edit, export, and attachment | No unauthorized rows, metadata, URLs, counts, or mutations |
| Member submits protected fields or invokes an admin action | Trusted state unchanged and denial recorded without sensitive data |
| Two concurrent reset submissions, then expired and replayed links | Exactly one valid reset succeeds |
| Collaborator loses access while an export is queued | Job and download recheck permissions |
