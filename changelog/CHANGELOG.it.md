# Changelog

[Bahasa Indonesia](CHANGELOG.id.md) · [English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md) · [Français](CHANGELOG.fr.md) · [Русский](CHANGELOG.ru.md) · [Español](CHANGELOG.es.md) · [Polski](CHANGELOG.pl.md) · [Italiano](CHANGELOG.it.md) · [Tiếng Việt](CHANGELOG.vi.md) · [ไทย](CHANGELOG.th.md) · [Filipino](CHANGELOG.fil.md) · [Português](CHANGELOG.pt.md) · [Čeština](CHANGELOG.cs.md)

## 1.0.9

- «Segnala un bug» ora include uno screenshot della schermata di gioco nel registro, così i problemi visivi sono più facili da vedere e correggere. L'immagine viaggia solo con il registro e non viene mai salvata nella galleria.
- Rapporti di crash falsi corretti: uscire normalmente, riavviare o aprire e chiudere il launcher non conta più come crash. L'invio automatico del registro avviene ora solo dopo un vero crash.

## 1.0.8

- Nuovo Spawn casuale nel pannello Sistema: i punti di partenza sono nascosti e le posizioni mescolate all'inizio della partita. Gli alleati restano vicini e in multiplayer controlla il proprietario della stanza mentre gli ospiti seguono automaticamente.
- Le posizioni di partenza in multiplayer restano ora sincronizzate per tutti, inclusi i giocatori che entrano in una stanza manualmente. Punti di spawn, colori dei giocatori e squadre coincidono su tutti i dispositivi, con indicatore di sincronizzazione nella lobby.
- Ricerca stanze riparata: le stanze su Server SEA si trovano di nuovo in modo affidabile e le richieste di amicizia mostrano un badge rosso sulla bolla chat finché non accetti o rifiuti.
- Segnala bug può ora inviare il log direttamente allo sviluppatore con una breve nota. L'invio automatico dopo un crash è facoltativo e disattivato di default, e la condivisione del file di log salva ancora uno zip con log attuale e precedente in Download.

## 1.0.7

- Nuovo editor di Regolazione in Strumenti: portata, danni, HP, velocità e costo di 140 unità ed edifici, fino a 10x, con valori originali e risultanti, ricerca, filtri clan e profili con nome. Solo giocatore singolo.
- Il multigiocatore usa sempre le statistiche predefinite. Entrare in multigiocatore con la Regolazione attiva riavvia una volta con una spiegazione chiara; il profilo torna attivo dopo aver chiuso e riaperto l'app.
- Caricamento più veloce: ogni variante di statistiche ha la sua cache, passare tra predefinite, Balance e Regolazione non ricostruisce più tutto.
- Lista amici corretta: lo scorrimento non salta più in alto e un amico che ha cambiato foto profilo non appare più due volte.
- La selezione unità con doppio tocco è più sicura con popolazione alta e tutte le schermate seguono ora l'orientamento del launcher.

## 1.0.6

- «Guarda IA contro IA» è completo. Come funziona: attiva «Guarda IA contro IA» nel pannello Sistema prima della schermaglia, scegli un'IA per lo slot 1 come per gli altri, poi inizia la partita. La nebbia si apre automaticamente e guardi soltanto; telecamera, mappa e Stats continuano a funzionare. I bonus Insane e Very Hard restano disattivati, per una partita equa.
- Nuova scheda Stats IA: tocca l'icona Stats per vedere in diretta riso, acqua, unità ed edifici, più tutte le 14 statistiche della partita per ogni IA. Le IA sconfitte sono barrate, l'IA selezionata risalta e il menu di pausa è dentro la scheda. La partita continua mentre è aperta.
- Le notifiche ora coprono tutte le IA, con nome dell'IA e colore dello slot. La riga standard senza nome è nascosta.
- Mappa spettatore quadrata come quella originale: trascinala, ridimensionala, nascondila e toccala per spostare la telecamera. L'HUD inferiore resta nascosto mentre guardi; il contatore FPS resta.
- Telecamera Mixed riparata: pizzica per lo zoom piatto, scorri due dita in su per inclinare in 3D, in giù per tornare normale. I modi telecamera ora sono 3D, Normal e Mixed.
- Testi di pannello e launcher riordinati in tutte le 13 lingue. Server SEA ora mostra quanti giocatori sono connessi.

## 1.0.5

- Download da Steam corretto: il manifest corretto di settembre ora viene controllato per primo, e il messaggio di errore dice onestamente quando su Steam non è stata trovata una versione compatibile invece di affermare che un download è fallito.
- Corretto il congelamento della lobby multigiocatore per diversi secondi dopo l'ingresso in una stanza; i punti di partenza restano visibili durante il caricamento.
- Le etichette di menu e pannelli ora vanno a capo invece di essere tagliate, inclusi i cursori dei trucchi.
- Nuovo interruttore «Guarda IA contro IA» nel pannello Sistema: in Schermaglia, lo slot 1 può essere affidato all'IA e tu guardi soltanto. I bonus di risorse Insane/Very Hard restano spenti mentre guardi, per una partita equa.

## 1.0.4

- Download from Steam (Experimental): aggiunti manifest candidati di settembre–ottobre, così i proprietari possono scaricare la build compatibile. Ogni candidato viene verificato con dimensione e hash esatti dell'exe prima del download completo.

## 1.0.3

- Starting Point Selection: tocca i punti nell'anteprima della mappa per scegliere i punti di spawn per te, alleati, IA e slot multigiocatore. I colori seguono colore e squadra scelti, e Alleati vicini mette gli alleati sul punto più vicino.
- Scorri elenchi mappe, menu e tendine trascinando il testo: barra di scorrimento e frecce funzionano ancora.
- Interruttore Balance in Strumenti > Mod: tocca la riga per vedere tutte le modifiche alle unità, la pillola attiva/disattiva (riavvio richiesto).
- I colori della lobby mostrano stanze di amici, accessibili, quasi piene e piene a colpo d'occhio.
- Download from Steam (Experimental) ora controlla i vecchi manifest per la build compatibile prima del download, e gli errori Steam sono nel log di segnalazione.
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

- Prima versione pubblica per Android 7 e successivi. Porta la tua cartella Battle Realms: Zen Edition — nessun file di gioco è incluso. Selettore manuale della cartella, più rilevamento in memoria interna e Download.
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
