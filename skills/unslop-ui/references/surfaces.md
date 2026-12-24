# Materials with memory

Keep stable surface IDs and separate physical state, rendering and transient effects. Pick the smallest persistent representation that survives save/load and detail changes. Preserve state on the same panel through mesh swaps. Clear it when a genuinely new part is installed.

## Glass

Identify thin pane, thick bottle, laminated windshield, mirror, frosted panel or transparent display. Set thickness, edge treatment, absorption, transmission, reflection and roughness from the intended construction. Use a compatible thin-surface or solid shader. Check both sides, grazing angles, nested panes, fog, rain, night headlights, sorting and fallback reflections. Keep labels, seals and frames distinct.

Define behavior by type. A laminated windshield can crack and remain a barrier. A breakable pane may progress through intact, cracked, partial opening and removed. A decorative pane can be permanent. For each state specify visibility, lighting, sound, interaction ray, projectile queries, body collision and navigation independently.

At a resolved impact locate the point in pane-local space. Confine cracks to the frame and use one authoritative state transition. Update visual holes and collision together. Pool short-lived fragments and cap active bodies. Avoid duplicate injury events from decorative debris. Test off-center hits, repeated hits, door motion, different approach angles and reload after breakage. Verify a small opening allows only appropriate queries and a removed barrier leaves no invisible wall.

## Dirt and mud

- Track dry soil, moisture, compaction and contamination separately. Match loose dust, clumps, wet sheen, ruts, footprints and travel resistance to the same sampled [terrain](world.md). A color overlay alone does not change traction.
- Accumulate grime where contact occurs. Use tire slip and surface wetness for spray, boot pressure for prints, hands for smudges and shelter for rain streaks. Project onto the receiver in stable surface coordinates. Prevent bleed across mirrored UVs, through thin panels or onto hidden faces.
- Let wet mud dry toward dusty residue. Rain may redistribute dirt. Wipers clear only swept arcs, leaving the edges. Washing removes visible dirt within the reachable footprint. A cleaned window still retains cracks and scratches.
- Keep authoritative excavation or traction data separate from cosmetic masks. Bound per-object texture memory, age temporary stamps, clear reused objects and store necessary changes across streaming.

Drive across dry dirt and wet mud, stop beside clean glass, apply spray, run wipers, wash one side and reload. Compare the driver view and exterior. Verify lights remain readable, missed areas remain dirty and removed soil is accounted for in [tool use](tools.md).
