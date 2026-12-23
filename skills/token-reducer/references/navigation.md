# Navigation and retrieval

## Example: tracing an unexpected 401

Start at the failing assertion. Read how the test creates the session and passes it to the request. Find the endpoint's registered middleware and the first branch returning 401. Compare the test with a passing request under the same middleware.

| Evidence | Next lookup | Why |
| --- | --- | --- |
| Both requests send a cookie | Cookie name and parsing code | A header can exist but use a stale key |
| Parsed identity is present | Policy registration and required role | The failure may come from authorization |
| A fixture changed its defaults | Direct callers and other consumers of the fixture | A shared fix has a wider test surface |

These are alternative leads. Follow the evidence from the actual project.

## When only Git is available

Run from the project root. Replace these example names with real ones.

```sh
git diff --stat
git diff --cached --stat
git grep -l -F -e 'createSession' -- src tests
git grep -n -F -e 'createSession' -- tests/checkout.test.ts
git diff -- src/session.ts
```

Git grep normally searches tracked files. Check untracked files, aliases, registration strings, and generated sources when relevant. For renamed symbols, validate references in tests, exported interfaces, docs, and dynamic lookups. A graph can miss reflection. Plain text can include unrelated symbols of the same name.

## Avoid repeated discovery

Reuse an existing trusted project map or index when current. For recurring work keep a compact session note with entry points, responsible symbols, configuration sources, test commands and the revision checked. Validate the working diff and generated inputs on resume. Refresh affected entries when dependencies or configuration change. Do not create a persistent cache by default.

For changes, inspect path lists and statistics first, then affected hunks with enough surrounding context to verify contracts. Separate staged, unstaged, and untracked work. For reviews include each requested file, even when summaries look clean. For repeated test failures, compare changed failure groups and inspect new causes while retaining unresolved ones.

## Large data and documentation

- For a table or API, first identify the relevant key, filter, ordering, and total if available. Request the fields needed to decide. For full coverage, traverse each page with stable ordering and reconcile counts or unique IDs. Avoid fetching a large record body twice.
- For library questions, confirm the installed version in the lockfile. Retrieve the relevant signature, constraints, and one matching example from versioned docs. Expand to migration notes for a version mismatch. Preserve the source URL and version when reusing a finding.
- For multiple large text artifacts, first select candidate paths with a local search. Use the helper's literal search on a candidate, then read a numbered range around the match. If several queries would repeatedly scan a large collection, prefer an already available index.
- For visual tasks, inspect the changed state at relevant sizes. Preserve layout, accessibility, and interaction checks. A source diff cannot verify rendered behavior.
