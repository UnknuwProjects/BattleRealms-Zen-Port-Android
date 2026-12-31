# Changelog

[Bahasa Indonesia](CHANGELOG.id.md) · [English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md) · [Français](CHANGELOG.fr.md) · [Русский](CHANGELOG.ru.md) · [Español](CHANGELOG.es.md) · [Polski](CHANGELOG.pl.md) · [Italiano](CHANGELOG.it.md) · [Tiếng Việt](CHANGELOG.vi.md) · [ไทย](CHANGELOG.th.md) · [Filipino](CHANGELOG.fil.md) · [Português](CHANGELOG.pt.md) · [Čeština](CHANGELOG.cs.md)

## 1.0.9

- Report Bug now includes a screenshot of the game screen in the log, so visual problems are easier to see and fix. The picture only travels with the log and is never saved to your gallery.
- Fixed false crash reports: closing the game normally, restarting, or opening and closing the launcher no longer counts as a crash. Automatic log sending now only happens after a real force close.

## 1.0.8

- New Random Spawn in the System panel: starting dots are hidden and positions are shuffled when the match begins. Allies stay near each other, and in multiplayer the room owner controls it while guests follow automatically.
- Multiplayer starting positions now stay in sync for everyone, including players who join a room manually. Spawn points, player colours, and teams match on every device, with a sync indicator in the lobby.
- Room discovery fixed: rooms on Server SEA are found reliably again, and friend requests now show a red badge on the chat bubble until you accept or decline.
- Report Bug can now send your log straight to the developer with a short note. Automatic sending after a crash is optional and off by default, and sharing the log file still saves one zip with the current and previous log in Download.

## 1.0.7

- New Adjustment editor in Tools: tune range, damage, HP, speed, and cost for 140 units and buildings, up to 10x, with the original and resulting values shown, search, clan filters, and named profiles. Single player only.
- Multiplayer always uses default stats. Entering multiplayer with Adjustment active restarts once with a clear explanation; your profile is active again after you close and reopen the app.
- Faster loading: each stat variant keeps its own cache, so switching between default, Balance, and Adjustment no longer rebuilds everything.
- Friend list fixes: scrolling no longer jumps back up, and a friend who changed their profile photo no longer appears twice.
- Double-tap unit selection is safer at high population, and every screen now follows the launcher orientation.

## 1.0.6

- Watch AI vs AI is complete. How it works: turn on "Watch AI vs AI" in the System panel before Skirmish, pick an AI for slot 1 like the other slots, then start the match. The fog opens automatically and you just watch; the camera, map, and Stats still work. Insane and Very Hard bonuses stay off, so the match is fair.
- New Stats AI card: tap the Stats icon to see live rice, water, units, and buildings plus all 14 match stats for every AI. Defeated AIs are crossed out, the selected AI stands out, and the pause menu is inside the card. The match keeps running while it is open.
- Notifications now cover every AI, with the AI name and slot colour. The plain stock line is hidden, so nothing shows without a name.
- Square spectator map like the stock one: drag it, resize it, hide it, and tap it to move the camera. The bottom HUD stays hidden while watching; the FPS meter stays.
- Mixed camera fixed: pinch for flat zoom, swipe up with two fingers to tilt into 3D, swipe down to return to normal. Camera modes are now 3D, Normal, and Mixed.
- Panel and launcher wording tidied up in all 13 languages. Server SEA now shows how many players are connected.

## 1.0.5

- Download from Steam fixed: the correct September manifest is now checked first, and the error message now honestly says when no compatible version was found on Steam instead of claiming a download failed.
- Fixed the multiplayer lobby freezing for several seconds after entering a room; starting-point dots also stay visible while the lobby loads.
- Menu and panel labels now wrap instead of being cut off, including the cheat sliders.
- New "Watch AI vs AI" toggle in the System panel: in Skirmish, slot 1 can be handed to the AI so you only spectate. Insane/Very Hard resource boosts stay off while spectating, for a fair match.

## 1.0.4

- Download from Steam (Experimental): added September–October manifest candidates so owners can fetch the compatible build. Each candidate is checked against the exact executable size and hash before the full download starts.

## 1.0.3

- Starting Point Selection: tap dots on the map preview to choose spawn points for you, allies, AI, and multiplayer slots. Dot colours follow the chosen player colour and team, and Allies Nearby moves allies to the nearest point.
- Scroll map lists, menus, and dropdowns by dragging the text — the scrollbar thumb and arrows still work too.
- Balance toggle in Tools > Mod: tap the row to see every unit change, use the pill to turn it on or off (restart required).
- Lobby colours show friend, joinable, almost full, and full rooms at a glance.
- Download from Steam (Experimental) now checks older manifests for the compatible build before downloading, and Steam errors are included in bug-report logs.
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

- First public release for Android 7 and newer. Bring your own Battle Realms: Zen Edition folder — no game files are included. Manual folder picker, plus detection in internal storage and Download.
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
