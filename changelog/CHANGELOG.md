# Changelog

[Bahasa Indonesia](CHANGELOG.id.md) · [English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md) · [Français](CHANGELOG.fr.md) · [Русский](CHANGELOG.ru.md) · [Español](CHANGELOG.es.md) · [Polski](CHANGELOG.pl.md) · [Italiano](CHANGELOG.it.md) · [Tiếng Việt](CHANGELOG.vi.md) · [ไทย](CHANGELOG.th.md) · [Filipino](CHANGELOG.fil.md) · [Português](CHANGELOG.pt.md) · [Čeština](CHANGELOG.cs.md)

## 1.0.5

- Download from Steam (Experimental): the 24 September manifest from the 1.60.1 release day is now checked first, and the error message now honestly says when no compatible 1.60.1 (DX9) version was found on Steam instead of claiming a download failed.
- Fixed the multiplayer lobby freezing for several seconds after entering a room; starting-point dots also stay visible while the lobby loads.
- Menu and panel labels now wrap instead of being cut off, including the cheat sliders.
- New "Watch AI vs AI" toggle in the System panel: in Skirmish, slot 1 can be handed to the AI so you only spectate. Insane/Very Hard resource boosts stay off while spectating, for a fair match.

## 1.0.4

- Download from Steam (Experimental): added September–October manifest candidates, starting with the 28 September 1.60.1-era manifest, so owners can fetch the compatible 1.60.1 (DX9) build instead of the current 1.61 build. Each candidate is checked against the exact 1.60.1 executable size and hash before the full download starts.

## 1.0.3

- Starting Point Selection: tap dots on the map preview to choose spawn points for you, allies, AI, and multiplayer slots. Dot colours follow the chosen player colour and team, and Allies Nearby moves allies to the nearest point.
- Scroll map lists, menus, and dropdowns by dragging the text — the scrollbar thumb and arrows still work too.
- Balance 1.61 toggle in Tools > Mod: tap the row to see every unit change, use the pill to turn it on or off (restart required).
- Lobby colours show friend, joinable, almost full, and full rooms at a glance.
- Download from Steam (Experimental) now checks older manifests for the 1.60.1 (DX9) build before downloading, and Steam errors are included in bug-report logs.
- Manage Mods opens the mod menu directly, the launcher carousel has 15 screenshots, and the log is now logs/battlerealms.log.

## 1.0.2

- Download from Steam (Experimental): sign in with your own Steam account (QR or password + Steam Guard) to download your own copy, with progress, cancel/resume, and version verification. Your password is never stored or sent to our server; the remember-account option keeps only an encrypted token on your device.
- Global and friend chat: tap a message to translate it into your launcher language, and set the chat font size (Small / Normal / Large).
- Profile: pick your Clan and it syncs with your avatar and online list; changing Clan no longer replaces a custom profile photo.
- Reply bubbles now fit the chat drawer and free window without being cut off.
- Server SEA is on by default on a fresh install; if you turned it off before, it stays off.
- The update dialog now shows What's new in your language, with a Full Changelog link.

## 1.0.1

- Folder picker fixed on Android 10: storage folders are visible again, and saves/logs can be written to the game folder.

## 1.0.0

- First public release for Android 7 and newer. Bring your own Battle Realms: Zen Edition 1.60.1 (DX9) folder — no game files are included. Manual folder picker, plus detection in internal storage and Download.
- Campaign, skirmish, and multiplayer, including Very Hard and Insane AI difficulty.
- Online play on Server SEA, with LAN and Server SEA + LAN modes, friend invites into your room, and room occupancy status.
- Global chat and friend DMs: text, images, voice notes, emoji, replies, mentions, reactions, report, and block.
- Player profiles: nickname, clan avatar or custom photo, bio, presence status, online list, and live match status with elapsed time.
- Customisable touch controls and shortcuts, trackpad cursor with exact-edge scrolling, one-tap run, and HP/UI toggles.
- Launcher and in-game panel: graphics settings, render scale, colour palette, FPS meter and graph, ping, and battery indicator.
- Renderer choices (ANGLE on Vulkan, Mesa Zink, Android system GLES) and optional GPU driver downloads matched to your device.
- 13 languages, official-source intro, and direct launch into the game.
- Mod manager for importing mods and maps, offline pause from the panel/chat, and bug-report logs.
- Optional single-player cheats behind a per-session agreement; locked in multiplayer.
