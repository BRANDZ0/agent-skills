# Original assets from brief to engine

## Tool selection

Inspect host capabilities and project versions before choosing a path. A listed MCP connector may lack an active scene, export support, or authentication. Verify the intended document, units, selection, and writable destination. Use a separate collection or revision for experiments. Confirm returned objects exist and inspect their transforms and renders. Do not assume a successful tool call produced a usable asset.

Use connected image tools for authorized concept exploration, Blender for editable geometry, and the target engine for final evaluation when available. Keep private files local unless transfer is authorized. A hosted GPU, paid generation, or publishing step requires appropriate authorization. If tools are missing, deliver the most useful feasible source or specification and name the missing verification.

## Art direction before detail

Write a short asset brief with role, silhouette at play distance, real scale, construction method, wear cause, moving parts, collision needs, and target cost. Compare distinct thumbnails or blockouts against a scale reference. Change mass distribution, balance, and negative space before adding texture.

Example: a floodplain courier's radio must be operated in wet gloves. Try a low, wide unit with a single guarded dial against a vertical unit with an offset carry handle. Test grip and silhouette from the gameplay camera. Carry the chosen guard geometry into switches and HUD marks. Put wear on strap contacts and grit inside the dial recess. Uniform scratches, random cables, and a new paint tint do little to identify its owner.

For 2D families, define optical weight, stroke endings, silhouette, negative space, and light direction. Inspect at final pixel size. Distinguish actions in monochrome. Test atlas bleed, transparent fringes, nine-slice corners, hover, disabled, and selected states.

For interactive assets start the [action record](gameplay.md) at blockout. Fit [hands](characters.md), [wardrobe](wardrobe.md) and [vehicle anchors](vehicles.md) together where relevant. Reuse the same [movement tests](movement.md) and [camera route](realism.md) after export.

For generated trees and sticks use the [branch hierarchy and Blender starter](forest.md). For hulls and floating props check the [waterline and load](lake.md#hulls-and-boarding) before finalizing pivots and collision.

## Blender production gates

1. **Blockout.** Verify dimensions, axis conventions, pivots, modular grid, attachment points, and screen coverage. Inspect front, side, three-quarter, and gameplay views. Fix intersecting or unsupported parts.
2. **Form.** Spend geometry on silhouette and functional joints. Calibrate bevels to object scale. Inspect face orientation, shading seams, smoothing, and deformation at extreme poses. Keep the editable master separate from export meshes.
3. **Surface.** Check UV distortion, texel density, mip padding, intentional overlaps, and baked lighting needs. Test normal map tangent conventions in the destination. Treat base color and data maps according to their color spaces. Document packed channels. Compare dry, wet, and worn states under neutral and scene lighting.
4. **Runtime.** Set budgets from comparable shipped project assets at target instance count. Plan material slots, texture memory, LODs, collisions, sockets, rig weights, and animation clips. Check foot sliding, root motion, bounds, and transitions.
5. **Round trip.** Export only intended objects using the project's format. Reimport into a clean test scene and compare scale, orientation, pivot, materials, animation, collision, and draw cost. Keep source, export settings, license, and preview linked.

## Destination checks

- **Unity:** identify render pipeline and target platform first. Inspect importer scale, normal and mask maps, prefab overrides, rig/avatar, LOD transitions, batching, and material variants in a player build.
- **Unreal:** inspect centimeter scale, sockets, collision, lightmap UVs where used, material instances, virtualized geometry eligibility, streaming and fallback meshes. Verify in a packaged build.
- **Roblox:** validate dimensions against a player rig, mesh pivots, collision fidelity, texture channels, asset permissions, streaming, and touch layouts. Test on a constrained device with multiple instances. Profile client and server separately at the same checkpoint. Repeat respawns, player exits, and streamed region unloads. Track event connections, running tasks, instances, UI copies, and pooled emitters. Confirm abandoned owners release them. Recheck after reconnecting.
- **Other engines:** use their native scene, material, physics, and profiling tools. Validate on the actual target rather than inferring compatibility from a Blender preview.
