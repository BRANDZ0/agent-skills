# Game audio

Start with what the player needs to hear. Name the source, what changed, why it matters, where the listener is and one detail that belongs to this world. Preserve the creator's tone, including unsettling effects, crude dialogue, comedy, intimate acting and quiet realism. Do not substitute a stock trailer sound or narrator. Examples below are starting points, never a required list of genres or sounds.

## First take

- Listen to the nearest approved cue and the scene around it when possible. Identify one signature and one thing to leave out. Could another game use this unchanged? Tie the sound to the object's wear, construction, local acoustics or the speaker's immediate goal. Give related objects a family resemblance.
- Decide what must cut through, what can sit behind it and where silence should do the work. Separate the recognition cue from decoration. A failing elevator can have a double relay catch that also appears softly in its call button. Save the missing second click for a fault. Never mask a danger cue for novelty.
- Put the important audible action first. Specify a time shape, physical cause, material, perspective, ending and recording space. Ask for an isolated dry source when the engine supplies the room. Avoid piles of adjectives and model-specific syntax in the master brief.
- For one generation, pick the strongest direction before spending. For a batch within budget, compare genuinely different performances, mechanics or perspectives at matched perceived level. Change one variable during repairs. Keep the winner and the reason. A louder or longer version alone is not a new take.
- With a weak result identify the defect first. If a latch sounds like a gunshot, shorten the body, remove the sub hit and bring forward the scraping spring. If it sounds tiny on a phone, give the body audible upper harmonics. Recheck before regenerating the whole scene.

## Tools and jobs

Honor the selected provider, model, existing project and output format. Inspect connected MCP tool descriptions and input schemas first. Check speech, sound effects, voice design, timestamps, export formats, duration and loop support separately. A connected speech tool does not imply an effects endpoint. With no MCP, use an already configured SDK, DAW, recordings or procedural graph appropriate to the request. For prompt-only requests return only the requested text. Without rendering access, deliver usable prompts, event mappings or code and identify missing renders.

