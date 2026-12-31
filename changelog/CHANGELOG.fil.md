# Changelog

[Bahasa Indonesia](CHANGELOG.id.md) · [English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md) · [Français](CHANGELOG.fr.md) · [Русский](CHANGELOG.ru.md) · [Español](CHANGELOG.es.md) · [Polski](CHANGELOG.pl.md) · [Italiano](CHANGELOG.it.md) · [Tiếng Việt](CHANGELOG.vi.md) · [ไทย](CHANGELOG.th.md) · [Filipino](CHANGELOG.fil.md) · [Português](CHANGELOG.pt.md) · [Čeština](CHANGELOG.cs.md)

## 1.0.9

- May kasama na ngayong screenshot ng screen ng laro ang "I-report ang Bug" sa log, kaya mas madaling makita at ayusin ang mga problema sa display. Ang larawan ay sumasama lang sa log at hindi kailanman nase-save sa gallery mo.
- Naayos ang mga maling crash report: ang normal na pag-exit, pag-restart, o pagbukas at pagsara ng launcher ay hindi na binibilang na crash. Ang awtomatikong pagpapadala ng log ay nangyayari na lang pagkatapos ng totoong force close.

## 1.0.8

- Bagong Random Spawn sa System panel: nakatago ang mga starting dot at hinahalo ang mga posisyon pag nagsimula ang match. Magkakalapit ang mga kakampi, at sa multiplayer ang may-ari ng room ang kumokontrol habang awtomatikong sumusunod ang mga bisita.
- Naka-sync na ngayon ang mga starting position sa multiplayer para sa lahat, pati mga manlalarong manual na sumali sa room. Tugma ang spawn points, kulay ng manlalaro, at team sa lahat ng device, may sync indicator sa lobby.
- Naayos ang paghahanap ng room: maaasahan nang mahanap ulit ang mga room sa Server SEA, at may pulang badge ang friend request sa chat bubble hanggang tanggapin o tanggihan mo.
- Maaari nang ipadala ng Report Bug ang log mo diretso sa developer na may maikling note. Opsiyonal ang awtomatikong pagpapadala pagkatapos ng crash at naka-off bilang default, at ang pag-share ng log file ay nagse-save pa rin ng isang zip na may kasalukuyan at nakaraang log sa Download.

## 1.0.7

- Bagong Adjustment editor sa Tools: range, damage, HP, bilis, at gastos ng 140 unit at gusali, hanggang 10x, kasama ang orihinal at resultang halaga, search, clan filter, at named profile. Single player lang.
- Laging default stats ang multiplayer. Ang pagpasok sa multiplayer habang aktibo ang Adjustment ay magre-restart nang isang beses na may malinaw na paliwanag; aktibo ulit ang profile mo pagkatapos isara at buksang muli ang app.
- Mas mabilis mag-load: bawat stat variant ay may sariling cache, kaya ang paglipat sa default, Balance, at Adjustment ay hindi na muling bumubuo ng lahat.
- Naayos ang friend list: hindi na tumatalon pataas ang scroll, at ang kaibigang nagpalit ng profile photo ay hindi na lumalabas nang dalawang beses.
- Mas ligtas ang double-tap unit selection sa mataas na populasyon, at lahat ng screen ay sumusunod na ngayon sa orientation ng launcher.

## 1.0.6

- Kumpleto na ang “Panoorin ang AI vs AI”. Ganito ito gumagana: i-on ang “Panoorin ang AI vs AI” sa System panel bago ang Skirmish, pumili ng AI para sa slot 1 tulad ng ibang slot, tapos simulan ang laban. Kusang bubukas ang fog at manonood ka na lang; gumagana pa rin ang camera, mapa, at Stats. Naka-off ang bonus ng Insane at Very Hard para patas ang laban.
- Bagong Stats AI card: i-tap ang Stats icon para makita nang live ang bigas, tubig, unit, at gusali, pati ang lahat ng 14 na stats ng laban para sa bawat AI. Naka-strikethrough ang talong AI, mas kitang-kita ang napiling AI, at nasa loob ng card ang pause menu. Tuloy ang laban habang bukas ito.
- Sakop na ng notifications ang lahat ng AI, kasama ang pangalan ng AI at kulay ng slot. Nakatago ang plain na stock line na walang pangalan.
- Parisukat na spectator map tulad ng stock: i-drag, baguhin ang laki, itago, at i-tap para ilipat ang camera. Nakatago ang ibabang HUD habang nanonood; nananatili ang FPS meter.
- Naayos ang Mixed camera: i-pinch para sa flat zoom, i-swipe pataas ang dalawang daliri para tumagilid sa 3D, pababa para bumalik sa normal. Ang camera modes ngayon ay 3D, Normal, at Mixed.
- Inayos ang mga salita sa panel at launcher sa lahat ng 13 wika. Ipinapakita na ng Server SEA kung ilang manlalaro ang konektado.

