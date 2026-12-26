# Physical objects, storage and use

For every interactive prop infer the missing links between seeing it, obtaining it, using it and leaving it somewhere. Use actual level, equipment and inventory data. Add the needed motions and recovery states in the existing game. For an art-only task provide the requested asset and appropriate pivots without building a new gameplay system.

## Follow one object

- Identify the item type, persistent instance or stack, current owner, physical location, scale, weight, moving parts, occupied hands, working end, usable surfaces and resulting state. Distinguish visible attachment from inventory ownership. A second hand may share contact without creating another item.
- Decide where it came from. Use an established pocket, belt, sheath, bag, case, shelf, vehicle or nearby surface. Fit the container opening and item size. A bulky parcel may need two hands or a counter. If a required prop is missing in a new scene, establish it during setup. In an existing save resolve missing data explicitly. Never silently mint a second quest item.
- Identify prerequisites such as opening a lid, setting down a cup or turning a handle. Reach with a free hand, establish grip, release the old support, move with clearance, interact and stow, drop or leave the result. If a rigid item clips through a closed bag or sleeve, change the path or open the obstruction. Review [grip and reach](characters.md#held-object-reach-and-twist).
- Drive sound, particles, resistance, quantity and UI from actual contact or state change. Preserve world pose when changing parents. Hide a stored prop only once occluded or fully inside. Never show two independent models during an equipment swap. Digital credits or intentionally abstract rewards may use direct feedback.
- Test empty, broken, full, rejected, cancelled, interrupted, dropped, reused, streamed out and reloaded states as applicable. Track one owner or world location per instance. For stacks, balance units transferred, consumed, discarded and remaining. On failure restore any still-valid prior state and retain irreversible changes already made.

## Mission handoff

For a physical mission gift use handoff plus death if applicable. Plan the [approach](npc.md) and availability of both actors before starting the line. Example: a courier walks around a parked van, stops within reach, swings a satchel forward, opens the flap, takes a key from a front pocket and offers it bow first.

1. Reserve a unique mission transfer ID and the stored item. Check eligibility, player capacity, current objective, free hands, distance and clear space. Handle replayed requests by returning the existing outcome.
2. Reach the real source. Move the bag if a rear pocket is inaccessible. Animate opening, finger contact, grip and withdrawal. Reveal the same object as it clears the opening. Support both a first-person receiver and a spectator view.
3. Offer and wait. Align the item for the recipient. Preserve the giver's grip until the recipient reaches the correct contact. If the recipient steps away or has no space, retract, return to storage or place it on a valid surface under the game's rules. Close the bag. Never complete a physical offer across a wall.
4. Recheck the reservation, capacity and both actors at contact. The authority commits ownership, inventory, objective and grant history together exactly once. Bind animation markers to the current interaction ID. A skipped scene needs the same transaction outcome. Save the authoritative checkpoint. On reconnect reconcile before showing a grant.
5. Transfer attachment without a pose jump. Release the giver's fingers, settle the wrist, stow the item or leave it equipped and restore both actors' next tasks. If the giver dies before commit, release the reservation and follow the project's recovery policy. After commit the item stays with the recipient. A later callback cannot reclaim or duplicate it. Test inventory full at the last instant and cancellation on both sides of commit.

### Replay checks

Run `python3 scripts/check_handoff.py reward.json` from the skill folder on an ordered export for one physical item, one transfer and one giver life. Use observed authoritative events. Do not fill missing observations with the expected answers. This format covers a direct gift. Map other established paths such as designated reward lockers separately.

The root contains item, source, transfer, outcome (granted, retained or dropped) and events. Every event includes a nondecreasing tick, event name, item and transfer IDs, owner after the event (giver, receiver or world), copies across logical owners and cumulative grants for this transfer. Serialize simultaneous events in authoritative order. Successful flow is reserve, retrieve with source, offer, contact, commit with capacity_ok true, then optional stow. Use return after retraction, drop for a world release and giver_death with disposition stored or dropped before commit. Use snapshot, reload and duplicate_ignored to check ownership after those events. Example cancellation:

```json
{
  "item":"key7", "source":"satchel/front", "transfer":"mission4", "outcome":"retained",
  "events":[
    {"tick":10,"event":"reserve","item":"key7","transfer":"mission4","owner":"giver","copies":1,"grants":0},
    {"tick":14,"event":"retrieve","source":"satchel/front","item":"key7","transfer":"mission4","owner":"giver","copies":1,"grants":0},
    {"tick":20,"event":"return","item":"key7","transfer":"mission4","owner":"giver","copies":1,"grants":0}
  ]
}
```

Exit 0 means the supplied events were consistent, 1 flags inconsistent state or evidence and 2 indicates invalid input. The checker cannot see clipping, missing animation, unlogged inventory replicas or transaction races. Compare actual frames, saved state and client views.

## Tape and other props

Resolve the meaning in context. Adhesive tape uses the tape profile. A cassette has reels, orientation, insertion, playback position and eject. A tape measure extends from a case, hooks to a reference, locks and retracts. Preserve the object's real purpose.

For adhesive tape, model a core, finite roll, free end, loose span and adhered pieces. Place the holding hand around the roll and pinch the edge with the other hand. Use an anchored dispenser when appropriate. Show the edge lifting, roll rotation, tension, press-down, separation and smoothing. Vary sound with pull speed. An empty roll cannot dispense.

- Track material length in a single unit. Pay out only newly unwound length. Moving already loose material is not another charge. For current radius r and a small payout ds, rotate by ds/r radians. Update radius over longer pulls with a core lower bound. Clamp to remaining stock. Keep paid-out material accounted for as loose, applied or discarded.
- Pin adhered samples to their receiving surface in local space. Conform a width-aware ribbon around supported corners. Give unsupported spans slack, gravity and tension limits. Check moving lids and split surfaces. A single flat decal cannot span a moving hinge. Apply gameplay sealing only if the required seam is covered and the material rule allows it.
- On tear separate the applied piece and roll edge exactly once. Preserve any loose end. On peel release anchors progressively. Persist remaining length, attached strips, seam state and any discarded piece. Test interruption halfway through, empty stock, moving the box after sealing, removing a strip and reloading.

Apply the same reasoning to unrelated objects. A flashlight needs a switch, power and beam state. A key must fit the lock, engage, turn and return or remain inserted. A bottle must clear its cap, tilt, empty and stop pouring. Identify what moves, what stays attached, what is consumed and what survives interruption before creating effects.

References include [Expressobits Inventory System](https://github.com/expressobits/inventory-system) for inventory separation, [Yarn Spinner for Unity](https://github.com/YarnSpinnerTool/YarnSpinner-Unity) for dialogue integration, [Unity interaction examples](https://github.com/Unity-Technologies/XR-Interaction-Toolkit-Examples) for grabbing, and [North Star rope simulation](https://github.com/oculus-samples/Unity-NorthStar/blob/main/Documentation/RopeSystem.md) for anchored flexible spans. Adhesion and mission semantics are project-specific.
