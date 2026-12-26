# Resolve each hit once

For terminal outcomes use [death and interruption](npc.md#death-and-interruption) before generic recovery logic.

Create a single authoritative result per event and target. Record event ID, cause, time, contact, surface, affected region, incoming direction and severity. Apply project eligibility, armor, immunity and health rules in a documented order. Clamp health, handle incapacity or death once and distribute the same result to animation, HUD, sound, captions and optional effects. Repeated networking or collision callbacks must not repeat a hit.

## Fall damage

1. Track support loss, descent and first valid landing. Capture velocity immediately before collision resolution. For an outward support normal n use closing speed = max(0, -dot(actor velocity minus support velocity at contact, n)). Separate wall hits from walkable landings. Use the game’s authored height model instead if required. Never charge both for one fall.
2. Map closing speed through a tunable safe range and severity curve. Evaluate surface, water depth, active mitigation and landing stance once. A moving lift changes relative speed. A shallow puddle should not erase a hard landing. Reset stale descent on teleport, respawn and explicit traversal transitions.
3. Emit one landing result for all foot contacts. Rearm after genuine separation. Blend into landing compression, stumble, fall or recovery using [movement](movement.md). Test just below, at and above thresholds, stairs, slopes, bounce, moving support, gliding, shallow water, deep water and reconnect.

## Visible injury

Choose responses by actual target and resolved hit. Use appropriate cloth, armor, dust, sparks, optional blood or no mark. Provide off, reduced and full feedback when suitable. Keep hit readability through alternate cues. Turning off blood should also remove existing visible traces and prevent new ones without changing damage.

Prepare bounded particle bursts, wound masks or skinned marks, surface decals and optional trail assets. Attach moving marks in bone or surface space. Place world decals only on valid receivers with matching normals. Prevent projection through walls, onto the sky or across unrelated meshes. Limit repeated marks, fade by surface, age and weather, clear on despawn and recycle pooled effects. Keep gameplay tracking data independent from display preferences.

Test armor absorption, a missed contact, repeated hits, healing, a rolling character, water entry, despawn, camera cuts and simultaneous actors. Compare event counts, health deltas and active effects before and after cleanup. Verify client prediction reconciles without duplicate marks.
