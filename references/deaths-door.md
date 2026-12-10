# Case study: Death's Door

In one Windows Mono build, a localization TextAsset named `DD_Loc_Round2.xlsx - Export` was stored in `sharedassets16.assets`. Its French column was used for Persian translations, so French was selected in the game. This was a version-specific choice, not a requirement for other games.

The prototype used a managed helper with TextMesh Pro and RTLTMPro to shape and reorder Persian text, plus a font source embedded in `sharedassets0.assets`. Game assembly and assets were version-specific. The complete text table was built and installed with backups; complete in-game visual verification was not established. Test the renderer and integration rather than treating this as proof of correctness in other games or versions.

Do not bundle or publish the game's assets, assembly, translations extracted from the game, third-party RTLTMPro source, or font files as part of this example. Obtain tools and fonts separately from their maintainers.
