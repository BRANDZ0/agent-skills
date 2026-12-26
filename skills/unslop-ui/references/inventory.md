# Game menus, inventory and icons

For physical quest rewards and visible equipment changes use [object continuity](objects.md#mission-handoff). Check retrieval, contact, capacity and persistence together.

## Design for the player's next decision

Identify the game, camera, input, reading distance, screen constraints and three most frequent actions. Inspect the actual world, title treatment, item models and existing controls. For open briefs compare two different structures internally. Choose by time to act, legibility and fit with the game. Avoid shipping the same translucent panels, centered card grid, neon outlines or random rarity gradients in unrelated games.

Start with a grayscale mockup using real labels, quantities, costs and the longest likely names. Make one thing visually dominant. Establish type scale, baseline, spacing, edge construction, icon weight and a restrained accent with a clear purpose. Borrow one construction detail from the world. Keep tactile decoration away from numbers and hit targets. Preserve a readable alternative to any physical in-world display.

| Surface | Decision and layout | Failure case |
| --- | --- | --- |
| Title, profiles, saves | Put resume context near Continue. Separate new game, load and overwrite. Show actual checkpoint, play time and save state. | First boot, missing save, corrupt slot, cloud conflict |
| Pause, settings, controls | Keep resume prominent. Show current mapping, pending changes and a reversible preview. | Device disconnect, binding conflict, resolution rollback, unpaused multiplayer |
| Backpack, equipment, stash | Keep selection and capacity visible. Align equipped comparison values. Put actions near the selected item. | Full, overweight, filtered, damaged, locked, incompatible |
| Hotbar, weapon wheel | Order by muscle memory. Keep slot anchors fixed and selection visible outside the aim area. | Depleted item, interrupted equip, dead zone, device switch |
| Crafting, shop, trade | Show owned versus required, output, capacity, currency and final quantity before committing. | Stale price, rejected trade, partial stack, delayed response |
| Map, missions, skills | Preserve zoom and focus. Distinguish player, tracked objective, prerequisites and undiscovered areas. | Overlapping markers, locked branch, offscreen target |
| Lobby, matchmaking, scoreboard | Separate ready, searching, joining and reconnecting. Keep identity and team alignment stable. | Late join, host departure, reordered list, duplicate names |
| Dialogue, death, results | Keep speaker, consequences and next available action legible. Separate retry from abandoning progress. | Skip, respawn delay, long localization, missing rewards |

For unfamiliar surfaces map entry, decision, feedback, reversal, interruption and return. Build only relevant screens.

## Worked direction

A night courier opens a worn dispatch satchel. A narrow route strip shows the next stop and free space. The central list groups parcels by destination with weight aligned on the right. A single angled stamp marks overdue packages. A sewn tool loop anchors the quick slots. Selecting a parcel reveals its recipient and one handoff action. A full bag names the missing space and offers a transfer. Keep the stamp off the address.

For a cockpit game try a fixed instrument rail with an active subsystem detail view. Compare the two designs with their title removed. If only the color changes, reconsider grouping, input path and material cues.

## Item and hotbar logic

1. Use one authoritative inventory. Separate item definition, unique instance or stack ID, quantity, condition, ownership and slot binding. Bind shortcuts by stable ID or an explicitly defined item-type policy. A filtered row index is never item identity. Distinguish focused, selected, queued and actually equipped.
2. Support the project's move, split, merge, swap, rotate, equip, quick transfer, drop and cancel paths. Preview the destination and remaining capacity. Validate bounds, footprint, weight, stack cap, compatibility and ownership before committing. A rejected operation leaves both containers intact. Provide click or controller alternatives to dragging.
3. Specify which ID survives split and merge. Update shortcuts and equipment in the same transaction. On depletion clear or rebind according to the documented policy. Test sorting, filtering, pickup while open and save/reload. Quantities must balance across containers except for explicit creation, consumption or destruction. Treat dropped world objects as owners.
4. In multiplayer show pending state, deduplicate requests by operation ID and reconcile from the authoritative result. Test rejection, duplicate acknowledgments, stale selections, simultaneous loot and disconnection. Do not create a second visible prop while waiting for equip. Align the held prop with [hand contact](characters.md#hands-in-motion) and the committed animation marker.
5. Keep the binding glyph, item silhouette, count and durability in separate zones. Show cooldown progress without hiding the icon. Keep the empty slot legible. Use a persistent selection shape and a separate equipped mark. Exercise number keys, wheel direction, controller bumpers, remapped actions and touch where supported. Use a radial dead zone and stable sector selection for wheels.

## Icon family

- Inventory the actual categories. Include tools, weapons, ammo, consumables, resources, armor, quest items, abilities, buffs, debuffs, currencies, map markers, system actions and device prompts only as needed. Give each a semantic name and a text fallback.
- Establish a shared keyline grid, padding, optical center, corner treatment, stroke family, camera angle, light direction and material response. Use a single visual language within each family. For detailed item renders use consistent scale cues, a clean alpha edge and the actual asset. For small action glyphs start with bold original silhouettes.
- Separate lookalikes by outline and negative space. A capped bottle, folded bandage and injector should survive a monochrome test. Reserve overlays for meaningful states. Pair color with a notch, symbol, label or pattern. Keep lock, active, broken, empty and unavailable distinct from keyboard focus.
- Review a contact sheet at actual minimum and maximum UI scale over dark, bright and busy scenes. Hide names, shuffle similar items and check recognition. Recheck with three-digit counts, selection, cooldown and durability together. Inspect atlas bleed, mip blur, scaling and clipped outlines. Replace unresolved placeholders before shipping. Verify source and attribution for imported artwork.

## Interaction review

Give each screen one input owner. Restore prior focus and scroll on Back. If an item disappears choose the nearest valid neighbor. Preserve selection through a layout change. Check every directional path, including disabled rows, empty tabs, nested dialogs and list virtualization. Trap focus inside the top modal. Cancel drag on interruption. Consume the closing input so it cannot fire a weapon. Switch device glyphs on intentional input and refresh on rebinding.

Capture first open, full, empty, selected, pending, denied, cancel and return states as applicable. Test safe areas, long translations, enlarged text, keyboard-only, controller-only, narrow and ultrawide layouts. Verify navigation without sound or color alone. Profile a full bag during gameplay. Cache thumbnails, reuse cells and avoid rebuilding the entire list per frame. Follow [game interface checks](play.md) and [settings](settings.md).

### Check controller paths

For a fixed menu state export every intended focusable control and its actual directional, tab and Back transitions. Use an explicit return control as exit. Check each modal, input mode and changed layout separately. Run `python3 scripts/check_focus.py menu.json` from the skill directory.

```json
{
  "entry": "bag",
  "exits": ["close"],
  "controls": {
    "bag": {"right": "gear", "back": "close"},
    "gear": {"left": "bag", "back": "close"},
    "close": {}
  }
}
```

Exit 0 means every listed control is reachable and can reach an exit. Exit 1 reports missing targets, unreachable controls or traps. Exit 2 means malformed input. The export must include controls even if navigation currently misses them. Verify actual input, legibility, focus indicators and return behavior in game.

## Implementation references

- [Godot Menus Template](https://github.com/Maaack/Godot-Menus-Template) for screen flow and options. [InputGlyphs](https://github.com/eviltwo/InputGlyphs) for device-aware Unity prompts.
- [GLoot](https://github.com/peter-kish/gloot) for slots, stacking and serialization. [Expressobits Inventory System](https://github.com/expressobits/inventory-system) for separate UI, hotbars and multiplayer. [Unreal InventorySystem](https://github.com/benolimits/InventorySystem) for drag between backpack and quick slots.
- [Game Icons](https://github.com/game-icons/icons) for studying readable silhouettes. Check the [license](https://github.com/game-icons/icons/blob/master/license.txt) and credit each applicable author when using assets. These references are optional. Do not copy an entire game's visual identity.
