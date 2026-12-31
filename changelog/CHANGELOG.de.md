# Changelog

[Bahasa Indonesia](CHANGELOG.id.md) · [English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md) · [Français](CHANGELOG.fr.md) · [Русский](CHANGELOG.ru.md) · [Español](CHANGELOG.es.md) · [Polski](CHANGELOG.pl.md) · [Italiano](CHANGELOG.it.md) · [Tiếng Việt](CHANGELOG.vi.md) · [ไทย](CHANGELOG.th.md) · [Filipino](CHANGELOG.fil.md) · [Português](CHANGELOG.pt.md) · [Čeština](CHANGELOG.cs.md)

## 1.0.9

- „Bug melden“ enthält jetzt ein Bildschirmfoto des Spiels im Log, damit Anzeigeprobleme leichter zu sehen und zu beheben sind. Das Bild reist nur mit dem Log und wird nie in deiner Galerie gespeichert.
- Falsche Absturzberichte behoben: Normales Beenden, Neustarten oder Öffnen und Schließen des Launchers zählt nicht mehr als Absturz. Automatisches Senden des Logs passiert jetzt nur nach einem echten Absturz.

## 1.0.8

- Neuer Zufalls-Spawn im System-Panel: Startpunkte werden versteckt und die Positionen beim Spielstart gemischt. Verbündete bleiben nahe beieinander, im Mehrspieler steuert der Rauminhaber und Gäste folgen automatisch.
- Startpositionen im Mehrspieler bleiben jetzt für alle synchron, auch für Spieler, die einem Raum manuell beitreten. Spawnpunkte, Spielerfarben und Teams stimmen auf allen Geräten überein, mit Sync-Anzeige in der Lobby.
- Raumsuche repariert: Räume auf Server SEA werden wieder zuverlässig gefunden, und Freundschaftsanfragen zeigen eine rote Markierung an der Chat-Blase, bis du annimmst oder ablehnst.
- Bug melden kann das Log jetzt mit einer kurzen Notiz direkt an den Entwickler senden. Automatisches Senden nach einem Absturz ist optional und standardmäßig aus; das Teilen der Logdatei speichert weiterhin eine Zip mit aktuellem und vorherigem Log in Download.

## 1.0.7

- Neuer Anpassungs-Editor in Tools: Reichweite, Schaden, HP, Tempo und Kosten für 140 Einheiten und Gebäude bis 10x einstellen, mit Original- und Ergebniswerten, Suche, Clan-Filtern und benannten Profilen. Nur Einzelspieler.
- Multiplayer nutzt immer Standardwerte. Wer mit aktiver Anpassung in den Multiplayer geht, startet einmal neu, mit klarer Erklärung; das Profil ist nach Schließen und erneutem Öffnen wieder aktiv.
- Schnelleres Laden: Jede Stat-Variante hat ihren eigenen Cache, Wechsel zwischen Standard, Balance und Anpassung baut nichts mehr neu.
- Freundesliste repariert: Scrollen springt nicht mehr nach oben, und ein Freund mit neuem Profilfoto erscheint nicht mehr doppelt.
- Doppel-Tipp zur Einheitenauswahl ist bei hoher Bevölkerung sicherer, und alle Bildschirme folgen jetzt der Launcher-Ausrichtung.

## 1.0.6

- „KI gegen KI ansehen“ ist fertig. So geht es: „KI gegen KI ansehen“ im System-Panel vor dem Gefecht einschalten, für Slot 1 wie bei den anderen Slots eine KI wählen und das Spiel starten. Der Nebel öffnet sich automatisch und du schaust nur zu; Kamera, Karte und Stats funktionieren weiter. Boni für Insane und Very Hard bleiben aus, damit das Spiel fair ist.
- Neue Stats-KI-Karte: Auf das Stats-Symbol tippen, um Reis, Wasser, Einheiten und Gebäude live plus alle 14 Spielstatistiken für jede KI zu sehen. Besiegte KIs sind durchgestrichen, die gewählte KI hebt sich ab, und das Pausenmenü ist in der Karte. Das Spiel läuft weiter, solange sie offen ist.
- Meldungen gibt es jetzt für jede KI, mit KI-Name und Slotfarbe. Die namenlose Standardzeile ist versteckt.
- Quadratische Zuschauerkarte wie im Original: ziehen, Größe ändern, verstecken und antippen, um die Kamera zu bewegen. Das untere HUD bleibt beim Zuschauen versteckt; die FPS-Anzeige bleibt.
- Mixed-Kamera repariert: Mit zwei Fingern zoomen für flachen Zoom, nach oben wischen für 3D-Neigung, nach unten wischen für normal. Kameramodi sind jetzt 3D, Normal und Mixed.
- Texte in Panel und Launcher in allen 13 Sprachen aufgeräumt. Server SEA zeigt jetzt, wie viele Spieler verbunden sind.

## 1.0.5

