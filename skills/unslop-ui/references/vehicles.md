# Vehicle motion and occupant contact

## Prepare the vehicle and driver together

Measure wheelbase, tire radius, track, ride height, suspension travel and cabin clearances in consistent units. Set wheel pivots at hubs, door hinges on their axes and a steering pivot on the column. Separate visual meshes from chassis collision and wheel queries. Record center of mass, axle load, steering limits and driven wheels from project references.

Provide approach, door handle, entry, seat, eye, left/right rim, shifter, pedal and safe exit anchors. Include seated idle, look-back, left and right turns, pedal press, shift, brace, unbuckle and exit actions as appropriate. Test short and tall rigs with gloves, coats and backpacks.

| Phase | Binding and failure behavior |
| --- | --- |
| Enter | Reserve seat, confirm door path, resolve occupied hands and bulky gear, align pelvis to seat. On cancel restore movement, collision, items and reservation. |
| Drive | Vehicle carries seat. Solve pelvis and spine before limbs. Rotate rim targets with the actual visual steering column. Use elbow guides and curved fingers. Move the seat or adjust reach before stretching arms. |
| Full lock | Use authored release and regrip intervals before wrists exceed limits. Keep a support hand when feasible. Return smoothly through center. |
| Brake or shift | Follow animated pedals with the shoe, pivot near heel and avoid dashboard clipping. Release one hand to the shifter and reacquire its moving target. |
| Impact | Use restrained torso and head motion relative to seat. Preserve belt and cabin constraints. Clear grips only when the state requires it. |
| Exit | Check speed policy, sweep the destination and validate ground. Keep seated if blocked. Release constraints, transfer allowed velocity and restore control once. |

## Test handling separately from appearance

Run vehicle physics at the project simulation step. Tune spring and damping from supported mass, desired sag and travel. Check tire grip under simultaneous braking and turning. Drive wheel visuals from simulated angular velocity including slip. Use distance divided by radius only for rolling without slip. Map steering input to road wheels and steering column using the vehicle’s ratio.

Record straight acceleration, hard stop, tight turn, reverse, curb strike, uneven terrain and landing. Inspect suspension bottoming, tire penetration, chassis pitch, roll, steering return and wheel spin. Compare driver and exterior views frame by frame. Check hands against rim space, shoes against pedals and hips against seat during the same replay.
