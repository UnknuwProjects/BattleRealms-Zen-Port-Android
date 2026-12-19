# Changelog

[Bahasa Indonesia](CHANGELOG.id.md) · [English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md) · [Français](CHANGELOG.fr.md) · [Русский](CHANGELOG.ru.md) · [Español](CHANGELOG.es.md) · [Polski](CHANGELOG.pl.md) · [Italiano](CHANGELOG.it.md) · [Tiếng Việt](CHANGELOG.vi.md) · [ไทย](CHANGELOG.th.md) · [Filipino](CHANGELOG.fil.md) · [Português](CHANGELOG.pt.md) · [Čeština](CHANGELOG.cs.md)

## 1.0.5

- Download von Steam (Experimentell): Das Manifest vom 24. September, dem Erscheinungstag von 1.60.1, wird jetzt zuerst geprüft, und die Fehlermeldung sagt nun ehrlich, wenn auf Steam keine kompatible 1.60.1-Version (DX9) gefunden wurde, statt einen fehlgeschlagenen Download zu behaupten.
- Das mehrsekündige Einfrieren der Multiplayer-Lobby nach dem Betreten eines Raums wurde behoben; die Startpunkte bleiben während des Ladens sichtbar.
- Menü- und Panel-Beschriftungen werden jetzt umgebrochen statt abgeschnitten, auch die Cheat-Regler.
- Neuer Schalter „KI gegen KI ansehen“ im System-Panel: Im Skirmish kann Slot 1 der KI übergeben werden, du schaust nur zu. Die Ressourcen-Boni von Insane/Very Hard bleiben beim Zuschauen aus, für ein faires Spiel.

## 1.0.4

- Download von Steam (Experimental): Manifest-Kandidaten aus September–Oktober hinzugefügt, beginnend mit dem Manifest vom 28. September aus der 1.60.1-Ära, damit Besitzer den kompatiblen 1.60.1-(DX9)-Build statt des aktuellen 1.61-Builds laden können. Jeder Kandidat wird vor dem vollständigen Download gegen die exakte Größe und den Hash der 1.60.1-Exe geprüft.

## 1.0.3

- Starting Point Selection: Tippe auf die Punkte in der Kartenvorschau, um Spawnpunkte für dich, Verbündete, KI und Mehrspieler-Slots zu wählen. Die Punktfarben folgen der gewählten Spielerfarbe und dem Team, und Verbündete in der Nähe setzt Verbündete auf den nächsten Punkt.
- Scrolle Kartenlisten, Menüs und Dropdowns durch Ziehen des Texts — Scrollbalken und Pfeile funktionieren weiterhin.
- Balance-1.61-Schalter unter Tools > Mod: Tippe auf die Zeile für alle Einheitenänderungen, mit der Pille ein- oder ausschalten (Neustart nötig).
- Lobbyfarben zeigen Räume mit Freunden, beitretbare, fast volle und volle Räume auf einen Blick.
- Download von Steam (Experimental) prüft jetzt vor dem Download ältere Manifeste auf den 1.60.1-(DX9)-Build, und Steam-Fehler stehen im Bug-Report-Log.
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

- Erste öffentliche Version für Android 7 und neuer. Bringe deinen eigenen Ordner von Battle Realms: Zen Edition 1.60.1 (DX9) mit — es sind keine Spieldateien enthalten. Manuelle Ordnerauswahl plus Erkennung im internen Speicher und in Download.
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
