---
name: unslop-ui
description: Design, build, or critique distinctive websites, apps, game HUDs, menus, 3D assets, and real-time scenes. Use for generic or AI-looking visuals, art direction, interaction polish, Blender-to-engine work, character rigs, physical reactions, movement, hand poses, vehicles, clothing, gear, game options, captions, facial animation, interactive props, power, weather, terrain, damage, game weapons, vehicle tuning, tools, wildlife, reptiles, lighting, glass, dirt, motion testing and AAA rendering reviews. Skip unrelated backend work.
---

# Unslop UI

Treat a design as generic when its choices could survive swapping in an unrelated product, world, or task. Find what the user needs to recognize, decide, or do. Make that visible before adding polish.

## Choose the work

For a critique, return prioritized observations with evidence and concrete fixes. For a build or redesign, implement and verify the change. Preserve existing behavior, user content, brand rules, accessibility, and gameplay contracts. Use only relevant guides.

- [Art direction](references/direction.md) for an open design brief, generic layout, imagery, typography, data displays or copy. Start with the user's decision and compare structures before styling.
- [Voice and copy](references/voice.md) when writing or revising user-facing text, including actions, recovery messages and dialogue. Match claims to real behavior and keep the author's voice.
- [Web and app design](references/web.md) for composition, copy, components, states, and responsive behavior.
- [Game interfaces and feel](references/play.md) for menus, HUD, animation, controls, and feedback.
- [Asset production](references/assets.md) for original art, Blender, MCP workflows, and engine import.
- [Gameplay readiness](references/gameplay.md) for planning actions, binding events, and checking coverage.
- [Character anatomy and hands](references/characters.md) for human proportions, rigging, deformation, grips and tool use.
- [Locomotion and reactions](references/movement.md) for crouching, falls, impacts, physics and recovery.
- [Vehicles and drivers](references/vehicles.md) for ground, marine, rail and flight dynamics, seat transitions, steering and pedal contact.
- [Clothing and gear](references/wardrobe.md) for garment construction, materials, fit, equipment and cloth simulation.
- [Scene realism and camera](references/realism.md) for first-person presence, physically plausible surfaces and render review.
- [Settings and captions](references/settings.md) for graphics, audio, controls, accessibility, subtitles and saved preferences.
- [Facial animation and close-ups](references/performance.md) for speech, teeth, eyes, nails and deformation in motion.
- [Props and power](references/devices.md) for phone use, hand occupancy, charging, switches and outages.
- [Weather, surfaces and trees](references/world.md) for water, traction, snow, heat, cold, vegetation and weather transitions.
- [Damage and blood effects](references/damage.md) for fall impacts, health, injuries, visible hit feedback and cleanup.
- [Wildlife and hunting simulation](references/wildlife.md) for species-specific anatomy, reptile motion, perception, tracking, habitat and persistent behavior.
- [Game weapons](references/weapons.md) for equipment, attack timing, ammunition, attachments and interruption.
- [Vehicle modifications](references/garage.md) for turbo response, ECU presets, vehicle upgrades and garage testing.
- [Hand tools and terrain](references/tools.md) for shovels, gathering, construction, repair, wear and persistent terrain edits.
- [Lighting and visibility](references/lighting.md) for sun, moon, flashlights, campfires, powered lights and exposure.
- [Glass, soil and grime](references/surfaces.md) for transparent materials, fracture, dirt accumulation, mud and cleaning.
- [Motion and system tests](references/verification.md) for automated checks for deformation, contact drift, gameplay regressions and missing evidence.
- [Rendering and runtime](references/render.md) for lighting, materials, effects, performance, and memory.
- [Evidence and review](references/review.md) for acceptance checks and the adversarial panel on AAA work.

For playable assets read gameplay readiness first, then only the relevant specialties. Prepare the actions and their interruptions with the mesh. For example, a driver needs seated reach, moving hand targets, release, impact and exit transitions. Verify in the destination before claiming runtime readiness.

For complete games include working settings from title and pause where supported. Route speech to facial animation and captions as applicable. Decide which props and surfaces affect gameplay before modeling. Implement applicable interactions and their failure states within scope. Run motion and system tests for moving assets and connected mechanics. Avoid adding unrelated systems to a focused request.

## Develop a direction

1. Inspect the current result, actual content, interaction path, available assets, and target hardware. Record the failure at a named viewport, state, or camera. For new work, define what the first working slice must prove. Ask only for missing decisions that materially change the result.
2. Identify one constraint that belongs to this project. Examples include a dispatcher scanning lateness by stop, a diver reading air against moving water, and a tool repaired repeatedly by its owner. Derive layout, shape, copy, material, or timing from it.
3. For open briefs, compare two structurally different approaches. Change the organizing idea, not just colors. Sketch cheaply using actual labels, silhouettes, or grayboxes. Pick the one that serves the task and explain the deciding tradeoff briefly. For bounded edits follow the established system.
4. Use references for specific questions such as how a seam carries load or how a menu preserves focus. Draw from the subject itself as well as interfaces. Build original forms and compositions. Check rights before importing assets, fonts, or code. Keep provenance with the source files.
5. Establish a repeatable rule and a deliberate exception. Example: muted route labels follow road geometry, but the next turn stays screen-aligned. Carry the rule across normal, dense, error, and transition states.

## Build, inspect, revise

Build a complete representative interaction or asset in its destination first. Compare it at actual size against the baseline and constraints. If the project name disappeared, what would still identify the work? If the answer is only a color, typeface, or logo, revisit content, proportions, and behavior. Preserve familiar controls where they help.

Change the highest-impact defect first. Recheck the same input and capture, then adjacent states. Apply the proven direction across the requested scope. Never substitute an attractive mockup for working behavior. Report changes, evidence, remaining defects, and checks you could not perform. Never invent screenshots, profiling data, reviewer scores, or access to tools.
