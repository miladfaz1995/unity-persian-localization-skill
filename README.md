# Unity Persian and Arabic Localization Skill

An agent skill for investigating and adapting Unity game localization for Persian and Arabic. It covers text extraction and translation validation, fonts, shaping, bidirectional layout, safe backups and in-game checks. It is a workflow and set of supporting tools, not an automatic universal patch. [راهنمای فارسی](README.fa.md)

## Use

Install or copy this folder as a skill using your agent's skill installation instructions, then ask the agent to localize a Unity project or game for which you have the required access. `SKILL.md` is the entry point. Compatibility and installation steps depend on the agent.

The skill does not include game asset files, fonts or third-party libraries. Obtain any dependencies from their maintainers and check their licenses. Approaches differ by Unity version, game renderer, scripting backend and platform. The included Death's Door case study describes one prototype; selected screens have been tested, but the full game has not been verified.

## Example screenshots

These user-provided images show selected screens from the Death's Door case study, including Persian item descriptions, dialogue and controller prompts. They do not demonstrate compatibility with other games. Game artwork and related rights belong to their respective owners.

![Persian upgrade description](screenshots/upgrades.png)

![Persian dialogue](screenshots/dialogue.png)

![Persian settings and controller prompts](screenshots/settings-controller.png)

## CSV validator

Python 3 is required. Given a source table and translated table with matching IDs:

```sh
python scripts/validate_translations.py original.csv translated.csv --source-column English --target-column Persian
```

Use `--id-column` if the identifier column is not named `ID`. The validator flags missing, duplicate and unexpected IDs, empty translations for nonempty source rows, and differences in common markup and button tokens. Review reports manually; it does not verify translation quality, RTL rendering or every game's markup syntax.

## Scope

Keep backups before changing game files and respect the game's version and user modifications. The skill does not promise support for every game, renderer or anti-cheat environment. No license for this repository has been selected yet.
