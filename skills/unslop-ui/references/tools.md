# Give each tool a physical task

Apply [object continuity](objects.md) for source, storage, use and interrupted work. For adhesive tape track the roll and applied strip separately.

Define the working end, exposed handle length, primary and sliding hand anchors, reach, swing clearance, compatible materials, effort, wear, feedback and cancellation. Match the grip and stance to load. Preview the reachable work surface. Do not reward an animation that misses or passes through an obstruction.

## Shovel example

1. Probe from the character to the blade contact. Check permission, material, slope, depth, protected structures, underground obstructions, load capacity and nearby actors. A dry surface can hide rock or a buried object.
2. Plant feet, bend at hips and knees, slide the support hand, align blade to the surface and shift weight through the step. Separate push, pry, lift, carry and tip. Use a different response for loose dirt, wet clay, frozen ground or a blocked bite.
3. At contact let one terrain owner calculate the actual removable quantity. Transfer only that amount into blade load. If a cut fails, retain the original surface and give blocked feedback. Preserve loaded state after interruption. Never grant the same soil as both loot and blade contents.
4. At dump, check destination capacity, deposit the accepted amount and retain any remainder. Update shape, material, collision, navigation, nearby roots, water and support as appropriate. In a fixed landscape use authored dig sites and matching collision stages. Record edits across chunk boundaries and reload.
5. Replay at a seam and beside a foundation. Verify removed quantity equals carried plus deposited plus accounted losses in consistent units. Check for floating props, stale paths, duplicated resources and invisible holes. Use [surface feedback](surfaces.md).

## Other tool families

For nozzles, aerosols, hose lines, paint or extinguishers apply [spray responses](spray.md) and test the receiver as well as the emitter.

| Family | Contact and success check |
| --- | --- |
| Axe, pick, hoe, rake | Select wood, ore or soil by actual contact. Accumulate work on that target. Resolve depletion, tree fall or furrow once. |
| Hammer, wrench, drill, saw | Align with a work point, validate parts, support and available power. Pause progress on loss of contact. Inspect completed geometry and inventory cost. |
| Shears, knife, sickle | Select eligible growth and verify reach. Change plant stage, yield and regrowth timestamp together. |
| Bucket, pump, hose | Check fluid type, volume, rate and destination. Stop on empty, full, disconnection or power loss. Preserve partial fills. |
| Brush, cloth, washer | Project the working footprint onto reachable surfaces and update only contacted dirt. Check creases and opposite faces. |
| Rope, winch, jack | Validate anchors and load state. Drive tension or support from simulation and handle slack, obstruction, detach and unsupported loads. |

For each enabled verb test wrong material, no space, broken tool, interrupted use, repeat input, drop, repair and save/load. Decide explicitly whether a blocked attempt costs effort or wear. Keep alternate combat use on a separate action binding.
