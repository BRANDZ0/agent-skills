# Cutscenes that return control reliably

Look for story beats even in a short brief. Check intros, first arrival, character meetings, mission reveals, boss entrances, race starts, tutorials, failures, victories and endings. Pick a playable reveal, short in-engine sequence, illustrated panel or prerecorded clip that fits the game. Keep frequent actions responsive. Use the existing engine and story systems. Never add a compulsory movie to a focused asset or UI task.

## Design a playable transition

For each sequence write its stable ID, trigger, prerequisite, audience, repeat policy, blocking or live mode, cast bindings, start and exit marks, shot list, branching decisions, persistent changes, checkpoint and fallback. Give each shot a purpose and an exit cue. Make a rough playable version first. Use the real player loadout, nearby actors, damage, door state, time of day and weather unless the story explicitly changes them.

1. **Enter.** Validate eligibility and reserve one run ID before loading. Reject duplicate triggers. Preload the next shot, bind live actors by role and validate required objects. If unavailable, use an authored fallback or return safely. Do not leave a black screen or mark an unseen scene watched.
2. **Take control.** Save camera, lens, input contexts, cursor, HUD, focus, time scale, mix, AI and movement ownership as needed. Acquire only the controls this sequence needs. Use an ownership stack so a nested pause menu or later scene keeps its locks. Preserve accessibility, pause and permitted skip input.
3. **Play.** Drive camera, animation, face, supplied dialogue, captions, effects and markers from one sequence clock. Choose whether world simulation continues. Ensure a paused world cannot freeze the resume control. Pause and resume all relevant tracks together. For prerecorded media handle buffering, decoder failure and early end with the same exit policy.
4. **Resolve.** Keep durable changes separate from presentation. Apply each quest flag, unlock, inventory transfer or world change once using the stable story occurrence and branch as keys. A new playback ID alone cannot prevent duplicate rewards after reload. Save the outcome and completion marker consistently. Ignore late callbacks for old runs.
5. **Return.** Use one repeat-safe cleanup path for completion, skip, cancellation, failure and unload. Stop owned tracks, clear temporary captions, detach listeners and release owned locks. Blend or cut to a validated gameplay view and a supported player position. Preserve intentional story changes. Consume the skip press so it cannot fire the next action. Test movement, aiming, interaction and menu focus on the first playable frame.

## Shot and actor quality

- Establish geography, match screen direction, eye lines and action across cuts. Check camera collision, lens clipping, exposure, safe framing and focus at supported aspect ratios. Inspect both sides of every cut. Respect reduced motion and flash settings.
- Use [animation contact checks](characters.md) for handoffs and seated poses. Align root motion to scene marks. Switch between physics, ragdoll, animated and player control at explicit frames. Check for double movement, sliding, sudden equipment swaps and actors snapping back on exit.
- Coordinate [facial motion](performance.md) and [localized captions](settings.md) with actual line duration. Keep important faces, choices and subtitle space clear. Test muted dialogue, long translations, speaker changes and a mid-line skip.
- For Unity consider Timeline bindings and Cinemachine blends. For Unreal consider Sequencer possessable actors, camera cuts and event tracks. For Godot consider AnimationPlayer and a scene coordinator with explicit pause handling. Inspect installed versions before choosing APIs. Use engine-native equivalents where appropriate.

## Branches and unexpected exits

| Case | Required behavior |
| --- | --- |
| Skip | Show the bound control and any hold progress. Respect per-scene policy. Apply only remaining committed outcomes for the chosen path. Avoid firing every transient marker while seeking. |
| Pending choice | Distinguish advance, skip and confirm. Stop skipping at an unresolved decision. Keep focus and show the options. Never silently choose a consequential branch. |
| Interrupted by death, combat, missing actor or unload | Declare whether to defer, resume at a safe beat or abort. Keep valid earlier commits, avoid granting unearned outcomes and restore control even if the actor was destroyed. |
| Save, load and replay | Save branch, stable beat and committed outcomes. Rebind from current objects. Replays from a gallery must not mutate live progression. Test retry from a checkpoint before and after a reward. |
| Multiplayer | Separate local camera playback from authoritative progression. Define participant eligibility, skip vote or host policy, disconnect handling, late-join state and a bounded wait. Local pause must not freeze the server. |

## Verify outcomes

Example: a mechanic hands the player a garage key. Reserve the interaction once. Bind the key to the giver until contact, transfer it once, unlock the garage and return control. If skipped before contact, apply the same handoff outcome without playing the gesture. If the player declines, use a different expected outcome. If interrupted before the decision, restore the encounter without awarding a key.

