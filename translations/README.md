# Battle Realms translations

All player-visible text for the Android port lives here, in plain XML
that anyone can edit: the launcher and panel, the in-game text, and the
dialogue subtitles. If your language reads awkwardly in the port, this
is the place to fix it.

Nothing here is a game asset. There is no audio, no image and no
original game file in this folder — only translated text. The English
game text itself is not included; it stays in your own copy of the
game. Indonesian is the reference translation for the game and
subtitle text.

## Layout

- `ui/` — launcher, panel and settings strings, 13 languages.
  `values/` is the English source, `values-id/`, `values-de/` and so
  on hold the translations. Every file has the same keys in the same
  order.
- `game/id/` — in-game text (menus, tooltips, messages, goals),
  Indonesian. Other languages use the text that ships with the game,
  so a new language here means translating from the Indonesian files
  against your own game copy.
- `subtitle/` — dialogue subtitles for Indonesian, Czech, Filipino
  and Portuguese, the languages the stock game has no subtitle text
  for. The other launcher languages already ship in the game.
- `glossary.md` — terms that must stay as they are.
- `tools/validate.py` — the checker CI runs on every pull request.

## Editing a string

Each line is one string:

```xml
<string name="send_log_now">Send log now</string>
```

Translate the text between the tags. Keep the `name` unchanged, keep
placeholders such as `%s`, `%d` and `%1$s` exactly as they are, and
write `\n` where a line break belongs. In `game/` and `subtitle/`
files also keep the `id` and `flag` attributes — they tell the port
which line of the game your text replaces.

Short labels should stay short. A button that grows to twice the
English length will not fit on a phone screen.

## Adding a language

Copy the closest existing folder, rename it with the language code
(`values-xx` for the UI, `xx` for game and subtitle text), translate,
and open a pull request. One language per pull request keeps review
simple. New UI languages also need a launcher entry, which we add
when the translation is merged.

## Contributors

Translators are credited here and in the release notes.

- Indonesian, Czech, Filipino and Portuguese game and subtitle text,
  and the 13-language launcher text: UnknuwProjects
