# Changelog

[Bahasa Indonesia](CHANGELOG.id.md) · [English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md) · [Français](CHANGELOG.fr.md) · [Русский](CHANGELOG.ru.md) · [Español](CHANGELOG.es.md) · [Polski](CHANGELOG.pl.md) · [Italiano](CHANGELOG.it.md) · [Tiếng Việt](CHANGELOG.vi.md) · [ไทย](CHANGELOG.th.md) · [Filipino](CHANGELOG.fil.md) · [Português](CHANGELOG.pt.md) · [Čeština](CHANGELOG.cs.md)

## 1.0.9

- „Nahlásit chybu“ nyní přikládá snímek herní obrazovky do protokolu, takže problémy se zobrazením jdou snáze vidět a opravit. Obrázek cestuje jen s protokolem a nikdy se neukládá do galerie.
- Opraveny falešné zprávy o pádech: běžné ukončení, restart ani otevření a zavření spouštěče se už nepočítá jako pád. Automatické odeslání protokolu teď nastane jen po skutečném pádu.

## 1.0.8

- Nový Náhodný spawn v panelu Systém: startovní body jsou skryté a pozice se na začátku zápasu promíchají. Spojenci zůstávají blízko u sebe a ve hře více hráčů řídí majitel místnosti, hosté následují automaticky.
- Startovní pozice ve hře více hráčů jsou nyní synchronizované pro všechny, včetně hráčů, kteří se do místnosti připojí ručně. Spawn body, barvy hráčů a týmy se shodují na všech zařízeních, s indikátorem synchronizace v lobby.
- Hledání místností opraveno: místnosti na Server SEA se znovu spolehlivě najdou a žádosti o přátelství ukazují červený odznak na bublině chatu, dokud je nepřijmeš nebo neodmítneš.
- Nahlásit chybu nyní může poslat log přímo vývojáři s krátkou poznámkou. Automatické odeslání po pádu je volitelné a ve výchozím stavu vypnuté a sdílení souboru logu stále ukládá jeden zip s aktuálním a předchozím logem do Download.

## 1.0.7

- Nový editor Úprav v Nástrojích: dosah, poškození, HP, rychlost a cena 140 jednotek a budov až 10x, s původními a výslednými hodnotami, hledáním, filtry klanů a pojmenovanými profily. Jen jeden hráč.
- Multiplayer vždy používá výchozí statistiky. Vstup do multiplayeru s aktivní Úpravou restartuje jednou s jasným vysvětlením; váš profil je znovu aktivní po zavření a opětovném otevření aplikace.
- Rychlejší načítání: každá varianta statistik má vlastní cache, přepínání mezi výchozími, Balance a Úpravou už nic nepřestavuje.
- Seznam přátel opraven: posouvání už neskáče nahoru a přítel, který si změnil profilovou fotku, se už nezobrazuje dvakrát.
- Výběr jednotky dvojitým klepnutím je při vysoké populaci bezpečnější a všechny obrazovky nyní následují orientaci launcheru.

## 1.0.6

- „Sledovat AI proti AI“ je hotové. Jak to funguje: zapněte „Sledovat AI proti AI“ v panelu Systém před potyčkou, vyberte AI pro slot 1 stejně jako pro ostatní sloty a spusťte zápas. Mlha se otevře automaticky a vy jen sledujete; kamera, mapa i Stats dál fungují. Bonusy Insane a Very Hard zůstávají vypnuté, aby byl zápas férový.
- Nová karta Stats AI: klepněte na ikonu Stats a uvidíte živě rýži, vodu, jednotky a budovy plus všech 14 statistik zápasu pro každou AI. Poražené AI jsou přeškrtnuté, vybraná AI vyniká a menu pauzy je uvnitř karty. Zápas běží dál, dokud je karta otevřená.
- Oznámení teď pokrývají všechny AI, se jménem AI a barvou slotu. Obyčejný řádek bez jména je skrytý.
- Čtvercová mapa diváka jako originální: táhněte ji, měňte velikost, skrývejte a klepejte pro pohyb kamery. Dolní HUD zůstává při sledování skrytý; měřič FPS zůstává.
- Kamera Mixed opravena: štípnutí pro plochý zoom, přejetí dvěma prsty nahoru pro náklon do 3D, dolů pro návrat do normálu. Režimy kamery jsou teď 3D, Normal a Mixed.
- Texty panelu a launcheru uklizené ve všech 13 jazycích. Server SEA teď ukazuje, kolik hráčů je připojeno.

## 1.0.5

