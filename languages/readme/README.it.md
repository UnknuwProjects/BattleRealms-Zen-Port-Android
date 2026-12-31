[![English](https://flagcdn.com/w20/gb.png) English](../README.md) · [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](README.id.md) · [![Español](https://flagcdn.com/w20/es.png) Español](README.es.md) · [![Português](https://flagcdn.com/w20/pt.png) Português](README.pt.md) · [![Français](https://flagcdn.com/w20/fr.png) Français](README.fr.md) · [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](README.de.md) · [![Italiano](https://flagcdn.com/w20/it.png) Italiano](README.it.md) · [![Polski](https://flagcdn.com/w20/pl.png) Polski](README.pl.md) · [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](README.cs.md) · [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](README.fil.md) · [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](README.vi.md) · [![Русский](https://flagcdn.com/w20/ru.png) Русский](README.ru.md) · [![ไทย](https://flagcdn.com/w20/th.png) ไทย](README.th.md)

# Lingue di Battle Realms

Tutti i testi visibili del port Android, un file per lingua: [`it/strings.txt`](../it/strings.txt) contiene launcher e pannello, il testo di gioco e i sottotitoli dei dialoghi insieme. Se questa lingua suona strana nel port, è quel file da correggere. [`index.txt`](../index.txt) elenca le lingue e cosa copre ciascuna.

**[Apri il file di testo italiano](../it/strings.txt)**

Qui non ci sono risorse di gioco. Niente audio, immagini o file originali del gioco in questa cartella — solo testo tradotto. L'inglese è il predefinito e la fonte del testo di launcher e pannello. Il testo originale inglese di gioco e sottotitoli non è pubblicato qui; resta nella tua copia del gioco, quindi il pack indonesiano è il riferimento per struttura ed etichette di quell'area, da tradurre sulla tua copia.

## Copertura

![Languages](https://img.shields.io/badge/languages-13-blue)
![UI strings](https://img.shields.io/badge/UI_strings-917-green)
![Full pack](https://img.shields.io/badge/full_pack-7%2C240_strings-green)

Un set completo ha 7.240 testi: 917 di launcher e pannello, 4.206 di gioco e 2.117 righe di sottotitoli. «In questo pack» conta il testo tradotto salvato qui. «Visibile in gioco» conta tutto ciò che vede il giocatore: se un pack non ha ancora un suo testo di gioco o di sottotitoli, il port mostra il testo originale dai file di gioco del giocatore — il testo c'è, solo non è una traduzione salvata in questo pack.

| Lingua | Launcher e pannello | Testo di gioco | Sottotitoli | In questo pack | Visibile in gioco |
| --- | ---: | ---: | ---: | ---: | ---: |
| [![English](https://flagcdn.com/w20/gb.png) English](../README.md) | 917 | 4.206 · dai file di gioco | 2.117 · dai file di gioco | 917 | 7.240 |
| [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](README.id.md) | 917 | 4.206 | 2.117 | 7.240 | 7.240 |
| [![Español](https://flagcdn.com/w20/es.png) Español](README.es.md) | 917 | 4.206 · dai file di gioco | 2.117 · dai file di gioco | 917 | 7.240 |
| [![Português](https://flagcdn.com/w20/pt.png) Português](README.pt.md) | 917 | 4.206 · dai file di gioco | 2.117 | 3.034 | 7.240 |
| [![Français](https://flagcdn.com/w20/fr.png) Français](README.fr.md) | 917 | 4.206 · dai file di gioco | 2.117 · dai file di gioco | 917 | 7.240 |
| [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](README.de.md) | 917 | 4.206 · dai file di gioco | 2.117 · dai file di gioco | 917 | 7.240 |
| [![Italiano](https://flagcdn.com/w20/it.png) Italiano](README.it.md) | 917 | 4.206 · dai file di gioco | 2.117 · dai file di gioco | 917 | 7.240 |
| [![Polski](https://flagcdn.com/w20/pl.png) Polski](README.pl.md) | 917 | 4.206 · dai file di gioco | 2.117 · dai file di gioco | 917 | 7.240 |
| [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](README.cs.md) | 917 | 4.206 · dai file di gioco | 2.117 | 3.034 | 7.240 |
| [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](README.fil.md) | 917 | 4.206 · dai file di gioco | 2.117 | 3.034 | 7.240 |
| [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](README.vi.md) | 917 | 4.206 · dai file di gioco | 2.117 · dai file di gioco | 917 | 7.240 |
| [![Русский](https://flagcdn.com/w20/ru.png) Русский](README.ru.md) | 917 | 4.206 · dai file di gioco | 2.117 · dai file di gioco | 917 | 7.240 |
| [![ไทย](https://flagcdn.com/w20/th.png) ไทย](README.th.md) | 917 | 4.206 · dai file di gioco | 2.117 · dai file di gioco | 917 | 7.240 |

## Correggere una traduzione

Non serve programmare — tutto il lavoro è modificare testo in un file.

1. Apri [`it/strings.txt`](../it/strings.txt).
2. Clicca l'icona matita per modificarlo qui su GitHub.
3. Trova la riga e cambia solo il testo dopo il segno `=`:

   ```ini
   send_log_now = Invia log ora
   ```

   La parola prima di `=` (`send_log_now`) è un'etichetta che il port cerca. Non cambiarla mai e non cancellare righe.
4. Alcune righe contengono codici come `%s` o `%d`. Il port li sostituisce con un nome o un numero mentre il gioco gira, lasciali quindi come sono e traduci solo le parole intorno:

   ```ini
   cheat_s_on = Cheat: %s attivo
   ```
5. Quando hai finito, scorri in basso, scrivi una riga breve sul tuo cambiamento e scegli **Propose changes**, poi **Create pull request**. La tua modifica ci arriva per la revisione; una volta unita entra nella prossima versione e il tuo nome va nella lista dei contributori qui sotto.

È tutto. Un controllo automatico gira sulla tua pull request e indica la riga esatta se un'etichetta o un codice `%s` è cambiato per sbaglio.

## Formato del pack

Questo pack (`it/strings.txt`) inizia così:

```ini
[language]
code = it
name = Italian
ui = complete
game = fallback-stock
subtitle = fallback-stock

[ui]
send_log_now = Invia log ora
[game]
!untranslated fallback=stock-game
[subtitle]
!untranslated fallback=stock-game
```

- `[ui]` — launcher, pannello e impostazioni. L’inglese è la fonte; ogni lingua porta le stesse etichette nello stesso ordine.
- `[game:<file>]` e `[subtitle:<folder>/<file>]` — testo di gioco e sottotitoli dei dialoghi. L’etichetta porta la voce che il testo sostituisce (`e0001@1:0`); non cambiarla mai.
- Una lingua senza un suo testo di gioco o di sottotitoli lo dice chiaramente con il marcatore `!untranslated`. Il port mostra allora il testo originale dai file di gioco del giocatore. Tradurre quell’area significa sostituire il marcatore con le sezioni del pack indonesiano, tradotte sulla tua copia, e segnarla `complete` in `[language]` e `index.txt`.

Modifica solo il testo dopo ` = `. Mantieni segnaposto come `%s`, `%d` e `%1$s` come sono. Escape: `\\` per una barra rovesciata, `\n` per andare a capo, `\t`, `\r` e `\s` per uno spazio al bordo del testo. Le etichette corte restano corte — un pulsante lungo il doppio dell’inglese non sta sullo schermo di un telefono.

## Aggiungere una lingua

Copia la cartella `en/` e rinomina la copia con il codice della tua lingua (per esempio `ja/` per il giapponese). Nella copia imposta `code` e `name` nella sezione `[language]` in alto, poi traduci il testo dopo ogni `=` in `[ui]`. I marcatori `[game]` e `[subtitle]` possono restare — il port mostra il testo dai file di gioco del giocatore finché qualcuno traduce anche quell’area. Aggiungi una riga per la tua lingua in `index.txt`, poi apri una pull request, una lingua per richiesta. Una nuova lingua del launcher ha bisogno anche di una voce di menu, che aggiungiamo quando la traduzione viene unita.

[`glossary.md`](../glossary.md) elenca i termini che devono restare come sono, e [`tools/validate.py`](../tools/validate.py) è il controllo che la CI esegue su ogni pull request.

## Contributori

I traduttori sono citati qui e nelle note di versione.

- Testo di gioco e sottotitoli in indonesiano, ceco, filippino e portoghese, e testo del launcher in 13 lingue: UnknuwProjects