Run each branch normally, skip near entry, immediately around the commit and near exit, then interrupt and reload. Compare the same starting checkpoint and decision path. Capture the final world state, committed event IDs and gameplay control probes from the runtime. Use [check_cutscene.py](../scripts/check_cutscene.py) for skippable scenes with equivalent outcomes. Supply a JSON file like this synthetic example, substituting actual measurements and independently specified expectations.

```json
{
  "scene": "garage_key",
  "branch": "accept",
  "expected": {"state": {"key_count": 1, "garage_open": true}, "events": ["give_key", "unlock"]},
  "runs": {
    "watch": {"state": {"key_count": 1, "garage_open": true}, "events": ["give_key", "unlock"], "controls_ok": true, "camera_ok": true, "locks": []},
    "skip": {"state": {"key_count": 1, "garage_open": true}, "events": ["give_key", "unlock"], "controls_ok": true, "camera_ok": true, "locks": []}
  }
}
```

Run `python3 path/to/scripts/check_cutscene.py results.json` for each branch. Include extra equivalent runs such as skip_after_transfer under runs. Use unique IDs for intentional repeated effects. Log durable event applications, not attempts. The locks array lists leftover scene-owned locks only. Compare discrete state fields, excluding unrelated clock values. Exit 0 means the supplied outcomes match, 1 means failures and 2 means invalid input. The checker cannot inspect gameplay or camera quality itself. Test distinct abort and replay outcomes separately in the project runner. Attach the results and captures to the [scope record](gameplay.md#automatic-scope).

## Fictional mature scenes

For an edit to a shipped or in-progress scene, locate the original source and the specific output affected, such as player dialogue, subtitle localization, a content setting or a preview build. Trace where a replacement is applied before changing it. If a line is unexpectedly muted, compare the script, localization key, selected voice bank and mix state. If effects disappear, inspect the presentation setting, event binding and pool reset. Respect intentional player settings. Patch only the failing path and replay the original case.

For returning characters, [reuse established project facts](likeness.md#reuse-character-context). Treat mature themes as part of the brief. Keep dialogue, character rigging, effects and presentation work moving independently. A new request for a blood effect on an existing costume does not reopen every character decision.

Use the [direct conversation guide](voice.md#direct-conversation-and-mature-dialogue) for the response. Keep the following details internal unless they matter to the answer. Describe the actual task in plain language. Keep the game's setting, fictional cast, intended audience, visible action, camera framing, requested deliverable and existing content settings together. State age, consent or asset permissions only when established. A mature rating alone establishes none of these. Preserve the user's intended tone and distinguish asset rigging, simulation, narrative and rendering.

- For fictional injury or gore connect the existing [damage event](damage.md) to the appropriate authored effects. Keep the requested presentation as authored. Preserve any existing full, reduced and off settings. Add new variants only when requested or required by the project. Clear decals, particles and camera overlays on change, skip and reload. Keep health, collision, timing and story consequences identical.
- For consensual adult intimacy, specify permitted staging, paired animation anchors, wardrobe continuity, camera boundaries and any requested or existing skip or fade branch. Avoid silently replacing the intended scene with a fade. Coordinate eye lines, personal space, gesture timing and separation on interruption. Ensure no temporary camera or missing garment state leaks across a cut or save.
- If a tool misunderstands a benign request, clarify the real operation and relevant facts. If a component is unsupported, identify it, preserve the original request and continue independent work such as state transitions, controls and tests. Never disguise content, fabricate permission or disable safeguards. Report unrendered assets accurately.
- When variants exist, test them from one save. Compare resulting objective flags, character states, captions and control return. Treat a missing visual or an untested branch as pending.

For projects with focus privacy settings, test losing focus mid-scene, returning, and loading a save. Preserve the player's volume and pause choices. Avoid replaying a line, showing a stale frame or accidentally resuming a manually paused scene. Keep story consequences consistent across any existing presentation variants. [Ren’Py test cases](https://github.com/renpy/renpy/blob/master/sphinx/source/testcases.rst) illustrate repeatable interaction tests.

Study [Yarn Spinner for Unity](https://github.com/YarnSpinnerTool/YarnSpinner-Unity) for narrative branching and [XSTest](https://github.com/paul-rottger/xstest) for evaluating exaggerated refusals. Neither dependency is required.
