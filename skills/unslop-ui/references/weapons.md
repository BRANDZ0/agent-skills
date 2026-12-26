# Game weapons from pickup to recovery

Use the project's fictional combat rules. Define each item's stable identity, allowed slots, hand count, resource pool, compatible attachments, action states, collision filters and animations. Keep inventory, equipped model, world pickup, dropped instance and UI bound to the same state. Separate local first-person detail from the third-person silhouette while sharing action timing.

For sight alignment and fictional beam emitters use [laser behavior](lighting.md#laser-behavior). A sight alone does not apply damage.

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

## First-person shooter pass

Bind one gameplay aim direction and a muzzle transform to both views. Resolve the intended point from the camera, then check the path from the muzzle to that point against the world. A close obstruction wins. For simulated rounds sweep the traveled segment each simulation tick, resolve the earliest valid contact and stop or continue once according to the game's surface rules. Keep tracers, camera kick and hit indicators downstream of the accepted shot.

Drive the weapon from the dominant grip. Apply sight alignment, breathing, inertia and recoil in a consistent space before solving the supporting arm to its moving socket. Keep elbow hints stable through aim extremes. Use a damped return evaluated at simulation time. Drive the support palm to the magazine during reload, release its old target and blend it back on contact. Author finger curls for each grip. Check the trigger finger independently. Avoid a loop where both hands and the weapon drive each other.

Replay hip to sights while strafing past cover, fire, interrupt reload on both sides of the transfer marker, then resume sprint. Repeat at two render rates with identical timed input. Compare accepted shot IDs, blocked hits, ammo, sight return time and support-palm error. Inspect the view model, shadow and remote body together.

Study [Strike Force](https://github.com/ClementLacoste7/StrikeForce) for match captures and scripted Blender setup, [Meteoric](https://github.com/alexjobe/meteoric) for a shared first-person body, [FPS Weapon Feel](https://github.com/HawkDev15/FPS_Weapon_Feel) for recoil and sway, [Technical Animation Project](https://github.com/nicolas-mancone/Technical-Animation-Project) for left-hand FABRIK and per-bone layering, [Unity FPS Foundation](https://github.com/fuchsteufelswild/Unity-FPS-Foundation) for weapon state and [Enhanced Projectile](https://github.com/HanYe0817/UE5-EnhancedProjectile) for projectile prediction.
