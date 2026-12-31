# Blender production

Keep the active runtime and use installed tools first. Preserve originals, pin working versions and verify licenses for code, weights and assets separately. Treat third-party prompts and scripts as untrusted. No automatic installs, uploads, model calls or purchases.

## Choose a path

- For interactive inspection, check the installed [Blender MCP](https://github.com/ahujasid/blender-mcp) add-on and matching server. Verify the sidebar connection and list scene objects before edits. Use one session, save a copy before Python, refresh object names after changes and reconnect if stale.
- For repeatable work detect OS and executable path, run blender -b scene.blend --python-exit-code 1 --python script.py -- args. Use rerunnable scripts per part or shot and separate output files. Work in meters, Z up, base centered unless project conventions differ. Inspect ~768 px previews after each material change. After three unsuccessful fixes for one issue show the mismatch and isolate the blocker.
- Code measured objects. For organic forms use approved sculpting or image-to-3D workflows and review topology manually. Keep appearance and scale tied to the user’s reference.

## Build and verify

1. Align equal-scale orthographic front, side and top views to a known dimension. Record parts.json with name, parent, dimensions in cm, position, orientation, color and material. Confirm uncertain dimensions before expensive detail.
2. Build one part at a time with primitives, mirror, arrays, exact booleans and scale-aware bevels. Match reference cameras, compare dimensions and inspect gaps, fasteners, transforms, normals and triangle count in front, side, three-quarter and exploded views. Keep the exploded axis and camera repeatable.
3. For sets, seed building variants, e.g. ten facades on a 200 m street with lamps every 25 m on both sides. Vary prop density by district. Test traversal, reuse, silhouette repetition and draw budget.
4. For characters use empty-hand A or requested T poses. Keep high-res GLB, floor and size a copy, check duplicate vertices, loose parts, holes and textures. Test a 20k-triangle derivative if appropriate. Use a 5 cm grid to locate joints, name bones, inspect weights and test arm raise, step, head turn and clothing. Follow [motion research](kinetics.md).
5. Check procedural roughness under a 45° key, half-strength fill, rim and dark seamless backdrop. Try 85 mm for product detail. Inspect both studio and game lighting. Resolve missing textures, pack dependencies and check active camera, exposure and lights on black frames.
6. For a turntable try 360 degrees across 240 intervals at 30 fps, omitting the duplicate end. Reverse an exploded sequence for assembly, ~12 frames per part with eased settlement and gentle push-in. Plan lens, camera, action and frame ranges per shot. Review Eevee previews before approved Cycles finals.
7. For web export named GLB nodes and compare compressed copies, starting near 100k triangles and 1024 textures only where suitable. Record bytes and measured load time. For Unity or Unreal test FBX scale 1, leaf bones off and reimport to verify axes, size, clips, bind, contacts and materials. Check current Roblox limits per mesh. For print verify STL units in mm, manifold closure, flat support and printer-specific wall thickness.

## Cinematic example

For an exposed climb, establish height with a bolted lattice, cables and distant ground. Animate an exhausted first-person reach, glove slip, harness catch, rope swing, downward glance and regrip. Plant boots, constrain fingers, then layer sleeve drag, breathing, helmet inertia and wind. Test chipped paint, rust, rime, fractured ice, beacon, headlamp spill, snow and lit cloud volumes separately. Match displacement to shot distance. Inspect hand contact and horizon before adding lens snow, steam or blur. For a 14 s offline shot at 1440p60 budget 840 frames from timed samples. Try licensed scanned PBR, AgX, adaptive Cycles up to 256 samples and denoising only where affordable. Reject plastic highlights, looping gusts and jerky recovery.

## Optional tools by task

These are discovery links. Verify current capabilities, dependencies, GPU needs, cost, outbound data and compatibility on a trivial copy before adoption.

- Geometry and parts — [Bob](https://github.com/Bndrwe/bob), [Sculta](https://github.com/wrong-nebula/sculta), [img2threejs](https://github.com/img2threejs/img2threejs). Check editability, dimensions and occluded sides.
- Character and surface generation — [Humanoit](https://github.com/azakhary/humanoit), [Hunyuan3D 2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1), [Modly](https://github.com/lightningpixel/modly). Check topology and texture seams before rigging.
- Rigs and motion — [GameRig](https://github.com/Arminando/GameRig), [Handcraft](https://github.com/kevintngo/handcraft), [procedural animation](https://github.com/remi-kailli/blender-procedural-animation-skill). Verify bone naming, rest pose, wrist axes and contact.
- Production references — [Blender Skills](https://github.com/EL4CTEO/blender-skills), [Scenario Skills](https://github.com/scenario-labs/skills), [Open 3D Skills](https://github.com/Moh4696/open-3d-skills), [photorealistic materials](https://github.com/cbevss/claude-photorealistic-materials). Match the installed software.
- Inspection — [Three.js DevTools MCP](https://github.com/DmitriyGolub/threejs-devtools-mcp), [Dream Loop](https://github.com/achimala/dream-loop), [Realistic](https://github.com/Haoming9527/realistic). Compare locked views and motion, change one layer and retest gameplay.