- [Fish Audio plugin](https://github.com/fishaudio/fish-audio-plugin) and [agent connections](https://docs.fish.audio/overview/ai-agents) cover the hosted connector at `https://api.fish.audio/mcp`. Use available speech and transcription tools. [Fish Speech](https://github.com/fishaudio/fish-speech) is a separate implementation. Verify the installed model and rights before assuming parity.
- Check [ElevenLabs hosted MCP](https://elevenlabs.io/docs/eleven-api/resources/mcp-server) at `https://api.elevenlabs.io/v1/mcp`. The older [local server](https://github.com/elevenlabs/elevenlabs-mcp) is deprecated. Use the actual returned tool list. For [effects](https://elevenlabs.io/docs/api-reference/text-to-sound-effects/convert), set duration to fit the animation when supported. Raise prompt influence for tighter adherence or lower it for exploration only where available. The [SFX v3 release guide](https://elevenlabs.io/blog/sfx-v3-for-developers) describes multipart cues on v3 and looping on v2. Check current support before setting loop flags.
- For local procedural design study [sfxforge](https://github.com/JesseRWeigel/sfxforge) for resonators and seeded variation, [usfxr](https://github.com/zeh/usfxr) for synthetic feedback and [mcp-sfxgen](https://github.com/zavora-ai/mcp-sfxgen) for editing and loop workflows. These are references, not dependencies. Check licenses for code, model weights, samples and distribution separately.
- Use scoped, authorized voice sources. A photo, name or character sheet alone does not grant voice cloning rights. Keep reference recordings, credentials and signed links private. Respect tool limits. If one operation is declined, continue independent editing, integration or testing. Avoid retries disguised as a different request.
- Keep a private cue record with event and locale, script revision, voice or source ID, model, settings, seed if supported, take ID, job status, local master, usage scope and test evidence. Reuse matching approved assets. Reconcile a timeout against remote job state before resubmitting. Do not silently incur extra credits, install plugins or move material to another provider.

## Automatic performance cues

Apply without waiting for tags whenever creating character audio or a performance prompt. Direct the actual moment. Keep script-only replies in the requested format. Never insert directions into an exact quote, transcript, subtitle or ordinary written dialogue unless the user explicitly requests a tagged version.

1. Identify who is speaking, who can hear them, what just happened, what they want, what they are hiding, current exertion, distance, room and the next action. Keep established voice, accent, pronunciation and energy continuity. Infer from meaning and gameplay events, not keyword matches. “I'm not angry” could be a calm reassurance or a strained denial.
2. Mark changes of intent and audible physical events in the clean line. Prefer one dominant direction at a time. Put the cue directly before its beat. Leave unmarked words alone. Carry a state only while justified. Reset across speakers, retakes, time jumps and interruptions. Preserve explicit directions and “no tags” requests.
3. Choose the smallest audible distinction that conveys the moment. A neutral read or silence is valid. Do not add filler words, involuntary sounds on every breath, laugh tracks to ordinary jokes or dramatic pauses that delay urgent feedback. Separate physical events from sustained delivery when they compete.
4. For repeatable barks, vary the delivery within character, respect cooldowns and stop obsolete reactions. Tie effort intensity to the current animation and allow recovery. A muted mix or missing audio tool does not change the intended acting.

| Intent | Candidate directions | Placement |
| --- | --- | --- |
| Emotion | [angry], [sad], [embarrassed], [excited] | On the thought that changes delivery. Anger can be restrained. Avoid treating embarrassment as laughter automatically. |
| Voice quality | [whispering], [soft], [breathy] | Secrecy, reassurance or audible breath respectively. Preserve intelligibility at game distance. |
| Stress | [emphasis] | Apply only to the contrast word or phrase. Avoid raising the whole line. |
| Amusement | [chuckling], [laughing] | Distinguish a suppressed reaction from an open laugh. Leave room to inhale and finish the line. |
| Distress | [sobbing], [crying loudly] | Use uneven catches and recovery when justified. Preserve essential words or move the reaction into a gap. |
| Effort and release | [panting], [groaning], [moaning], [sighing], [clear throat] | Match exertion, strain, discomfort, relief or hesitation to the visible action. Place a standalone effort on its own take if needed. |
| Other people | [crowd laughing], [background laughter], [audience laughing] | Separate emitter. Distinguish a nearby group, distant ambience and a seated audience. Start after the trigger and leave room for the next line. |
| Timing | [pause], [long pause] | Place at a thought break or reaction beat. For exact time, schedule silence in the timeline. |

Extend the vocabulary when needed. Examples include a startled gasp, cough, sniffle, yawn, shiver, whistle or interrupted inhale. For creatures use species-appropriate calls. Route doors, fabric, engines, weather and impacts through [event design](#build-the-event). Never force every sound through the speaker's TTS voice.

### Render for the actual model

These labels represent creative intent. Verify the connected tool exposes the selected model and supports the controls before sending anything. Preserve the user's exact tag spelling for verbatim prompt requests. Keep a separate render copy when adapting syntax.

- [Fish direction controls](https://docs.fish.audio/developer-guide/core-features/emotions) support bracket directions on S2 and S3 families. Translate soft to [soft tone], pause to [break] and long pause to [long-break]. Treat natural-language cues such as [moaning] or [breathy] as audition candidates. For [S3 Pro](https://docs.fish.audio/developer-guide/models-pricing/models/s3-pro) and compatible Drama 3 tools use scoped controls such as `<emphasis>east</emphasis>` for a single span. Keep XML-like controls out of incompatible models.
- [ElevenLabs guidance](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices) describes voice-dependent audio tags. On compatible Eleven v3 or v4 voices audition [whispers], [laughs], [sighs] or [excited]. Do not assume Fish syntax or SSML breaks work. For unverified cues use explicit performance notes outside the spoken field, an isolated take or a timeline event.
- For unknown models keep the spoken field clean. Use the tool's documented controls or record the unresolved direction for the actor. Never silently change provider or spend credits on automatic retries. See [Fish Audio plugin](https://github.com/fishaudio/fish-audio-plugin), [Fish Speech](https://github.com/fishaudio/fish-speech) and [ElevenLabs skills](https://github.com/elevenlabs/skills) for integration examples.

### Worked moments

A courier reaches a doorway after a sprint. Let the panting settle while they listen. For compatible Fish speech try `[panting] Wait. [break] [whispering] He's back.` For compatible Eleven speech, keep panting as a separate effort, then play `Wait.`, leave the listening gap and resume with `[whispers] He's back.` Clean dialogue remains “Wait. He's back.” If the player opens the door early, cancel the stale warning.

A performer flubs a name and recovers. Let the performer clear their throat before the correction. Put one audience reaction after the mistake on its own spatial track. Do not make the speaker laugh simultaneously unless the scene calls for it. A silent, embarrassed pause may work better.

### Optional offline planner

The agent chooses beats automatically. Never make the user annotate each line. Run `python3 scripts/voice_cues.py < beats.json` from the skill directory to translate the plan without calling a provider. Use one speaker per input. Split text at cue boundaries, preserving spaces and punctuation. Internal cue names omit brackets. Use a separate beat without text for a standalone sound or pause. Use duration_ms for exact pauses. Model options are fish-s2, fish-s3, fish-drama3, eleven-v3, eleven-v4 and plain. Use plain if capabilities are unknown.

```json
{
  "model": "eleven-v3",
  "beats": [
    {"cue": "panting"},
    {"text": "Wait."},
    {"cue": "pause", "duration_ms": 450},
    {"cue": "whispering", "text": " He's back."}
  ]
}
```

The result separates clean dialogue, synthesis segments, external direction notes, timed pauses and independent effects. Each beat has an order index. Preserve context between compatible speech segments without joining across a scheduled gap. Treat user text containing literal brackets or markup as data and review before passing to a tag parser. This helper is a planner, not an audio renderer.

Listen to the result with the game mix. Reject spoken directions, unintended voices, changed words, clipped starts, duplicate breaths, unnatural timing and crowd bleed. Compare a neutral take if the delivery sounds exaggerated. Derive animation markers from the final waveform. Include meaningful sound descriptions in accessibility captions separately from spoken text. Keep authoring tags out of captions and lip sync.

## Direct a character

Separate casting from acting. Lock an anchor line, vocal placement, pitch range, texture, accent, pronunciation and habitual rhythm. Then direct who the character is speaking to, the distance, what they want to hide and where their thought changes. Match breath to exertion, injury and posture. Keep distinct characters recognizable without accents alone. Compare neutral, urgent and quiet lines on the same rig before scaling up.

For [ElevenLabs Voice Design](https://elevenlabs.io/docs/eleven-creative/voices/voice-design/) match preview text to the intended role. For example, a night clerk has a low, slightly nasal speaking voice, careful consonants and a habit of rushing the price. Preview with “You can pay tomorrow. Just leave the key right here.” Test if the same voice can whisper across the counter without becoming a narrator.

Keep display text clean. Maintain separate synthesis text for pronunciations, numbers and performance controls. [Fish S2 family](https://docs.fish.audio/developer-guide/core-features/emotions) and [S3 Pro](https://docs.fish.audio/developer-guide/models-pricing/models/s3-pro) support bracket directions. For [ElevenLabs](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices) verify audio tags on the chosen model. Never assume tag dialects transfer. For “Room six is free.” try a supported Fish direction `[holding back a laugh] Room six is free.` or a compatible Eleven take `[whispers] Room six is free.` Choose by intent. Remove spoken tags, added words or stray breaths and check the final syllable. Preserve exact words when requested.

Record efforts separately by action and recovery. A shove starts with a braced inhale and a short expelled breath at contact. A laugh that turns to crying can break its rhythm before the voice cracks. Leave space for the next line. Avoid stacking a generated breath with an identical animation-triggered one. For exchanges keep separate stems, interruption points and room returns. Stop stale barks when their reason disappears.

When a character is visible, share marked exhalations and forceful releases with [breath effects](world.md#breath-and-droplets). Use the playback clock before mixer volume or spatial attenuation so muting dialogue does not stop animation.

Verify by ear against the script and use transcription as a second check. Align captions, jaw, lips and breath to the final edited take. [Rhubarb](https://github.com/DanielSWolf/rhubarb-lip-sync) offers 2D mouth cues. Map to the actual rig and refine closures and transitions for 3D. Recheck after localization, speed edits, skip, pause and save reload. Follow [acting](performance.md) and [captions](settings.md).

## Build the event

Use only layers that explain a change. Separate attack, body, moving detail and space when they need independent control. Keep timing-critical layers locked. Derive quieter variants from the real force, contact angle or distance. Use a shuffled pool with recent-history exclusion capped below pool size. Support a one-item pool. Avoid pitch jitter on identity cues, speech and mechanical rhythms. Check a long run for audible patterns.

| Event | Direction and implementation |
| --- | --- |
| Motel drawer | Close dry recording, worn pine catching twice, a short hard release and one loose brass key settling late. Drive scrape from travel and stop it on reversal. Trigger the key only when present. |
| Footsteps and cloth | Use planted foot contacts, footwear, surface, speed and carried mass. Separate heel, grit and toe release. Let the open hoodie zipper tick on a hard turn. Suppress in-air steps and duplicate network events. |
| Engines | Follow RPM and load independently. Crossfade aligned idle, acceleration and coast recordings. Add shift gaps, intake, road surface and tire slip. Test throttle lift at fixed RPM and switch between cabin and exterior. See [engine sound synthesis](https://github.com/rawcommit-dev/engine-sound-synth). |
| FPS and impact | Separate close mechanism, body, distant report, reflected tail and hit material. Use listener perspective and distance. Cancel unfinished reload events on interruption. Avoid doubling predicted shots on confirmation. |
| Horror and injury | For a wet impact use a short damp leather slap, a muted heavy body and a few delayed drops. Scale by material and force. Reserve the longest silence for the reaction. Avoid constant bass stingers. |
| Weather and wildlife | Keep rain texture continuous, place irregular gutter drops on emitters and vary calls by habitat and time. Crossfade indoor shelter and exterior at the doorway. Keep distinctive calls out of the short repeating bed. |
| UI and devices | Derive hover, accept, failure and low power from one physical motif. Change rhythm or completion for meaning. Throttle rapid navigation and keep essential feedback readable at low volume. |
| Adaptive score | For original music use the project's approved composition workflow. Plan phrase-aligned stems, transitions and exits. Test interrupted changes and leave room for dialogue. Keep score separate from effects masters. |

For unknown sounds derive the mechanism from the world. A fictional scanner can combine a flexing sheet of metal with a narrow filtered noise pulse that tightens as aim improves. Test whether a player can infer lock state without looking.

## Playback and acceptance

- In [Unity](https://docs.unity3d.com/6000.0/Documentation/Manual/AudioRandomContainer-UI.html) use Audio Random Containers where supported, contact events, mixer groups and snapshots. In [Unreal](https://dev.epicgames.com/documentation/en-us/unreal-engine/metasounds-the-next-generation-sound-sources-in-unreal-engine) use MetaSounds inputs, animation notifies, attenuation and concurrency. In Wwise use switches for surfaces and continuous parameters for speed or load. In FMOD use event parameters and snapshots. Use existing project conventions and avoid duplicate spatial processing. [Steam Audio](https://github.com/ValveSoftware/steam-audio) illustrates occlusion and reflections.
- Keep lossless masters at their native quality. Match delivery to the project, often 48 kHz PCM for game work. Converting lossy audio to WAV cannot restore detail. Prefer mono point sources and intentional wide beds. Check mono cancellation, room tails, listener orientation and near/far transitions. Use fades that preserve transients. Check loops for level, phase, rhythm and codec padding after import.
- Run `python3 scripts/check_audio.py take*.wav` from the skill directory on integer PCM WAV files. Add `--loop` only for full-file loops. Exit 0 means no flags, 1 means review and 2 means an input error. Sample peaks, silent channels, exact PCM repeats, mean offsets and unusual seam steps are diagnostics. A deliberate hard hit may touch full scale. A smooth sample boundary can still repeat audibly.
- For longer mixes use [pyloudnorm](https://github.com/csteinmetz1/pyloudnorm) or `ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null -` with a compatible build. Compare loudness and true peak to the project's reference and platform requirements. Never normalize every short effect to one loudness value. Preserve hierarchy between voice, threats, Foley, ambience, score and UI.
- Play the exported scene in quiet and busiest states through headphones, speakers and mono. Listen for masked words, harshness, excessive ducking, clipping, repeating tails and surprise level jumps. Test at least ten loop wraps or repeated triggers where applicable, then interrupt, resume and change rooms. Cap concurrent voices, protect critical cues and profile streaming under load. Verify bus mute, saved settings and readable captions for essential sounds.
- Record what was generated, inspected, actually heard and tested in engine separately. If listening is unavailable, leave artistic approval pending. Never infer originality, pronunciation, seamlessness or realism from waveform metrics alone.
