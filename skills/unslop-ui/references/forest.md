# Trees, branches and climbing

Choose forest for vegetation, tree_climb for interactive holds and sticks for portable wood. Preserve static requests. A scenic forest does not need thousands of simulated branches.

## Asset generation

Start with a species, season, age, habitat and purpose. Study growth on the exposed and sheltered sides. Block trunk lean, taper, root flare, major forks and negative space before bark detail. Compare young, mature, storm-damaged, crowded and open-grown silhouettes. Use stable per-instance seeds. Do not repeat a scaled crown along every bank. Fit roots to slope and soil, blend into terrain and keep paths and buildings clear.

For a quick editable broadleaf prototype, run [tree_blockout.py](../scripts/tree_blockout.py) from the skill directory in a separate Blender process. Use a new output path.

```sh
blender -b --factory-startup --python-exit-code 2 -P scripts/tree_blockout.py -- grove_04.blend --seed 4 --height 8
```

This generates tapered curve segments, parent-relative pivots, branch IDs and folded leaf meshes. Height is trunk height in meters. The script checks attachment points before saving. It does not weld forks, produce finished bark, add colliders or certify holds. For a finished asset reshape the crown to reference, vary taper and scars, model root buttresses, build smooth fork transitions and remove internal geometry where appropriate. Align bark grain along growth, correct stretched UVs and inspect branch undersides, silhouettes and cut ends. Compare the imported asset from ground, climbing and distant cameras.

Maintain a stable tree and branch ID, parent, attachment coordinate, rest frame, radius along length, material, condition, collision proxy and permitted interactions. Keep the gameplay skeleton independent from render mesh simplification. Fit tapered capsules or short convex proxies to solid sections. Skip leaf collision except intentional soft feedback. Preserve anchors across streaming and detail changes.

## Wind, leaves and contact

- Use shared gusts with local shelter. Anchor roots. Propagate motion from trunk through limbs to twigs. Add local deflection once per level. Drive leaf stems from the moving twig, then add smaller flutter. Avoid doubling wind in both physics and shader. Test calm, gust onset, reversal and settling.
- Place leaves on appropriate growing shoots. Vary orientation around the stem, curl, size, light response and maturity within a family. Preserve leaf backs, seasonal color and branch gaps. Use clusters and distant impostors with matched canopy coverage. Check alpha edges, mip loss, shadow shimmer, overdraw and floating leaves after LOD changes.
- Keep player-contact branches on the same evaluated pose for collision and rendering. Apply load at contact points. A longer lever arm can increase bending moment. Use a bounded damped response around the rest frame with limits calibrated per branch. Add wind and multiple climbers before testing load. Cap solver steps under hitches. Decorative shader movement alone cannot carry a player.
- If breakage is supported, evaluate condition, sustained strain and transient impact under authored game rules. Warn through visible flex, bark noise or debris. Commit a break once. Detach the correct subtree with inherited point velocity, invalidate only affected holds, update collisions and navigation, then release attached leaves. Never restore a broken support on camera changes.
- Detached leaves tumble with air drag, settle on actual ground or drift on [water](lake.md). Pool distant debris. Drive rustling from movement and contact, with quiet intervals.

## Climbing

1. Find reachable holds on usable trunk features and branches. Reject loose twigs, missing clearance, obstructed reach paths and impossible body positions. Include approach, jump catch where supported, first weight transfer and a valid abort. Never allow climbing empty space beside the mesh.
2. Store hand and foot contacts in branch-local space. Rebuild them each physics step from the current support. Move the body with its support once. Check [reach and twist](characters.md#held-object-reach-and-twist), palm orientation, fingers around the actual diameter, knee direction, boot contact and head clearance. Shift hips before moving a supporting limb. Preserve believable support or explicitly transition into a hang.
3. Author trunk ascent, stepping onto a fork, traversing sideways, ducking under a limb, balancing, hanging, resting, reversing, descending and dropping where supported. For a moving target evaluate its reachable future pose. If a contact becomes unreachable, pause, replant or release instead of stretching. Resolve occupied hands before the grab.
4. On loss of support attempt a catch only within the valid swept path and reach. Otherwise release IK, inherit existing support motion once and transition to falling. Resolve landing, ragdoll or [water entry](lake.md#swimming) from the actual collision. Cancel stale climb inputs and sound events.
5. Test different rig sizes, backpacks, wet bark, sudden gust, two players, interrupted mount, failed grip, broken fork and save/reload. Check support-local drift with [walking review](movement.md#walking-review) and signed joint limits on the final rig.

## Sticks and fallen wood

Generate loose sticks from the same bark, taper, branching pattern and age as the surrounding stand. Expose end grain, snapped fibers, stripped patches and wet or mossy sides where appropriate. Choose a center of mass and collision shape matching the piece. Distinguish small visual litter, rigid pickups, bendable saplings and heavy fallen logs.

On separation transfer identity from the tree to one world object. Select grips from diameter, balance and clearance. Check one-hand pickup, two-hand carry, snagging on a doorway, switching items, release and settling. Use the object's release velocity, surface friction, bounce and rolling resistance. Underwater use local displacement and flow. A snagged log must not tunnel through a bank. Persist important pieces and prevent duplicated pickups after streaming.

References include [tree-gen](https://github.com/friggog/tree-gen), [Modular Tree](https://github.com/MaximeHerpin/modular_tree), [EZ Tree](https://github.com/dgreenheck/ez-tree), [Unity climbing detection](https://github.com/Unity-Technologies/CharacterControllerSamples/blob/master/_Documentation/Samples/PlatformerSample/CharacterStates/climbing.md) and [IK climbing example](https://github.com/Maksim-Vi/ClimbingSystem). Check versions and licenses before adopting third-party assets.
