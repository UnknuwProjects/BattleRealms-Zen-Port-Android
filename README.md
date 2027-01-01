[![English](https://flagcdn.com/w20/gb.png) English](README.md) · [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](docs/readme/README.id.md) · [![Español](https://flagcdn.com/w20/es.png) Español](docs/readme/README.es.md) · [![Português](https://flagcdn.com/w20/pt.png) Português](docs/readme/README.pt.md) · [![Français](https://flagcdn.com/w20/fr.png) Français](docs/readme/README.fr.md) · [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](docs/readme/README.de.md) · [![Italiano](https://flagcdn.com/w20/it.png) Italiano](docs/readme/README.it.md) · [![Polski](https://flagcdn.com/w20/pl.png) Polski](docs/readme/README.pl.md) · [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](docs/readme/README.cs.md) · [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](docs/readme/README.fil.md) · [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](docs/readme/README.vi.md) · [![Русский](https://flagcdn.com/w20/ru.png) Русский](docs/readme/README.ru.md) · [![ไทย](https://flagcdn.com/w20/th.png) ไทย](docs/readme/README.th.md) · [![日本語](https://flagcdn.com/w20/jp.png) 日本語](languages/readme/README.ja.md) · [![한국어](https://flagcdn.com/w20/kr.png) 한국어](languages/readme/README.ko.md) · [![中文](https://flagcdn.com/w20/cn.png) 中文](languages/readme/README.zh.md) · [![العربية](https://flagcdn.com/w20/sa.png) العربية](languages/readme/README.ar.md) · [![हिन्दी](https://flagcdn.com/w20/in.png) हिन्दी](languages/readme/README.hi.md) · [![Türkçe](https://flagcdn.com/w20/tr.png) Türkçe](languages/readme/README.tr.md) · [![Українська](https://flagcdn.com/w20/ua.png) Українська](languages/readme/README.uk.md)

# Battle Realms: Zen Edition — Android Port

An unofficial native **Android (arm64)** port of **Battle Realms: Zen
Edition**.

Download the latest APK from the [Releases](../../releases) page.

See the [Changelog](changelog/CHANGELOG.md) for what changed in each version.

> [!NOTE]
> This repository and its releases do **not** include any game files.
> You must provide your own legally acquired copy of
> **Battle Realms: Zen Edition**.

Battle Realms is the work of Ed Del Castillo and Liquid Entertainment. The best way to thank them is owning the original on Steam, or donating to their Help Fund Battle Realms GoFundMe.

[![Buy on Steam](https://img.shields.io/badge/Buy%20on%20Steam-171A21?style=for-the-badge&logo=steam&logoColor=white)](https://store.steampowered.com/app/1025600/Battle_Realms_Zen_Edition/) [![Support on GoFundMe](https://img.shields.io/badge/Support%20on%20GoFundMe-00B964?style=for-the-badge&logo=gofundme&logoColor=white)](https://www.gofundme.com/f/help-fund-battle-realms)

## Features

- **Full game**: campaign, skirmish up to 8 players, and Online PvP
- **Online multiplayer on Server SEA**: play with others without the same Wi-Fi
- **Global chat and friends**: messages, images, voice notes, reactions,
  mentions, private chat, invite-to-room, tap-to-translate, and
  adjustable chat font size
- **Player profiles**: clan icons or your own photo, bio, and online status
- **Custom GPU drivers** matched to your phone, downloaded in-app
- **Touch controls made for RTS**: tap to select, tap once to walk, tap
  twice to run, double-tap a unit to select all of its kind on screen
- **Target mode** for abilities and building placement: aim first,
  confirm when ready
- **Custom shortcut buttons** with function labels and a free layout editor
- **In-game panel**: graphics, controls, cheats, and system options;
  opening it pauses offline games
- **20 languages**, including full Indonesian game text and story subtitles
- **Full-screen display** that follows your phone or tablet shape
- **Mouse and keyboard support**, mod import, in-app update check, and a
  built-in bug report menu

## Requirements

- **Architecture**: `arm64-v8a` (64-bit ARM)
- **OS**: Android 7.0 or newer
- **Game files**: your own copy of Battle Realms: Zen Edition

## Installation

1. Download and install the latest APK from [Releases](../../releases).
2. Copy your Battle Realms: Zen Edition game folder to
   your phone, or sign in with your own Steam account in the app and
   download your copy there.
3. Open the app, tap **Game Folder**, and select that folder.
4. Tap **Play**.

Your saves and settings stay in the game folder, so reinstalling the APK
does not lose progress.

## 📱 Performance

**📱 Redmi Note 12 Pro 5G**

![MediaTek Dimensity 1080](https://img.shields.io/badge/Dimensity-1080-ED1C24?style=flat-square&logo=mediatek&logoColor=white) ![Mali-G68 MC4](https://img.shields.io/badge/Mali--G68-MC4-0091BD?style=flat-square&logo=arm&logoColor=white) ![2400×1080 · 100% · Vulkan](https://img.shields.io/badge/2400%C3%971080-100%25_Vulkan-AC162C?style=flat-square&logo=vulkan&logoColor=white) ![51–200 FPS](https://img.shields.io/badge/FPS-51%E2%80%93200-brightgreen?style=flat-square) ![avg 110](https://img.shields.io/badge/avg-110-brightgreen?style=flat-square&logo=speedtest&logoColor=white) ![Smooth](https://img.shields.io/badge/%E2%9A%A1_Smooth-brightgreen?style=flat-square) ![Tested — playable](https://img.shields.io/badge/%E2%9C%85_Tested-playable-brightgreen?style=flat-square)

FPS colours: 🟩 60+ Smooth · 🟨 30–59 Playable · 🟥 <30 Heavy

FPS from device log (236 samples; range trimmed of loading spikes).

[Help us fill the device performance list](../../issues/new?template=upload-device-log.yml) — upload your log, we read everything from your phone model to its FPS and add it to the tested-device list.

## Translations

All of the port's text lives in [languages](languages/) — one file per
language covering the launcher, panel, in-game text and subtitles.
Fix a translation or add a new language with a pull request;
translators are credited in the [language guide](languages/README.md) and
the release notes.

## Credits

- Recompilation base: [eendor](https://github.com/eendor) — [Ko-fi](https://ko-fi.com/X0E22BZ8QV)
- Optional GPU drivers are downloaded in-app from their open-source
  projects: Turnip builds by [K11MCH1](https://github.com/K11MCH1/AdrenoToolsDrivers)
  (Adreno 6xx/7xx), [StevenMXZ](https://github.com/StevenMXZ/freedreno_turnip-CI)
  (Adreno 8xx) and [MrPurple666](https://github.com/MrPurple666/purple-turnip)
  (unified), [MaliSX2](https://github.com/bmdhacks/malisx2) by bmdhacks for
  Mali, loaded with [libadrenotools](https://github.com/bylaws/libadrenotools)
  by bylaws. The port runs on the phone's own driver without them.

## Support

This port is free for everyone. Voluntary support helps cover paid tools and future development — thank you.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-FF5E5B?style=for-the-badge&logo=kofi&logoColor=white)](https://ko-fi.com/unknuwprojects) [![Saweria](https://img.shields.io/badge/Saweria-FFAA00?style=for-the-badge)](https://saweria.co/Unknuw) [![Sociabuzz](https://img.shields.io/badge/Sociabuzz-6C5CE7?style=for-the-badge)](https://sociabuzz.com/unknuw/tribe) [![Trakteer](https://img.shields.io/badge/Trakteer-E5484D?style=for-the-badge)](https://trakteer.id/UnknuwProjects)

<details>
<summary>QRIS (Indonesia) — scan to support</summary>

<p align="center">
  <img src="assets/qris.jpg" alt="QRIS Unknuw Projects" width="320">
</p>

</details>

## Disclaimer

No copyrighted game code, assets, or proprietary files are distributed
here. **Battle Realms** and its assets and trademarks belong to their
respective owners. This unofficial fan port is not affiliated with or
endorsed by them.
