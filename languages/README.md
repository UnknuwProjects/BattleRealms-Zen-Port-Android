# Battle Realms languages

Every player-visible string of the Android port, one file per
language: `languages/<code>/strings.txt` holds the launcher and
panel, the in-game text and the dialogue subtitles together. If your
language reads awkwardly in the port, that file is the place to fix
it. `index.txt` lists the languages and what each one covers.

Nothing here is a game asset. There is no audio, no image and no
original game file in this folder — only translated text. The
English game text itself is not included; it stays in your own copy
of the game. Indonesian is the reference translation for the game
and subtitle text.

## The pack format

```ini
[meta]
code = id
name = Indonesian
ui = complete
game = complete
subtitle = complete

[ui]
send_log_now = Kirim Log Sekarang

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
  game copy, and marking it `complete` in `[meta]` and `index.txt`.

Edit only the text after ` = `. Keep placeholders such as `%s`, `%d`
and `%1$s` exactly as they are. Escapes: `\\` for a backslash, `\n`
for a line break, `\t`, `\r`, and `\s` for a space at either edge of
the text. Short labels should stay short — a button twice the
English length will not fit on a phone screen.

## Adding a language

Copy the closest existing folder, rename it with the language code,
translate, add a line to `index.txt`, and open a pull request. One
language per pull request keeps review simple. A new launcher
language also needs a menu entry, which we add when the translation
is merged.

`glossary.md` lists terms that must stay as they are, and
`tools/validate.py` is the checker CI runs on every pull request.

## Contributors

Translators are credited here and in the release notes.

- Indonesian, Czech, Filipino and Portuguese game and subtitle text,
  and the 13-language launcher text: UnknuwProjects
