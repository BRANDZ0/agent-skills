# Game feel, decisions and visual review

Choose a relevant experiment and baseline. Keep results measurable at the target camera and hardware. Values are tunable examples from the supplied game design (@Aiazujeta), game feel (@boilerplatedev), polish (@leolee_log) and realism cards. Never apply every effect to one interaction.

## Decisions

- Make safe and risky routes legible. Try triple payoff for the harder path and keep both viable. Let players bank gains or stake only the visibly unbanked part.
- Test a 2 s combo with rising feedback and a clear reset. Prevent idle spam. A cued 80–120 ms precision bonus might triple a normal result while ordinary input still works.
- Pause solo play for three distinct upgrade choices. Give each one or two synergy tags, try interactions on a third of the pool and explain the first combination. Test three circular counters in mixed groups for a dominant tactic.
- Earn a shared scarce resource through active play. Compare spending on recovery versus attack. Warn before spawning pressure that would make one choice mandatory.
- Separate enemy windup, contact and recovery (try 0.6/0.1/0.8 s). Temporarily reverse roles with a rare 10 s power surge and warn during the last 3 s.
- In competition test bounded help proportional to the gap without forcing wins. For closing space test five contractions with 30 s warning, reachable exits and escalating pressure.
- On loss show real progress, personal best and next goal. Aim for a clean in-memory retry under a second near the challenge. Reset timers, sounds, input, spawned actors and duplicate awards.
- For optional earned surprises give a small guaranteed reward and test a 5% bonus with a ceiling of 30 attempts, short reveal and transparent rules. Keep purchases out of it.
- Record a noncolliding best-run ghost at 20 Hz with interpolated pose, course version and live delta. Hint at a mastery shortcut saving 10–15% and check whether learners notice.
- Plot intensity over time. Try 20–30 s calmer play after fights. Show a future destination early and let a later traversal skill unlock three uses. Connect each systemic element to two others, e.g. wind spreads grass fires, water extinguishes and wets fuel.

## Response

- On confirmed impact pause attacker and victim for 3–6 frames at reference 60 Hz, scale by damage and still sample input. Keep network ticks alive. Apply scaled knockback once on release. Decay optional camera shake inside 0.5 s with strength and off controls.
- Allow one late jump for ~100 ms after walking off. Clear on takeoff. Buffer early presses ~120 ms, consume once on the first eligible tick and clear on cancellation. Test overlapping windows and held keys.
- For stylized motion preserve area or volume during squash. Readable enemy anticipation might take 0.3–0.8 s. Keep routine player feedback within 100 ms.
- Emit 8–15 directional flecks from contact fading within 0.4 s. Layer transient, body and low impact with ±5% pitch variation and brief mix ducking. Match surface and force.
- Ease camera lookahead outside a dead zone and avoid flips at small reversals. Optional damage labels can group hits within 0.2 s, accent criticals and fade over 0.6 s.
- On press, compress to 92–94%, collapse shadow and click within 80 ms. Release with 4–5% overshoot and settle in ~150 ms. Preserve the hit target, cancel on drag-out and never delay action for animation.

## Art direction and usability

1. Make a one-page reference sheet with palette, line weight, corner treatment, light direction and examples. Compare thumbnails, regenerate outliers only and preserve gameplay.
2. Pull hues from the setting. Challenge default neon gradients and glass. Test a 60/30/10 distribution with one focal accent in grayscale.
3. Start with two embedded font families and titles twice body size. Check glyph coverage, localization and real devices. Use a margin rhythm, remove competing focal points and inspect at actual size.
4. Give buttons different responses by action and add essential tap, pickup, hit, win and loss sounds early. Fly a reward to its counter in ~400 ms, pop to 125% with rising pitch and confirm the award independently of animation.
5. Hint the first verb within 3 s, dismiss on success and give ~10 safe seconds before a second lesson. Observe a silent first run. Rank stalls and wrong taps, fix the smallest cause of the top confusion and retest.
6. Rank features by contribution to the loop. Propose parking the bottom half where useful, preserving existing work until a scope decision.

## Material and light passes

Lock camera and time. Compare each layer against the baseline and frame budget. Disable expensive detail outside its useful range.

- Darken damp ground, collect mirror puddles in depressions and streak roughness between. Let shallow water show bottom geometry, deepen absorption offshore and put foam at contact. Reflect sky coherently.
- Cluster ground cover with varied heights and common gusts. Break repeats through macro masks, rotated patches, moss and cracks. Leave displaced snow rims along footprints and wheel tracks, then refill gradually.
- Give metal a sky, horizon and ground to reflect. Vary wear at contact, scratches in roughness and mud by exposure. Bevel to catch highlights at real scale. Test 2–3% on small stylized edges only.
- Give walls a history with blocked openings, different brick repairs, faded signs and runoff. Let daylight storefronts reflect street above faint goods, reversing the balance at dusk. Vary lit and dark parallax interiors.
- Try warm low side sun at 10–15 degrees and cooler sky fill. Motivate local warmth with a source and matching spill. Restrict bloom to highlights. Project moving lattice or blind shadows continuously across actors and vehicles.
- Occlude dusty shafts with geometry. Tint distance toward sky with mild desaturation even in stylized scenes, pool fog in valleys and preserve silhouette contrast. Use familiar size cues, low framing, haze and inertia to sell scale.
- Ground surfaces with subtle occlusion, avoiding dark outlines. Widen, soften and fade projected contact shadows with height. Backlight ears, wings, leaves and fabric using thickness masks.
- Vary regional skin tint with the character, including warmer cheeks, nose and ears, forehead variation, cooler jaw, pores and localized shine. Shade a moist cornea, iris fibers, lid shadow and off-white sclera.
- Reserve shallow focus and bokeh for deliberate close shots. Keep the subject readable at speed, offer peripheral blur controls and verify the reduced-motion view.
