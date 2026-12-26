# Rendering and runtime

For a requested AAA pass, inventory the entire visible pipeline, including small props, terrain, characters, VFX, water, HUD, and transitions. Build one representative slice, then cover every relevant scene and object family. Record exceptions for stylized, emissive, or deliberately unlit surfaces. Keep controls, collision, visibility, and simulation behavior stable. A UI-only patch should stay UI-only.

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
