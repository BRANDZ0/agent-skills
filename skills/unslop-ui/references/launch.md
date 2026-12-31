# Connected feature safety

Apply to related UI, games and app integrations. Follow the project’s security review workflow. In audit mode report verified issues first by severity, cite file and line, impact, evidence, fix and retest before editing. Use local fixtures, authorized staging accounts and dummy data. Never print secret values or test against unrelated live users.

1. Review client bundles, source maps, public environment prefixes (NEXT_PUBLIC, VITE), logs and permitted repository history for exposed credentials. Distinguish publishable identifiers. Redact findings, arrange revocation and rotation of real leaks and remove obsolete copies.
2. Review database and storage grants, Supabase row policies and Firebase rules. Default private data to deny. Test anonymous, owner and unrelated accounts using two test users.
3. Check object-level server authorization separately for every read, change, deletion and download. Assert denied requests leave storage unchanged.
4. Allowlist editable fields. Resolve price, plan, discounts, role and credits server-side. Verify payment signatures with provider libraries, deduplicate events and test that replay grants once.
5. Authenticate AI endpoints. Bound input, output, concurrency, spend and per-user minute/day volume. Test limits with mocked bills. Log request IDs and coarse usage without private prompts.
6. Limit signup attempts and verify accounts before granting credits. Use generic responses where account discovery is a risk.
7. Rate-limit recovery. Expire single-use reset links quickly and test expiration and reuse without exposing tokens.
8. Allowlist file types, check actual content and size, allocate random server names, use private buckets and isolate untrusted downloads from application execution.

Retest after major changes and before release. Record scope, passed and untested cases. See [OWASP guidance](https://cheatsheetseries.owasp.org/) on authorization, file upload and password recovery. Inspired by @LiveLoveSEO’s security cards.
