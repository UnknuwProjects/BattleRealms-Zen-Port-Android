# Changelog

[Bahasa Indonesia](CHANGELOG.id.md) · [English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md) · [Français](CHANGELOG.fr.md) · [Русский](CHANGELOG.ru.md) · [Español](CHANGELOG.es.md) · [Polski](CHANGELOG.pl.md) · [Italiano](CHANGELOG.it.md) · [Tiếng Việt](CHANGELOG.vi.md) · [ไทย](CHANGELOG.th.md) · [Filipino](CHANGELOG.fil.md) · [Português](CHANGELOG.pt.md) · [Čeština](CHANGELOG.cs.md)

## 1.0.5

- Stažení ze Steamu (Experimentální): manifest z 24. září, dne vydání 1.60.1, se nyní kontroluje jako první a chybová zpráva poctivě říká, když na Steamu nebyla nalezena kompatibilní verze 1.60.1 (DX9), místo tvrzení, že stažení selhalo.
- Opraveno několikasekundové zamrzání lobby pro více hráčů po vstupu do místnosti; startovní body zůstávají viditelné během načítání.
- Popisky nabídek a panelů se nyní zalamují místo ořezávání, včetně posuvníků cheatů.
- Nový přepínač „Sledovat AI proti AI“ v panelu Systém: ve Šarvátce lze slot 1 předat AI a jen sledovat. Bonusy zdrojů Insane/Very Hard zůstávají při sledování vypnuté, kvůli férovému zápasu.

## 1.0.4

- Download from Steam (Experimental): přidáni kandidáti manifestů ze září–října, počínaje manifestem z 28. září z éry 1.60.1, aby vlastníci mohli stáhnout kompatibilní build 1.60.1 (DX9) místo současného 1.61. Každý kandidát se před úplným stažením kontroluje podle přesné velikosti a hashe exe 1.60.1.

## 1.0.3

- Starting Point Selection: klepněte na body v náhledu mapy a vyberte startovní body pro sebe, spojence, AI i sloty pro více hráčů. Barvy bodů následují zvolenou barvu hráče a tým a Spojenci nablízku přesune spojence na nejbližší bod.
- Posouvejte seznamy map, nabídky a rozevírací seznamy tažením textu — posuvník i šipky stále fungují.
- Přepínač Balance 1.61 v Nástroje > Mod: klepněte na řádek pro všechny změny jednotek, pilulka zapíná/vypíná (nutný restart).
- Barvy lobby na první pohled ukazují místnosti přátel, přístupné, téměř plné a plné.
- Download from Steam (Experimental) nyní před stažením kontroluje staré manifesty kvůli buildu 1.60.1 (DX9) a chyby Steamu jsou v logu hlášení chyb.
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

- První veřejné vydání pro Android 7 a novější. Přines vlastní složku Battle Realms: Zen Edition 1.60.1 (DX9) — soubory hry nejsou součástí. Ruční výběr složky plus detekce v interním úložišti a Download.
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
