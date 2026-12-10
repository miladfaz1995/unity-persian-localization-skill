# Localization workflow

1. Inventory the user's files and format without modifying them. Identify localization tables, languages, IDs, placeholders, markup, line endings, encoding and source/target columns. Find all active text sources, not just the first asset that resembles a table.
2. Export a lossless, editable representation. For CSV keep IDs and Unicode text intact; use a CSV parser because cells may contain commas, quotes and newlines. Retain originals and provenance. Some games store text in asset bundles or elsewhere and require format-specific handling.
3. Establish a glossary and translate with context. Preserve IDs and formatting tags, including engine commands, interpolation tokens and button prompts. Avoid applying RTL display transformations to the source CSV unless a documented renderer-specific pipeline requires it.
4. Run the bundled validator when applicable. It supports two CSV files with `ID` and configurable text-column names. It reports duplicates, missing/extra IDs, empty translations and differences in common game tags. Its tag detector is deliberately limited and may report ordinary square-bracketed text; inspect results rather than altering markup blindly.
5. Import into a separately built asset. Verify every intended text and unaffected language column, file hashes and game version compatibility. Back up original files and document restoration. Do not overwrite an unknown mod or version.
6. Test the game itself, including font glyphs, RTL order, line breaking, menus and dialogue reveal. The final report should distinguish exported, translated, installed and visually verified work.

Example validator usage:

```sh
python scripts/validate_translations.py original.csv translated.csv --source-column English --target-column Persian
```
