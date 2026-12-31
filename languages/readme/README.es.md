[![English](https://flagcdn.com/w20/gb.png) English](../README.md) · [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](README.id.md) · [![Español](https://flagcdn.com/w20/es.png) Español](README.es.md) · [![Português](https://flagcdn.com/w20/pt.png) Português](README.pt.md) · [![Français](https://flagcdn.com/w20/fr.png) Français](README.fr.md) · [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](README.de.md) · [![Italiano](https://flagcdn.com/w20/it.png) Italiano](README.it.md) · [![Polski](https://flagcdn.com/w20/pl.png) Polski](README.pl.md) · [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](README.cs.md) · [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](README.fil.md) · [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](README.vi.md) · [![Русский](https://flagcdn.com/w20/ru.png) Русский](README.ru.md) · [![ไทย](https://flagcdn.com/w20/th.png) ไทย](README.th.md)

# Idiomas de Battle Realms

Todos los textos visibles del port de Android, un archivo por idioma: [`es/strings.txt`](../es/strings.txt) contiene el launcher y el panel, el texto del juego y los subtítulos de los diálogos. Si este idioma suena raro en el port, ese archivo es el que hay que corregir. [`index.txt`](../index.txt) enumera los idiomas y lo que cubre cada uno.

**[Abrir el archivo de texto en español](../es/strings.txt)**

Aquí no hay recursos del juego. No hay audio, ni imágenes, ni archivos originales del juego en esta carpeta: solo texto traducido. El inglés es el idioma por defecto y la fuente del texto del launcher y el panel. El texto original en inglés del juego y los subtítulos no se publica aquí; queda en tu propia copia del juego, así que el pack indonesio es la referencia de estructura y etiquetas de esa zona, para traducir contra tu propia copia.

## Cobertura

![Languages](https://img.shields.io/badge/languages-13-blue)
![UI strings](https://img.shields.io/badge/UI_strings-917-green)
![Full pack](https://img.shields.io/badge/full_pack-7%2C240_strings-green)

Un conjunto completo tiene 7.240 textos: 917 del launcher y el panel, 4.206 del juego y 2.117 líneas de subtítulos. «En este pack» cuenta el texto traducido guardado aquí. «Visible en el juego» cuenta todo lo que ve el jugador: si un pack aún no tiene texto propio del juego o de subtítulos, el port muestra el texto original de los archivos del juego del propio jugador; el texto está, solo que no es una traducción guardada en este pack.

| Idioma | Launcher y panel | Texto del juego | Subtítulos | En este pack | Visible en el juego |
| --- | ---: | ---: | ---: | ---: | ---: |
| [![English](https://flagcdn.com/w20/gb.png) English](../README.md) | 917 | 4.206 · desde los archivos del juego | 2.117 · desde los archivos del juego | 917 | 7.240 |
| [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](README.id.md) | 917 | 4.206 | 2.117 | 7.240 | 7.240 |
| [![Español](https://flagcdn.com/w20/es.png) Español](README.es.md) | 917 | 4.206 · desde los archivos del juego | 2.117 · desde los archivos del juego | 917 | 7.240 |
| [![Português](https://flagcdn.com/w20/pt.png) Português](README.pt.md) | 917 | 4.206 · desde los archivos del juego | 2.117 | 3.034 | 7.240 |
| [![Français](https://flagcdn.com/w20/fr.png) Français](README.fr.md) | 917 | 4.206 · desde los archivos del juego | 2.117 · desde los archivos del juego | 917 | 7.240 |
| [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](README.de.md) | 917 | 4.206 · desde los archivos del juego | 2.117 · desde los archivos del juego | 917 | 7.240 |
| [![Italiano](https://flagcdn.com/w20/it.png) Italiano](README.it.md) | 917 | 4.206 · desde los archivos del juego | 2.117 · desde los archivos del juego | 917 | 7.240 |
| [![Polski](https://flagcdn.com/w20/pl.png) Polski](README.pl.md) | 917 | 4.206 · desde los archivos del juego | 2.117 · desde los archivos del juego | 917 | 7.240 |
| [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](README.cs.md) | 917 | 4.206 · desde los archivos del juego | 2.117 | 3.034 | 7.240 |
| [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](README.fil.md) | 917 | 4.206 · desde los archivos del juego | 2.117 | 3.034 | 7.240 |
| [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](README.vi.md) | 917 | 4.206 · desde los archivos del juego | 2.117 · desde los archivos del juego | 917 | 7.240 |
| [![Русский](https://flagcdn.com/w20/ru.png) Русский](README.ru.md) | 917 | 4.206 · desde los archivos del juego | 2.117 · desde los archivos del juego | 917 | 7.240 |
| [![ไทย](https://flagcdn.com/w20/th.png) ไทย](README.th.md) | 917 | 4.206 · desde los archivos del juego | 2.117 · desde los archivos del juego | 917 | 7.240 |

## Cómo corregir una traducción

No hace falta programar: todo el trabajo es editar texto en un archivo.

1. Abre [`es/strings.txt`](../es/strings.txt).
2. Haz clic en el icono del lápiz para editarlo aquí mismo en GitHub.
3. Busca la línea y cambia solo el texto después del signo `=`:

   ```ini
   send_log_now = Enviar registro ahora
   ```

   La palabra antes de `=` (`send_log_now`) es una etiqueta que busca el port. No la cambies ni borres ninguna línea.
4. Algunas líneas contienen códigos como `%s` o `%d`. El port los sustituye por un nombre o un número mientras el juego funciona, así que déjalos tal cual y traduce solo las palabras de alrededor:

   ```ini
   cheat_s_on = Truco: %s activado
   ```
5. Cuando termines, baja hasta el final, escribe una línea breve sobre tu cambio y elige **Propose changes** y luego **Create pull request**. Tu edición nos llega para revisarla; al fusionarse entra en la siguiente versión y tu nombre va a la lista de contribuidores de abajo.

Eso es todo. Un comprobador automático se ejecuta en tu pull request y señala la línea exacta si una etiqueta o un código `%s` cambió por accidente.

## Formato del pack

Este pack (`es/strings.txt`) empieza así:

```ini
[language]
code = es
name = Spanish
ui = complete
game = fallback-stock
subtitle = fallback-stock

[ui]
send_log_now = Enviar registro ahora
[game]
!untranslated fallback=stock-game
[subtitle]
!untranslated fallback=stock-game
```

- `[ui]`: launcher, panel y ajustes. El inglés es la fuente; cada idioma lleva las mismas etiquetas en el mismo orden.
- `[game:<file>]` y `[subtitle:<folder>/<file>]`: texto del juego y subtítulos de diálogos. La etiqueta lleva la entrada que sustituye el texto (`e0001@1:0`); no la cambies.
- Un idioma sin texto propio del juego o de subtítulos lo dice claramente con el marcador `!untranslated`. El port muestra entonces el texto original de los archivos del juego del jugador. Traducir esa zona es sustituir el marcador por las secciones del pack indonesio, traducidas contra tu propia copia, y marcarla `complete` en `[language]` e `index.txt`.

Edita solo el texto después de ` = `. Mantén los marcadores como `%s`, `%d` y `%1$s` tal cual. Escapes: `\\` para una barra invertida, `\n` para un salto de línea, `\t`, `\r` y `\s` para un espacio en el borde del texto. Las etiquetas cortas deben seguir cortas: un botón con el doble de longitud que el inglés no cabe en la pantalla del móvil.

## Añadir un idioma

Copia la carpeta `en/` y renombra la copia con el código de tu idioma (por ejemplo `ja/` para japonés). En la copia, pon `code` y `name` en la sección `[language]` de arriba y traduce el texto después de cada `=` en `[ui]`. Los marcadores `[game]` y `[subtitle]` pueden quedarse: el port muestra el texto de los archivos del juego del jugador hasta que alguien traduzca también esa zona. Añade una línea para tu idioma en `index.txt` y abre un pull request, un idioma por solicitud. Un idioma nuevo del launcher también necesita una entrada de menú, que añadimos al fusionar la traducción.

[`glossary.md`](../glossary.md) enumera los términos que deben quedarse como están, y [`tools/validate.py`](../tools/validate.py) es el comprobador que CI ejecuta en cada pull request.

## Contribuidores

Los traductores reciben crédito aquí y en las notas de la versión.

- Texto del juego y subtítulos en indonesio, checo, filipino y portugués, y texto del launcher en 13 idiomas: UnknuwProjects
