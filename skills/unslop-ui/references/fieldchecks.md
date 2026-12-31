# 50 development checks

Adapted from David Norman’s 50 checks for game developers. Use the existing stage and scope plan. Pick the smallest applicable checks and record ID, build, setup, predicted outcome, actual evidence, decision and rerun. A player observation requires a player. Mark unavailable playtests pending. A greybox can prove a route with blocks. Test store assets when those exist.

## Design

01. Replay a mastered encounter ten times. Log decisions after the solution becomes familiar. Change one constraint if the same move always wins.
02. Ask after the first death what killed them and when they could have reacted. Replay the warning up to impact.
03. Apply the strongest tactic against three enemy types. Check whether each counter is readable before it hurts.
04. Offer two upgrades and watch the next fork. Record what changes in route or tactics.
05. Skip instruction and observe the first minute. Can a newcomer act, fail and voluntarily try again?
06. Log consumable pickups and unused stock at death. Make the next refill visible and compare use.
07. Offer the same risky shortcut at full and low health. Look for a reason to switch paths.
08. Run craft, sale and repurchase five times. Track inputs, prices, supply and demand for unbounded profit.

## Showing the game

09. Show the store thumbnail for five seconds. Ask a stranger to name the action.
10. Mute the trailer and hide captions. Can three frames convey cause, action and consequence?
11. Time a clean save to the first playable instance of the trailer promise.
12. Hide branding among four peers. Ask what scene they remember, revise one distinguishing feature and repeat.
13. Follow the mobile store path to the demo. Count taps, hesitations and blocked destinations.
14. Give three genre fans the pitch. Compare the routine they expect with one real session.

## Planning

15. Test the assumption that could sink the milestone first, such as the tightest turn at full player count.
16. Time one edit through packaging. Separate hands-on time from waiting before scheduling more content.
17. Teach a rule safely, test it alone, then change context in a third room. Track where transfer fails.
18. Set a prototype question, success measure and stop condition. Repeat across setups before expanding.

## Technical

19. Disconnect analytics in a test build. Collect a key offline, save and reload. Gameplay must proceed without telemetry.
20. Copy an older mid-quest save. Migrate, complete, reload and verify a single payout.
21. Capture the busiest scene on minimum hardware. Inspect frame spikes against budget (16.7 ms at 60 fps). Toggle one effect per trace.
22. Unplug a controller during confirmation. Continue on keyboard with focus intact, correct hints and one purchase.
23. Build from a clean checkout and empty cache on another machine. Check custom assets, casing and undeclared paths.
24. Replay a fixed seed with cosmetic snow enabled and disabled. Keep gameplay rolls independent of particle randomness.
25. Replay timed jumps at 30, 60 and 120 fps. Compare apex, distance and landing tick with fixed physics.
26. Shoot the fastest projectile at a thin wall. Sweep its volume across the tick and resolve first contact once.

## Testing

27. Trace raw device signal, binding, action and response before adjusting movement.
28. Identify pickups in grayscale at actual size in clutter. Give each a silhouette or symbol.
29. Watch a fresh player silently for one minute. Mark pauses, wrong turns and recoveries.
30. Collect a quest item early, accept later, then deliver. Verify credit and removal once.
31. Suspend during paid travel before and after debit. Restore a consistent destination and balance without double charge.
32. Keep the shortest failing input replay. Confirm it fails on the old build and passes after repair.

## Communication

33. Predict a dash endpoint near a wall from the description alone. Check the actual stop and what it can cross.
34. Attach build, setup, clip, last three inputs, expected and observed behavior plus reproduction rate.
35. Preserve a tester’s words alongside location and state. Repeat on grass and snow to isolate surface effects.
36. Record the constraint, rejected option and reason for each consequential design choice. State when to revisit.
37. Ask a returning player to predict targets and damage after a patch. State both changed and unchanged values, e.g. radius 2 to 3, still 10 per target.
38. Block a recipe one plank short. Show “2 of 3 planks · Find 1 more” at the action.

## Scope

39. Trace start to credits. Remove optional areas in a copy one at a time. Restore mandatory keys to the main route if appropriate and rerun.
40. Reuse a room. Compare fastest exit with collecting two gems first. Verify new routes use existing passages.
41. Multiply actions by frames, lines by locales and maps by states. Estimate each discipline in hours before promising a companion.
42. Disable a system in a copy. Trace every required item from fresh start. Test a spare key when crafting is absent.
43. Estimate a side activity as its own release including rules, prizes, saves and testing. Prototype one fishing spot first.
44. Cross characters and playable forms with weapons and maps. Inspect reach, clearance and animation in each changed case.

## Tools

45. Time save, import, atlas packing and launch separately. Split hot assets only if a repeat trace shows a gain.
46. Disable a plugin in a copy. Open every map and verify behavior as well as appearance, including buoyancy with fallback water.
47. Use a development-only live menu with named units, ranges, current and baseline values, reset and explicit persistence. Try gravity in a local sandbox. Change a fresh 40 HP target to 30 mid-session, rematch at 10 per hit and verify four hits become three. Time the edit. Keep authoritative network state protected and exclude controls from shipping builds.
48. Replay the same failing save on a tagged build with original pinned libraries, then vary one dependency. Archive the manifest.
49. Compare manual and scripted sprite trimming against a common foot baseline across idle frames. Preserve the pivot in export.
50. Pause a miss on the active tick. Overlay attack and target volumes, compare blade reach, adjust the offending track and retest near hits and near misses.
