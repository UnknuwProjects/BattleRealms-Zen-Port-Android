# Contributing a translation

1. Edit one language pack: `languages/<code>/strings.txt`. The
   pencil icon on GitHub is enough — change only the text after
   the `=` sign, never the label before it.
2. If you work from a local clone, run the checker before you push:

   ```sh
   python3 languages/tools/validate.py
   ```

   It verifies that every pack parses, that labels match the source
   in the same order, that placeholders such as `%s` and `%d` survive
   translation, and that untranslated areas carry their fallback
   marker. Editing on GitHub instead? The same checker runs
   automatically on your pull request.
3. Open a pull request naming the language and the area you touched,
   for example `id: fix panel wording` or `cs subtitle: Kenji lines`.

Rules that keep the port working:

- Never rename a label, and never change the `@id:flag` part of a
  game or subtitle label.
- Keep placeholders, `\n` line breaks and glossary terms intact.
- Translate meaning, not word order. Short labels stay short.
- Changing the English source text goes through an issue first, so
  every language can follow in the same release.
- By contributing you agree your translation ships in the port under
  the same licence as the rest of the project, with your name in the
  contributor list.
