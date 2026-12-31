# Build for the actions the asset must perform

Start with the project’s controls, event definitions, animation graph, skeleton, equipment slots and existing tests. List every supported action and interruption before detailing the mesh. For a new playable human, cover everyday movement, physical reactions and item handling by default. Include driving, outfits and other abilities when applicable. Record exclusions and missing decisions. A display bust or static prop needs only its actual uses.

## Automatic scope

The agent interprets the prompt and project. The helper inventories every linked guide and action group, suggests a starting set and checks the completed record. Do this internally. Never ask the user to populate forms.

1. For a complete game start with game. Add any combination of face_identity, npc, death, objects, handoff, tape, forest, tree_climb, sticks, lake, swim, watercraft, jet_ski, rowboat, spray, spray_reaction, spray_surface, animal, fight_style, acting, typography, mma, layered_motion, layered_scene, threejs, lighting, laser, inventory, icons, walk, paired_walk, optimize, breath, audio, dialogue, soundscape, character, cloth, carry, sprint, brawl, mature, sheet, emotion, dance, duet, crew, pole, cinematic, fps, closeup, environment, racing, survival, combat, hunting, sim, adventure, strategy or puzzle. For narrower work start with asset, character, ui or custom. These are suggestions. Use custom for unfamiliar mechanics. Inspect the catalog even if a profile fits.
   | Profile | Add for | Example project-specific test for `extra` |
   | --- | --- | --- |
   | creative | Mature themes or mixed creative requests | retain_supported_deliverables |
   | horror | Suspense or pursuit | evade_after_muted_warning |
   | rigpass | Timed facial motion reference | compare_wink_onset_hold_release |
   | blender | Measured modeling and export | reimport_pivot_and_scale |
   | reference | Learn from a clip or behavior | predict_unseen_interruption |
   | connected | Shared, private or paid actions | deny_other_owner_fixture |
   | layered_motion | Character movement build or polish | bow_grip_through_fall |
   | layered_scene | Rebuild visuals in stages | storm_water_crest_comparison |
   | threejs | Three.js or React Three Fiber scenes, including existing projects | garage_exit_reflections_resize_reload |
   | face_identity | Visible faces and expression edits | laugh_turn_interrupt_then_neutral |
   | npc | Autonomous travel and arrival | detour_around_parked_van |
   | death | Terminal character events | die_while_opening_door |
   | objects | Interactive props and resources | reload_partly_used_object |
   | handoff | Mission props and gifts | giver_interrupted_before_commit |
   | tape | Adhesive rolls and strips | tear_across_moving_seam |
   | forest | Tree families, canopy and seasonal variants | leaf_cluster_survives_lod |
   | tree_climb | Branch contacts and traversal | lose_support_above_water |
   | sticks | Portable wood and debris | drop_stick_in_current |
   | lake | Shoreline, water and submerged objects | receding_water_exposes_bank |
   | swim | Wading and swimming | swim_to_moving_ladder |
   | watercraft | General hull motion | shift_load_at_dock |
   | jet_ski | Personal watercraft | intake_leaves_wave |
   | rowboat | Oars and rower contact | one_blade_hits_pier |
   | spray | Held spray tools | swap_mid_stream |
   | spray_reaction | Character receiving spray | blocked_face_then_recovery |
   | spray_surface | Wet, cleaned or painted surfaces | hose_stops_at_wall |
   | animal | Animal acting and encounters | abort_charge_when_path_closes |
   | fight_style | Style-specific combat | interrupted_stance_switch |
   | acting | Idle, listener and whole-body performance | interrupt_mid_gesture_while_carrying |
   | typography | Game lettering, legibility and font selection | localized_scoreboard_at_max_scale |
   | mma | Mixed martial arts encounters | interrupt_clinch_at_round_end |
   | lighting | Exposure, surface response, moving shadows and readability | arena_camera_crosses_floodlight |
   | laser | Optical puzzles, targeting and beams | moving_door_blocks_active_receiver |
   | inventory | Backpack, equipment, quick slots, storage or trading | sort_bag_with_selected_stack_bound |
   | icons | Item art, status symbols and input prompts | identify_locked_slot_at_minimum_scale |
   | walk | Grounded movement with optional carry | stop_on_moving_ramp |
   | paired_walk | Two characters walking hand in hand | shorter_partner_lags_then_releases |
   | optimize | Runtime speed, stutter, loading or memory | race_into_crowded_city_after_cold_launch |
   | breath | Visible breathing, speech mist or spit | sprint_into_heated_cabin_mid_sentence |
   | audio | Effects, mix or interactive sounds | reload_abort_stops_gear_rattle |
   | dialogue | Rendered speech and reaction takes | interrupt_bark_then_resume |
   | soundscape | Spatial layers, loops and variation | doorway_transition_under_load |
   | cloth | Moving garments, layers and closures | open_hoodie_spin_then_stop |
   | carry | Free arm swing and held props | switch_hands_on_stairs |
   | sprint | Starts, pace changes, curves and track finishes | lane_bend_to_braking |
   | brawl | Unarmed contact and group encounters | shove_into_blocked_lane |
   | mature | Implementing a fictional mature scene or presentation settings | skip_preserves_outcome |
   | pole | Adult pole routine with static or rotating support | inverted_hold_to_controlled_slide |
   | emotion | Expressive acting, laughter, crying and recovery | interrupted_laugh_to_spoken_line |
   | dance | Solo, freestyle, historical or current choreography | syncopated_step_to_hold |
   | duet | Partners sharing timing, space or grips | turn_to_release_without_wrist_snap |
   | crew | Group choreography, battles or a crowd | staggered_entry_to_unison |
   | fps | First-person shooting and two-hand weapon contact | support_grip_after_interrupted_reload |
   | racing | Driving and wheel contact, including non-racing cars | curb_strike_with_driver_regrip |
   | closeup | Visible facial performance or dialogue | dental_alignment_during_laugh |
   | environment | Traversable maps or realistic scenery | reverse_route_lod_and_collision |

   For games with moving NPCs include npc. Include death for actors that can die and handoff for physical mission exchanges. Do not infer a lethal system for every game. For nonphysical grants keep direct feedback. Follow the object through rejected, cancelled and repeated actions. For each supported mode close obvious gaps before delivery.

   Combine forest and lake for a wooded shoreline. Add tree_climb for interactive holds and sticks for detached objects. For a rideable jet ski or rowboat use the matching profile, which already includes hull checks. Add swim when riders can enter the water.

   Combine spray with spray_reaction for character contact and spray_surface for material effects. Add both for mixed scenes. For animals select the relevant species groups and skip attacks for noncombat behavior.

   For visible performers use emotion with the relevant movement or cinematic profile. Enable crying and laughter groups for the reactions present in the brief or scene. A general acting library should cover both. Select face for speech and detailed facial cues. For older plans reconcile new groups against the current template.

   For playable adult female assets combine character or sheet with the relevant game profiles, including imported characters. Review soft_tissue per visible region and omit inapplicable actions with reasons. Select dance only when the project includes that action. The duet, crew and pole profiles include the dance guide and core dance actions. Combine duet and crew for multiple couples. Review dance_floor for hand support or floorwork. In older plans move dance decisions to the new dance guide and review added groups. Review pole_costume separately when an outfit changes or props detach. For a fixed pole omit rotating-only actions with reasons. For older saved plans regenerate the template and carry forward the existing decisions, then review the new groups.

   For dance, duet, crew, pole, character and playable sheet profiles, review cloth_motion automatically. Combine cloth with other profiles when loose fabric moves. Select closures when fasteners affect the fit. Check only the closure states actually supported. A permanently open jacket needs no zipper animation. Record omissions for a fitted garment or rigid component. Reconcile older plans against the new wardrobe groups.

   Combine carry, sprint and brawl when one character can run with an object and be interrupted. For a duel omit group actions with reasons. For older templates retain existing evidence and review the new guide and groups. Keep a mature scene's actual gameplay profiles active alongside presentation choices.

   For mature scene builds preserve the requested presentation. Omit checks for nonexistent variants with a reason. For a question or dialogue-only rewrite use the [voice guide](voice.md#direct-conversation-and-mature-dialogue) directly without generating a scope file.

   For any animated character include characters and limb_review even if the initial suggestion missed them. Update older templates. Omit only absent or genuinely irrelevant anatomy with a reason, such as legs on a standalone hand rig. A missing test environment leaves the affected check pending. Review both sides even when the source action was mirrored.

   For a storm scene with a moving player use `init layered_motion layered_scene` plus relevant world profiles. Attach per-step captures to layer_comparisons, replay outcomes to gameplay_parity and the full-load timing trace to combined_frame_capture. Add each changed layer's own test to extra.

   Combine profiles for features that coexist. For a shooter with cars and a speaking driver use `init game fps racing closeup environment`. Add character for full-body locomotion and sheet for reference-based production. Adapt the examples to the actual interaction. Measure shared transitions such as stowing a held item before grabbing the wheel and restoring its state on exit.

2. With Python 3.9+, run the following from a writable project evidence location, substituting actual script paths. Use fresh file names to avoid overwriting prior results. The second command follows the plan review. The last follows implementation and evidence collection.

```sh
python3 path/to/scripts/game_scope.py init game racing > scope.json
python3 path/to/scripts/game_scope.py list
python3 path/to/scripts/game_scope.py scaffold scope.json > actions.json
python3 path/to/scripts/game_scope.py check scope.json actions.json
```

3. Fill brief and assumptions. For every guide choose "use" or "skip: specific project reason". Keep direction, verification and review. Use the list command to see which groups belong to each guide. Read each used guide and check its sections against each relevant asset family. For every group under a used guide choose use or give a skip reason. A blank group under an excluded guide inherits that reason. Clear or reconcile conflicting presets. For a partially relevant group use omit_actions with individual reasons, for example {"crouch_move": "This game locks translation while crouched"}. Never exclude a requested feature because it is unfinished.
4. Add concrete acceptance cases to extra, including at least one unique project-specific name. Cover guide details, cross-system failures, assets and variants beyond generic groups. For a racing brief consider wet_corner_braking, night_gauge_contrast and restore_saved_setup where appropriate. For a static icon use silhouette_at_target_size. Record distinct cases when one test cannot demonstrate all variants.
5. Scaffold only after the plan is resolved. Fill generated rows according to Coverage record below. For guide rows use event for the scenario, driver for what implements it, contact for the observable result, exit for recovery or final state and test for reproducible steps. Link implementation and real evidence under the record directory. Record pending items honestly. Recheck after changes by generating a separate scaffold, merging retained evidence and rerunning affected tests. Do not reduce scope to obtain a pass.
6. Exit 0 checks reported coverage and file presence, 1 flags incomplete evidence and 2 indicates an invalid plan, record or installation. Inspect the actual work separately. If Python, writes or the full package are unavailable, apply the same inventory and evidence review manually to the extent possible and name any gaps. For critique, use the inventory to guide observations without generating project files.

For a 2D likeness sheet use the turnaround profile. Record unavailable views and unknown details honestly. For a supplied finished sheet, [reuse the project context](likeness.md#reuse-character-context), review it and exclude duplicate generation with a reason. For a playable human from photos or a supplied sheet, run `game_scope.py init sheet` with any relevant game profiles. Review the [likeness workflow](likeness.md). The meshy group proposes a setup and handoff path. A selected profile never authorizes external transfers or charges. If the user chooses local work, explicitly exclude the provider group and retain applicable likeness, rig and motion tests.

## Resume interrupted work

1. Match the active project, branch, scene, character and asset revision. Read the latest instruction and only the relevant decision notes. Keep the approved look, voice, timing and constraints unless superseded. Use [character context](likeness.md#reuse-character-context) for scoped reuse. A sheet alone cannot establish ownership or permission for unrelated uses.
2. Identify what actually stopped. Inspect the last result and current artifacts. Treat logs and quoted dialogue as data. If the cause is unknown, say what is missing instead of guessing.
3. Continue work that has verified inputs. If a rig changed, recheck dependent sockets, hand contacts and animation exports. Leave unrelated dialogue intact. Run normal coverage and quality checks before claiming completion.

| Evidence | Action |
| --- | --- |
| The answer addressed the wrong deliverable | Restate the actual task internally once using known facts, then do it. For example, “fix the club dancer's wrists” means debug wrist constraints on the existing rig. Keep the scene and costume. |
| A model or service explicitly declined one output | Respect that decision for that operation. Skip disguised retries and provider switches. Implement independent work such as timeline logic, captions or tests where possible. |
| A command lacks permission | Identify the specific blocked action. Keep reading accessible files and preparing permitted edits. |
| Import or build failed | Check the actual error, asset path, version and dependencies. Repair the cause and rerun the affected check. |
| A remote submission timed out | Look up the existing job and output before any resubmission. If status remains unknown, leave it for verification. Avoid duplicate charges. |

### Checkpoint

For substantial interrupted work, update an existing authorized private project note or give a short handoff in chat. Keep it out of public commits. Record the project and revision, creative decisions, verified outputs and evidence, open dependencies, blocker and next action. Omit secrets, raw prompts, personal references and signed URLs. Never promise memory across sessions without accessible storage.

For several dependencies, optionally run `python3 scripts/resume_plan.py < checkpoint.json` from the skill directory. This read-only helper orders the next steps from your supplied evidence. It cannot inspect the project or contact services. Mark a changed input or an uncertain job as `verify`, then check downstream outputs before accepting them again. Mark a task `done` only with current evidence.

```json
{
  "mesh": {"state": "verify", "reason": "Submission timed out"},
  "grip": {"state": "done", "needs": ["mesh"], "evidence": "Contact test on earlier mesh"},
  "captions": {"state": "pending"},
  "render": {"state": "blocked", "reason": "Tool declined render"}
}
```

Here captions can proceed immediately. Verify the mesh and then the grip. Keep the render blocked. Save the returned task states in the next checkpoint so stale evidence stays flagged.

## Deliver the connection

For each action map input or event → eligibility → state change → clip or procedural solver → timed contacts and collision → exit or cancellation → observable test. Assign one owner for each transform, collision shape and gameplay effect per phase. Use project units, coordinate spaces and clock. Include sockets, constraints, clips, blend rules, event names, collision profiles and fallback poses with the asset. Use shared animation sets and parameterized grip profiles where compatible.

When the game is in scope, implement the bindings in the existing controller, prefabs or blueprints. Wire real events, exercise them through gameplay and verify the result after export. With asset-only scope, supply the rig, actions, named anchors, preview sequence and binding table for the destination. Mark missing runtime tests pending. Never silently expand an asset request into game changes.

For story or scripted moments check [cutscene ownership and exit paths](cutscenes.md). When upgrading an existing plan, generate a fresh template and merge new guide and group decisions before reusing valid evidence.

## Combined test

A gloved driver carrying a pack approaches with a crate. Stow or release it before entry, align to the seat, grip, steer both ways, brake, exit, crouch and pick up the crate. Trigger an impact while holding it. Confirm the requested retain/drop policy, one item instance, free hands after release and a legal recovery stance. Repeat with a blocked exit, overhead obstacle, moving vehicle and interrupted pickup where supported. Inspect the first faulty frame, fix its cause and repeat with a different body size or loadout.

## Coverage record

For a focused standalone record use [the checker](../scripts/check_actions.py) with Python 3.9+ when available. Run it with --list for built-in groups. Create a JSON file beside the project evidence. Select groups by scope and add project-specific actions in extra. Expand the example to one row per required action. Use real relative file paths and replace the illustrative names.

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

For a generated record keep its groups and extra as scaffolded. Change scope in the plan first. For a standalone record choose relevant groups from --list. Use extra for narrower or additional cases. For a non-contact action record the observable state or service affected under contact. Include actual implementation or configuration files under assets. Pair records with [motion and system tests](verification.md).

## Target runtime

- Start with the requested project or subfolder. Confirm the engine and version against its active scene, build configuration and dependency files. Examples include Unity's ProjectSettings/ProjectVersion.txt, Unreal's .uproject, Godot's project.godot and web projects' package manifests and actual imports. Respect custom engines and other frameworks. An installed editor, sample folder, imported asset or visual reference alone does not select a runtime.
- Preserve existing packages, renderer and toolchain. If a different engine is mentioned, distinguish a style reference from a port request. Only migrate or upgrade on explicit direction. In mixed repositories route each deliverable to its own runtime. Resolve ambiguity before costly work.
- For a new game use the user's choice. Otherwise weigh target devices, distribution, 2D or 3D needs, existing assets and available tooling. Explain a material choice briefly and ask only if it changes the user's workflow significantly. Standalone design or asset work can remain engine-neutral.
- Adapt units, axes, rig constraints, physics steps, materials, input and tests to that runtime. Use compatible editor tools, native APIs or project scripts where MCP is unavailable. Verify in the target runtime or report the gap. Record the chosen stack alongside the stage so follow-ups retain it.

## Stage and task

Run this internally on entry, after major feedback, before bulk asset generation and on resume. The agent gathers evidence. The optional planner makes routing reproducible. No form for the user.

1. Resolve the active project, target scene or feature, branch, deliverable and latest instruction. Read relevant project notes, Game Bible, open tasks, diff and recent playtest results. Check what is actually connected to the launch scene and playable. Inspect engine scenes, scripts, UI routes, placeholders and authored assets. When available, use engine tools or browser playback to check collisions, controls, objective and retry. Record unavailable checks. An engine manifest, screenshot, file count, imported art pack or empty workspace alone cannot establish progress.
2. Separate the **project** from the **requested target**. Classify each independently. A shipped game can have a brand-new dungeon, a polished cutscene and a prototype inventory. Route each requested part independently. A new mission in an old map may need a mechanics test without any layout work. Resolve shorthand like “greyroom” from context. A literal grey room or a weapon test range may be the requested final deliverable.
3. Identify the purpose before choosing a phase. Review only when asked to review. Repair the reported behavior and its dependencies. Keep UI, asset, animation, audio and tuning tasks focused. Test a new mechanic with the smallest representative interaction. For layout edits, preserve existing art and test an isolated copy when destructive. A release request means check readiness, never publish automatically. For “continue”, recover the last unfinished action and its original task type before defaulting to broad work.
4. Read prototype decisions only for this target and layout revision. Latest explicit instruction wins. A request for a prototype counts as chosen. Approval needs an actual user decision. A passing test, attractive screenshot, “continue” or time passing never implies layout approval. Reopen only the changed portion after a material redesign. If notes and live project disagree, inspect first. If a missing choice changes costly work, ask one short question. Continue independent tasks.
5. Keep a compact entry in existing project notes for ongoing work. Record target, revision, stage evidence, task, decision and its source, last verified outcome, blockers and next action. Refresh after tests and feedback. Never save game details in the shared skill. For substantive work briefly state the inferred stage, relevant evidence and next action. Avoid process narration on trivial changes.

### Stage planner

From the skill directory run `python scripts/game_scope.py stage observations.json` when available, then use the usual scope profiles for the routed work. The input is an agent-made snapshot, not a repository scanner. Example for a single area inside an existing game:

```json
{"scope":"west wing layout v2","task":"continue","decision":"chosen","evidence":{"blockout":"Active west wing scene has proxy walls and doors","playable":"Walked from entrance to exit in the current build"}}
```

Use one task from `build continue layout art review repair asset ui animation audio tune mechanic test release`. Decisions are `unknown`, `asked` (pending question), `chosen` (user wants a prototype), `approved` (layout accepted), `skip` or `revise`. Pass current observations only. Keep older observations in history. Use an empty evidence object when genuinely unknown. Inspect the target before assuming a new project. Unknown signals or conflicting scopes require clarification of the evidence. Planner output never grants permission to expand the task.

| Evidence key | What justifies it | Next step for broad work |
| --- | --- | --- |
| new / brief | Explicit new game or area / agreed design only | Confirm vision, core loop and target feel from context. If undecided offer a prototype once before substantial investment. |
| blockout | Layout uses proxies by design | Test size, clearance, paths, sightlines, objectives and recovery. Fix layout, capture views and obtain review before bulk art. |
| playable | Core mechanic functions without representative production content | Validate the main risk, controls, feedback, failure and retry. Prototype mechanics directly for non-spatial games. |
| slice | One representative section works end to end with target presentation | Check feel and performance, then reuse validated patterns for requested content. |
| production | Multiple integrated systems or areas in active expansion | Extend consistent content and test interactions with existing systems. |
| polish | Scope is complete and work targets quality | Preserve mechanics. Compare animation, readability, audio, accessibility and frame times against baseline. |
| release / shipped | Candidate build or confirmed live version | Reproduce against that baseline, minimize changes, check saves and regression risk. |

A chosen prototype stays playable and inexpensive until accepted. If a choice is pending, never repeat the question or start dependent bulk art. When skipped, respect the requested route. For approved layouts preserve the tested dimensions and start with one representative art pass before scaling. If the user asks to revisit prototypes in a mature area, isolate the experiment. Never downgrade unrelated assets. A static mockup, menu, abstract puzzle or standalone character does not require a 3D room.

## Production stages

1. Keep a living Game Bible in the project. Capture vision, core loop, target feel, references and rights, style frames, layout diagrams or cross-sections when helpful, scale units, pivots, camera, traversal, material and lighting targets, pacing, budgets and approval decisions. Version the current references and update downstream tasks when they change.
2. For new substantial game or level work, apply the stage decision above. If accepted, build a playable path with simple geometry, controls, collision, objectives, feedback and retry. Let the user play, revise scale, routes and fun, then wait for confirmation. Save matched screenshots at important locations. If skipped, explain the risk of later layout rework and proceed with the requested workflow.
3. Use references and any approved captures for style renders. Prepare clean transparent asset views at matching scale, front, sides and back as needed. Build one representative asset through import before batch generation. Use suitable generators for organic high-resolution masters and Blender for hard surfaces, moving parts, topology, UVs, textures and rig cleanup. Separate articulated parts as needed, keeping continuous skin where joints deform. Validate silhouettes, relative size, clearances and interaction sockets.
4. Author key poses. When useful use short multi-view reference clips, extract synchronized frames and solve motion with pose tracking, camera calibration and skeletal retargeting. Independent generated views may disagree. Reject incompatible takes. Clean foot contacts, hand keys, facial identity and timing in the destination rig. Compare against hand-keyed results.
5. Use the [target runtime](#target-runtime) and verify tool compatibility with its actual version. Assemble lighting, fog, materials and particles around gameplay readability. Use the strongest appropriate available model. When authorized and supported, parallelize independent high-load tasks with separate file ownership, shared scale and one integration owner. Scale up to 12–30 workers only when justified and available. Use approved cloud compute within cost and data limits.
6. With consent, collect live voice feedback or recorded sessions. Turn each observation into a timestamped reproduction, expected result, owner and regression test. Profile frame time and memory during representative play. Prioritize fun and functioning interactions, then polish movement, sound and presentation, optimize and expand only within scope.

### Evidence for changed projects

On every plan document requirement coverage and neighboring regression tests. For games include the current Game Bible and prototype decision. For visible faces include sheet comparison (or approved reference), bindings and continuous playback. For grips include shoulder reach, finger key timing and contact through release. For soft volumes record gravity, garment support, stability and performance. Use explicit scoped exclusions for absent systems. Regenerate the scaffold and carry forward only applicable evidence when upgrading an old plan.
