# Rendering and runtime

For a requested AAA pass, inventory the entire visible pipeline, including small props, terrain, characters, VFX, water, HUD, and transitions. Build one representative slice, then cover every relevant scene and object family. Record exceptions for stylized, emissive, or deliberately unlit surfaces. Keep controls, collision, visibility, and simulation behavior stable. A UI-only patch should stay UI-only.

## PBR materials

Adapt this prompt to the objects actually visible in the shot.

> Use PBR materials (physically based rendering). Make each surface recognizable by how it catches light. Match base color, roughness, metallic response and normal detail to its construction and real-world scale. Keep the art direction, geometry, camera, lighting and gameplay unchanged for this pass. Show the original and the material upgrade side by side from the same view.

- **Wood, brick and fabric.** Follow board grain, recess mortar and align weave with garment panels. Use subtle normal detail and vary roughness at handled areas. Keep these surfaces nonmetallic. Check that fine patterns stay stable at gameplay distance.
- **Painted metal.** Treat ordinary opaque paint as nonmetallic and exposed steel as metallic. Match chips to edges and use. Keep paint intact on a new object. Use roughness to control highlight spread.
- **Import and inspect.** Reuse the engine’s material workflow and existing maps. Check color versus data texture settings, channel packing, normal orientation and whether the shader expects smoothness or roughness. Avoid baked lighting in base color. Use constants where a texture adds no visible benefit.
- **Compare.** Lock exposure, framing, light, weather and animation time for both captures. Check at play distance and close up. Then sweep a light across both versions to catch inverted detail, seams and plastic shine. Check frame time and texture memory against the project budget. Keep deliberate stylization. For a new asset, label any plain-material baseline as a preview. If rendering is unavailable, report what remains unverified.

## Layered scene pass

