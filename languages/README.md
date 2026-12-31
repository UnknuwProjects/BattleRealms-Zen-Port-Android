[![English](https://flagcdn.com/w20/gb.png) English](en/) · [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](id/) · [![Español](https://flagcdn.com/w20/es.png) Español](es/) · [![Português](https://flagcdn.com/w20/pt.png) Português](pt/) · [![Français](https://flagcdn.com/w20/fr.png) Français](fr/) · [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](de/) · [![Italiano](https://flagcdn.com/w20/it.png) Italiano](it/) · [![Polski](https://flagcdn.com/w20/pl.png) Polski](pl/) · [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](cs/) · [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](fil/) · [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](vi/) · [![Русский](https://flagcdn.com/w20/ru.png) Русский](ru/) · [![ไทย](https://flagcdn.com/w20/th.png) ไทย](th/)

# Battle Realms languages

Every player-visible string of the Android port, one file per
language: `languages/<code>/strings.txt` holds the launcher and
panel, the in-game text and the dialogue subtitles together. If your
language reads awkwardly in the port, that file is the place to fix
it. `index.txt` lists the languages and what each one covers.

Nothing here is a game asset. There is no audio, no image and no
original game file in this folder — only translated text. English is
the default and the source for the launcher and panel text. The
original English game and subtitle text is not published here; it
stays in your own copy of the game, so the Indonesian pack is the
reference for the structure and labels of that area, to translate
against your own game copy.

## Coverage

![Languages](https://img.shields.io/badge/languages-13-blue)
![UI strings](https://img.shields.io/badge/UI_strings-917-green)
![Full pack](https://img.shields.io/badge/full_pack-7%2C240_strings-green)

A complete pack holds 7,240 strings: 917 launcher and panel
strings, 4,206 in-game strings and 2,117 subtitle lines. Where a
pack has no game or subtitle text of its own yet, the port shows
the text from the player's own game copy instead.

| Language | Launcher & panel | Game text | Subtitles | In this pack |
| --- | ---: | ---: | ---: | ---: |
| [![English](https://flagcdn.com/w20/gb.png) English](en/) | 917 · 100% | game copy | game copy | 917 · 13% |
| [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](id/) | 917 · 100% | 4,206 · 100% | 2,117 · 100% | 7,240 · 100% |
| [![Español](https://flagcdn.com/w20/es.png) Español](es/) | 917 · 100% | game copy | game copy | 917 · 13% |
| [![Português](https://flagcdn.com/w20/pt.png) Português](pt/) | 917 · 100% | game copy | 2,117 · 100% | 3,034 · 42% |
| [![Français](https://flagcdn.com/w20/fr.png) Français](fr/) | 917 · 100% | game copy | game copy | 917 · 13% |
| [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](de/) | 917 · 100% | game copy | game copy | 917 · 13% |
| [![Italiano](https://flagcdn.com/w20/it.png) Italiano](it/) | 917 · 100% | game copy | game copy | 917 · 13% |
| [![Polski](https://flagcdn.com/w20/pl.png) Polski](pl/) | 917 · 100% | game copy | game copy | 917 · 13% |
| [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](cs/) | 917 · 100% | game copy | 2,117 · 100% | 3,034 · 42% |
| [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](fil/) | 917 · 100% | game copy | 2,117 · 100% | 3,034 · 42% |
| [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](vi/) | 917 · 100% | game copy | game copy | 917 · 13% |
| [![Русский](https://flagcdn.com/w20/ru.png) Русский](ru/) | 917 · 100% | game copy | game copy | 917 · 13% |
| [![ไทย](https://flagcdn.com/w20/th.png) ไทย](th/) | 917 · 100% | game copy | game copy | 917 · 13% |

## How to fix a translation

No coding needed — the whole job is editing text in one file.

1. Open your language folder above (for example `id/` for
   Indonesian) and open `strings.txt`.
2. Click the pencil icon to edit it right here on GitHub.
3. Find the line and change only the text after the `=` sign:

   ```ini
   send_log_now = Kirim Log Sekarang
   ```

   The word before `=` (`send_log_now`) is a label the port looks
   up. Never change it, and never delete a line.
4. Some lines contain codes like `%s` or `%d`. The port replaces
   them with a name or a number while the game runs, so keep them
   exactly as they are and only translate the words around them:

   ```ini
   welcome_player = Welcome, %s
   ```
5. When you are done, scroll down, write one short line about what
   you changed, and choose **Propose changes**, then **Create pull
   request**. That sends your edit to us for review; once it is
   merged, it ships in the next release and your name goes in the
   contributor list below.

That is all. A checker runs automatically on your pull request and
points at the exact line if a label or a `%s` code was changed by
accident.

## The pack format

The default English pack (`en/strings.txt`) looks like this:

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

A pack with its own game and subtitle text replaces those markers
with labelled sections, as in the Indonesian pack:

```ini
[game:front_end]
e0001@1:0 = Permainan Baru

[subtitle:Kenji_Dialogue/Kenji]
e0000@400:0 = Aku Kenji dari klan Serpent
```

- `[ui]` — launcher, panel and settings. English (`en/strings.txt`)
  is the source; every language carries the same labels in the same
  order.
- `[game:<file>]` and `[subtitle:<folder>/<file>]` — in-game text
  and dialogue subtitles. The label carries the entry the text
  replaces (`e0001@1:0`); never change it.
- A language without its own game or subtitle text says so plainly:

  ```ini
  [game]
  !untranslated fallback=stock-game
  ```

  The port then shows the text that ships with the player's game
  copy. Translating that area means replacing the marker with the
  sections from the Indonesian pack, translated against your own
  game copy, and marking it `complete` in `[language]` and `index.txt`.

Edit only the text after ` = `. Keep placeholders such as `%s`, `%d`
and `%1$s` exactly as they are. Escapes: `\\` for a backslash, `\n`
for a line break, `\t`, `\r`, and `\s` for a space at either edge of
the text. Short labels should stay short — a button twice the
English length will not fit on a phone screen.

## Adding a language

1. Copy the `en/` folder and rename the copy with your language
   code (for example `ja/` for Japanese).
2. In the copy, set `code` and `name` in the `[language]` section
   at the top, then translate the text after each `=` in `[ui]`.
   The `[game]` and `[subtitle]` markers can stay as they are —
   the port shows the text from the player's own game copy until
   someone translates that area too.
3. Add one line for your language to `index.txt`, copying the
   shape of the other lines.
4. Open a pull request, one language per request. A new launcher
   language also needs a menu entry, which we add when the
   translation is merged.

`glossary.md` lists terms that must stay as they are, and
`tools/validate.py` is the checker CI runs on every pull request.

## Contributors

Translators are credited here and in the release notes.

- Indonesian, Czech, Filipino and Portuguese game and subtitle text,
  and the 13-language launcher text: UnknuwProjects
