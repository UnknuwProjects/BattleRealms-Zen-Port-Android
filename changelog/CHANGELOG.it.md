# Changelog

[Bahasa Indonesia](CHANGELOG.id.md) · [English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md) · [Français](CHANGELOG.fr.md) · [Русский](CHANGELOG.ru.md) · [Español](CHANGELOG.es.md) · [Polski](CHANGELOG.pl.md) · [Italiano](CHANGELOG.it.md) · [Tiếng Việt](CHANGELOG.vi.md) · [ไทย](CHANGELOG.th.md) · [Filipino](CHANGELOG.fil.md) · [Português](CHANGELOG.pt.md) · [Čeština](CHANGELOG.cs.md)

## 1.0.5

- Download da Steam (Sperimentale): il manifest del 24 settembre, giorno di uscita della 1.60.1, ora viene controllato per primo, e il messaggio di errore dice onestamente quando su Steam non è stata trovata una versione 1.60.1 (DX9) compatibile invece di affermare che un download è fallito.
- Corretto il congelamento della lobby multigiocatore per diversi secondi dopo l'ingresso in una stanza; i punti di partenza restano visibili durante il caricamento.
- Le etichette di menu e pannelli ora vanno a capo invece di essere tagliate, inclusi i cursori dei trucchi.
- Nuovo interruttore «Guarda IA contro IA» nel pannello Sistema: in Schermaglia, lo slot 1 può essere affidato all'IA e tu guardi soltanto. I bonus di risorse Insane/Very Hard restano spenti mentre guardi, per una partita equa.

## 1.0.4

- Download from Steam (Experimental): aggiunti manifest candidati di settembre–ottobre, a partire da quello del 28 settembre dell'era 1.60.1, così i proprietari possono scaricare la build compatibile 1.60.1 (DX9) invece dell'attuale 1.61. Ogni candidato viene verificato con dimensione e hash esatti dell'exe 1.60.1 prima del download completo.

## 1.0.3

- Starting Point Selection: tocca i punti nell'anteprima della mappa per scegliere i punti di spawn per te, alleati, IA e slot multigiocatore. I colori seguono colore e squadra scelti, e Alleati vicini mette gli alleati sul punto più vicino.
- Scorri elenchi mappe, menu e tendine trascinando il testo: barra di scorrimento e frecce funzionano ancora.
- Interruttore Balance 1.61 in Strumenti > Mod: tocca la riga per vedere tutte le modifiche alle unità, la pillola attiva/disattiva (riavvio richiesto).
- I colori della lobby mostrano stanze di amici, accessibili, quasi piene e piene a colpo d'occhio.
- Download from Steam (Experimental) ora controlla i vecchi manifest per la build 1.60.1 (DX9) prima del download, e gli errori Steam sono nel log di segnalazione.
- Gestisci mod apre direttamente il menu mod, il carosello ha 15 screenshot e il log è ora logs/battlerealms.log.

## 1.0.2

- Download da Steam (Experimental): accedi con il tuo account Steam (QR o password + Steam Guard) per scaricare la tua copia, con avanzamento, annulla/riprendi e verifica della versione. La password non viene mai salvata né inviata al nostro server; ricordare l'account conserva solo un token cifrato sul dispositivo.
- Chat globale e con gli amici: tocca un messaggio per tradurlo nella lingua del launcher e imposta la dimensione del font della chat (Piccola / Normale / Grande).
- Profilo: scegli il tuo Clan e si sincronizza con avatar e lista online; cambiare Clan non sostituisce più una foto profilo personalizzata.
- Le bolle di risposta ora stanno nel cassetto chat e nella finestra libera senza essere tagliate.
- Server SEA è attivo per impostazione predefinita su una nuova installazione; se lo avevi disattivato, resta disattivato.
- La finestra di aggiornamento ora mostra le novità nella tua lingua, con link al changelog completo.

## 1.0.1

- Selettore cartella corretto su Android 10: le cartelle di archiviazione sono di nuovo visibili e salvataggi/log possono essere scritti nella cartella del gioco.

## 1.0.0

- Prima versione pubblica per Android 7 e successivi. Porta la tua cartella Battle Realms: Zen Edition 1.60.1 (DX9) — nessun file di gioco è incluso. Selettore manuale della cartella, più rilevamento in memoria interna e Download.
- Campagna, schermaglia e multigiocatore, incluse le difficoltà IA Very Hard e Insane.
- Gioco online su Server SEA, con modalità LAN e Server SEA + LAN, inviti agli amici nella tua stanza e stato di occupazione delle stanze.
- Chat globale e DM con gli amici: testo, immagini, note vocali, emoji, risposte, menzioni, reazioni, segnalazione e blocco.
- Profili giocatore: nickname, avatar del clan o foto personalizzata, bio, stato di presenza, lista online e stato partita in diretta con tempo trascorso.
- Controlli touch e scorciatoie personalizzabili, cursore trackpad con scorrimento esattamente al bordo dello schermo, corsa con un tocco e pulsanti HP/UI.
- Launcher e pannello in gioco: impostazioni grafiche, scala di rendering, palette colori, contatore e grafico FPS, ping e indicatore batteria.
- Scelta del renderer (ANGLE su Vulkan, Mesa Zink, GLES di sistema Android) e download opzionali di driver GPU adatti al dispositivo.
- 13 lingue, intro sulla fonte ufficiale e avvio diretto nel gioco.
- Gestore mod per importare mod e mappe, pausa offline da pannello/chat e log per segnalazioni di bug.
- Cheat opzionali per giocatore singolo dietro accordo per sessione; bloccati in multigiocatore.
