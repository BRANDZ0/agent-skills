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

## Select the actual vehicle model

For watercraft use [hull motion and propulsion](lake.md#hulls-and-boarding). Apply the jet_ski or rowboat profile for their distinct controls and rider animation.

Use shared occupant, ownership, input, damage, camera and save logic. Select propulsion, contact, control and failure rules per vehicle. Transition explicitly between models for amphibious craft. See [garage upgrades](garage.md) and [lighting](lighting.md).

| Vehicle | Prepare and test |
| --- | --- |
| Cars, vans, trucks, buses and off-road vehicles | Driven axles, steering geometry, load distribution, clearance, tire response and braking. Check empty versus loaded, doors, passengers and reverse. |
| Bikes, motorcycles and ATVs | Use balance and lean for two wheels, individual support for four. Bind hands, saddle, pegs or pedals. Check low speed, cornering, stop and dismount. |
| Tracked and construction vehicles | Model left and right drive, track-ground contact, pivot turns, hydraulic reach and changing center of mass. Verify a bucket transfers [material](tools.md) once. |
| Trailers and articulated vehicles | Set coupling pivots, travel limits and connected brakes. Test reversing, tight turns, uncoupling, reconnect and saved attachment identity. |
| Boats and submersibles | Sample hull support, flow, drag, thrust and rudder or jet response. Test docking, grounding, disabled propulsion and depth control where supported. |
| Fixed-wing aircraft | Tie lift and drag to relative airflow and orientation. Check taxi, takeoff, stall response, bank, flare, landing gear contact and crosswind. |
| Helicopters and drones | Couple thrust direction, spin response, stabilization and available power. Check hover drift, changing payload, rotor clearance and loss of power. |
| Rail vehicles | Follow continuous track distance with bogie orientation, coupling slack and brake propagation. Test switches, curves, platform alignment and reversing. |
| Sleds, snowmobiles and hover vehicles | Match runner, track or lift forces to support samples. Check changes in slope, missing support, lateral drift and recovery. |
| Fictional and space vehicles | Declare gravity, inertia, drag, attitude controls, energy and docking constraints. Verify coasting, reference-frame changes and control handoff. |

Test idle, occupied, moving, disabled, abandoned and restored states where applicable. Never assume a wheeled suspension or ground plane for another vehicle family.

## Match car handling to driver motion

Use engine wheel forces or a custom solver with one owner per force. For a custom model sample each contact in fixed steps. Derive compression and compression rate from suspension travel, clamp spring plus damping load to nonnegative values and remove tire forces while airborne. Compute wheel slip from hub velocity relative to the road and tread speed. Stabilize near zero speed. Limit combined braking and cornering to the available grip for that load and surface. Apply forces at contact and derive visual wheel travel and rotation from the same simulation.

Drive hand targets from rotating rim anchors and feet from moving pedals. At high steering angles schedule a release and regrip before reaching wrist limits. Blend the shifting hand to the lever and back. Test seat extremes, reversing, a curb under one wheel, braking mid-turn, wet pavement and landing. Compare suspension travel, tire load, stopping distance, wheel penetration and hand drift at two render rates from identical starts.

Study [OSDS](https://github.com/simcruisegame/osds) for routes and drivetrain, [CARLA](https://github.com/carla-simulator/carla) for traffic scenarios, [Vehicle Physics](https://github.com/Atthree/VehiclePhysics) for suspension and grip, [CargoKing](https://github.com/DerKunde/CargoKing) for debugging forces, [VDrift](https://github.com/VDrift/vdrift) for simulation and [Ink Drift Tokyo](https://github.com/gazhenko/ink-drift-tokyo) for combined slip. Match the project's own art direction.