For a full visual rebuild use the following sequence. Match the brief and existing world. Use the complete storm treatment for a requested storm scene. Skip irrelevant layers with a reason, including water in a dry interior. Follow [character movement](movement.md#layered-motion-pass) for moving actors.

1. Replace visible blockouts with detailed models at matching scale, pivot and footprint. Preserve gameplay colliders, cover, navigation and interaction sockets. Inspect silhouettes at play distance.
2. Assign physically plausible materials by surface. Share equivalent materials and vary roughness and normal detail at real scale. Inspect grazing highlights for plastic skin, oversized grain or inverted normals.
3. Animate storm clouds and let sky changes drive ambient lighting and reflections coherently. Keep cloud direction consistent with wind. Stagger expensive environment updates and check for visible jumps.
4. Combine broad water swells, smaller crossing waves and fine ripples. Match normals to displacement. Blend sky reflection by viewing angle, shallow and deep color by water thickness, and crest foam by steepness with gradual decay. Check banks, submerged legs and floating objects against the existing simulation.
5. Give one warm practical source a visible emitter and distance falloff. Show local spill on nearby characters, walls and water. Check occlusion behind walls and avoid a global orange tint.
6. Add wind-driven rain with shelter masks and surface hits. Align splashes to hit normals and surface type. Match wetness, puddle rings and foot contacts. Bound particle counts and overdraw.
7. Add distance mist, restrained glow around bright sources and a final grade in separate comparisons. Preserve silhouettes, skin tones, warning colors and HUD contrast. Inspect dark interiors and bright exits in motion.

## Matched comparisons

Record the original input replay, simulation ticks, seed, camera, weather phase, resolution, hardware and build. Lock unrelated settings. Compare each new layer with the last accepted version and finish with original versus final. Provide labeled paired images for static edits and synchronized clips for movement, animated weather and transitions. Include normal speed and slow contact review. Link the actual captures per layer with the change, measured cost and decision. Continue without waiting for approval between layers unless requested.

Replay identical inputs and compare simulated transforms, collision outcomes, triggers, inventory, damage and action timing within documented project tolerances. Separate visual offsets from simulation. Revert regressions before stacking more work. Add project-specific checks to `extra` for each changed layer. The scope checker checks evidence records. Inspect the captures yourself.

Use the requested target or project budget. If neither exists, provisionally target 60 FPS (16.67 ms per frame). Follow [runtime profiling](optimization.md) and compare each step against the last accepted capture. For a 60 FPS run with a frame_ms column use `python scripts/check_frames.py after.csv --baseline before.csv --fps 60`. Record p99, worst spikes, missed frames and hardware. Inspect misses even when p99 passes. Reduce the costly layer and replay. Check all layers together under maximum visible load. If capture or target hardware is unavailable, provide reproducible steps and label the missing comparisons or performance unverified.

## Baseline

Use [runtime profiling](optimization.md) for before and after captures, bottleneck isolation and frame checks.

Lock a repeatable camera path, hardware, build, resolution, quality preset, and seed. Capture bright and dark frames plus motion. Include the busiest scene and a cold traversal. Derive milliseconds per frame as 1000 divided by target FPS. At 60 FPS the whole frame has about 16.7 ms. Track CPU and GPU separately, frame-time percentiles, hitches, peak resident memory, and streaming pressure.

## Work in this order

1. **Light and exposure.** Set world scale and exposure reference. Establish a motivated key, physical sky or calibrated HDRI environment, and believable bounce. Avoid double-counting sunlight in the environment and directional source. Match probe placement to indoor and outdoor zones. Compare baked lightmaps and probes for static sets with dynamic GI for moving light or changing geometry. Check light leaks, dark corners, and moving characters.
2. **Materials.** Audit every family with neutral light and a moving highlight. Use physically plausible base color, metalness, roughness, normals, and appropriate texture scale. Add clear coat, anisotropy, transmission, or subsurface response only where the material warrants it. Break visible tiling with localized variation. Check glossy shimmer, mip transitions, tangent seams, and wetness under changing light.
3. **Grounding.** Tune shadow range, cascades or virtual maps, bias, and softness. Inspect wheels, feet, rails, and thin geometry. Add contact shadows where grounding fails. Avoid double-darkening baked occlusion with screen-space AO. Check detached shadows and acne at grazing angles.
4. **Reflections.** Establish probes or captures as fallback. Use planar reflections for a critical flat surface, SSR for visible detail, and ray tracing where supported and affordable. Check Fresnel response, roughness, off-screen loss, disocclusion, and reflection stability during camera turns.
5. **World and weather.** Use aerial perspective or height fog to separate planes. Add volumetrics only where light scattering matters. Link rain shelter, splashes, surface darkening, puddles, wind, and audio. Keep precipitation out of interiors. Match shore foam and water movement to scale. Vary foliage by slope, moisture, and exposure. Preserve recognizable landmarks and enemy silhouettes.
6. **Camera and output.** Establish a linear lighting workflow and one appropriate display transform. Inspect highlight rolloff, black detail, white balance, and exposure adaptation at transitions. Avoid applying a filmic transform twice. Add restrained bloom around genuinely bright sources. Check grading against skin, road cues, and accessibility colors.
7. **Motion.** Check motion vectors on skinned, instanced, and wind-driven objects before TAA or temporal upscaling. Reset history on camera cuts. Compare native and reconstructed images in motion for trails, edge crawl, and disappearing particles. Evaluate velocity-based motion blur with an off setting. Keep HUD and captions sharp. Avoid using depth of field, shake, or lens effects to conceal defects.
8. **Sound and effects.** Match effects to event timing, scale, and material. Test obstruction, surface footsteps, reverb transitions, voice limits, and the mix under load. Bound particles and transparent overdraw. Verify that reducing effects leaves gameplay telegraphs intact.

## Spend measured headroom

- GPU-bound: isolate passes with captures and toggles. Reduce overdraw, light overlap, expensive shadows, and resolution of costly passes before removing signature shapes. Compare instancing, LOD/HLOD, impostors, and occlusion where appropriate.
- CPU-bound: inspect simulation, draw submission, object churn, and synchronization. For traversal hitches separate shader compilation, asset I/O, and residency. Prewarm measured hot paths. Bound prefetch and pools.
- Offer tested quality tiers. Lower tiers can replace dynamic GI with baked lighting, expensive reflections with captures, or volumetrics with depth fog. Preserve gameplay cues. Check battery and thermal behavior on mobile. Frame generation does not repair input latency.

## Memory is a release gate

Track owners and teardown for listeners, timers, tasks, render targets, buffers, textures, audio, caches, and spawned objects. Prevent late callbacks from retaining unloaded scenes. Bound caches and pools. Handle cancellation, failed loads, and shutdown.

Warm up, capture a baseline, then repeat identical enter, play, exit, and reload cycles. Sample the same quiescent checkpoint each time after normal cleanup. Compare live object counts, retained references, allocations, CPU memory, GPU residency, and resource handles. Separate transient peaks and bounded cache plateaus from growing retention. Extend the run for slow growth. Trace survivors to owners, fix teardown, and repeat. Block release on confirmed leaks. Report test duration, cycles, hardware and observed trend. Never promise zero leaks from a finite run.

## Three.js browser scenes

Detect `three`, `@react-three/fiber` or an existing Three.js import map. Apply this pass to relevant 3D tasks even if the user only says “make it look real.” For a new browser scene, choose Three.js when it fits the target. Keep existing Unity, Unreal and other renderers. Preserve intentional stylization. For a browser driving game combine `init game threejs racing environment`. For a model viewer start with `init threejs` and document narrower checks.

### Establish a reference shot

Pick one demanding gameplay view and a short repeatable camera move. Record units, lens, viewpoint, time of day, dominant light direction and material references. For a garage exit, start beside a parked car, turn across the wet ramp, then drive into daylight. Capture the same frames before and after with exposure locked for diagnosis. Judge shape, scale and contact at play distance before adding effects.

### Build and diagnose

1. **Respect the installed version.** Inspect the lockfile, renderer creation and current post-processing chain. Match core and addon versions. In R3F use the existing Canvas, camera, render loop and color settings. Avoid a second renderer or animation loop. Check who owns final output before changing it.
2. **Import a representative GLB.** Use GLTFLoader or the project's wrapper. Configure KTX2Loader with renderer support detection for compressed textures, and Draco or Meshopt only when the file needs it. Verify meters, axes, pivots, silhouettes, bevels, UV scale and tangent seams. Compare a moving skinned asset against its approved neutral pose. Preserve imported material assignments, skeletons and morph targets.
3. **Fix color at the source.** Preserve loader annotations. For manually loaded conventional sRGB base color and emissive images set `texture.colorSpace = THREE.SRGBColorSpace`. Keep normal, roughness, metalness and AO data at `THREE.NoColorSpace`. For glTF ORM check red occlusion, green roughness and blue metallic. Verify a neutral gray patch and skin tones before grading. If the scene looks milky, bypass post effects and look for duplicate output conversion.
4. **Light the materials.** Start with MeshStandardMaterial and a correctly oriented HDR environment assigned to `scene.environment`. A visible background alone does not supply this lighting. Check a chrome sphere and rough gray sphere while rotating the camera. Align the shadow light with the sky and avoid duplicate sun energy. Reserve MeshPhysicalMaterial features such as clearcoat for visible benefits. Distinguish coated car paint, rubber, brushed metal and damp concrete by highlight width and surface detail. Localize wetness to exposed surfaces and low spots.
5. **Anchor motion.** For WebGL shadow maps enable renderer shadows, select casting lights and set relevant mesh castShadow and receiveShadow flags, including imported children. Tighten the directional shadow camera around the playable region before increasing map size. Inspect feet and tires at grazing angles while moving. Tune bias in small steps against acne and detached shadows. Use baked indirect light for static architecture and preserve moving contact. Keep reflection probes or environment lighting when screen-space reflections lose off-screen objects. Budget a planar capture only for a prominent flat reflector.
6. **Transform once.** Work in linear light. Compare neutral and filmic tone mapping at matching reference brightness. In WebGL EffectComposer place OutputPass after linear effects and before any pass requiring sRGB input. Direct rendering already has an output path. For WebGPURenderer use the installed version's node pipeline (RenderPipeline where supported) and its output transform. Do not stack WebGL composer passes onto it. Test WebGL 2 fallback separately for shader and feature parity. Keep HUD and captions clear of scene bloom and depth of field.

### Prove the result in motion

- Repeat the shot in sun and shade. Check highlight clipping, disappearing reflections, shimmering fences, foliage edges and wheel contact. Test resize, high pixel density and returning from a background tab. Update camera projection and drawing buffer, composer and dependent target sizes consistently. Apply pixel ratio once.
- On a target desktop and a lower tier where available, record browser, GPU, backend, resolution, pixel ratio, p95 frame time and cold-load stalls. Use renderer.info counters for draw calls and resource trends where available. Count all passes and measure time separately. Compare a lower internal resolution with effects toggled individually. Scale expensive reflection updates, shadow range and pixel ratio against the measured bottleneck. Instance repeated props in cullable groups. Preserve silhouettes, controls and legible cues.
- Repeat unload and reload. Dispose owned render targets, textures, materials and geometries when unused. Respect shared loader caches and R3F ownership. Verify resource counts settle after warm-up. Test a failed asset load and a supported fallback. Record the route and actual captures in the scope evidence. Mark missing device or visual checks unverified.

Official references · [GLTFLoader](https://threejs.org/docs/pages/GLTFLoader.html) · [Material maps](https://threejs.org/docs/pages/MeshStandardMaterial.html) · [Color management](https://threejs.org/manual/pages/color-management.html) · [OutputPass](https://threejs.org/docs/pages/OutputPass.html) · [WebGPU](https://threejs.org/manual/pages/webgpurenderer) · [RenderPipeline](https://threejs.org/docs/pages/RenderPipeline.html) · [Example source](https://github.com/mrdoob/three.js/tree/dev/examples)
