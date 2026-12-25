# Speech and close inspection

Set detail by closest playable view, including photo mode, dialogue and first-person hands. Check the neutral mesh under plain light before shading. Preserve the character’s intended anatomy and asymmetry.

- **Mouth:** shape the lip seal, corners and inner lip, add a mouth cavity, gums, distinct upper and lower tooth rows and tongue where visible. Parent upper teeth to skull and lower teeth to jaw. Fit bite at rest. Keep teeth inside lips, avoid glowing enamel, dark gaps at seams and a tongue passing through the chin.
- **Eyes:** fit lids to globe curvature, align iris size and gaze, check tear line, lashes, brows and catchlights. Let lids follow vertical gaze and meet on a blink. Limit convergence for near targets, release invalid targets and blend eyes into head turns. Check the profile for protrusion.
- **Hands:** match nail beds to distal segments, curvature, cuticles, free edge and wear. Preserve fingertip pads and creases. Check nails under curl, thumb tap and glove swaps. Keep dirt and sheen tied to use. Inspect ears, hairline, beard, neck seams and accessories during head turns.

## Bind dialogue

1. Read the actual localized line and timed phoneme or mouth-shape cues when available. Map the rig’s jaw, lip seal, rounding, stretch, tongue and cheek controls. If only text is available, mark estimated timing as provisional. Preserve silence.
2. Blend neighboring sounds with short anticipation. Test closed lips for M/B/P, lower lip against upper incisors for F/V, rounded vowels, wide vowels and a relaxed pause. Avoid doubling jaw rotation through both bones and shapes.
3. Share playback time with [captions](settings.md). Layer emotion, breath, blink and gaze without overriding speech closures. On interruption clear the old cue track, blend to the next expression and release look targets. Rebind after speaker or language changes.
4. Capture front, profile and gameplay views through talk while walking, smile plus blink, head turn, shout, whisper, interruption and return to idle. Scrub extreme combinations for teeth through cheeks, stuck eyes, collapsed lips, floating nails and rigid hair. Check reduced-detail transitions and actual exported curves.

Use [body and grip checks](characters.md) plus [motion measurements](verification.md). A perfect rest pose cannot validate moving anatomy.

## Preserve identity through speech

Compare neutral, smile, wide laugh, blink and jaw opening from front, profile and three-quarter views with the same focal length and light. Keep skull, eye spacing and dental arch stable. In Blender pose the jaw at its hinge first, sculpt corrective shapes for jaw plus smile and lip seal, then check the engine import for doubled jaw motion. Separate rigid dental geometry from deforming cheek weights. At maximum opening inspect the inner cheeks from below. Check a closed-lip consonant, lower lip against upper teeth, and tongue behind incisors. Blend overlapping speech shapes around phoneme timing, preserve emotion and gaze, and return to the resting pose on interruption.

Compare a plain material pass with final skin under soft daylight and oblique light. If the silhouette collapses, correct weights or topology first. Keep pore detail at physical scale and vary roughness across forehead, cheeks and lips. Verify eyelid closure, iris occlusion, gums and skin seams after each mesh detail switch. Track lip gap only during intended seals and dental drift in the parent bone's space.

Study [Unity Digital Human](https://github.com/Unity-Technologies/com.unity.demoteam.digital-human) and its [character sample](https://github.com/Unity-Technologies/com.unity.demoteam.digital-human.sample) for deformation, eyes and skin. Compare [Anyone3D](https://github.com/CharlieDreemur/Anyone3D) for mouth geometry, [MetaHuman for Blender](https://github.com/Mesh-Wrights/MetaHumanForBlender) for expression edits, [MetaHuman animation pipeline](https://github.com/Telegamez/mh-to-glb-anim-pipe) for exported shapes, [OmniFaceRig](https://github.com/facebookresearch/omnifacerig) for inner-mouth research and [uLipSync](https://github.com/hecomi/uLipSync) for speech-driven weights.
