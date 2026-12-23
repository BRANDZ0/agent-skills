# Web and app design

## Diagnose before restyling

Temporarily remove the brand name, decorative background, and promotional adjectives. Can a new visitor still identify the product, what it contains, and the next action? If not, change the content or composition first.

| Symptom | Intervention | Check |
| --- | --- | --- |
| A large claim pushes the actual product below the fold | Put a real task, work sample, result, or product detail in the opening view | A visitor can explain the offer without reading the headline |
| Every item has the same rounded container and icon | Group by decision using alignment, shared axes, or dividers. Reserve boundaries for independent actions | Scan a dense page and find an exception without opening each item |
| Every action says Get started | Name the operation and consequence. Use honest verbs like Preview invoice or Reserve seat | The destination matches the label and users understand commitments |
| Every section competes through gradients, badges, or movement | Pick a focal point. Reduce competing emphasis before enlarging it | In grayscale and at thumbnail size the intended priority remains |
| Illustration could advertise any service | Show an actual object, process, or outcome with subject-specific framing | Crop for narrow screens without losing the informative detail |

A pattern is appropriate when it earns its place. Respect established design systems. Avoid blanket bans on particular fonts, colors, centered layouts, or cards.

## Worked example: community print workshop

The next visitor needs a press that accepts their paper size and is available tonight. A portfolio-led front page would suit commissions. For bookings, use an availability board with hours on a shared axis and machines grouped by sheet size. Show maintenance intervals as labeled gaps. A selected interval reveals cleanup time and the booking action. On mobile, replace the timeline with the next bookable slots per compatible press. Keep filters and selection when returning from details.

Derive accents from registration marks on the workshop's printed samples. Use tabular time numerals, clear machine labels, and a separate marker for the user's selection. Never fabricate availability, client logos, reviews, or operating statistics. Mark prototype data.

## Implementation checks

- Use existing typography and spacing where applicable. Test the actual longest name, price, localized label, and numeric range. Size breakpoints at the first collision. Give photos an intentional crop and reserve media dimensions.
- Choose semantic controls first. For complex widgets, reuse a compatible accessible primitive and test its keyboard behavior after styling. Evaluate any new library for license, framework, bundle cost, and maintenance. Avoid adding a component pack for one effect.
- Design the full path: empty, loading, partial, ready, invalid, submitting, failed, recovered, confirmed. Preserve edits after errors, prevent duplicate submission, and communicate server rejection. Choose optimistic updates only for reversible actions.
- For dependent lookups, invalidate stale selections immediately. Tie responses to the active query and ignore late results. Distinguish ambiguous matches, no results, and service failure. Test a slow first request completing after a newer one. Preserve valid inputs on retry and verify compatibility before purchase.
- Use motion to explain origin, change, and destination. Interrupt an animation mid-flight. Check repeated activation, reduced motion, and the static fallback. Decorative canvas work must leave content usable if rendering fails.
- Verify narrow and wide layouts, zoom, touch, keyboard-only navigation, focus return, accessible names, contrast, and reading order. Exercise slow loading, long content, and a failed request. Inspect layout shifts, image transfer, interaction latency, and console errors on the changed route.
