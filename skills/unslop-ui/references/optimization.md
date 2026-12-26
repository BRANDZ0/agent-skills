# Game optimization

Apply to playable changes, from a single effect to an entire game. For a small edit measure the affected path. For a full build include the frame_budget and runtime_resources groups. Use existing project tools first. Keep optimizations reversible and preserve the game's visual direction, responsiveness, accessibility and rules.

## Define a repeatable run

1. Read the project's minimum and recommended device targets, resolution, quality, refresh, frame cap and latency goals. Record build revision, CPU, GPU, RAM, VRAM, driver, OS, power mode, renderer, sync, upscaling and frame generation. When targets are absent choose a provisional baseline and label it. Never assume high-end hardware. Keep generated frames separate from simulation and input timings.
2. Set frame time to 1000 / target FPS. At 30, 60, 90 and 120 FPS that is approximately 33.33, 16.67, 11.11 and 8.33 ms. Reserve headroom for spikes. CPU and GPU stages can overlap. Inspect the critical path and waits instead of adding their durations. Set separate project limits for RAM, VRAM, cold start, scene transitions, audio underruns and server tick time.
3. Save a reproducible camera or input replay with seed, player count, spawn density, network conditions and start/end markers. Capture a packaged build on target hardware. Use instrumented builds to explain costs and production-equivalent builds to verify gains. Keep cold launch and first use separate from warmed traversal. Never discard a real hitch as warmup.
4. Capture a quiet control, a typical route and a worst case. Examples include a fast drive into a dense market, first explosion beside reflective water, or a crowd with voice, breath, cloth, ragdolls and shadows. Test menu to spawn, death, respawn and level unload. Use multiple matched runs, ideally three or more per condition. Report run variation. Include sustained play on battery-limited devices and repeated enter/exit cycles for memory.
5. Identify the largest reproducible cost. Change one cause at a time and rerun the same route. Keep a change only when it helps beyond run variation without breaking quality. If the target is unavailable, provide the patch, trace hooks or replay steps and mark results pending.

## Find the limiting work

| Evidence | Next experiment and repair | Protect |
| --- | --- | --- |
| GPU frame drops as resolution increases | Hold scene and caps fixed. Compare GPU pass times at two render scales. Inspect transparency, shadow cascades, reflections, post effects and redundant passes. Cull occluded work and reduce overdraw before reducing image quality. | Readable HUD, silhouettes, nearby contact shadows and stable motion |
| Render thread stalls with dense props | Inspect draw submission, state changes and visibility. Try instancing repeated meshes and grouping compatible materials. Measure culling granularity and memory after batching. | Unique materials and visibility around corners |
| Main thread spikes with crowds | Trace per-frame queries, allocations, AI, animation and pathfinding. Cache stable lookups, stagger noncritical perception, batch jobs and bound pools. Stop work on inactive actors. | Nearby animation, footsteps, attack timing, hitboxes and deterministic state |
| Physics cost rises after a slow frame | Inspect fixed-step backlog, contact pairs, substeps and active bodies. Simplify distant colliders, filter unused pairs, sleep settled bodies and budget cosmetic debris. | Authoritative simulation, fast projectile sweeps and vehicle stability across frame rates |
| First encounter freezes | Correlate disk reads, decompression, shaders, pipeline creation and uploads. Precache actually used variants, stage uploads and preload likely next cells asynchronously. Verify a clean first run and account for added startup time. | No hidden loading freeze or unbounded preload |
| Memory climbs on every reload | Compare snapshots at the same settled point. Inspect retained references, event subscriptions, streaming handles, texture residency and pooled objects. Bound caches and verify a plateau after reuse. | Avoid repeated unload and reload churn |
| Smooth frames but delayed controls or teleporting players | Separate present queue, input sampling, server tick p99, packet loss, jitter, bandwidth and interpolation. Profile interest management, replication frequency and delta updates under realistic player counts. | Authority, reconciliation, interaction range and input response |
| Sustained slowdown on mobile | Trace temperature, clock changes, memory and power. Try a sustainable frame cap and bounded resolution changes with hysteresis and cooldown. | Stable pacing and legible UI without oscillation |
| UI, particles or sound dominate | Split frequently invalidated UI regions, virtualize long lists and batch updates. Pool emitters, cap translucent coverage, prioritize audible voices and avoid synchronous decoding. | Essential alerts, dialogue sync, screen-reader behavior and captions |

