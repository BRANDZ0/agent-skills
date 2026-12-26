# Game typography

Choose type before final layout. Read the world, period, platform, audience, existing brand, writing systems, viewing distance and most crowded gameplay frame. Identify one specific visual trait that fits the fiction. Compare at least two plausible directions internally using actual strings at shipping sizes. Preserve an established family when it works. Avoid a default font chosen by habit or a novelty font across every role.

## Assign roles

- **Title and chapter cards.** Use expressive proportions, details or original lettering that echo a real motif in the game. Refine optical spacing manually. Test the small logo and full title separately.
- **HUD and scoreboard.** Prioritize open counters and distinct 0/O, 1/I/l, 5/S and 8/B. Use tabular digits where supported or a fixed-width numeric field. Reserve width for signs, units, overtime, decimals and maximum counts. Replay rapidly changing timers and ammo without layout jitter.
- **Menus and inventory.** Use distinct heading, item, action and metadata styles with a shared baseline and deliberate spacing. Try the longest item, remapped prompts and disabled states. Preserve hierarchy without relying on color alone.
- **Dialogue and captions.** Favor clear, familiar forms, adequate line spacing and a controllable background. Test speaker labels, sound descriptions, names, punctuation, increased scale and two voices. Do not sacrifice readability to suggest an accent or emotion.
- **In-world labels.** Match physical construction, printing or handwriting. Check distance, angle, texture filtering, glare and damage. Provide a readable inspection or overlay for essential information.
- **Localization.** Choose fallbacks by script and typographic fit. Check weight, baseline, diacritics, shaping, bidirectional order, joining, plural forms and line breaks in actual languages. Do not synthesize missing glyphs with lookalike letters.

## Example auditions

| World | Try | Verify |
| --- | --- | --- |
| Night racing | [Barlow](https://github.com/jpt/barlow) condensed headings with open regular labels versus [IBM Plex](https://github.com/IBM/plex) Sans and Mono instruments | Lap times, reflective dashboard and night glare |
| Historical mystery | [Source Serif](https://github.com/adobe-fonts/source-serif) for case headings with [Source Sans](https://github.com/adobe-fonts/source-sans) for interaction | Small evidence labels, long names and diary pages |
| Arcade | [Pixelify Sans](https://github.com/eifetx/Pixelify-Sans) as a display accent versus custom grid lettering | Pixel alignment, controller prompts and a readable alternative for long text |

Treat these as auditions. Search the project's licensed assets first. [Google Fonts](https://github.com/google/fonts) and [Noto](https://github.com/notofonts/noto-fonts) offer further options. Verify each selected file's redistribution terms, required notices, weight and script coverage. Keep existing assets intact.

## Deliver and verify

Define reusable role styles for family, fallback, size, line height, tracking, weight, alignment, contrast treatment and numeric behavior. Test in the built game with real language packs. Include minimum resolution, couch distance, ultrawide, maximum text scale, light and dark scenes and reduced graphics settings. Watch for clipping, shimmer, late font swaps, unexpected wrapping and missing glyph boxes. Keep UI text separate from scene bloom. Do not flatten live labels into decorative images.

Use `python3 scripts/check_glyphs.py strings.txt primary.ttf fallback.ttf` on a UTF-8 corpus and the actual ordered standalone font files when [fontTools](https://github.com/fonttools/fonttools) is available. Inspect reported fallback use and missing characters. This checks character maps only. Confirm shaping with the engine or [HarfBuzz](https://github.com/harfbuzz/harfbuzz), then inspect packed atlases. For scalable distance fields see [msdf-atlas-gen](https://github.com/Chlumsky/msdf-atlas-gen). Check padding, range, small-size sampling, outlines and effects before shipping. Use [FontBakery](https://github.com/googlefonts/fontbakery) for deeper font-file quality checks where appropriate.