## 1.0.5

- Naayos ang Download mula sa Steam: ang tamang manifest noong Setyembre ang una nang sinusuri, at tapat nang sinasabi ng error message kapag walang katugmang bersyon na nakita sa Steam sa halip na sabihing nabigo ang download.
- Naayos ang pag-freeze ng multiplayer lobby nang ilang segundo pagkatapos pumasok sa room; nananatiling nakikita ang mga starting point habang naglo-load.
- Nagwa-wrap na ang mga label ng menu at panel sa halip na maputol, kasama ang mga cheat slider.
- Bagong toggle na “Panoorin ang AI laban sa AI” sa System panel: sa Skirmish, maaaring ibigay ang slot 1 sa AI at manonood ka lang. Naka-off ang resource boost ng Insane/Very Hard habang nanonood, para patas ang laban.

## 1.0.4

- Download from Steam (Experimental): nagdagdag ng September–October manifest candidates para makuha ng owners ang compatible na build. Sinusuri ang bawat candidate laban sa eksaktong laki at hash ng exe bago magsimula ang buong download.

## 1.0.3

- Starting Point Selection: i-tap ang mga tuldok sa preview ng mapa para pumili ng spawn points para sa iyo, kakampi, AI, at multiplayer slots. Sumusunod ang kulay ng tuldok sa piniling kulay at team, at inilalagay ng Allies Nearby ang kakampi sa pinakamalapit na punto.
- I-scroll ang listahan ng mapa, menu, at dropdown sa pag-drag ng teksto — gumagana pa rin ang scrollbar at arrows.
- Balance toggle sa Tools > Mod: i-tap ang row para makita lahat ng pagbabago sa unit, pill para i-on/off (kailangan ng restart).
- Ipinapakita ng lobby colours ang room ng kaibigan, puwedeng salihan, halos puno, at puno sa isang tingin.
- Sinusuri na ng Download from Steam (Experimental) ang lumang manifests para sa compatible na build bago mag-download, at kasama ang Steam errors sa bug-report log.
- Direktang binubuksan ng Manage Mods ang mod menu, 15 screenshots na ang carousel, at logs/battlerealms.log na ang log.

## 1.0.2

- Download mula Steam (Experimental): mag-sign in gamit ang sarili mong Steam account (QR o password + Steam Guard) para i-download ang sarili mong kopya, may progress, cancel/resume, at version verification. Hindi kailanman sine-save o ipinapadala sa server namin ang password mo; encrypted token lang sa device ang itinatago ng remember-account.
- Global at friend chat: i-tap ang mensahe para isalin sa wika ng launcher, at itakda ang laki ng font ng chat (Maliit / Normal / Malaki).
- Profile: piliin ang Clan mo at magsi-sync ito sa avatar at online list; hindi na pinapalitan ng pagpapalit ng Clan ang custom profile photo.
- Kasya na ang reply bubbles sa chat drawer at free window nang hindi napuputol.
- Naka-on ang Server SEA bilang default sa bagong install; kung pinatay mo ito dati, mananatili itong naka-off.
- Ipinapakita na ng update dialog ang What's new sa wika mo, may link sa Full Changelog.

## 1.0.1

- Naayos ang folder picker sa Android 10: nakikita na ulit ang storage folders, at naisusulat ang saves/logs sa game folder.

## 1.0.0

- Unang public release para sa Android 7 pataas. Dalhin ang sarili mong Battle Realms: Zen Edition folder — walang kasamang game files. Manual folder picker, plus detection sa internal storage at Download.
- Campaign, skirmish, at multiplayer, kasama ang Very Hard at Insane AI difficulty.
- Online play sa Server SEA, may LAN at Server SEA + LAN modes, imbitasyon ng kaibigan sa room mo, at room occupancy status.
- Global chat at friend DMs: text, images, voice notes, emoji, replies, mentions, reactions, report, at block.
- Player profiles: nickname, clan avatar o custom photo, bio, presence status, online list, at live match status na may elapsed time.
- Customisable touch controls at shortcuts, trackpad cursor na may exact-edge scrolling, one-tap run, at HP/UI toggles.
- Launcher at in-game panel: graphics settings, render scale, colour palette, FPS meter at graph, ping, at battery indicator.
- Renderer choices (ANGLE on Vulkan, Mesa Zink, Android system GLES) at optional GPU driver downloads na akma sa device mo.
- 13 wika, official-source intro, at direct launch papasok sa game.
- Mod manager para mag-import ng mods at maps, offline pause mula panel/chat, at bug-report logs.
- Optional single-player cheats sa likod ng per-session agreement; naka-lock sa multiplayer.