For imported Blender or Meshy assets inspect vertex counts after UV and normal splits, material slots, skin influences, morph targets, texture dimensions and mip residency. Build screen-size LODs with transition hysteresis. Check facial seams, finger contacts, silhouette, foliage shimmer and locomotion against the source. Use target-specific compression and compare artifacts, download size, decode time and resident memory separately. Avoid shipping unused source assets. Keep editable originals intact.

## Tools by project

Use only relevant, compatible tools. Check project versions, platform support and licenses before adding dependencies. No external install is required for the CSV helper.

- **Unity** — Inspect CPU Timeline, rendering, GPU and allocation markers in a connected player. Compare multiple frames with [Profile Analyzer](https://docs.unity3d.com/Packages/com.unity.performance.profile-analyzer@latest/) and retained objects with Memory Profiler. Study [Unity ECS samples](https://github.com/Unity-Technologies/EntityComponentSystemSamples) when many similar entities dominate. Avoid a broad rewrite without measured need.
- **Unreal** — Start with `stat unit` and GPU pass timings. Use [Unreal Insights capture examples](https://github.com/CesiumGS/cesium-unreal/blob/main/Documentation/performance-profiling-with-unreal-insights.md) for thread, loading and task correlation. Investigate [PSO precaching](https://dev.epicgames.com/documentation/unreal-engine/pso-precaching-for-unreal-engine) for first-use pipeline stalls. Compare packaged builds.
- **Godot and browser games** — Use the [Godot profiler](https://docs.godotengine.org/en/stable/tutorials/performance/cpu_optimization.html) or browser Performance and Memory traces. Inspect script time, physics, GPU work, main-thread long tasks and resource uploads. Avoid synchronous GPU readbacks in the hot loop.
- **Tracing** — [Tracy](https://github.com/wolfpld/tracy) for native CPU/GPU zones, waits and allocations. [Perfetto](https://github.com/google/perfetto) for system scheduling and Android traces. [PresentMon](https://github.com/GameTechDev/PresentMon) for Windows frame histories. [RenderDoc](https://github.com/baldurk/renderdoc) for inspecting individual draws and resources. Verify timing outside capture overhead.
- **Asset pipelines** — [meshoptimizer](https://github.com/zeux/meshoptimizer) for simplification and vertex order, [KTX-Software](https://github.com/KhronosGroup/KTX-Software) for texture packaging and [ozz-animation](https://github.com/guillaumeblanc/ozz-animation) for skeletal animation processing. Validate the target importer and runtime before adopting a format.

## Frame checks

From the skill directory run [check_frames.py](../scripts/check_frames.py) with one interval in milliseconds per frame in a CSV column named `frame_ms`. Use the same metric and units for both captures. Example limits below are illustrative. Choose tolerances before inspecting results.

```sh
python3 scripts/check_frames.py after.csv --baseline before.csv --fps 60 \
  --p99-ms 17 --hitch-ms 33.4 --max-hitches 0 --max-regression-pct 5 --min-seconds 60
```

For [PresentMon CSV](https://github.com/GameTechDev/PresentMon/blob/main/README-ConsoleApplication.md), select one process and swap chain. Use `--column MsBetweenPresents` for application present intervals. For displayed pacing use valid `DisplayedTime` intervals only and report non-displayed frames separately. Never silently drop stalls, mix streams, substitute GPU duration or use cumulative timestamps. Invalid or missing intervals stop the checker.

The report uses total frames divided by elapsed time for average FPS, nearest-rank p50/p95/p99 in ms, strictly over-budget percentage and longest streak, worst frame index and hitch frame count at or above the threshold. Consecutive hitch frames may be one incident. Positive p99 change means slower. Defaults use one frame budget for p99 and twice the budget for a hitch, with zero hitches allowed. Adjust for capture precision and sync cadence. Exit 0 meets configured checks, 1 misses a limit, 2 indicates bad input. Short samples and unequal durations produce warnings. The tool cannot verify scene equivalence, measure input latency or diagnose a cause on its own.

## Ship decision

Compare the same scenes side by side at matched settings. Test responsiveness, animation contacts, streaming pop-in, collisions, network synchronization, captions and audio continuity. Preserve user-selected quality settings. Offer scalable presets separately from measured like-for-like wins. Record baseline and candidate build IDs, device, route, run count, frame tails, hitch counts, memory peaks, load times, evidence paths and remaining risks. Add reproducible checks to existing CI where stable hardware is available. Keep noisy shared-runner results informational. Do not claim a universal FPS guarantee.
