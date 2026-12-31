# Contributing a translation

1. Fork the repository and edit the XML files for one language.
2. Run the checker before you push:

   ```sh
   python3 translations/tools/validate.py
   ```

   It verifies that every file parses, that keys match the English
   source in the same order, and that placeholders such as `%s` and
   `%d` survive translation.
3. Open a pull request naming the language and the area you touched,
   for example `id: fix panel wording` or `subtitle cs: Kenji lines`.

Rules that keep the port working:

- Never rename a `name`, `id` or `flag` attribute.
- Keep placeholders, `\n` line breaks and glossary terms intact.
- Translate meaning, not word order. Short labels stay short.
- Changing the English source text goes through an issue first, so
  every language can follow in the same release.
- By contributing you agree your translation ships in the port under
  the same licence as the rest of the project, with your name in the
  contributor list.
