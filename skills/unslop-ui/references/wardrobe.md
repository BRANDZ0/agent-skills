# Clothing, armor and equipment

## Design a specific outfit

Choose the wearer’s work, climate, movement and maintenance habits. Draw front, back and side silhouettes with layer order, closures, access paths and attachment points. Set an identifiable cut and focal area. Compare silhouettes at play distance. Use original pieces and record provenance for external patterns, meshes and fabrics.

Example for a dock mechanic: a waxed canvas jacket with a short front for seated clearance, longer rear hem, shaped elbows and a gusset under each arm. Keep the radio reachable above the belt. Place compressed cloth under the harness, abrasion at cuffs and salt near the hem. Verify the harness can open and the wearer can reach the radio while seated.

## Build and fit

1. Start with measured neck, chest, waist, hip, inseam and limb dimensions. Add ease for underlayers and movement. Block panels around real seam lines, grain direction, darts and folds. Check matching sewn edges, sleeve rotation and hem length before adding detail.
2. Model thickness on exposed edges, lapels, cuffs and straps. Anchor zippers, buckles, rivets and stitches to their construction. Use geometry for silhouette and working parts, baked detail for distant stitching. Keep hard plates rigid and articulate overlaps.
3. Fit base, mid, outer, harness and accessory layers in order. Transfer weights from compatible surfaces, isolate left/right and nearby limbs, normalize and repaint armpits, crotch, elbows and knees. Test extreme supported body shapes. Use local correctives for recurring collapse. Restore masked body regions on swap.
4. Pin waistbands, shoulders and fasteners. Simulate loose panels with appropriate stretch, bending, damping and collision thickness. Preserve clearance from body and other layers. Reset after teleport, respawn or outfit change. Provide skinned or baked fallback at distance or on devices without cloth simulation.
5. Align fabric weave to panels and scale it to real dimensions. Vary roughness, fuzz, thickness and response to water by material. Keep metal hardware distinct from coated plastic and cloth. Check grazing light, neutral light, wet conditions, mip shimmer and texture seams.

## Equip, use and drop

Give each item a compatible slot, socket and local offset, occupied volume, allowed combinations, grip targets and stow or drop policy. Define worn, held and world representations with consistent size, material and item identity. Keep pouches attached to the supporting belt, straps tensioned and tools within reach. Check backpack versus seat, helmet versus camera and cuff versus glove.

At the pickup marker bind once and disable conflicting world simulation. At release preserve world pose, detach once, restore collision safely and inherit appropriate motion. Reject incompatible slots without destroying the old item. Test rapid swaps, full inventory, interrupted equip, impact, drop and pickup again. Confirm one owner and one visible instance.

Review idle, sprint, squat, seated steering, overhead reach, fall and get-up at full and reduced detail. Look inside sleeves and under straps during transitions. Reject visible clipping, detached hardware, rubber armor, inverted cloth and abrupt simulation changes.

