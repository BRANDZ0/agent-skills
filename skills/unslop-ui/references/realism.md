# Realism from the play camera

Choose a real scale reference, time of day, weather, camera height and closest viewing distance. Match the intended level of stylization. Block the route first. Compare the same views after every lighting, geometry or material change.

- **Construction:** verify support, fastening, bevel size, hinge clearance, contact shadows and reach. Cluster dirt by drainage and wear by use. Break repetition in silhouette, spacing and age before adding noise.
- **Materials:** compare cloth, skin, hair, glass, painted metal and rubber under soft neutral and directional light. Check real-scale texture frequency, roughness, reflections and thin edges. Preserve pores and weave without sparkling at distance. Inspect eye wetness, lip separation, hairline and skin tone across lighting changes.
- **Environment:** vary vegetation by exposure, foot traffic and soil. Check roots meet the terrain, wind affects connected branches consistently and nearby small objects have believable weight.
- **View:** for authored POV, lead turns with gaze, let head and torso follow and tie modest vertical motion to actual steps. For interactive cameras preserve immediate input, horizon stability and reduced-motion settings. Avoid compulsory blur, blink or bob. Test indoor-to-sunlight exposure without losing important cues.
- **Review:** follow an uncut route from seated to standing, reach a latch, walk across a threshold, look down, turn and return. Inspect hands, reflections, shadow, feet and body continuity. Add inspection cameras to expose hidden defects. Review at speed and scrub contact frames. Compare Blender with the target build at its actual resolution and performance budget. An offline render alone cannot validate runtime behavior.

## Build a believable map from a playable route

Block out one continuous route at player scale before scattering detail. Include a distant landmark, approach, threshold, close interaction and reverse view. For driving, check sightlines at speed and turn clearance. For FPS, compare standing and crouched sightlines with actual collision. Save cameras and a seed to repeat the route.

Derive broad terrain layers from slope, height, drainage and use. Anchor trees and structures to sampled ground, reserve road and doorway clearance, and vary clusters by habitat. Break visible tiling with large-scale variation. Place wear where feet, tires, hands or water reach. Tie rendered surface blends to physical material, traction, footfalls and impact feedback. Inspect grazing angles, repeated silhouettes, floating roots, collision seams, light leaks, streaming stalls and detail popping in both directions. Compare neutral light, final weather and a low-detail setting.

For generated meshes inspect the untextured silhouette, scale, pivot, UVs, normal seams and moving-part separation in Blender. Correct fused joints and baked highlights before building collision and detail levels. Reimport one representative asset and test its closest interaction before processing the batch.

Study [Cinder Wardens](https://github.com/Legendo-1/ZSurvivalGame) for terrain masks, [Castle on the Crag](https://github.com/Su3Doesign/wizardingworld) for modular stonework, [Treeline](https://github.com/dev-kkyu/treeline) for Meshy to Blender to Unity, [Village Mesh](https://github.com/martian3062/village_mesh) for mapped streets, [WeaponForge](https://github.com/lommaj/ModArena/blob/HEAD/Docs/Art/WeaponForge151.md) for generated prop cleanup and [Strike Force asset tools](https://github.com/ClementLacoste7/StrikeForce/tree/HEAD/Tools/AssetSetup) for scripted imports.
