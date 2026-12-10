# RTL rendering and fonts

## Diagnose first

- Identify the renderer and how text reaches it. Unity UI Text, TextMesh Pro and custom renderers have different integration points. Check whether shaping or bidirectional processing already occurs before adding it.
- Check the game's scripting backend and version; an approach requiring managed assembly changes may not work for an IL2CPP game. Do not assume a particular injection method or assembly can be used.
- Right alignment only changes placement. Correct Persian/Arabic display also requires contextual glyph shaping, bidirectional ordering, glyph coverage and suitable line breaking. Avoid blindly reversing strings.
- Preserve logical source text and tags in translation files. Apply the renderer-specific transformations once at the rendering boundary; double processing can corrupt text. Preserve placeholders and game control tags through the pipeline.

## Font and integration

- Obtain a font with sufficient Persian/Arabic glyph coverage and a redistribution license suitable for the intended use. Include required Arabic presentation forms if the selected shaping implementation produces them. Test mixed Latin, numbers, punctuation and diacritics as needed. Check fallback fonts and glyph atlas capacity.
- Identify the game's existing font and material/shader behavior. A dynamic TMP font asset or a prebuilt atlas can be appropriate depending on the Unity/TMP version and platform; verify API availability and asset compatibility rather than assuming runtime creation works.
- RTLTMPro is one possible third-party solution for TextMesh Pro, not a universal Unity patch. Obtain it from its maintainer, inspect its license and compatibility, and adapt its public APIs to the installed version. Do not include its code or bundled fonts in this skill.
- Text reveal effects, line wrapping, rich-text markup and bidirectional runs may interact with shaping. Test them in the running game; a string that looks correct in isolation may fail in dialogue.
- Protect controller icon tags during text shaping, then restore them unchanged before the renderer parses them. Check the actual game's tag syntax and test multiple controller and keyboard bindings; icon rendering may depend on a separate sprite asset.
- If a shaped paragraph is reversed before automatic wrapping, its visual lines can appear in reverse vertical order. Test line order and character reveal separately: correcting final line placement alone may still reveal the end of the sentence first. Preserve the mapping needed for pauses, animations and mixed-direction runs; test those behaviors in game.
- Missing-glyph boxes can be specific to one UI path. Trace where item descriptions, names and dialogue receive their fonts and text, and check whether game logic resets the font or bypasses the localization hook when input mode changes. Avoid assuming that a successful dialogue test covers every screen.

## Practical sample

Test a sentence such as `سلام، Reaper! 123` plus longer multiline dialogue and any game's own markup. Compare punctuation and number order, letter joining, wrapping and character-by-character reveal. Confirm menus, subtitles, item descriptions and different font sizes. Record which screens and scenarios were actually observed.
