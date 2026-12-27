# Speech and close inspection

Set detail by closest playable view, including photo mode, dialogue and first-person hands. Check the neutral mesh under plain light before shading. Preserve the character’s intended anatomy and asymmetry.

- **Mouth:** shape the lip seal, corners and inner lip, add a mouth cavity, gums, distinct upper and lower tooth rows and tongue where visible. Parent upper teeth to skull and lower teeth to jaw. Fit bite at rest. Keep teeth inside lips, avoid glowing enamel, dark gaps at seams and a tongue passing through the chin.
- **Eyes:** fit lids to globe curvature, align iris size and gaze, check tear line, lashes, brows and catchlights. Let lids follow vertical gaze and meet on a blink. Limit convergence for near targets, release invalid targets and blend eyes into head turns. Check the profile for protrusion.
- **Hands:** match nail beds to distal segments, curvature, cuticles, free edge and wear. Preserve fingertip pads and creases. Check nails under curl, thumb tap and glove swaps. Keep dirt and sheen tied to use. Inspect ears, hairline, beard, neck seams and accessories during head turns.

For visible speakers and listeners use [whole-body acting](acting.md) even when only the dialogue changed.

## Bind dialogue

For generated voices infer [performance cues](audio.md#automatic-performance-cues) from the action first. Time breath, lids, jaw and gesture to the final audible take. Keep audience reactions off the speaking character’s mouth track.

For visible airflow or spit, mark exhalations, closed lips, nostril flow and accent releases on this same timeline. Use [breath and droplets](world.md#breath-and-droplets). A jaw opening on its own never proves exhalation.

1. Read the actual localized line and timed phoneme or mouth-shape cues when available. Map the rig’s jaw, lip seal, rounding, stretch, tongue and cheek controls. If only text is available, mark estimated timing as provisional. Preserve silence.
2. Blend neighboring sounds with short anticipation. Test closed lips for M/B/P, lower lip against upper incisors for F/V, rounded vowels, wide vowels and a relaxed pause. Avoid doubling jaw rotation through both bones and shapes.
3. Share playback time with [captions](settings.md). Layer emotion, breath, blink and gaze without overriding speech closures. On interruption clear the old cue track, blend to the next expression and release look targets. Rebind after speaker or language changes.
4. Capture front, profile and gameplay views through talk while walking, smile plus blink, head turn, shout, whisper, interruption and return to idle. Scrub extreme combinations for teeth through cheeks, stuck eyes, collapsed lips, floating nails and rigid hair. Check reduced-detail transitions and actual exported curves.

Use [body and grip checks](characters.md) plus [motion measurements](verification.md). A perfect rest pose cannot validate moving anatomy.

## Preserve identity through speech

Use [face continuity](face.md) before importing or generating any facial motion. Bind incoming animation to the approved character. Test one channel at a time, then inspect combined layers on the final mesh.

Compare neutral, smile, wide laugh, blink and jaw opening from front, profile and three-quarter views with the same focal length and light. Keep skull, eye spacing and dental arch stable. In Blender pose the jaw at its hinge first, sculpt corrective shapes for jaw plus smile and lip seal, then check the engine import for doubled jaw motion. Separate rigid dental geometry from deforming cheek weights. At maximum opening inspect the inner cheeks from below. Check a closed-lip consonant, lower lip against upper teeth, and tongue behind incisors. Blend overlapping speech shapes around phoneme timing, preserve emotion and gaze, and return to the resting pose on interruption.

Compare a plain material pass with final skin under soft daylight and oblique light. If the silhouette collapses, correct weights or topology first. Keep pore detail at physical scale and vary roughness across forehead, cheeks and lips. Verify eyelid closure, iris occlusion, gums and skin seams after each mesh detail switch. Track lip gap only during intended seals and dental drift in the parent bone's space.

Study [Unity Digital Human](https://github.com/Unity-Technologies/com.unity.demoteam.digital-human) and its [character sample](https://github.com/Unity-Technologies/com.unity.demoteam.digital-human.sample) for deformation, eyes and skin. Compare [Anyone3D](https://github.com/CharlieDreemur/Anyone3D) for mouth geometry, [MetaHuman for Blender](https://github.com/Mesh-Wrights/MetaHumanForBlender) for expression edits, [MetaHuman animation pipeline](https://github.com/Telegamez/mh-to-glb-anim-pipe) for exported shapes, [OmniFaceRig](https://github.com/facebookresearch/omnifacerig) for inner-mouth research and [uLipSync](https://github.com/hecomi/uLipSync) for speech-driven weights.

## Emotional performance

Read the scene before choosing a pose. Write a short intent for the character, the event that changes it, who can see the response, what the character wants to conceal and what remains afterward. Use a consistent baseline for this character. Do not infer a single expression from demographics. Treat the examples as choices for acting, not signals that diagnose a person's feelings.

### Build one continuous response

1. Mark the trigger, first visible change, buildup, peak, interruption or release and residual state on the scene clock. Match supplied performance or voice cues where available. For silent reactions use authored beats. Let shoulders, eyes and voice lead or trail one another according to intent.
2. Author separate channels for gaze and lids, brows, cheeks, jaw and lips, breathing, spine and hands. In Blender use keyed shape controls and corrective combinations. In Unreal use facial curves and masked body layers. In Unity combine blend shapes with masked animation layers. Map each source channel once and clamp to tested rig ranges. Check the actual exported character.
3. Give speech closures and jaw mechanics priority over broad mouth shapes. Keep eye contact and cheek tension expressive during a closed consonant. Coordinate breath with the line and blend chest motion into the current exertion level. Only one layer drives each contribution. Preserve foot, grip and seat constraints when posture changes. Resolve body contacts after acting layers and evaluate loose garments and hair last.
4. Interrupt from the current pose and velocity. Fade cancelled facial cues without resetting the character to neutral for one frame. Persist attention, breath phase and residual emotion across camera cuts. Clear a stale target on speaker change, seek or skip. Use a stable event ID so replay or replication cannot trigger the same reaction twice.

### Crying and tears

- Choose a specific response such as holding back tears, silent crying, a broken line or a burst of sobs. Test a restrained version before increasing amplitude. Possible onset cues include a fixed gaze, slower blink, inner-brow tension, swallowing or a brief lip press. Avoid activating all cues together.
- For sobs, mark irregular catches, suspended breaths, exhalations and quiet gaps. Drive restrained rib, clavicle and head responses from the breath envelope. Vary jaw opening and lip tension between pulses. Preserve the underlying words and breathing pauses. During recovery reduce the pulse first and let gaze and facial tension settle separately.
- When tears are visible, build lower-lid wetness before a drop separates. Bind the forming bead to the deforming lid. On release follow the cheek with a surface attachment and project gravity onto the current skin tangent. Test a head tilt, blink, smile and hand wipe. Fade a wet trail separately from the drop. Avoid floating beads, trails crossing the eyeball, constant emission and resetting existing tears at a cut. For distant views retain the expression and simplify moisture.

### Laughter and other reactions

- Differentiate a suppressed smile, breathy chuckle, open laugh and exhausted recovery. Mark individual bursts and inhalations from the performance. Lift cheeks and narrow lids as appropriate, vary the jaw pulses and let the rib cage initiate a smaller shoulder or head response. Avoid a repeated mechanical bob or uniform mouth opening driven by audio volume. Test a laugh interrupted by speech, then a lingering smile.
- For surprise into fear, separate the initial orienting response from the later protective shift. For anger, test a contained jaw and gaze before a stronger gesture. For grief, relief, embarrassment or joy, vary effort, eye target, delayed release and hand tension. For mixed reactions such as laughing through tears, share one breath track and preserve tear state during cheek motion.
- For an expressive dancer, attach acting cues to meaningful phrase changes. Keep the groove, spot turns, balance and support intact. A smile need not pulse on every beat. In a wide shot make the reaction legible through posture and timing. In close-up review asymmetry, skin folds, lids, teeth and lips.

### Evidence and research

Capture neutral to onset to peak to recovery, a mid-reaction interruption and the same moment across a cut. Review silent and with supplied dialogue. Use [the event checker](../scripts/check_dance.py) with the [cue format](dance.md#validate-the-performance) for independently marked events such as breath catch, cheek lift, laugh peak, tear release and resumed speech. Export the observed times from final curves or inspected frames. Use [motion traces](verification.md) to bound mouth penetration, eyelid gap, tear-to-skin distance and pose discontinuity. Review the intended emotion with a viewer or record that readability remains unverified. Timing alone cannot establish emotional realism.

- [FaceForge](https://github.com/gddickinson/FaceForge) for individual facial actions and anatomy. [EMOTE in Inferno](https://github.com/radekd91/inferno) for separating emotional delivery from spoken content.
- [NVIDIA Audio2Face samples](https://github.com/NVIDIA/Audio2Face-3D-Samples) for mapping facial weights. [AMUSE](https://github.com/kiranchhatre/amuse) and [EMAGE](https://github.com/MichaelaQ/BEAT-EMAGE) for speech-related body, face and hand coordination.
- [Nonverbal Vocalization Dataset](https://github.com/deeplyinc/Nonverbal-Vocalization-Dataset) for categories including crying and laughter. [Laughter detection](https://github.com/jrgillick/laughter-detection) for candidate laughter intervals. These are audio references, not animation clips. Use authorized material and confirm timing by ear. Keep private performance recordings local unless transfer is authorized.
