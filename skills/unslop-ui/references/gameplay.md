# Build for the actions the asset must perform

Start with the project’s controls, event definitions, animation graph, skeleton, equipment slots and existing tests. List every supported action and interruption before detailing the mesh. For a new playable human, cover everyday movement, physical reactions and item handling by default. Include driving, outfits and other abilities when applicable. Record exclusions and missing decisions. A display bust or static prop needs only its actual uses.

## Deliver the connection

For each action map input or event → eligibility → state change → clip or procedural solver → timed contacts and collision → exit or cancellation → observable test. Assign one owner for each transform, collision shape and gameplay effect per phase. Use project units, coordinate spaces and clock. Include sockets, constraints, clips, blend rules, event names, collision profiles and fallback poses with the asset. Use shared animation sets and parameterized grip profiles where compatible.

When the game is in scope, implement the bindings in the existing controller, prefabs or blueprints. Wire real events, exercise them through gameplay and verify the result after export. With asset-only scope, supply the rig, actions, named anchors, preview sequence and binding table for the destination. Mark missing runtime tests pending. Never silently expand an asset request into game changes.

## Combined test

A gloved driver carrying a pack approaches with a crate. Stow or release it before entry, align to the seat, grip, steer both ways, brake, exit, crouch and pick up the crate. Trigger an impact while holding it. Confirm the requested retain/drop policy, one item instance, free hands after release and a legal recovery stance. Repeat with a blocked exit, overhead obstacle, moving vehicle and interrupted pickup where supported. Inspect the first faulty frame, fix its cause and repeat with a different body size or loadout.

## Coverage record

Use [the checker](../scripts/check_actions.py) with Python 3.9+ when available. Run it with --list for built-in groups. Create a JSON file beside the project evidence. Select groups by scope and add project-specific actions in extra. Expand the example to one row per required action. Use real relative file paths and replace the illustrative names.

```json
{
  "groups": [],
  "extra": ["open_door"],
  "actions": {
    "open_door": {
      "event": "Interact on unlocked door",
      "driver": "DoorController + right arm IK",
      "assets": ["rig/door.glb"],
      "contact": "Grip follows lever until latch clears",
      "exit": "Release on completion or cancel and restore hand",
      "test": "Cancel mid-turn and check lever return",
      "status": "pending",
      "evidence": []
    }
  }
}
```

Run `python3 path/to/check_actions.py path/to/actions.json`. Exit 0 means the declared records and referenced nonempty files are present with reported passes. Exit 1 means incomplete or failed coverage. Exit 2 means invalid input. Compare the declared scope with the brief independently. Inspect captures, traces or tests yourself. The checker cannot evaluate anatomy, play clips, verify claims or discover omitted mechanics. Record pending or fail honestly even when that prevents a clean report.

For connected features choose relevant groups from --list. Use extra for narrower or additional cases. For a non-contact action record the observable state or service affected under contact. Include actual implementation or configuration files under assets. Pair records with [motion and system tests](verification.md).