For fitted adult outfits, repeat the [secondary body motion checks](characters.md#secondary-body-motion) after swaps. Compare free motion, supported motion and seated compression. Reset stale garment offsets on replacement and keep rigid gear attached to its hard mount.

For layered garments, use one contact proxy per interacting layer and bind decorative seams and trim as followers. Fit the supported rest pose before adding inertia. Compare identical turns and sit-to-stand clips with each outfit. Flag double-applied compression, mesh tunneling, floating seams and lag after a garment swap.

## Motion by construction

Inspect the actual garment on the reference and the imported mesh. Record the closure state, seams, open edges, lining, material, load-bearing attachments and nearby obstacles. A painted zipper on one welded surface cannot open. Separate the front edges and rebuild the visible inside before tuning the solver. Keep real side, shoulder and sleeve seams connected. Check thickness, texture backs, normals and UV seams when a flap turns over.

### Open hoodie replay

1. **Map support.** Follow the animated shoulders, neckline, sleeve heads and fitted cuff bands. Fade influence gradually into the torso, sleeve folds, hood and hem. Anchor the hood at the collar. When down, let it drape over the upper back and collide with neck and shoulders. When up, fit it around head and hair proxies and test head turns. Keep cuff anchors local to the forearm.
2. **Separate the fronts.** For an open hoodie remove cross-front stitches, welded vertices and follower weights that bridge the opening. Each panel can lag, swing out, brush the other panel and settle independently. Natural contact is allowed. Do not enforce a permanent gap or mirror one side onto the other. Keep zipper tape flexible but less extensible than the fabric. Bind pull and slider to their own attachment. Anchor each cord at its eyelet, limit stretch and check the tips against face and chest.
3. **Respect fasteners.** On a conventional bottom-up zipper constrain matched tape samples below the slider and leave the upper section free. Reverse the rule for other constructions as needed. For a fully closed state constrain the joined seam while letting the surrounding cloth bend. Buttons, snaps, belts and ties constrain only their attachment areas. If interactive, engage constraints progressively as the slider passes, preserving local position and velocity. If runtime stitching is unavailable, use matched meshes or authored corrective states with a blended handoff. Never snap distant panels together in one frame.
4. **Replay.** Capture idle, lateral step, arm cross, overhead reach, quick spin, reverse, crouch, full stop and return to idle. Repeat mirrored and at the fastest supported tempo. Look for the trailing edge catching up on reversal, fabric folding where an elbow compresses it, and hems continuing briefly after the body stops. Watch the inside shirt, neck, wrists, underarms and back from front, side and rear. Test an interrupted dance into a run. Compare the same take with alternate supported closures.
5. **Check the loop.** Run several cycles without resetting cloth. Inspect the exact seam and neighboring frames. Stop on different phases. A hood should not flip through the head, string tips should not explode outward, and hardware should not float after the garment settles.

### Apply to other clothing

| Construction | What follows the body | What moves and what to check |
| --- | --- | --- |
| Tee, knit top, compression wear | Neckline, shoulder and fitted regions | Use skinning and pose correctives for tight fabric. Let untucked hems lift and sleeves wrinkle. Pin tucked sections at the waistband. |
| Open shirt, cardigan, coat, blazer | Shoulder structure, collar, closed buttons | Free plackets, lapels, coat tails and vents independently. Check seat backs, pockets and crossed arms. |
| Shorts, jeans, loose trousers | Waist, fitted seat, belt loops | Bend at hip and knee, preserve the crotch seam and keep separate legs from sticking together. Check cuffs over shoes and ankle clearance. |
| Skirt, dress, robe, wrap | Waist or bodice, actual ties | Preserve pleats and actual slit boundaries. Check thigh separation, spins, stairs and seated folds. A wrap overlaps without welding. |
| Scarf, tie, cape, long sash | Knot, clasp or shoulder line | Use a chain or panel according to width. Check neck, backpack, ground, doors and rotating props. |
| Gloves, socks, shoes, hats | Appropriate hand, foot or head bones | Keep rigid soles, brims and hard fittings stable. Use local creases, loose laces or straps only where visible. |
| Harness, armor, layered outfits | Buckles, plates, supported straps | Constrain beneath the load. Keep dangling ends free, prevent inner fabric surfacing and restore hidden geometry when layers change. |

For unlisted garments classify every section by attachment, freedom, material and contact. Tune bend, stretch, shear, damping, mass per area and drag separately. Start with stronger bending resistance for structured denim than a thin lining. Compare against the target garment in motion. Wet or wind-exposed states need their own tests. Apply relative airflow once.

### Simulate and troubleshoot

- Fit an evenly spaced simulation mesh in physical units. Preserve open boundaries when simplifying. Bind each render panel to the corresponding simulation region, excluding its neighbor across gaps. Keep rigid hardware out of cloth constraints. Check rest intersections and collapsed triangles before starting.
- Evaluate the final character pose and collision proxies together. Keep collision radii close to the body plus the actual underlayer. Distinguish collisions with the body, other garments and the cloth itself. Use self-contact where loose panels can fold over. If fast limbs pass through, inspect pose timing and swept paths, then increase substeps or use continuous collision if available. Huge offsets can make cloth hover.
- For vibration inspect opposing constraints, self-contact distance versus mesh spacing, duplicate colliders and bad weights before adding damping. For frozen hems check pins, hidden seam welds and culling. For stretchy cuffs check topology, solver convergence and attachment drift. Fix the cause before retesting.
- Carry a continuous simulation across clip changes. For teleports, respawn or a large outfit change reseed from a collision-free posed mesh and discard stale velocity. Test low frame rate, offscreen return, camera cuts and detail switching. Compare a reduced mesh, bone-driven fallback or baked loop with the near view. Budget by visible character count.

### Engine references

- **Blender** — Use weighted pin groups and intentional sewing edges. Inspect [shape settings](https://github.com/wlk-r-dev/blender-manual-4.5/blob/main/physics/cloth/settings/shape.md) and [collision settings](https://github.com/wlk-r-dev/blender-manual-4.5/blob/main/physics/cloth/settings/collisions.md). Rebuild caches after topology or pin changes. Verify how the target engine receives animation. A skinned mesh export alone does not transfer a running cloth solver.
- **Unreal** — [Chaos Panel Cloth](https://dev.epicgames.com/documentation/en-us/unreal-engine/panel-cloth-editor-overview) supports a separate simulation mesh. Inspect panel boundaries, weight transfer, movement limits and the Physics Asset. Verify the cooked build.
- **Unity** — [Cloth](https://docs.unity3d.com/6000.0/Documentation/Manual/class-Cloth.html) uses painted movement constraints and explicitly configured collision shapes. Choose self-contact particles at fold-prone edges. Verify the project's engine version and test collision coverage during extreme poses.
- Study [GarmentCode](https://github.com/maria-korosteleva/GarmentCode) for patterns and seams, [XRTailor](https://github.com/openxrlab/xrtailor) for fabric mechanics and collisions and [ClothDD](https://github.com/colingalbraith/ClothDD) for real-time constraints. These are references, not runtime requirements.

### Measure the replay

Use [check_cloth.py](../scripts/check_cloth.py) with one contiguous movement and stop. Extend the [trace format](verification.md) with a settle deadline and named free markers. Measure each free marker's **signed displacement** along a chosen local axis from its nonsimulated skinned counterpart. Use a body-relative frame so a rigidly attached panel cannot pass just because the actor turns. Each entry in free lists minimum peak-to-peak excursion before the deadline and maximum peak-to-peak variation from the deadline through the end. A stable nonzero drape is valid. Capture enough time after the stop to detect delayed oscillation. Measure a separate interval for each closure state.

Include other bounded measurements such as maximum body or underlayer penetration, attachment drift, stretch relative to rest length and error between joined seam pairs. For open edges remove the joined-seam bound. Confirm independence with an asymmetric motion and inspect the underlying topology. Set limits from an approved take, not this illustrative data.

```json
{
  "start": 0, "end": 5, "settle_by": 3,
  "limits": {"left_mm":[-100,100],"right_mm":[-100,100],"penetration_mm":[0,2],"pull_drift_mm":[0,2]},
  "free": {"left_mm":[12,3],"right_mm":[12,3]},
  "frames": [
    {"frame":0,"left_mm":0,"right_mm":0,"penetration_mm":0,"pull_drift_mm":0},
    {"frame":1,"left_mm":32,"right_mm":-18,"penetration_mm":0,"pull_drift_mm":1},
    {"frame":2,"left_mm":-12,"right_mm":23,"penetration_mm":1,"pull_drift_mm":0},
    {"frame":3,"left_mm":4,"right_mm":6,"penetration_mm":0,"pull_drift_mm":1},
    {"frame":4,"left_mm":5,"right_mm":5,"penetration_mm":0,"pull_drift_mm":0},
    {"frame":5,"left_mm":4,"right_mm":6,"penetration_mm":0,"pull_drift_mm":0}
  ]
}
```

Run `python3 path/to/scripts/check_cloth.py cloth.json`. Exit 0 means supplied measurements met their bounds, 1 reports a failed measurement, 2 rejects invalid input. Use check_trace.py alone for fitted items without free markers. Save matching footage and review panel intersections, hems, shadows and silhouette separately. A measurement pass cannot establish visual realism.
