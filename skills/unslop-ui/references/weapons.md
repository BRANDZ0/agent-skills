# Game weapons from pickup to recovery

Use the project's fictional combat rules. Define each item's stable identity, allowed slots, hand count, resource pool, compatible attachments, action states, collision filters and animations. Keep inventory, equipped model, world pickup, dropped instance and UI bound to the same state. Separate local first-person detail from the third-person silhouette while sharing action timing.

## Prepare the asset

Author carry, ready, aim, use, empty, recovery, swap, stow and interrupted poses as applicable. Provide grip and support targets, prop pivots, sight line, effect origin, detachable pieces and holster anchors. Check gloved fingers, wrists, eye alignment and shoulder position during crouch, sprint, leaning, confined turns and camera changes. Release and reacquire the support hand for interactions. Re-evaluate sockets when an attachment changes. See [hands](characters.md).

## Resolve each action

Use eligibility → windup → commit → recovery. Before commitment, cancellation releases reservations. After commitment preserve consumed resources and the existing result. Reject stale callbacks from a previous equipped item. Drive animation markers, reticle, sound cues, captions, recoil and effects from the same accepted event. Keep camera shake optional.

| Family | Rules to implement and test |
| --- | --- |
| Melee, shields and dual-use tools | Sweep a contact volume from the previous pose during active frames. Track targets per swing. Resolve block, parry, stamina, miss, interrupted recovery and multi-hit windows explicitly. |
| Ranged | Validate ready state, cooldown, resource count and selected fire mode. Check obstruction between the model origin and intended aim point so a camera cannot fire through a wall. Pick one hit authority per shot. Handle tap, held input, empty state and release. |
| Bows and charged abilities | Bind draw or charge to the pose and resource reservation. Cancel cleanly, commit once on release and remove any preview prop. |
| Thrown items and area effects | Transfer hand ownership to one world object at release. Handle interrupted throws, expiry, cover, friendly rules and one result per target per intended pulse. |
| Beams, energy and mounted systems | Use simulation-time costs and ticks. Stop on empty, overheat, dismount, lost input or changed ownership. Limit mounted pose reach and restore the previous loadout. |

For reloads, define the exact transfer marker for each magazine or unit. Do not duplicate reserves on cancellation, animation replay or network correction. Check ammo plus reserves plus spent or dropped units against the initial total and pickups. Route accepted hits through [damage](damage.md) and [surface state](surfaces.md). Keep cosmetic particles separate from hit detection.

Replay an empty use, mid-reload swap, blocked aim, moving target, late event, interrupted melee and pickup after drop. Test low frame rate and duplicate messages. Inspect the exact contact frame and compare owner, spectator and inventory counts.
