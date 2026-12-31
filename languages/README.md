[![English](https://flagcdn.com/w20/gb.png) English](README.md) · [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](readme/README.id.md) · [![Español](https://flagcdn.com/w20/es.png) Español](readme/README.es.md) · [![Português](https://flagcdn.com/w20/pt.png) Português](readme/README.pt.md) · [![Français](https://flagcdn.com/w20/fr.png) Français](readme/README.fr.md) · [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](readme/README.de.md) · [![Italiano](https://flagcdn.com/w20/it.png) Italiano](readme/README.it.md) · [![Polski](https://flagcdn.com/w20/pl.png) Polski](readme/README.pl.md) · [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](readme/README.cs.md) · [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](readme/README.fil.md) · [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](readme/README.vi.md) · [![Русский](https://flagcdn.com/w20/ru.png) Русский](readme/README.ru.md) · [![ไทย](https://flagcdn.com/w20/th.png) ไทย](readme/README.th.md)

# Battle Realms languages

Every player-visible string of the Android port, one file per language: [`en/strings.txt`](en/strings.txt) holds the launcher and panel, the in-game text and the dialogue subtitles together. If this language reads awkwardly in the port, that file is the place to fix it. [`index.txt`](index.txt) lists the languages and what each one covers.

**[Open the English text file](en/strings.txt)**

Nothing here is a game asset. There is no audio, no image and no original game file in this folder — only translated text. English is the default and the source for the launcher and panel text. The original English game and subtitle text is not published here; it stays in your own copy of the game, so the Indonesian pack is the reference for the structure and labels of that area, to translate against your own copy of the game.

## Coverage

![Languages](https://img.shields.io/badge/languages-13-blue)
![UI strings](https://img.shields.io/badge/UI_strings-917-green)
![Full pack](https://img.shields.io/badge/full_pack-7%2C240_strings-green)

A complete set holds 7,240 strings: 917 launcher and panel strings, 4,206 in-game strings and 2,117 subtitle lines. “In this pack” counts the translated text stored here. “Shown in game” counts everything the player sees: where a pack has no game or subtitle text of its own yet, the port shows the original text from the player's own game files instead — the text is there, it just is not a translation stored in this pack.

| Language | Launcher & panel | Game text | Subtitles | In this pack | Shown in game |
| --- | ---: | ---: | ---: | ---: | ---: |
| [![English](https://flagcdn.com/w20/gb.png) English](README.md) | 917 | 4,206 · from game files | 2,117 · from game files | 917 | 7,240 |
| [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](readme/README.id.md) | 917 | 4,206 | 2,117 | 7,240 | 7,240 |
| [![Español](https://flagcdn.com/w20/es.png) Español](readme/README.es.md) | 917 | 4,206 · from game files | 2,117 · from game files | 917 | 7,240 |
| [![Português](https://flagcdn.com/w20/pt.png) Português](readme/README.pt.md) | 917 | 4,206 · from game files | 2,117 | 3,034 | 7,240 |
| [![Français](https://flagcdn.com/w20/fr.png) Français](readme/README.fr.md) | 917 | 4,206 · from game files | 2,117 · from game files | 917 | 7,240 |
| [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](readme/README.de.md) | 917 | 4,206 · from game files | 2,117 · from game files | 917 | 7,240 |
| [![Italiano](https://flagcdn.com/w20/it.png) Italiano](readme/README.it.md) | 917 | 4,206 · from game files | 2,117 · from game files | 917 | 7,240 |
| [![Polski](https://flagcdn.com/w20/pl.png) Polski](readme/README.pl.md) | 917 | 4,206 · from game files | 2,117 · from game files | 917 | 7,240 |
| [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](readme/README.cs.md) | 917 | 4,206 · from game files | 2,117 | 3,034 | 7,240 |
| [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](readme/README.fil.md) | 917 | 4,206 · from game files | 2,117 | 3,034 | 7,240 |
| [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](readme/README.vi.md) | 917 | 4,206 · from game files | 2,117 · from game files | 917 | 7,240 |
| [![Русский](https://flagcdn.com/w20/ru.png) Русский](readme/README.ru.md) | 917 | 4,206 · from game files | 2,117 · from game files | 917 | 7,240 |
| [![ไทย](https://flagcdn.com/w20/th.png) ไทย](readme/README.th.md) | 917 | 4,206 · from game files | 2,117 · from game files | 917 | 7,240 |

## How to fix a translation

No coding needed — the whole job is editing text in one file.

1. Open [`en/strings.txt`](en/strings.txt).
2. Click the pencil icon to edit it right here on GitHub.
3. Find the line and change only the text after the `=` sign:

   ```ini
   send_log_now = Send Log Now
   ```

   The word before `=` (`send_log_now`) is a label the port looks up. Never change it, and never delete a line.
4. Some lines contain codes like `%s` or `%d`. The port replaces them with a name or a number while the game runs, so keep them exactly as they are and only translate the words around them:

   ```ini
   cheat_s_on = Cheat: %s on
   ```
5. When you are done, scroll down, write one short line about what you changed, and choose **Propose changes**, then **Create pull request**. That sends your edit to us for review; once it is merged, it ships in the next release and your name goes in the contributor list below.

That is all. A checker runs automatically on your pull request and points at the exact line if a label or a `%s` code was changed by accident.

## The pack format

This pack (`en/strings.txt`) starts like this:

```ini
[language]
code = en
name = English
ui = complete
game = fallback-stock
subtitle = fallback-stock

[ui]
send_log_now = Send Log Now
[game]
!untranslated fallback=stock-game
[subtitle]
!untranslated fallback=stock-game
```

- `[ui]` — launcher, panel and settings. English is the source; every language carries the same labels in the same order.
- `[game:<file>]` and `[subtitle:<folder>/<file>]` — in-game text and dialogue subtitles. The label carries the entry the text replaces (`e0001@1:0`); never change it.
- A language without its own game or subtitle text says so plainly with the `!untranslated` marker. The port then shows the original text from the player’s own game files. Translating that area means replacing the marker with the sections from the Indonesian pack, translated against your own copy of the game, and marking it `complete` in `[language]` and `index.txt`.

Edit only the text after ` = `. Keep placeholders such as `%s`, `%d` and `%1$s` exactly as they are. Escapes: `\\` for a backslash, `\n` for a line break, `\t`, `\r`, and `\s` for a space at either edge of the text. Short labels should stay short — a button twice the English length will not fit on a phone screen.

## Adding a language

Copy the `en/` folder and rename the copy with your language code (for example `ja/` for Japanese). In the copy, set `code` and `name` in the `[language]` section at the top, then translate the text after each `=` in `[ui]`. The `[game]` and `[subtitle]` markers can stay as they are — the port shows the text from the player's own game files until someone translates that area too. Add one line for your language to `index.txt`, then open a pull request, one language per request. A new launcher language also needs a menu entry, which we add when the translation is merged.

[`glossary.md`](glossary.md) lists terms that must stay as they are, and [`tools/validate.py`](tools/validate.py) is the checker CI runs on every pull request.

## Contributors

Translators are credited here and in the release notes.

- Indonesian, Czech, Filipino and Portuguese game and subtitle text, and the 13-language launcher text: UnknuwProjects
