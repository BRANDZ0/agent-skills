# Review against evidence

For ordinary work inspect the result directly. For a requested AAA game or major visual overhaul, use a panel of independent adversarial subagents when supported and authorized. Give them the same brief, constraints, baseline and candidate captures, interactive build or recorded path, and measured results. Withhold other reviewers' scores. Each reviewer tries to disprove readiness. Use read-only review tasks.

| Reviewer | Challenge |
| --- | --- |
| Art director | Could this belong to an unrelated product? Identify weak silhouettes, repeated kit pieces, inconsistent materials, or arbitrary styling. |
| Interaction and accessibility reviewer | Try to lose focus, miss a threat, trigger an action twice, or fail with alternate inputs, long labels, muted sound, or reduced motion. |
| Rendering and runtime reviewer | Seek temporal artifacts, broken lighting, streaming spikes, thermal regressions, leaked resources, and gameplay changes under stress. |

Score each applicable dimension independently: originality and coherence, task clarity, accessibility and input, asset craft, temporal stability, performance, and resource lifecycle. Require each reviewer to report evidence, a reproducible counterexample where present, severity, and the smallest useful fix. Mark missing evidence unverified. Use N/A only for genuinely out-of-scope dimensions with a reason.

- 9–10: demonstrated at target conditions with no material unresolved defect. A 10 also survives the reviewer's stress case.
- 7–8: a specific visible or behavioral issue remains. Identify the state and repair.
- 1–6: core intent, interaction, or runtime requirements fail. Fix before polishing.

Iterate until every applicable rating from every reviewer reaches 9/10 or better, required checks pass, and no blocker remains. Never average away a low score. Fix causes, recapture the same cases, and obtain fresh scores on the changed build. Keep regression coverage on prior fixes. Do not pressure reviewers to raise ratings.

If delegation is unavailable, run separate self-review passes and identify them as such. If evidence, permissions, compute, or reproducible progress runs out, stop and report the unmet gate and next specific test. Never claim a panel passed based on self-review or static code alone.

## Evidence record

Record build or revision, device and viewport, exact reproduction path, before and after observation, measured result, remaining uncertainty, and reviewer verdict. For subjective comparisons, vary presentation order and ask what action a viewer would take before explaining the intended effect.

For playable assets compare the [action record](gameplay.md) with the original brief. Check the actual trigger, worst contact frame, interruption and recovery in the same build. Report missing, untested and failed actions separately. A complete record alone does not prove visual or physical quality.

For animated assets and linked systems follow [motion and system tests](verification.md). Separate measured violations, visible defects and unknowns. Include the first failing frame or event and the replay after correction.