- Stažení ze Steamu opraveno: správný zářijový manifest se nyní kontroluje jako první a chybová zpráva poctivě říká, když na Steamu nebyla nalezena kompatibilní verze, místo tvrzení, že stažení selhalo.
- Opraveno několikasekundové zamrzání lobby pro více hráčů po vstupu do místnosti; startovní body zůstávají viditelné během načítání.
- Popisky nabídek a panelů se nyní zalamují místo ořezávání, včetně posuvníků cheatů.
- Nový přepínač „Sledovat AI proti AI“ v panelu Systém: ve Šarvátce lze slot 1 předat AI a jen sledovat. Bonusy zdrojů Insane/Very Hard zůstávají při sledování vypnuté, kvůli férovému zápasu.

## 1.0.4

- Download from Steam (Experimental): přidáni kandidáti manifestů ze září–října, aby vlastníci mohli stáhnout kompatibilní build. Každý kandidát se před úplným stažením kontroluje podle přesné velikosti a hashe exe.

## 1.0.3

- Starting Point Selection: klepněte na body v náhledu mapy a vyberte startovní body pro sebe, spojence, AI i sloty pro více hráčů. Barvy bodů následují zvolenou barvu hráče a tým a Spojenci nablízku přesune spojence na nejbližší bod.
- Posouvejte seznamy map, nabídky a rozevírací seznamy tažením textu — posuvník i šipky stále fungují.
- Přepínač Balance v Nástroje > Mod: klepněte na řádek pro všechny změny jednotek, pilulka zapíná/vypíná (nutný restart).
- Barvy lobby na první pohled ukazují místnosti přátel, přístupné, téměř plné a plné.
- Download from Steam (Experimental) nyní před stažením kontroluje staré manifesty kvůli kompatibilnímu buildu a chyby Steamu jsou v logu hlášení chyb.
- Správa modů otevírá menu modů přímo, karusel má 15 snímků a log je nyní logs/battlerealms.log.

## 1.0.2

- Stažení ze Steamu (Experimental): přihlas se vlastním účtem Steam (QR nebo heslo + Steam Guard) a stáhni si vlastní kopii, s průběhem, zrušením/pokračováním a ověřením verze. Heslo se nikdy neukládá ani neposílá na náš server; zapamatování účtu uchovává jen šifrovaný token v zařízení.
- Globální chat a chat s přáteli: klepni na zprávu a přelož ji do jazyka launcheru a nastav velikost písma chatu (Malé / Normální / Velké).
- Profil: vyber si Klan a synchronizuje se s avatarem a seznamem online; změna Klanu už nenahrazuje vlastní profilovou fotku.
- Bubliny odpovědí se nyní vejdou do zásuvky chatu i volného okna bez oříznutí.
- Server SEA je při nové instalaci ve výchozím stavu zapnutý; pokud jsi ho dříve vypnul, zůstane vypnutý.
- Dialog aktualizace nyní zobrazuje novinky ve tvém jazyce, s odkazem na úplný seznam změn.

## 1.0.1

- Výběr složky opraven na Androidu 10: složky úložiště jsou znovu viditelné a uložené hry/logy lze zapisovat do složky hry.

## 1.0.0

- První veřejné vydání pro Android 7 a novější. Přines vlastní složku Battle Realms: Zen Edition — soubory hry nejsou součástí. Ruční výběr složky plus detekce v interním úložišti a Download.
- Kampaň, potyčka a multiplayer, včetně obtížností AI Very Hard a Insane.
- Online hra na Server SEA, režimy LAN a Server SEA + LAN, pozvánky přátel do tvého pokoje a stav obsazenosti pokojů.
- Globální chat a DM přátel: text, obrázky, hlasové zprávy, emoji, odpovědi, zmínky, reakce, nahlášení a blokování.
- Profily hráčů: přezdívka, avatar klanu nebo vlastní foto, bio, stav přítomnosti, seznam online a živý stav zápasu s časem.
- Přizpůsobitelné dotykové ovládání a zkratky, kurzor trackpadu s posouváním přesně u okraje obrazovky, běh jedním klepnutím a tlačítka HP/UI.
- Launcher a panel ve hře: nastavení grafiky, měřítko renderování, barevná paleta, měřič a graf FPS, ping a indikátor baterie.
- Volba rendereru (ANGLE na Vulkanu, Mesa Zink, systémový GLES Androidu) a volitelné stahování GPU ovladačů podle zařízení.
- 13 jazyků, intro o oficiálním zdroji a přímý vstup do hry.
- Správce modů pro import modů a map, offline pauza z panelu/chatu a logy pro hlášení chyb.
- Volitelné cheaty pro jednoho hráče po souhlasu na relaci; v multiplayeru uzamčené.
