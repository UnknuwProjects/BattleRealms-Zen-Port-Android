# Changelog

[Bahasa Indonesia](CHANGELOG.id.md) · [English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md) · [Français](CHANGELOG.fr.md) · [Русский](CHANGELOG.ru.md) · [Español](CHANGELOG.es.md) · [Polski](CHANGELOG.pl.md) · [Italiano](CHANGELOG.it.md) · [Tiếng Việt](CHANGELOG.vi.md) · [ไทย](CHANGELOG.th.md) · [Filipino](CHANGELOG.fil.md) · [Português](CHANGELOG.pt.md) · [Čeština](CHANGELOG.cs.md)

## 1.0.9

- „Zgłoś błąd” dołącza teraz zrzut ekranu gry do dziennika, żeby problemy z obrazem było łatwiej zobaczyć i naprawić. Obraz podróżuje tylko razem z dziennikiem i nigdy nie trafia do galerii.
- Naprawiono fałszywe raporty o awariach: normalne wyjście, restart albo otwieranie i zamykanie launchera nie liczy się już jako awaria. Automatyczne wysyłanie dziennika następuje teraz tylko po prawdziwej awarii.

## 1.0.8

- Nowy Losowy Spawn w panelu System: punkty startowe są ukryte, a pozycje mieszane na początku meczu. Sojusznicy zostają blisko siebie, a w trybie wieloosobowym steruje właściciel pokoju, goście podążają automatycznie.
- Pozycje startowe w trybie wieloosobowym są teraz zsynchronizowane dla wszystkich, także graczy dołączających do pokoju ręcznie. Punkty spawnu, kolory graczy i drużyny zgadzają się na wszystkich urządzeniach, z wskaźnikiem synchronizacji w lobby.
- Wyszukiwanie pokoi naprawione: pokoje na Server SEA znów są niezawodnie znajdowane, a zaproszenia do znajomych pokazują czerwony znacznik na dymku czatu, dopóki nie zaakceptujesz lub nie odrzucisz.
- Zgłoś błąd może teraz wysłać log prosto do dewelopera z krótką notatką. Automatyczne wysyłanie po awarii jest opcjonalne i domyślnie wyłączone, a udostępnianie pliku loga nadal zapisuje jeden zip z bieżącym i poprzednim logiem w Download.

## 1.0.7

- Nowy edytor Dostosowania w Narzędziach: zasięg, obrażenia, HP, prędkość i koszt 140 jednostek i budynków do 10x, z wartościami oryginalnymi i wynikowymi, wyszukiwaniem, filtrami klanów i nazwanymi profilami. Tylko gra jednoosobowa.
- Multiplayer zawsze używa domyślnych statystyk. Wejście do multiplayera z aktywnym Dostosowaniem restartuje grę raz z jasnym wyjaśnieniem; profil działa ponownie po zamknięciu i ponownym otwarciu aplikacji.
- Szybsze ładowanie: każdy wariant statystyk ma własną pamięć podręczną, przełączanie między domyślnymi, Balance i Dostosowaniem niczego już nie przebudowuje.
- Lista znajomych naprawiona: przewijanie nie skacze już w górę, a znajomy, który zmienił zdjęcie profilowe, nie pojawia się już dwa razy.
- Wybór jednostki podwójnym stuknięciem jest bezpieczniejszy przy dużej populacji, a wszystkie ekrany podążają teraz za orientacją launchera.

## 1.0.6

- „Oglądaj SI kontra SI” jest gotowe. Jak to działa: włącz „Oglądaj SI kontra SI” w panelu System przed potyczką, wybierz SI dla slotu 1 tak jak dla pozostałych i rozpocznij mecz. Mgła otwiera się automatycznie i tylko oglądasz; kamera, mapa i Stats nadal działają. Bonusy Insane i Very Hard pozostają wyłączone, żeby mecz był uczciwy.
- Nowa karta Stats SI: dotknij ikony Stats, aby zobaczyć na żywo ryż, wodę, jednostki i budynki oraz wszystkie 14 statystyk meczu dla każdej SI. Pokonane SI są przekreślone, wybrana SI się wyróżnia, a menu pauzy jest w karcie. Mecz trwa dalej, gdy karta jest otwarta.
- Powiadomienia obejmują teraz wszystkie SI, z nazwą SI i kolorem slotu. Zwykła linia bez nazwy jest ukryta.
- Kwadratowa mapa widza jak oryginalna: przeciągaj ją, zmieniaj rozmiar, ukrywaj i dotykaj, aby przesunąć kamerę. Dolny HUD pozostaje ukryty podczas oglądania; licznik FPS zostaje.
- Kamera Mixed naprawiona: uszczypnij, aby płasko przybliżyć, przesuń dwa palce w górę, aby pochylić w 3D, w dół, aby wrócić do normalnego widoku. Tryby kamery to teraz 3D, Normal i Mixed.
- Teksty panelu i launchera uporządkowane we wszystkich 13 językach. Server SEA pokazuje teraz, ilu graczy jest połączonych.

## 1.0.5

