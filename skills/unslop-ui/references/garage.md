# Vehicle upgrades that change play

Use game simulation parameters. Fit modifications to the vehicle's actual architecture. A battery motor, turbine or pedal bike needs its own response model. Keep the immutable stock configuration, installed part IDs, condition, selected map and transient simulation state separate.

## Garage flow

1. Define slot, vehicle family, fit, dependencies, conflicts, mass and center offset, affected curves, visual mounts, cost and save version. Distinguish cosmetic changes from handling changes. Preview on a temporary copy. Explain rejected combinations in the menu.
2. Rebuild effective values from stock in a documented order. Replace base curves, combine compatible modifiers once, then apply limits. Validate fit at full steer, suspension travel, door opening and wheel rotation. Avoid stacking bonuses on menu reopen.
3. Commit parts, payment, inventory and configuration as one operation. Cancel without spending. Reconcile multiplayer authority and restore a valid configuration on missing content. Remove a required part only with explicit handling of dependents.
4. Show comparable measured results and units. Label estimates. A larger peak output may lose launch traction or worsen response. Keep preview and runtime on the same model.

## Simulation connections

- **Turbo and ECU:** choose a game-authored torque curve and a compatible virtual ECU map. Sample requested response by simulated speed, load and throttle. At each fixed step move boost toward the allowed target using separate rise and decay times. A simple lag model uses factor = 1 - exp(-dt / tau) with a positive time constant. Limit output by the installed system, heat state and traction logic. Apply boost once, accounting for curves that already include it. Switching maps changes the target without instantly filling boost. Derive gauges and feedback from the resulting state.
- **Drivetrain:** route delivered torque through clutch or converter, gearbox, differential and driven wheels. Test shifts under load, open versus limited slip behavior, reverse and wheelspin. For electric vehicles include charge, regen limits, battery temperature and reduced power.
- **Chassis:** connect tire compound and radius to grip, gearing and speed readout. Connect suspension, brakes, steering, load, aero and ride height to their own systems. Check wheel clearance, brake balance and bottoming. Adjust mass distribution for cargo and fitted parts.
- **Body and accessories:** check sockets, paint, windows, lights, mirrors, exhaust visuals, roof racks, trailers and accessory power. Preserve [dirt and damage](surfaces.md) on surviving panels. Update collision on structural swaps.

## Controlled comparison

Replay the same vehicle, seed, surface, payload, starting speed and input. Compare stock, modification, map change, restored stock and reload. Log input, gear, simulated RPM, requested and actual boost, output, wheel slip, temperature, distance and speed over time. Test throttle lift, rapid reapplication, prolonged load and a rejected install. Verify rollback matches the stock baseline within documented tolerances. Recheck [driver contact](vehicles.md) after each cabin change.
