# Unslop UI

[Read the skill](../skills/unslop-ui/SKILL.md) · [Copy the install prompt](#install) · [Research notes](#research-notes)

A good test for generic design is to swap the product name. Would the page still work for a dozen unrelated businesses? Try the same with a game prop. Could you move it into another world without changing its shape, materials, or history?

Unslop UI turns those questions into an implementation and review process for agents that support SKILL.md. It works with the project's existing stack. It includes no engine, asset pack, hosted service, or required plugin.

## Install

Copy this prompt into your agent. For a single chat, replace the first line with `Use this skill for this chat only. Do not install it.`

```text
Install this skill for the current project and use it for design work.
https://github.com/BRANDZ0/agent-skills/tree/main/skills/unslop-ui

Read SKILL.md. If installing, include the references.
Tell me whether it is active or needs a new session.
```

### Manual setup

1. [Download the ZIP](https://github.com/BRANDZ0/agent-skills/archive/refs/heads/main.zip) and extract it.
2. Open [skills/unslop-ui/](../skills/unslop-ui/). Import that folder into your agent or copy it into the project's skills directory.
3. Check that the folder contains `SKILL.md` directly. Start a fresh session and ask your agent to use the skill by name.

| Project | Example destination |
| --- | --- |
| Codex | `.agents/skills/unslop-ui/SKILL.md` |
| Claude Code | `.claude/skills/unslop-ui/SKILL.md` |

## Visual examples

These original mockups illustrate design decisions with sample data.

### Booking a press

<img src="../assets/unslop-web.svg" width="720" alt="A generic Book now page becomes an A3 press schedule with 17:00 selected on Riso 01 and cleanup time included.">

The booking page answers three questions before asking for a commitment. Which machine fits my paper? When can I use it? How much time do I have to print?

### Approaching a turn

<img src="../assets/unslop-hud.svg" width="720" alt="A centered turn notice hides the road. The revised HUD puts a yellow left chevron and 80 m in the top corner, matching the roadside signs.">

Both views show the same speed, turn, and distance. Moving the cue frees the sightline. Matching its shape to the road signs connects the interface to the world. A playable version still needs testing at speed.

## What changes in practice

| Request | Generic response | A direction grounded in the task |
| --- | --- | --- |
| Book a print workshop | Hero image, three benefit cards, Book now | A press schedule filtered by sheet size and cleanup time, with the next compatible slots on mobile |
| Design a night racing HUD | Neon speedometer and glowing panels | A turn cue shaped like the roadside markers, kept clear of the driving line and tested against bright signage |
| Model a courier's radio | Standard box with random scratches | A guarded dial usable in wet gloves, a grip that fits the rig, and wear concentrated at strap contacts |
| Improve a rainy harbor | Bloom and fog everywhere | Roofs interrupt rainfall, puddles collect in low spots, and signal lights remain readable from the boat |

These are example decisions. Each project gets its own direction.

## Try it

**Website or app**

> Use Unslop UI to rebuild the booking flow around the customer's actual decision. Compare two layouts using our real content, implement the stronger one, and test keyboard navigation, narrow screens, and a failed booking.

**Game HUD and assets**

> Use Unslop UI for a salvage game. Design a winch control and matching HUD cue that show cable tension without covering the load. Check the silhouette at gameplay distance, controller navigation, and the warning with color and sound removed.

**AAA rendering pass**

> Use Unslop UI to audit the entire racing scene from coastal sunset through the tunnel into the night city. Preserve lap timing and controls. Compare the same drive before and after on target hardware. Profile frame times and retained memory across repeated transitions. Run independent adversarial reviews and iterate until each applicable score reaches 9/10. Show any unmet gates.

## What the agent loads

| Guide | Evidence to request |
| --- | --- |
| [Web and apps](../skills/unslop-ui/references/web.md) | Actual content, responsive captures, keyboard path, error recovery |
| [Game interfaces and feel](../skills/unslop-ui/references/play.md) | Gameplay at peak pressure, input trace, safe areas and focus transitions |
| [Original asset production](../skills/unslop-ui/references/assets.md) | Blockout, source file, material checks and round-trip import |
| [Rendering and runtime](../skills/unslop-ui/references/render.md) | Matched captures, frame times, memory trends, quality tiers |
| [Review](../skills/unslop-ui/references/review.md) | Per-reviewer findings, reproduction steps and unresolved risks |

A connected editor or MCP can help the agent manipulate a scene. The host must provide access. For a full game review the agent needs a playable build, target hardware, and profiling evidence. A host without delegation can perform a labeled self-review. A numerical rating is a review target, never a certification. A finite memory test can detect growth without proving that every path is leak-free.

## Research notes

The following references informed the workflow. Their code, art, and paid components are separate from this skill. Check licensing, version support, and project fit before reuse.

### Design judgment

- [Impeccable](https://github.com/pbakaus/impeccable), [Anthropic frontend design](https://github.com/anthropics/skills/tree/main/skills/frontend-design), [Taste Skill](https://github.com/Leonxlnx/taste-skill), [Anti AI Slop Design](https://github.com/jalaalrd/anti-ai-slop-design), and [Beuniq](https://github.com/nurssk/beuniq-design-skill) informed the distinction between generic styling and product-specific decisions. The skill separates the visual critique from behavioral checks.
- [MengTo Skills](https://github.com/MengTo/Skills) and [Game UX/UI Skill](https://github.com/SillyToolValley/game-ux-ui-skill) illustrate reference-driven composition and screenshot review. Compare a specific property such as scale or hierarchy, then create an original solution.

### Interaction and component references

- For keyboard patterns and accessible behavior, start with [WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/). For compatible React projects, compare [React Aria](https://react-aria.adobe.com/), [Base UI](https://base-ui.com/react/overview/about), and [Radix Primitives](https://www.radix-ui.com/primitives/docs/overview/introduction).
- For dense workflows, inspect [BoardUI](https://boardui.com/), [EvilCharts](https://evilcharts.com/), [affectUI](https://affectui.com/), and [Arc UI](https://uiarc.dev/). Compare grouping, interaction states, and chart legibility using your data.
- For transition studies, inspect [Transitions](https://transitions.dev/), [Kobra](https://kobra.systems/), [Bencho](https://bencho.dev/), and [beUI](https://beui.dev/). Check interruption and reduced-motion behavior yourself.
- For visual exploration, compare [HorizonX](https://horizonx.so/), [Libraries.dev](https://libraries.dev/), [Okkernoot](https://okkernoot.dev/), and [Neural Canvas Hero](https://21st.dev/@iamspacecome/components/neural-canvas-hero). Ask whether the effect explains the product before adopting it.

### Game production and vocabulary

- [Hypercho](https://hypercho.com/) and [GameDev Superpowers](https://gamedevsuperpowers.com/) illustrate mechanics in motion. Translate a term into a testable change, toggle it, then compare the same input. [Xbox Accessibility Guidelines](https://learn.microsoft.com/gaming/accessibility/guidelines) inform the input and readability checks.
- [Game Studio Skills](https://github.com/bindaksu/gamedev-skills), [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios), [Claude Game Skills](https://github.com/Xyloforge/claude-game-skills), [Awesome GameDev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills), and [AI Game Dev UE5](https://github.com/Kizura-v/AI-Game-Dev-UE5) informed the split between playable prototypes, specialty guidance, and independent review.
- [Blender Game Skills](https://github.com/majidmanzarpour/blender-game-skills), [Blender Agent Skills](https://github.com/lobinni/blender-agent-skills), and [Scenario Blender skills](https://github.com/scenario-labs/skills/tree/main/skills/dcc/blender) informed the staged asset workflow. Verify export details against the [Blender manual](https://docs.blender.org/manual/en/latest/addons/import_export/scene_gltf2.html).
- For runtime investigations, consult [Unreal Memory Insights](https://dev.epicgames.com/documentation/en-us/unreal-engine/memory-insights-in-unreal-engine), [Unity Memory Profiler](https://docs.unity3d.com/Packages/com.unity.memoryprofiler@latest), and [Roblox performance diagnostics](https://create.roblox.com/docs/performance-optimization/identify) for the target version.