- Pobieranie ze Steam naprawione: właściwy manifest z września jest teraz sprawdzany jako pierwszy, a komunikat błędu uczciwie mówi, gdy na Steam nie znaleziono zgodnej wersji, zamiast twierdzić, że pobieranie się nie powiodło.
- Naprawiono kilkusekundowe zamrażanie lobby gry wieloosobowej po wejściu do pokoju; punkty startowe pozostają widoczne podczas ładowania.
- Etykiety menu i paneli zawijają się teraz zamiast być ucinane, w tym suwaki cheatów.
- Nowy przełącznik „Oglądaj SI kontra SI” w panelu System: w Potyczce slot 1 można oddać SI i tylko oglądać. Bonusy zasobów Insane/Very Hard pozostają wyłączone podczas oglądania, dla uczciwego meczu.

## 1.0.4

- Download from Steam (Experimental): dodano kandydatów manifestów z września–października, aby właściciele mogli pobrać zgodną wersję. Każdy kandydat jest sprawdzany pod kątem dokładnego rozmiaru i hasha exe przed pełnym pobraniem.

## 1.0.3

- Starting Point Selection: dotknij punktów na podglądzie mapy, aby wybrać punkty startowe dla siebie, sojuszników, SI i slotów wieloosobowych. Kolory punktów podążają za wybranym kolorem gracza i drużyną, a Sojusznicy w pobliżu ustawiają sojuszników na najbliższym punkcie.
- Przewijaj listy map, menu i listy rozwijane, przeciągając tekst — suwak i strzałki paska przewijania nadal działają.
- Przełącznik Balance w Narzędzia > Mod: dotknij wiersza, aby zobaczyć wszystkie zmiany jednostek, pigułka włącza/wyłącza (wymagany restart).
- Kolory lobby pokazują pokoje znajomych, dostępne, prawie pełne i pełne na pierwszy rzut oka.
- Download from Steam (Experimental) sprawdza teraz starsze manifesty pod kątem zgodnej wersji przed pobraniem, a błędy Steam trafiają do logu zgłoszenia błędu.
- Zarządzaj modami otwiera menu modów bezpośrednio, karuzela ma 15 zrzutów, a log to teraz logs/battlerealms.log.

## 1.0.2

- Pobieranie ze Steam (Experimental): zaloguj się na własne konto Steam (QR albo hasło + Steam Guard), aby pobrać własną kopię, z postępem, anulowaniem/wznawianiem i weryfikacją wersji. Hasło nigdy nie jest zapisywane ani wysyłane na nasz serwer; zapamiętanie konta przechowuje tylko zaszyfrowany token na urządzeniu.
- Czat globalny i znajomych: dotknij wiadomości, aby przetłumaczyć ją na język launchera, i ustaw rozmiar czcionki czatu (Mała / Normalna / Duża).
- Profil: wybierz Klan, synchronizuje się z awatarem i listą online; zmiana Klanu nie zastępuje już własnego zdjęcia profilowego.
- Dymki odpowiedzi mieszczą się teraz w szufladzie czatu i wolnym oknie bez przycinania.
- Server SEA jest domyślnie włączony przy nowej instalacji; jeśli wcześniej go wyłączyłeś, pozostaje wyłączony.
- Okno aktualizacji pokazuje teraz nowości w twoim języku, z linkiem do pełnej listy zmian.

## 1.0.1

- Wybór folderu naprawiony na Androidzie 10: foldery pamięci są znów widoczne, a zapisy/logi można zapisywać w folderze gry.

## 1.0.0

- Download from Steam (Experimental) sprawdza teraz starsze manifesty pod kątem zgodnej wersji przed pobraniem, a błędy Steam trafiają do logu zgłoszenia błędu.
- Kampania, potyczka i tryb wieloosobowy, w tym poziomy trudności AI Very Hard i Insane.
- Gra online na Server SEA, tryby LAN oraz Server SEA + LAN, zaproszenia znajomych do pokoju i status zajętości pokojów.
- Czat globalny i wiadomości prywatne znajomych: tekst, obrazy, wiadomości głosowe, emoji, odpowiedzi, wzmianki, reakcje, zgłaszanie i blokowanie.
- Profile graczy: nick, awatar klanu lub własne zdjęcie, bio, status obecności, lista online i status meczu na żywo z czasem gry.
- Konfigurowalne sterowanie dotykowe i skróty, kursor trackpada z przewijaniem dokładnie przy krawędzi ekranu, bieg jednym dotknięciem i przyciski HP/UI.
- Launcher i panel w grze: ustawienia grafiki, skala renderowania, paleta kolorów, licznik i wykres FPS, ping i wskaźnik baterii.
- Wybór renderera (ANGLE na Vulkanie, Mesa Zink, systemowy GLES Androida) i opcjonalne pobieranie sterowników GPU dopasowanych do urządzenia.
- 13 języków, intro o oficjalnym źródle i bezpośrednie wejście do gry.
- Menedżer modów do importu modów i map, pauza offline z panelu/czatu i logi do zgłoszeń błędów.
- Opcjonalne cheaty dla jednego gracza po zgodzie na sesję; zablokowane w trybie wieloosobowym.
