---
name: unity-persian-localization
description: Localize Unity games into Persian or Arabic, including text extraction, translation validation, right-to-left rendering and font integration. Use when adapting a Unity game's localization or investigating Persian/Arabic display problems.
---

# Unity Persian and Arabic localization

Work from the user's own game files or project. First determine Unity version, platform, Mono versus IL2CPP, text renderer, localization format, language selection and font assets. Identify whether source is available; do not assume TextMesh Pro, a particular asset name, a French language slot, or that a technique for one game applies to another.

Read [references/unity-rtl.md](references/unity-rtl.md) for shaping, bidirectional text, fonts and renderer integration. For extraction, translation and verification, read [references/localization.md](references/localization.md). The [Death's Door case](references/deaths-door.md) is a case study, not a general patch recipe.

Preserve existing translations and user changes. Before changing game files, close the game, record hashes and make verified backups outside the files to be modified. Build output separately, verify it, and provide a restore path. Do not distribute game files or third-party libraries or fonts with the skill. Obtain dependencies from their maintainers and check applicable licenses for the user's intended use. Never bypass access controls or anti-cheat protections.

Translate to the user's requested language, maintaining stable IDs, interpolation tokens, control prompts and markup. Do not claim completion if rows are missing, translation is unreviewed, or on-screen behavior is untested. Run `scripts/validate_translations.py` against source and translated CSVs when their schema is supported; investigate reported mismatches in context. Automated checks cannot assess translation quality or visual correctness.

Test on a representative sample before scaling: joined and non-joined Persian/Arabic letters, mixed Latin text and digits, punctuation, line wrapping, rich-text tags, button prompts, and dialogue reveals. Check dialogue, character names, item descriptions and menus independently, with keyboard and controller where available. Confirm that alignment, logical text order, shaping and bidirectional layout are each handled correctly; right alignment alone is not RTL support. Report the tested scope and limitations.
