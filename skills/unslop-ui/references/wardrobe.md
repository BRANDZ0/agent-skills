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