- Download von Steam behoben: Das richtige September-Manifest wird jetzt zuerst geprüft, und die Fehlermeldung sagt nun ehrlich, wenn auf Steam keine kompatible Version gefunden wurde, statt einen fehlgeschlagenen Download zu behaupten.
- Das mehrsekündige Einfrieren der Multiplayer-Lobby nach dem Betreten eines Raums wurde behoben; die Startpunkte bleiben während des Ladens sichtbar.
- Menü- und Panel-Beschriftungen werden jetzt umgebrochen statt abgeschnitten, auch die Cheat-Regler.
- Neuer Schalter „KI gegen KI ansehen“ im System-Panel: Im Skirmish kann Slot 1 der KI übergeben werden, du schaust nur zu. Die Ressourcen-Boni von Insane/Very Hard bleiben beim Zuschauen aus, für ein faires Spiel.

## 1.0.4

- Download von Steam (Experimental): Manifest-Kandidaten aus September–Oktober hinzugefügt, damit Besitzer den kompatiblen Build laden können. Jeder Kandidat wird vor dem vollständigen Download gegen die exakte Größe und den Hash der Exe geprüft.

## 1.0.3

- Starting Point Selection: Tippe auf die Punkte in der Kartenvorschau, um Spawnpunkte für dich, Verbündete, KI und Mehrspieler-Slots zu wählen. Die Punktfarben folgen der gewählten Spielerfarbe und dem Team, und Verbündete in der Nähe setzt Verbündete auf den nächsten Punkt.
- Scrolle Kartenlisten, Menüs und Dropdowns durch Ziehen des Texts — Scrollbalken und Pfeile funktionieren weiterhin.
- Balance-Schalter unter Tools > Mod: Tippe auf die Zeile für alle Einheitenänderungen, mit der Pille ein- oder ausschalten (Neustart nötig).
- Lobbyfarben zeigen Räume mit Freunden, beitretbare, fast volle und volle Räume auf einen Blick.
- Download von Steam (Experimental) prüft jetzt vor dem Download ältere Manifeste auf den kompatiblen Build, und Steam-Fehler stehen im Bug-Report-Log.
- Mods verwalten öffnet das Mod-Menü direkt, das Launcher-Karussell hat 15 Screenshots, und das Log heißt jetzt logs/battlerealms.log.

## 1.0.2

- Download von Steam (Experimental): Melde dich mit deinem eigenen Steam-Konto an (QR oder Passwort + Steam Guard), um deine eigene Kopie herunterzuladen, mit Fortschritt, Abbrechen/Fortsetzen und Versionsprüfung. Dein Passwort wird nie gespeichert oder an unseren Server gesendet; die Option zum Merken des Kontos speichert nur ein verschlüsseltes Token auf deinem Gerät.
- Globaler und Freunde-Chat: Tippe auf eine Nachricht, um sie in deine Launcher-Sprache zu übersetzen, und stelle die Chat-Schriftgröße ein (Klein / Normal / Groß).
- Profil: Wähle deinen Clan, er wird mit Avatar und Online-Liste synchronisiert; ein Clanwechsel ersetzt kein eigenes Profilfoto mehr.
- Antwort-Blasen passen jetzt in die Chat-Schublade und das freie Fenster, ohne abgeschnitten zu werden.
- Server SEA ist bei einer Neuinstallation standardmäßig an; wenn du ihn vorher ausgeschaltet hast, bleibt er aus.
- Der Update-Dialog zeigt jetzt „Neuigkeiten“ in deiner Sprache, mit Link zum vollständigen Changelog.

## 1.0.1

- Ordnerauswahl unter Android 10 behoben: Speicherordner sind wieder sichtbar, und Spielstände/Logs können in den Spielordner geschrieben werden.

## 1.0.0

- Erste öffentliche Version für Android 7 und neuer. Bringe deinen eigenen Ordner von Battle Realms: Zen Edition mit — es sind keine Spieldateien enthalten. Manuelle Ordnerauswahl plus Erkennung im internen Speicher und in Download.
- Kampagne, Scharmützel und Mehrspieler, einschließlich der KI-Schwierigkeiten Very Hard und Insane.
- Online-Spiel auf Server SEA, mit LAN- und Server-SEA-+-LAN-Modi, Freundes-Einladungen in deinen Raum und Raumbelegungsstatus.
- Globaler Chat und Freunde-DMs: Text, Bilder, Sprachnachrichten, Emoji, Antworten, Erwähnungen, Reaktionen, Melden und Blockieren.
- Spielerprofile: Nickname, Clan-Avatar oder eigenes Foto, Bio, Anwesenheitsstatus, Online-Liste und Live-Matchstatus mit Spielzeit.
- Anpassbare Touch-Steuerung und Shortcuts, Trackpad-Cursor mit Scrollen genau am Bildschirmrand, Laufen mit einem Tippen und HP/UI-Schalter.
- Launcher und In-Game-Panel: Grafikeinstellungen, Render-Skalierung, Farbpalette, FPS-Anzeige und -Graph, Ping und Akkuanzeige.
- Renderer-Auswahl (ANGLE auf Vulkan, Mesa Zink, Android-System-GLES) und optionale GPU-Treiber-Downloads passend zu deinem Gerät.
- 13 Sprachen, Intro zur offiziellen Quelle und direkter Start ins Spiel.
- Mod-Manager zum Importieren von Mods und Karten, Offline-Pause über Panel/Chat und Logs für Fehlerberichte.
- Optionale Einzelspieler-Cheats hinter einer Zustimmung pro Sitzung; im Mehrspieler gesperrt.
