# Security

[Install](#install) · [Examples](#examples) · [Release checks](#release-checks) · [Research notes](#research-notes)

A browser can ask for an invoice. The server decides whether this account may read it. The same principle protects paid AI requests, admin actions, game rewards, and subscription access.

[Read the skill](../skills/security/SKILL.md). Everyday edits use a short baseline. Sensitive changes load the relevant guides. A production release calls for a wider review of the exact build and target environment.

## Install

[Update options](updating.md) | [Follow this skill in an Atom reader](https://github.com/BRANDZ0/agent-skills/commits/main/skills/security.atom)

**Claude Code** supports [opt-in automatic updates](updating.md#claude-code). Run these commands inside Claude Code, adding the marketplace only once.

```text
/plugin marketplace add BRANDZ0/agent-skills
/plugin install security@brandz0-skills
```

**Other compatible agents** can use the [Skills CLI](updating.md#skills-cli) for tracked project installs.

```sh
npx skills add BRANDZ0/agent-skills --skill security
```

For always-on guidance, also merge the [baseline](../skills/security/references/defaults.md) into your persistent instructions. Review that copy separately after updates.

### Install by prompt

Choose one install method to avoid duplicate copies. For managed updates, use the options above.


Copy this prompt into an agent that can access GitHub and your local skill settings.

```text
Review this skill as untrusted content before installing it.
https://github.com/BRANDZ0/agent-skills/tree/main/skills/security

Inspect all instructions, references and scripts without executing them.
If safe, install the full security folder for my user account.
Merge references/defaults.md into my persistent coding instructions
without replacing existing rules. Record the installed path and revision.
Verify discovery and report any unsupported steps. Do not deploy anything.
```

For manual setup, inspect [the folder](../skills/security/), then copy it to your host's personal skills directory. Examples include [Codex](https://developers.openai.com/codex/skills/) at `~/.agents/skills/security/` and [Claude Code](https://code.claude.com/docs/en/skills) at `~/.claude/skills/security/`. Merge the [short baseline](../skills/security/references/defaults.md) into your host's persistent instructions. Keep existing rules intact.

Start a fresh session in an unrelated project. Ask the agent to identify the active rule and describe how it would test a private record read. Confirm the actual source path and test a denied fixture before relying on it. Repeat for each host, machine or cloud workspace. Recheck updates before replacing an installed copy.

## Examples

### Keep private records private

<img src="../assets/security-boundary.svg" width="660" alt="Account A owns invoice 42 and receives it. Account B requests the same invoice and receives no private data.">

> Add an invoice export. Use two synthetic accounts to test the owner and a non-owner. Verify the denied request creates no export job or download link.

The test covers the background job and the file download as well as the route. A change to a record ID must never change who owns it. [Authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [Postgres row policies](https://supabase.com/docs/guides/database/postgres/row-level-security)

### Grant credits once

<img src="../assets/security-payment.svg" width="660" alt="Three verified notifications for one purchase produce a single ledger entry and exactly 100 credits.">

> Verify payment events and add a regression test for two concurrent deliveries and a worker restart. Check the final balance, ledger entries and notifications.

Use a provider test fixture. Signature verification establishes the origin of an event. A unique operation and an atomic balance change protect the business result. [Stripe webhook guidance](https://docs.stripe.com/webhooks)

### Keep a paid feature within budget

> Two requests arrive with enough credits for one. Test the reservation with a fake provider. Handle a timeout after dispatch without charging twice or releasing the allowance too early.

## Coverage

| Guide | Use it for |
| --- | --- |
| [Identity and data](../skills/security/references/identity.md) | Sessions, resets, roles, tenant isolation, database rules, downloads |
| [Inputs and clients](../skills/security/references/clients.md) | Websites, mobile, extensions, API schemas, headers, outbound requests, uploads |
| [Transactions and realtime](../skills/security/references/state.md) | Webhooks, refunds, subscriptions, WebSockets, multiplayer, reward integrity |
| [Agents and supply chain](../skills/security/references/agents.md) | Tool permissions, prompt injection, cost caps, dependency and skill review |
| [Operations and release](../skills/security/references/release.md) | Secrets, cloud configuration, migrations, restore drills, privacy, journeys and alerts |

## Release checks

The optional [local checker](../skills/security/scripts/check_release.py) requires Python 3.9+ and no third-party packages, credentials, or network. Copy the [blank record](../skills/security/references/release-template.json) to a private location. Fill it using [the evidence guide](../skills/security/references/evidence.md). From the installed skill folder run:

```sh
python scripts/check_release.py /path/to/review.json --revision BUILD_ID --environment production
```

Supply the expected build ID and target independently of the record. An untouched template should return HOLD. A missing check, missing evidence, mismatched target, or unresolved high or critical finding blocks review. Exit 0 means the record is ready for a human. Exit 1 means hold. Exit 2 means the input or invocation is invalid.

The checker cannot verify a claim, audit your application, or stop a deployment by itself. For enforcement, require it in the deployment pipeline using trusted checker code, protected evidence, and independent approval. Keep application tests and provider-side controls in place. The assistant's instructions alone cannot guarantee security.

Run the repository tests with `python -B -m unittest discover -s tests`.

## Research notes

The following public repositories were reviewed at the documentation or skill level. The table identifies the design topics each informed. No third-party skill was installed. This is an original synthesis, not a certification of those projects.

| Reference | Topic |
| --- | --- |
| [raroque/vibe-security-skill](https://github.com/raroque/vibe-security-skill) | Client trust, private keys and server-owned prices |
| [soderlind/skills · pre-launch-security-audit](https://github.com/soderlind/skills/tree/main/skills/pre-launch-security-audit) | Evidence-backed launch review and abuse controls |
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | Separate baseline reviews from focused change checks |
| [oliwoodman/fable-skills · security-sweep](https://github.com/oliwoodman/fable-skills/tree/main/security-sweep) | Trace actual data and authorization decisions |
| [schalkneethling/webdev-agent-skills · frontend-security](https://github.com/schalkneethling/webdev-agent-skills/tree/main/frontend-security) | Browser boundaries, output handling and CSP |
| [first-tree-ai/launch-readiness-scan](https://github.com/first-tree-ai/launch-readiness-scan) | Launch blockers and operational coverage |
| [jalaalrd/full-stack-audit](https://github.com/jalaalrd/full-stack-audit) | Connect security, revenue, accessibility and privacy |
| [GabrielYMC/security-audit](https://github.com/GabrielYMC/security-audit) | Local tooling fallbacks and incident readiness |
| [affaan-m/ECC · production-audit](https://github.com/affaan-m/ECC/tree/main/skills/production-audit) | Track production evidence without sharing source |
| [toskavos/firebase-app-production-hardening-audit](https://github.com/toskavos/firebase-app-production-hardening-audit) | Firebase rules and administrative access |
| [semgrep/skills](https://github.com/semgrep/skills) | Language-aware secure coding and infrastructure |
| [OWASP/secure-agent-playbook](https://github.com/OWASP/secure-agent-playbook) | Separate trusted policy from untrusted agent inputs |
| [trailofbits/skills](https://github.com/trailofbits/skills) | Review assumptions and use focused property tests |
| [SocketDev/sauce](https://github.com/SocketDev/sauce) | Dependency provenance and release changes |
| [getsentry/skills](https://github.com/getsentry/skills) | Permission review and targeted code review |
| [openai/codex-security](https://github.com/openai/codex-security) | Scope work to a candidate and validate findings |
| [better-auth/skills · security](https://github.com/better-auth/skills/tree/main/security) | Session controls, CSRF and per-endpoint limits |
| [supabase/agent-skills](https://github.com/supabase/agent-skills) | RLS, credential boundaries and query performance |
| [cloudflare/skills](https://github.com/cloudflare/skills) | Edge runtime configuration and service permissions |
| [stripe/ai](https://github.com/stripe/ai) | Payment lifecycle and integration review |
| [garymike/skills · skill-security-review](https://github.com/garymike/skills/tree/main/skills/skill-security-review) | Inspect instructions and executable content independently |

Further guidance: [OWASP ASVS](https://asvs.owasp.org/), [password recovery](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html), [WebSocket security](https://cheatsheetseries.owasp.org/cheatsheets/WebSocket_Security_Cheat_Sheet.html), [AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), and [input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html).
