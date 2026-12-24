# One world state for physics and presentation

Use a shared simulation clock, seeded weather transitions and local sampling. Expose wind vector, precipitation type and rate, ambient temperature, shade, shelter, wetness, snow depth, ice state and water level as needed. Store state by region or surface. Blend between zones and save long-lived accumulation. Sample at actual contacts. Rendering, footsteps, AI, vehicle tires, clothing and tracks must agree even on low graphics.

## Surface responses

| Surface | Simulation | Test |
| --- | --- | --- |
| Water | Sample wave height and current at multiple buoyancy points. Apply buoyancy from displaced volume and drag relative to flow. Use separate entry and exit thresholds for wading and swimming. Keep breathing checks at the head. | Walk a shoreline, jump into shallow and deep water, float, climb out and test a moving platform. Check splash, wet clothing and underwater view at the same crossing. |
| Ice | Use low lateral grip and braking, preserve momentum, allow controlled recovery. Tune footwear and tires separately. For breakable ice swap support collision and water state together. | Compare stopping distance from equal speed. Test one foot or axle on dry ground, turns and thaw beneath a stationary actor. |
| Snow | Track depth, compaction and underlying support. Adjust sink, gait, vehicle resistance, footfall cues and tracks by load. Refill under new snowfall. | Check footprints against planted feet, wheel ruts, steep ground, trail aging and reload. |
| Rain and mud | Accumulate exposed wetness, drain by slope and material, change roughness, splashes and traction where appropriate. | Cross a roof edge, puddle and indoor threshold. Check runoff, shelter and drying. |

Freeze and melt through accumulated exposure and separate thresholds. Avoid instant toggling around zero. Keep visual transitions synchronized with supporting collision. Select the underlying surface when a thin decorative layer cannot support weight.

## Exposure and weather

Integrate a game-specific exposure meter from ambient conditions, radiation, shelter, wind, exertion, wetness, insulation and time. Separate hot and cold warnings, sustained penalties and recovery. Use different entry and recovery thresholds. Drive shivering, breath, sweat, fatigue, captions and status cues from that state. Test wet clothes in wind, dry shelter, shade, heat sources and rapid zone changes. Define pause and offline rules. Avoid applying damage every rendered frame.

For storms share event IDs across flash, delayed thunder, optional captions and authored outages. Respect reduced flashes. Check fog visibility, day/night transitions, rain under cover and particle budgets. Visual culling must never stop a relevant hazard.

## Trees and vegetation

Construct species-specific trunk taper, root flare, branch hierarchy, leaf clusters, age and damage. Vary silhouettes, scale and placement by slope, moisture and light. Anchor roots, keep paths clear and distribute understory in patches. Match leaf translucency, bark direction and seasonal response.

Use shared wind with anchored roots, smaller trunk motion and increasing branch and tip response. Keep attachments coherent across detail levels. Distinguish solid trunk collision from passable foliage. Check canopy shadows, distant leaf coverage, billboard rotation and wind continuity. If trees can fall, resolve a single fall event, swap standing collision, sweep the moving trunk, settle debris and persist the stump. Test wildlife paths and cover after the change.

Use [lighting](lighting.md) for time-of-day and local emitters, [surface state](surfaces.md) for glass and dirt, and [tools](tools.md) for lasting terrain edits. Recheck support and navigation after changes.
