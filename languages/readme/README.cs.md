[![English](https://flagcdn.com/w20/gb.png) English](../README.md) · [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](README.id.md) · [![Español](https://flagcdn.com/w20/es.png) Español](README.es.md) · [![Português](https://flagcdn.com/w20/pt.png) Português](README.pt.md) · [![Français](https://flagcdn.com/w20/fr.png) Français](README.fr.md) · [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](README.de.md) · [![Italiano](https://flagcdn.com/w20/it.png) Italiano](README.it.md) · [![Polski](https://flagcdn.com/w20/pl.png) Polski](README.pl.md) · [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](README.cs.md) · [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](README.fil.md) · [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](README.vi.md) · [![Русский](https://flagcdn.com/w20/ru.png) Русский](README.ru.md) · [![ไทย](https://flagcdn.com/w20/th.png) ไทย](README.th.md)

# Jazyky Battle Realms

Všechny viditelné texty Android portu, jeden soubor na jazyk: [`cs/strings.txt`](../cs/strings.txt) obsahuje launcher a panel, text hry i titulky dialogů pohromadě. Pokud tento jazyk zní v portu neobratně, opravuje se právě tento soubor. [`index.txt`](../index.txt) uvádí jazyky a jejich pokrytí.

**[Otevřít český textový soubor](../cs/strings.txt)**

Nejsou tu žádné herní assety. Žádné audio, obrázky ani originální soubory hry v této složce — jen přeložený text. Angličtina je výchozí a zdrojem textu launcheru a panelu. Originální anglický text hry a titulků se tu nezveřejňuje; zůstává ve vaší kopii hry, indonéský pack je proto referencí struktury a štítků této oblasti, k překladu podle vlastní kopie.

## Pokrytí

![Languages](https://img.shields.io/badge/languages-13-blue)
![UI strings](https://img.shields.io/badge/UI_strings-917-green)
![Full pack](https://img.shields.io/badge/full_pack-7%2C240_strings-green)

Kompletní sada má 7 240 textů: 917 launcheru a panelu, 4 206 textů hry a 2 117 řádků titulků. „V tomto packu“ počítá přeložený text uložený tady. „Viditelné ve hře“ počítá vše, co hráč vidí: když pack ještě nemá vlastní text hry nebo titulků, port ukáže originální text ze souborů hry hráče — text existuje, jen to není překlad uložený v tomto packu.

| Jazyk | Launcher a panel | Text hry | Titulky | V tomto packu | Viditelné ve hře |
| --- | ---: | ---: | ---: | ---: | ---: |
| [![English](https://flagcdn.com/w20/gb.png) English](../README.md) | 917 | 4 206 · ze souborů hry | 2 117 · ze souborů hry | 917 | 7 240 |
| [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](README.id.md) | 917 | 4 206 | 2 117 | 7 240 | 7 240 |
| [![Español](https://flagcdn.com/w20/es.png) Español](README.es.md) | 917 | 4 206 · ze souborů hry | 2 117 · ze souborů hry | 917 | 7 240 |
| [![Português](https://flagcdn.com/w20/pt.png) Português](README.pt.md) | 917 | 4 206 · ze souborů hry | 2 117 | 3 034 | 7 240 |
| [![Français](https://flagcdn.com/w20/fr.png) Français](README.fr.md) | 917 | 4 206 · ze souborů hry | 2 117 · ze souborů hry | 917 | 7 240 |
| [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](README.de.md) | 917 | 4 206 · ze souborů hry | 2 117 · ze souborů hry | 917 | 7 240 |
| [![Italiano](https://flagcdn.com/w20/it.png) Italiano](README.it.md) | 917 | 4 206 · ze souborů hry | 2 117 · ze souborů hry | 917 | 7 240 |
| [![Polski](https://flagcdn.com/w20/pl.png) Polski](README.pl.md) | 917 | 4 206 · ze souborů hry | 2 117 · ze souborů hry | 917 | 7 240 |
| [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](README.cs.md) | 917 | 4 206 · ze souborů hry | 2 117 | 3 034 | 7 240 |
| [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](README.fil.md) | 917 | 4 206 · ze souborů hry | 2 117 | 3 034 | 7 240 |
| [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](README.vi.md) | 917 | 4 206 · ze souborů hry | 2 117 · ze souborů hry | 917 | 7 240 |
| [![Русский](https://flagcdn.com/w20/ru.png) Русский](README.ru.md) | 917 | 4 206 · ze souborů hry | 2 117 · ze souborů hry | 917 | 7 240 |
| [![ไทย](https://flagcdn.com/w20/th.png) ไทย](README.th.md) | 917 | 4 206 · ze souborů hry | 2 117 · ze souborů hry | 917 | 7 240 |

## Jak opravit překlad

Bez programování — celá práce je úprava textu v jednom souboru.

1. Otevřete [`cs/strings.txt`](../cs/strings.txt).
2. Klikněte na ikonu tužky a upravujte přímo tady na GitHubu.
3. Najděte řádek a změňte jen text za znaménkem `=`:

   ```ini
   send_log_now = Odeslat log nyní
   ```

   Slovo před `=` (`send_log_now`) je štítek, který port hledá. Nikdy ho neměňte a žádný řádek nemažte.
4. Některé řádky obsahují kódy jako `%s` nebo `%d`. Port je během hry nahrazuje jménem nebo číslem, nechte je tedy přesně tak a překládejte jen slova kolem:

   ```ini
   cheat_s_on = Cheat: %s zap.
   ```
5. Až skončíte, sjeďte dolů, napište jeden krátký řádek o změně a zvolte **Propose changes**, pak **Create pull request**. Vaše úprava k nám přijde ke kontrole; po sloučení jde do dalšího vydání a vaše jméno na seznam přispěvatelů níže.

To je vše. Automatická kontrola běží na vašem pull requestu a ukáže přesný řádek, pokud se štítek nebo kód `%s` omylem změnil.

## Formát packu

Tento pack (`cs/strings.txt`) začíná takto:

```ini
[language]
code = cs
name = Czech
ui = complete
game = fallback-stock
subtitle = complete

[ui]
send_log_now = Odeslat log nyní
[game]
!untranslated fallback=stock-game
[subtitle:Dragon_Dialogue/Arah]
e0000@210:0 = Tak se naše cesty znovu kříží.
```

- `[ui]` — launcher, panel a nastavení. Angličtina je zdroj; každý jazyk nese stejné štítky ve stejném pořadí.
- `[game:<file>]` a `[subtitle:<folder>/<file>]` — text hry a titulky dialogů. Štítek nese záznam, který text nahrazuje (`e0001@1:0`); nikdy ho neměňte.
- Jazyk bez vlastního textu hry nebo titulků to říká jasně značkou `!untranslated`. Port pak ukáže originální text ze souborů hry hráče. Přeložit tuto oblast znamená nahradit značku sekcemi z indonéského packu, přeloženými podle vlastní kopie, a označit ji `complete` v `[language]` a `index.txt`.

Upravujte jen text za ` = `. Placeholdery jako `%s`, `%d` a `%1$s` nechte přesně tak. Escape: `\\` zpětné lomítko, `\n` nový řádek, `\t`, `\r` a `\s` mezera na okraji textu. Krátké štítky zůstávají krátké — tlačítko dvakrát delší než anglické se na obrazovku telefonu nevejde.

## Přidání jazyka

Zkopírujte složku `en/` a kopii přejmenujte kódem svého jazyka (například `ja/` pro japonštinu). V kopii nastavte `code` a `name` v sekci `[language]` nahoře a přeložte text za každým `=` v `[ui]`. Značky `[game]` a `[subtitle]` mohou zůstat — port ukáže text ze souborů hry hráče, dokud někdo nepřeloží i tuto oblast. Přidejte řádek svého jazyka do `index.txt` a otevřete pull request, jeden jazyk na žádost. Nový jazyk launcheru potřebuje i položku menu, přidáme ji při sloučení překladu.

[`glossary.md`](../glossary.md) uvádí termíny, které musí zůstat, a [`tools/validate.py`](../tools/validate.py) je kontrola, kterou CI spouští na každém pull requestu.

## Přispěvatelé

Překladatelé jsou uvedeni tady a v poznámkách k vydání.

- Text hry a titulky indonésky, česky, filipínsky a portugalsky a text launcheru ve 13 jazycích: UnknuwProjects
