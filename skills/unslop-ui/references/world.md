# One world state for physics and presentation

Use a shared simulation clock, seeded weather transitions and local sampling. Expose wind vector, precipitation type and rate, ambient temperature, shade, shelter, wetness, snow depth, ice state and water level as needed. Store state by region or surface. Blend between zones and save long-lived accumulation. Sample at actual contacts. Rendering, footsteps, AI, vehicle tires, clothing and tracks must agree even on low graphics.

Use [lake and hull logic](lake.md) for shorelines, fluid contacts, swimming and watercraft. Use [tree systems](forest.md) for branch structure, leaf motion, climbing and dropped wood.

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

## Breath and droplets

Use the breath profile for visible airflow or spit. Combine with dialogue, sprint, cinematic or emotion as needed. Read [speech timing](performance.md#bind-dialogue). Identify whether the actor breathes and where air exits.

### Timing and outlets

- Mark inhale, hold, oral or nasal exhale and recovery on the final performance clock. Shape one outgoing breath across several words. A whisper can produce visible mist. An open jaw, loud sound or new syllable alone must never trigger a puff.
- Blend idle and speech under one owner. During sprint recovery increase cadence and flow, then ease toward rest. Laughter has uneven pulses. Sobs catch on intake before a broken release. A cough builds then bursts. Cancel pending speech cues on interruption and resume breathing from the current pose.
- Place an emitter just outside the animated lips and separate downward nostril sockets for nasal air. Check closed lips. A scarf diffuses flow around fabric edges. A sealed mask blocks it unless there is a real outlet. Underwater replace mist with bubbles only on actual air release. A breath hold emits nothing.

### Condensation

Sample air temperature, humidity and wind at the outlet. Blend local volumes across doorways. Cold and higher humidity favor visible moisture. Shelter can block wind without making the air warm. Avoid a hard freezing threshold or using body exposure as an air sensor.

Start transparent, thicken just beyond the lips, expand into uneven wisps and dissolve. For close-ups try a 40 ms formation delay and 0.4–1.2 second fade as adjustable starting points. Use soft intersections and restrained backlighting. Avoid dark smoke, hard sprite edges and identical rings.

Spawn in world space with outlet velocity inherited once plus a directed jet. Relax toward local air velocity with frame-rate independent drag. Add mild lift and turbulence. Head turns affect new emissions only. In a moving vehicle account for cabin air velocity once. When breath reaches cold glass, intersect the cone with the facing pane, build a local fog patch and clear it with ventilation or a wipe along its actual path.

### Saliva

Use subtle lip highlights for normal speech. Allow a rare glint on an authored forceful release during a yell, laugh or cough. For deliberate spit animate preparation, lip opening, directed release and recovery. Temperature never controls spit. A scarf intercepts drops.

Give larger drops gravity and drag. Sweep from previous to current position and stop on first contact. Let finer particles follow the wind more readily. Use tiny fading wet marks only on compatible materials. Avoid white pellets and continuous spray. Cap marks per actor. Cull distant glints while retaining story-critical actions.

### Implementation

Run `python3 scripts/breath_events.py < cues.json` from the skill folder for an optional [reference planner](../scripts/breath_events.py). Supply chronological events with IDs unique to actor, playback and marker. Duplicated IDs represent the same event. Humidity and flow are normalized. Cover can be open, scarf, sealed or valve. Mist is a tunable visual weight. The planner does not render particles.

```json
[
  {"id":"guard/1/0","time":0,"phase":"inhale","temp_c":-6,"humidity":0.7,"flow":0.6},
  {"id":"guard/1/1","time":0.4,"phase":"mouth","temp_c":-6,"humidity":0.7,"flow":0.8,"cover":"scarf"},
  {"id":"guard/1/2","time":1.2,"phase":"mouth","temp_c":19,"humidity":0.4,"flow":0.9,"release":"spit"}
]
```

In Unity drive world-space ParticleSystems or VFX Graph with Timeline markers. In Unreal feed animation curves or notifies to Niagara user parameters with local space disabled for detached puffs. In Blender key emitter strength to the final performance before baking. In multiplayer share cue identity and timing, simulate cosmetics locally and deduplicate prediction echoes. Reset stale events on replay or seek. Pool emitters and cap translucent overdraw.

Capture inhale, whisper, shout, head turn, crosswind, scarf removal and warm doorway transitions. Check mute, interruption, low frame rate, crowds and first-person sightlines. Compare spectator and close-up views against snow and darkness. Record actual frames before visual approval.

### References

- [Cold Breath](https://github.com/sfDesat/cold-breath) demonstrates environmental triggers and exertion. [Library of Congress](https://www.loc.gov/everyday-mysteries/categories/meteorology-climatology/item/why-do-i-see-my-breath-when-its-cold-outside/) explains condensation.
- [uLipSync](https://github.com/hecomi/uLipSync) supports live and baked speech timing. Author airflow separately.
- [Unity VFX Graph samples](https://github.com/Unity-Technologies/VisualEffectGraph-Samples) illustrate translucent effects. [KvantSpray](https://github.com/keijiro/KvantSpray) illustrates particle instancing.
- [LeafVFX](https://github.com/seiko-dev/LeafVFX) provides a Niagara example. See [emitter settings](https://dev.epicgames.com/documentation/en-us/unreal-engine/emitter-settings-reference-for-niagara-effects-in-unreal-engine) for simulation space.

## Trees and vegetation

Construct species-specific trunk taper, root flare, branch hierarchy, leaf clusters, age and damage. Vary silhouettes, scale and placement by slope, moisture and light. Anchor roots, keep paths clear and distribute understory in patches. Match leaf translucency, bark direction and seasonal response.

Use shared wind with anchored roots, smaller trunk motion and increasing branch and tip response. Keep attachments coherent across detail levels. Distinguish solid trunk collision from passable foliage. Check canopy shadows, distant leaf coverage, billboard rotation and wind continuity. If trees can fall, resolve a single fall event, swap standing collision, sweep the moving trunk, settle debris and persist the stump. Test wildlife paths and cover after the change.

Use [lighting](lighting.md) for time-of-day and local emitters, [surface state](surfaces.md) for glass and dirt, and [tools](tools.md) for lasting terrain edits. Recheck support and navigation after changes.
