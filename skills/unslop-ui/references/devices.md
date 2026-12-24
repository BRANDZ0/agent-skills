# What can the player actually use?

Inventory prominent props. Mark each functional, conditional, damaged or decorative. Record available verbs, conditions, feedback, persistence and failure behavior. Decorative items get no false interaction prompts. For a functional prop verify the real state change and side effects from input to save and reload. Explain unavailable actions through consistent cues.

## Phone in a moving hand

- Define inventory identity, pocket socket, hand preference, palm grip, screen axes, thumb reach and ear target. On use check ownership, capacity, power and current action. Resolve occupied hands by explicit stow, swap or decline. Do not take a required steering hand or break a two-hand pose silently.
- Play draw → transfer at contact → raise → read, tap or answer → lower → pocket. Bind one hand to the phone or drive the phone from the hand, never both. Follow the moving screen with the thumb in phone-local space, limit gaze and elbow reach, preserve lower-body walking and damp excessive arm swing. Align a call to the correct ear.
- Route input to the phone only while open. A tap should activate the matching screen control once. Synchronize screen emission, vibration, incoming call, optional caption and notification state. At zero power allow the intended dead-device response, suppress active features and retain saved content.
- Cancel on interruption, drop, forced fall, lost target or equipment change. Release thumb, gaze, input and grip constraints in order. Verify one item remains, the next action can start and a cancelled call never leaves a floating screen.

## Simulated power

Model sources, storage, links, switches, protection and consumers using stable IDs. Recompute connected components after topology changes with a visited set. Count each source once. In a simple capacity model sum enabled demand, apply a deterministic overload policy and supply only eligible loads. Distinguish a closed switch from actual delivered power. Use explicit reset or hysteresis to prevent rapid toggling.

For a battery in watt-hours use net delivered watts times elapsed simulation seconds divided by 3600. Clamp to capacity and bound charge and discharge by available energy and rate. Avoid double spending across consumers or simultaneous feedback loops. Keep the authoritative state independent of visual updates. Drive lamps, motors, doors, chargers, sound and UI from delivered state. Define each door’s outage policy and preserve a viable gameplay route.

Test a disconnected cable, competing loads, flat battery, generator restart, switch spam, cyclic links, unloaded rooms and reload during an outage. Check a charging phone continues on battery after unplugging. Weather affects the network only through authored game rules.
