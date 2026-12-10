# Case study: Death's Door

In one Windows Mono build, a localization TextAsset named `DD_Loc_Round2.xlsx - Export` was stored in `sharedassets16.assets`. Its French column was used for Persian translations, so French was selected in the game. This was a version-specific choice, not a requirement for other games.

The prototype used a managed helper with TextMesh Pro and RTLTMPro to shape and reorder Persian text, plus a font source embedded in `sharedassets0.assets`. Game assembly and assets were version-specific. The user observed dialogue, controller prompts, a character name and upgrade descriptions after targeted fixes; the entire game and every input, visual effect and translation have not been verified.

Observed issues included reversed sprite tags for controller prompts, reversed visual line order in dialogue, reveal starting at the end, a dialogue name font being reset, and item descriptions bypassing the Persian text path. The prototype addressed these separately. This is an example of investigation and incremental testing, not a universal patch or proof that the same implementation will work in other versions.

The repository includes illustrative gameplay screenshots supplied for this case study. They depict Death's Door, whose game artwork and related rights belong to their respective owners; they are not part of the skill's implementation. Do not bundle or publish the game's asset files, assembly, translations extracted from the game, third-party RTLTMPro source, or font files as part of this example. Obtain tools and fonts separately from their maintainers.
