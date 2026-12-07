# Weryfikacja spójności konstrukcyjnej — Dom w Krzemowej Dolinie

Model `budynek.yaml` w. 0.2 (2026-12-07) · koncepcja Inwestora (skany 11.11.2026: rzut, fundamenty, więźba, przekrój) · wygenerowano 2026-12-07 skryptem `tools/krzemowa_dolina/weryfikacja_konstrukcji.py`

> **Charakter dokumentu:** weryfikacja spójności koncepcji i modelu (drogi obciążeń, podparcia, zgodność rysunków) z orientacyjnym sprawdzeniem nośności. To nie jest projekt konstrukcji — wymaga weryfikacji i podpisu konstruktora z uprawnieniami. [ZAŁ] — założenie, [UPR] — uproszczenie.

## 1. Wynik

**Ustalenia:** 0 krytyczne (A), 4 istotne (B), 4 drobne (C). **Kontrole modelu:** 102 OK, 4 uwag, 0 błędów.

Najważniejsze:

1. **Model odwzorowuje ustrój nośny z koncepcji.** Dach jest płatwiowo-kleszczowy: płatew kalenicowa B5, płatwie pośrednie B4/B6 i 9 słupków lub stolców w szczytach i w ścianie C. Na werandzie płatwie B7/B8/B9 stoją na stolcach, a murłaty i belka czołowa na słupach. Każda belka ma w modelu jawnie zapisane podpory. Rysunki, model 3D i IFC wygenerowano ponownie.
2. **Płatwie pośrednie z drewna klejonego GL24h 20×20 zamiast 12×20 z koncepcji** przenoszą przęsło 5,59 m bez słupa w pokoju dziennym (η = 76% / 90%). Spód płatwi +2,715 mieści się nad sufitem +2,70. Płatew kalenicowa 12×20 C24: η = 77%. Wszystkie sprawdzone pozycje spełniają warunki.
3. Bloki werandy 24×24×100 ze spodem −1,20: D = 0,85…0,94 m ≥ h_z = 0,80 m.
4. W projekcie konstrukcji zostaje: węzły (wieszaki płatwi werandy, stolce na nadprożach, kotwy słupów i podwalin), krokwie koszowe, nośność tarczowa ścian i opinia geotechniczna (ustalenia B i C).

### 1.1 Korekty wprowadzone w modelu (wersja 0.2) po weryfikacji z 2026-12-06

- Krokwie 8×20 w warstwach dachu (DSP1, DSP2). Ciężar dachówki w koronkę wynosi teraz 0,95 kN/m².
- Płatwie pośrednie B4/B6 to GL24h 20×20, płatew kalenicowa B5 to C24 12×20. Płatwie są wysunięte pod okapy szczytów.
- Pod płatwiami stoją słupki 14×14 w szczytach A i D oraz w ścianie C. Nad oknami O0-03, O0-04 i O0-07 są stolce na nadprożach. Słupek w osi B nie jest potrzebny.
- Ściana C jest nośna (SW1, 16,4 cm). Powierzchnie pomieszczeń przeliczono.
- Weranda: płatwie B7/B8 (osie B, C) i płatew kalenicowa B9 stoją na stolcach na B1 i w ścianie S0-01. Belki B1–B3 obniżono do +2,06, żeby nie kolidowały z krokwiami 8×20. Murłaty i płatwie werandy wysunięto pod okap szczytu.
- Ściana S0-01 w strefie dachu poprzecznego jest teraz szczytem pod połacią werandy. Wcześniej trójkąt nad jej koroną był otwarty między wnętrzem a werandą.
- Sufit płaski +2,70 biegnie między płatwiami pośrednimi, jak w przekroju koncepcji. Bloki werandy mają 100 cm wysokości i spód −1,20, a pomost 18 cm grubości.

| # | Waga | Temat | Ustalenie | Zalecenie | Odn. |
|---|---|---|---|---|---|
| 1 | **B** | Siły skupione na nadprożach | Słupki pod płatwiami wypadają nad otworami O0-02, O0-03, O0-04, O0-07 (jak w koncepcji); w modelu stoją na nadprożach 14×20 (stolce). Nad otworem O0-01 opiera się krokiew koszowa. Nadproża w koncepcji niezwymiarowane. | Nadproża 14×20 C24 wystarczają (η ≤ 32%) — podwójne słupki przy ościeżach, połączenie stolca / kosza z nadprożem (kotwy, płytki, wieszak); wrysować w projekcie konstrukcji. | §5 poz. N-… |
| 2 | **B** | Węzły płatwi werandy z płatwiami głównymi | Końce płatwi werandy dochodzą do lica płatwi głównych: B7 → B4, B8 → B4, B9 → B5 (różne poziomy spodów, §2). Siły w węzłach — §5 (reakcje). | Zaprojektować wieszaki stalowe (np. belkowe z blachą ≥ 2 mm, łączniki wg ETA) lub wymiany; sprawdzić docisk i rozwarstwienie płatwi głównej od siły z wieszaka. | §2, §5 |
| 3 | **B** | Krokwie koszowe — wymiar przyjęty, poza modelem | Kosz (rzut 4,84 m) opiera się na murłacie S0-01, na płatwi B4 i w styku kalenic. Przy 2×8×20: η = 7%. Schemat modelu nie opisuje belek pochyłych — kosze są w warstwie zastępczej połaci. | Zwymiarować krokwie koszowe w projekcie konstrukcji (min. 2×8×20 łączone gwoździami/śrubami). | §5 poz. KR-K |
| 4 | **B** | Usztywnienie (tarcze) ścian szkieletowych | Zapotrzebowanie na nośność tarczową: 2,0 kN/m (szczyty + ściana C, wiatr na ścianę podłużną) i 1,3 kN/m (ściany podłużne). Poszycie z płyty DWD 16 mm (miękka płyta pilśniowa) ma nośność tarczową zależną od ETA producenta i łączników — w koncepcji brak zastrzałów. | Potwierdzić nośność tarczową DWD wg ETA (rozstaw zszywek/gwoździ) albo dodać poszycie OSB/3 15 mm od wewnątrz lub zastrzały w ścianach szczytowych; kotwy podwaliny do płyty. | §5.6 |
| 5 | **C** | Ścianka S0-07 pod płatwią B6 | Ścianka działowa stoi pod płatwią B6 bez słupka (podpory płatwi: A–C–D); ugięcie końcowe płatwi nad ścianką do 23,8 mm. | Szczelina pod sufitem ≥ 25 mm i mocowanie przesuwne ścianki (kątowniki z otworem fasolowym) — ścianka nie może podpierać płatwi. | §2, §5 |
| 6 | **C** | Ścianka S0-08 pod płatwią B6 | Ścianka działowa stoi pod płatwią B6 bez słupka (podpory płatwi: A–C–D); ugięcie końcowe płatwi nad ścianką do 23,8 mm. | Szczelina pod sufitem ≥ 25 mm i mocowanie przesuwne ścianki (kątowniki z otworem fasolowym) — ścianka nie może podpierać płatwi. | §2, §5 |
| 7 | **C** | Wieszaki B2/B3 przy ścianie S0-01 | Murłaty werandy dochodzą do lica ściany poniżej jej korony — oparcie wyłącznie na łączniku. | Wieszak stalowy do słupka ściany lub słupek pod belką w ścianie; reakcja G 1,1 kN + S 0,4 kN. | §5 poz. B2 |
| 8 | **C** | Brak danych geotechnicznych | Nośność bloków policzona dla przykładowego gruntu (piasek średni, φ' = 33°) — brak opinii geotechnicznej. | Opinia geotechniczna (kat. I) przed projektem budowlanym; sprawdzić poziom wody gruntowej. | §4 |

## 2. Spójność geometryczna modelu (kontrole automatyczne)

| Grupa | Element | Kontrola | Wartość w modelu | Wymaganie | Stan | Uwagi |
|---|---|---|---|---|---|---|
| Słupy | `SL1` | Oparcie na bloku FB1a | spód słupa −0,20, wierzch bloku −0,20 | równe | OK |  |
| Słupy | `SL2` | Oparcie na bloku FB2a | spód słupa −0,20, wierzch bloku −0,20 | równe | OK |  |
| Słupy | `SL3` | Oparcie na bloku FB3a | spód słupa −0,20, wierzch bloku −0,20 | równe | OK |  |
| Słupy | `SL4` | Oparcie na bloku FB4a | spód słupa −0,20, wierzch bloku −0,20 | równe | OK |  |
| Słupy | `SL5` | Oparcie na bloku FB5a | spód słupa −0,20, wierzch bloku −0,20 | równe | OK |  |
| Słupy | `SL6` | Element ustroju? | STAL_KOMIN, z 2,45…3,95 | — | INFO | Komin systemowy zapisany jako „słup” — nie jest elementem ustroju nośnego; przejście przez połać N wymaga wymianu i odstępu od drewna wg DTR komina. |
| Słupy | `SL7` | Stolec na belce B1 | spód stolca 2,26 = wierzch B1 | równe | OK |  |
| Słupy | `SL8` | Stolec na belce B1 | spód stolca 2,26 = wierzch B1 | równe | OK |  |
| Słupy | `SL9` | Stolec na belce B1 | spód stolca 2,26 = wierzch B1 | równe | OK |  |
| Słupy | `SL10` | Słupek w ścianie S0-01 — oparcie | płyta −0,16, żebro F1 | żebro pod ścianą | OK |  |
| Słupy | `SL11` | Stolec w ścianie S0-01 — oparcie | nadproże otworu O0-02 (1,02 m), wierzch 2,30 | nadproże 14×20 pod stolcem | OK | Nadproże obciążone siłą skupioną — §5 poz. N-… |
| Słupy | `SL12` | Słupek w ścianie S0-01 — oparcie | płyta −0,16, żebro F1 | żebro pod ścianą | OK |  |
| Słupy | `SL13` | Stolec w ścianie S0-04 — oparcie | nadproże otworu O0-07 (1,30 m), wierzch 2,30 | nadproże 14×20 pod stolcem | OK | Nadproże obciążone siłą skupioną — §5 poz. N-… |
| Słupy | `SL14` | Słupek w ścianie S0-04 — oparcie | płyta −0,16, żebro F4 | żebro pod ścianą | OK |  |
| Słupy | `SL15` | Słupek w ścianie S0-04 — oparcie | płyta −0,16, żebro F4 | żebro pod ścianą | OK |  |
| Słupy | `SL16` | Słupek w ścianie S0-05 — oparcie | płyta −0,16, żebro F5 | żebro pod ścianą | OK |  |
| Słupy | `SL17` | Słupek w ścianie S0-05 — oparcie | płyta −0,16, żebro F5 | żebro pod ścianą | OK |  |
| Słupy | `SL18` | Słupek w ścianie S0-05 — oparcie | płyta −0,16, żebro F5 | żebro pod ścianą | OK |  |
| Słupy | `SL19` | Stolec w ścianie S0-02 — oparcie | nadproże otworu O0-03 (1,30 m), wierzch 2,30 | nadproże 14×20 pod stolcem | OK | Nadproże obciążone siłą skupioną — §5 poz. N-… |
| Słupy | `SL20` | Słupek w ścianie S0-02 — oparcie | płyta −0,16, żebro F2 | żebro pod ścianą | OK |  |
| Słupy | `SL21` | Stolec w ścianie S0-02 — oparcie | nadproże otworu O0-04 (1,30 m), wierzch 2,30 | nadproże 14×20 pod stolcem | OK | Nadproże obciążone siłą skupioną — §5 poz. N-… |
| Słupy | `SL1` | Element podpierany | B1, B2 | belka/płatew nad słupem | OK |  |
| Słupy | `SL2` | Element podpierany | B1 | belka/płatew nad słupem | OK |  |
| Słupy | `SL3` | Element podpierany | B1 | belka/płatew nad słupem | OK |  |
| Słupy | `SL4` | Element podpierany | B1 | belka/płatew nad słupem | OK |  |
| Słupy | `SL5` | Element podpierany | B1, B3 | belka/płatew nad słupem | OK |  |
| Słupy | `SL7` | Element podpierany | B7 | belka/płatew nad słupem | OK |  |
| Słupy | `SL8` | Element podpierany | B9 | belka/płatew nad słupem | OK |  |
| Słupy | `SL9` | Element podpierany | B8 | belka/płatew nad słupem | OK |  |
| Słupy | `SL10` | Element podpierany | B7 | belka/płatew nad słupem | OK |  |
| Słupy | `SL11` | Element podpierany | B9 | belka/płatew nad słupem | OK |  |
| Słupy | `SL12` | Element podpierany | B8 | belka/płatew nad słupem | OK |  |
| Słupy | `SL13` | Element podpierany | B4 | belka/płatew nad słupem | OK |  |
| Słupy | `SL14` | Element podpierany | B5 | belka/płatew nad słupem | OK |  |
| Słupy | `SL15` | Element podpierany | B6 | belka/płatew nad słupem | OK |  |
| Słupy | `SL16` | Element podpierany | B4 | belka/płatew nad słupem | OK |  |
| Słupy | `SL17` | Element podpierany | B5 | belka/płatew nad słupem | OK |  |
| Słupy | `SL18` | Element podpierany | B6 | belka/płatew nad słupem | OK |  |
| Słupy | `SL19` | Element podpierany | B4 | belka/płatew nad słupem | OK |  |
| Słupy | `SL20` | Element podpierany | B5 | belka/płatew nad słupem | OK |  |
| Słupy | `SL21` | Element podpierany | B6 | belka/płatew nad słupem | OK |  |
| Belki | `B1` | Podparcie wg modelu (`podpory`) | słup SL1; słup SL2; słup SL3; słup SL4; słup SL5; wsporniki 0,07 / 0,07 m | pod osią belki, rzędne zgodne | OK |  |
| Belki | `B2` | Podparcie wg modelu (`podpory`) | słup SL1; wieszak przy S0-01; wsporniki 0,49 / 0,00 m | pod osią belki, rzędne zgodne | uwaga | Koniec belki przy licu ściany S0-01, wierzch 2,260 — 9 cm poniżej korony: oparcie tylko przez wieszak stalowy do słupka ściany (lub słupek pod belką). |
| Belki | `B3` | Podparcie wg modelu (`podpory`) | słup SL5; wieszak przy S0-01; wsporniki 0,49 / 0,00 m | pod osią belki, rzędne zgodne | uwaga | Koniec belki przy licu ściany S0-01, wierzch 2,260 — 9 cm poniżej korony: oparcie tylko przez wieszak stalowy do słupka ściany (lub słupek pod belką). |
| Belki | `B4` | Podparcie wg modelu (`podpory`) | słup SL13; słup SL16; słup SL19; wsporniki 0,55 / 0,55 m | pod osią belki, rzędne zgodne | OK |  |
| Belki | `B5` | Podparcie wg modelu (`podpory`) | słup SL14; słup SL17; słup SL20; wsporniki 0,55 / 0,55 m | pod osią belki, rzędne zgodne | OK |  |
| Belki | `B6` | Podparcie wg modelu (`podpory`) | słup SL15; słup SL18; słup SL21; wsporniki 0,55 / 0,55 m | pod osią belki, rzędne zgodne | OK |  |
| Belki | `B7` | Podparcie wg modelu (`podpory`) | słup SL7; słup SL10; wieszak na B4; wsporniki 0,49 / 0,00 m | pod osią belki, rzędne zgodne | OK | Koniec przy licu B4: wieszak stalowy na boku B4 (spód 2,642 / 2,715, wierzch 2,842 / 2,915). |
| Belki | `B8` | Podparcie wg modelu (`podpory`) | słup SL9; słup SL12; korona S0-05; wieszak na B4; wsporniki 0,49 / 0,00 m | pod osią belki, rzędne zgodne | OK | Koniec przy licu B4: wieszak stalowy na boku B4 (spód 2,642 / 2,715, wierzch 2,842 / 2,915). |
| Belki | `B9` | Podparcie wg modelu (`podpory`) | słup SL8; słup SL11; wieszak na B5; wsporniki 0,49 / 0,00 m | pod osią belki, rzędne zgodne | OK | Koniec przy licu B5: wieszak stalowy na boku B5 (spód 3,028 / 3,056, wierzch 3,228 / 3,256). |
| Belki | `B2` | Zasięg pod okap szczytu werandy | koniec y = −2,79; okap y = −2,83 | do krawędzi okapu (więźba) | OK |  |
| Belki | `B3` | Zasięg pod okap szczytu werandy | koniec y = −2,79; okap y = −2,83 | do krawędzi okapu (więźba) | OK |  |
| Belki | `B7` | Zasięg pod okap szczytu werandy | koniec y = −2,79; okap y = −2,83 | do krawędzi okapu (więźba) | OK |  |
| Belki | `B8` | Zasięg pod okap szczytu werandy | koniec y = −2,79; okap y = −2,83 | do krawędzi okapu (więźba) | OK |  |
| Belki | `B9` | Zasięg pod okap szczytu werandy | koniec y = −2,79; okap y = −2,83 | do krawędzi okapu (więźba) | OK |  |
| Fundamenty | `S0-01` | Ściana nośna nad żebrem płyty | F1 0,25×0,80 m, mimośród osi 0,4 cm | żebro pod całą długością | OK |  |
| Fundamenty | `S0-02` | Ściana nośna nad żebrem płyty | F2 0,25×0,80 m, mimośród osi 0,4 cm | żebro pod całą długością | OK |  |
| Fundamenty | `S0-03` | Ściana nośna nad żebrem płyty | F3 0,25×0,80 m, mimośród osi 0,4 cm | żebro pod całą długością | OK |  |
| Fundamenty | `S0-04` | Ściana nośna nad żebrem płyty | F4 0,25×0,80 m, mimośród osi 0,4 cm | żebro pod całą długością | OK |  |
| Fundamenty | `S0-05` | Ściana nośna nad żebrem płyty | F5 0,24×0,80 m, mimośród osi 0,0 cm | żebro pod całą długością | OK |  |
| Ściany | `S0-01` | Słupki pod płatwiami w ścianie | SL10, SL11, SL12; SZ1 22,0 cm, warstwa konstr. 14 cm | słupek 14×14 w warstwie | OK |  |
| Ściany | `S0-04` | Słupki pod płatwiami w ścianie | SL13, SL14, SL15; SZ1 22,0 cm, warstwa konstr. 14 cm | słupek 14×14 w warstwie | OK |  |
| Ściany | `S0-05` | Słupki pod płatwiami w ścianie | SL16, SL17, SL18; SW1 16,4 cm, warstwa konstr. 14 cm | słupek 14×14 w warstwie | OK |  |
| Ściany | `S0-02` | Słupki pod płatwiami w ścianie | SL19, SL20, SL21; SZ1 22,0 cm, warstwa konstr. 14 cm | słupek 14×14 w warstwie | OK |  |
| Ściany | `S0-07` | Ścianka działowa pod płatwią B6 (bez słupka) | korona 2,700, spód płatwi 2,715 (między nimi sufit 15 mm) | szczelina ≥ ugięcie płatwi | uwaga | Ścianka nie może podpierać płatwi: mocowanie przesuwne do sufitu, szczelina ≥ w_fin płatwi (§1, §5). |
| Ściany | `S0-08` | Ścianka działowa pod płatwią B6 (bez słupka) | korona 2,700, spód płatwi 2,715 (między nimi sufit 15 mm) | szczelina ≥ ugięcie płatwi | uwaga | Ścianka nie może podpierać płatwi: mocowanie przesuwne do sufitu, szczelina ≥ w_fin płatwi (§1, §5). |
| Dach/ściany | `S0-01` | Korona ściany okapowej pod krokwiami | korona 2,354; spód krokwi 8×20: 2,361 | korona ≤ spód krokwi (murłata) | OK |  |
| Dach/ściany | `S0-03` | Korona ściany okapowej pod krokwiami | korona 2,354; spód krokwi 8×20: 2,361 | korona ≤ spód krokwi (murłata) | OK |  |
| Dach/ściany | `S0-01` | Profil korony ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/ściany | `S0-02` | Profil korony ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/ściany | `S0-04` | Profil korony ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/ściany | `S0-05` | Profil korony ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/ściany | `S0-08` | Profil korony ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/więźba | `B1` | Wierzch belki ↔ spód krokwi (szczyt werandy) | wierzch 2,260; spód krokwi 2,275…3,215; kolizja 0 mm | wierzch ≤ spód krokwi | OK |  |
| Dach/więźba | `B2` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 2,260; spód krokwi 2,266…2,266; kolizja 0 mm, szczelina min. 6 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B3` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 2,260; spód krokwi 2,266…2,266; kolizja 0 mm, szczelina min. 6 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B4` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 2,915; spód krokwi 2,915…2,915; kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B5` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 3,256; spód krokwi 3,256…3,256; kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B6` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 2,915; spód krokwi 2,915…2,915; kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B7` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 2,842; spód krokwi 2,842…2,842; kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK | W obrysie domu krokwie dachu poprzecznego (warstwa DSP1) leżą 2,6 cm wyżej — różnica wynika z deskowania okapu w DSP2 (warstwy zastępcze); w realizacji krokiew ciągła, podkładka/zacios na płatwi. |
| Dach/więźba | `B8` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 2,842; spód krokwi 2,842…2,842; kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK | W obrysie domu krokwie dachu poprzecznego (warstwa DSP1) leżą 2,6 cm wyżej — różnica wynika z deskowania okapu w DSP2 (warstwy zastępcze); w realizacji krokiew ciągła, podkładka/zacios na płatwi. |
| Dach/więźba | `B9` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 3,228; spód krokwi 3,228…3,228; kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK | W obrysie domu krokwie dachu poprzecznego (warstwa DSP1) leżą 2,6 cm wyżej — różnica wynika z deskowania okapu w DSP2 (warstwy zastępcze); w realizacji krokiew ciągła, podkładka/zacios na płatwi. |
| Dach/sufit | `ST1` | Zasięg sufitu płaskiego ↔ płatwie pośrednie | y 1,706…4,286 | lica zewn. płatwi 1,706…4,286 (koncepcja: sufit na dolnej krawędzi płatwi) | OK |  |
| Dach/sufit | `ST1` | Sufit pod płatwiami | spód sufitu 2,700, wierzch 2,715; spód płatwi 2,715 | wierzch sufitu ≤ spód płatwi | OK |  |
| Dach/sufit | `ST1` | Skos przy licu płatwi | skos 2,843; sufit 2,700 | — | INFO | Lico płatwi widoczne na 14 cm między skosem a sufitem (jak w przekroju koncepcji). |
| Dach | `DS1` | Kalenica główna = kalenica werandy (kosze schodzą do punktu) | 3,538 / 3,538 | równe | OK |  |
| Dach | `B5/B9` | Płatew kalenicowa werandy w osi kalenicy werandy | x = 4,371; kalenica werandy x = 4,371 | równe | OK |  |
| Dach | `B5` | Płatew kalenicowa w osi kalenicy | y = 2,996; kalenica y = 2,996 | równe | OK |  |
| Komin | `SL6` | Wylot komina względem kalenicy (dach > 12°) | wylot 3,95, odl. od kalenicy 1,57 m | ≥ 3,20 | OK | Odległość od kalenicy tylko o 7,5 cm większa niż 1,5 m — przy przesunięciu komina bliżej kalenicy wymóg rośnie do +3,84. |
| Komin | `SL6` | Odstęp komina od płatwi (rzut) | 18 cm | wg DTR komina (zwykle 5–10 cm) | OK |  |
| Weranda | `T1` | Spód pomostu ↔ wierzch bloków | pomost −0,02…−0,20; bloki −0,20 | legary na blokach (przekładka z papy) | OK |  |
| Dach | `DACHOWKA` | Ciężar pokrycia w modelu | 31,7 kN/m³ × 3 cm = 0,95 kN/m² | karpiówka w koronkę ≈ 0,95 kN/m² | OK |  |
| Dach | `DSP1/DSP2` | Wysokość krokwi w warstwach dachu | 20 / 20 cm | 20 cm (więźba koncepcji) | OK |  |

Walidacja schematu modelu (`lamela.model`): Walidacja: brak uwag.

## 3. Zgodność modelu z koncepcją (ustrój nośny)

| # | Element | Koncepcja (skany) | Model | Stan |
|---|---|---|---|---|
| K1 | Ustrój dachu głównego | płatwiowo-kleszczowy: płatew kalenicowa + 2 płatwie pośrednie (osie 4, 6 — ±1,19 m od kalenicy), kleszcze, murłaty; słupki w szczytach i na ścianie C | płatew kalenicowa B5, pośrednie B4/B6 (±1,19 m), słupki/stolce SL13–SL21 (9 szt.); kleszcze — warstwa zastępcza | OK |
| K2 | Płatew kalenicowa | 12×20 C24 | 12×20 C24 | OK |
| K3 | Płatwie pośrednie | 12×20 C24 (przęsło A–C 5,59 m — niewystarczające, §5.4) | 20×20 GL24h, spód +2,715 (nad sufitem +2,70) | zmiana |
| K4 | Krokwie | 8×20 cm co 0,89 m (81 + 8) | warstwa KROKWIE 20 cm (8×20 co 0,89) | OK |
| K5 | Krokwie werandy | 8×20 co 0,95 m (87 + 8), na murłatach i płatwiach werandy | warstwa KROKWIE_ODK 20 cm; murłaty B2/B3, płatwie B7/B8/B9 | OK |
| K6 | Krokwie koszowe | kosze W i E (więźba) — przekrój niepodany | warstwa zastępcza połaci (schemat modelu: belki poziome); w §5 przyjęto 2×8×20 | uwaga |
| K7 | Weranda — płatwie | płatwie na słupach osi B i C, płatew kalenicowa na słupie środkowym (więźba) | B7/B8 i B9 12×20 na stolcach SL7, SL8, SL9, SL10, SL11, SL12; końce na wieszakach przy B4 i B5 | OK |
| K8 | Weranda — murłaty | do krawędzi okapu szczytu (więźba) | B2/B3 od y = −2,79 (okap y = −2,83) | OK |
| K9 | Ściana C | rzut: 6 cm; fundamenty: żebro 24 cm + słupki | SW1 16,4 cm (nośna, słupki 14×14) + żebro F5 24×80 | zmiana |
| K10 | Słupek pod płatwią N w osi B | w przekroju — słupek od płatwi do podłogi (oś 6, ściana S0-07) | brak — B6 GL24h na podporach A–C–D | zmiana |
| K11 | Płyta fundamentowa | ŻB 20 cm C25/30, Ø10 co 15 górą i dołem; żebra 25 cm (obwód), 24 cm (oś C), spód −1,16 | ZB_C25 20 cm; F1–F4 25×80, F5 24×80; spód −1,16 | OK |
| K12 | Bloki werandy | 24×24×80 C25/30, spód −1,10 (przekrój) | 24×24×100, spód −1,20 / wierzch −0,20 | zmiana |
| K13 | Okap / kalenica / kąt | +2,51 / +3,53 / 16° | +2,51 / +3,54 / 16° | OK |
| K14 | Dach werandy | 16° (szkic), kosze do kalenicy głównej (więźba) | 17,55° — kalenice równe (uwaga w meta modelu) | uwaga |
| K15 | Słupy werandy | 14×14, rozstaw 162 / 109 / 109 / 162 (w świetle), zastrzały | 14×14, osie 1,82 / 1,22 / 1,22 / 1,82; zastrzały tylko w wizualizacji | OK |
| K16 | Sufit | płaski +2,70 na dolnej krawędzi płatwi pośrednich | ST1 +2,70 między licami płatwi (y 1,71…4,29) | OK |
| K17 | Komin | wylot +3,95 | SL6 do +3,95 | OK |

Stan „zmiana” oznacza świadomą korektę koncepcji wynikającą z weryfikacji (§1.1, §5.4).

## 4. Fundamenty — głębokość posadowienia i bloki werandy

Strefa przemarzania I (Lubrza, pow. świebodziński): h_z = 0,80 m (PN-81/B-03020). Teren z mapy DXF (dzialka.yaml), po zewnętrznej stronie fundamentu.

| Element | Teren | Spód | D | Wymaganie | Stan | Uwagi |
|---|---|---|---|---|---|---|
| `F1` | −0,35 | −1,16 | 0,81 | ≥ 0,80 m | OK | Zapas tylko 1 cm — przy niwelacji terenu nie obniżać go przy budynku. |
| `F2` | −0,35 | −1,16 | 0,81 | ≥ 0,80 m | OK | Zapas tylko 1 cm — przy niwelacji terenu nie obniżać go przy budynku. |
| `F3` | −0,35 | −1,16 | 0,81 | ≥ 0,80 m | OK | Zapas tylko 1 cm — przy niwelacji terenu nie obniżać go przy budynku. |
| `F4` | −0,30 | −1,16 | 0,86 | ≥ 0,80 m | OK |  |
| `F5` | −0,35 | −1,16 | 0,81 | w obrysie ogrzewanym | OK |  |
| `FB1a` | −0,26 | −1,20 | 0,94 | ≥ 0,80 m | OK |  |
| `FB1b` | −0,33 | −1,20 | 0,87 | ≥ 0,80 m | OK |  |
| `FB2a` | −0,35 | −1,20 | 0,85 | ≥ 0,80 m | OK |  |
| `FB2b` | −0,35 | −1,20 | 0,85 | ≥ 0,80 m | OK |  |
| `FB3a` | −0,35 | −1,20 | 0,85 | ≥ 0,80 m | OK |  |
| `FB3b` | −0,35 | −1,20 | 0,85 | ≥ 0,80 m | OK |  |
| `FB4a` | −0,35 | −1,20 | 0,85 | ≥ 0,80 m | OK |  |
| `FB4b` | −0,35 | −1,20 | 0,85 | ≥ 0,80 m | OK |  |
| `FB5a` | −0,35 | −1,20 | 0,85 | ≥ 0,80 m | OK |  |
| `FB5b` | −0,35 | −1,20 | 0,85 | ≥ 0,80 m | OK |  |

**Bloki 24×24×100 pod słupami werandy:** nośność podłoża wg PN-EN 1997-1 zał. D (DA2*, γ_R;v = 1,4) dla przykładowego gruntu: piasek średni, φ' = 33°, γ = 18,5 kN/m³ [ZAŁ — brak badań]. Odrywanie: wiatr od spodu na dach werandy c_f = −0,9 [ZAŁ], q_p = 0,544 kN/m².

| Słup | Blok | D [m] | V_d [kN] | σ [kPa] | R_d [kN] | η | 0,9·G − 1,5·W↑ [kN] |
|---|---|---|---|---|---|---|---|
| SL1 | FB1a | 0,94 | 5,7 | 100 | 30,8 | 19% | 2,0 (docisk) |
| SL2 | FB2a | 0,85 | 9,2 | 161 | 28,2 | 33% | 2,7 (docisk) |
| SL3 | FB3a | 0,85 | 4,6 | 79 | 28,2 | 16% | 1,9 (docisk) |
| SL4 | FB4a | 0,85 | 9,2 | 161 | 28,2 | 33% | 2,7 (docisk) |
| SL5 | FB5a | 0,85 | 5,7 | 100 | 28,2 | 20% | 2,0 (docisk) |

Słupy werandy kotwić do bloków stalowymi kotwami (np. podstawa słupa na trzpieniu) — przekładka z papy nie przenosi sił poziomych.

## 5. Orientacyjne sprawdzenie nośności ustroju (model w. 0.2)

### 5.1 Obciążenia

| Pozycja | Wartość |
|---|---|
| Śnieg: strefa 1, A ≈ 82 m n.p.m. | s_k = 0,70 kN/m²; μ₁ = 0,8 → s = 0,560 kN/m²; kosz μ₂ = 1,247 → 0,873 kN/m² (PN-EN 1991-1-3 + NA) |
| Wiatr: strefa 1, v_b,0 = 22 m/s, kat. terenu II [ZAŁ] | q_b = 0,3025, q_p(3,6 m) = 0,544 kN/m² |
| Dach główny: Dachówka ceramiczna karpiówka w koronkę (model: 31,7 kN/m³ × 3 cm) | 0,950 kN/m² |
| Dach główny: Łaty 40×50 co ok. 0,15 + kontrłaty 25×50 co 0,89 | 0,062 kN/m² |
| Dach główny: Membrana wysokoparoprzepuszczalna | 0,005 kN/m² |
| Dach główny: Krokwie 8×20 C24 co 0,89 m | 0,076 kN/m² |
| Dach główny: Wełna mineralna 20 cm (ρ ≈ 35 kg/m³) | 0,070 kN/m² |
| Dach główny: Folia paroizolacyjna | 0,005 kN/m² |
| Dach główny: Ruszt 25×50 co 0,40 | 0,013 kN/m² |
| Dach główny: Boazeria 15 mm | 0,068 kN/m² |
| **Dach główny razem** | **1,248 kN/m² połaci = 1,298 kN/m² rzutu** |
| Weranda/okapy: Dachówka ceramiczna karpiówka w koronkę | 0,950 kN/m² |
| Weranda/okapy: Łaty + kontrłaty | 0,062 kN/m² |
| Weranda/okapy: Membrana | 0,005 kN/m² |
| Weranda/okapy: Deskowanie pełne 25 mm (widoczne od spodu) | 0,125 kN/m² |
| Weranda/okapy: Krokwie 8×20 C24 co 0,95 m (odkryte) | 0,071 kN/m² |
| **Weranda razem** | **1,212 kN/m² połaci = 1,271 kN/m² rzutu** |
| Sufit płaski między płatwiami (boazeria, ruszt, kleszcze) [ZAŁ] | 0,12 kN/m² |
| Krokwie dachu głównego → murłata / płatew pośrednia / płatew kalenicowa (jedna strona) | G: 1,87 / 2,30 / 0,48; S: 0,81 / 0,99 / 0,21 kN/m |
| Krokwie werandy → murłata B2 / płatew B7 / płatew kalenicowa B9 (jedna strona) | G: 1,22 / 2,47 / 0,45; S: 0,54 / 1,09 / 0,20 kN/m |

Kombinacje PN-EN 1990 + NA: 6.10a (1,35G + 1,5·0,5S), 6.10b (0,85·1,35G + 1,5S); k_mod = 0,6 (G) / 0,8 (G+S, śnieg zachowawczo średniotrwały) [ZAŁ], γ_M = 1,3 (C24) / 1,25 (GL); k_def = 0,8 (kl. użytk. 2), ψ₂,S = 0. Ugięcia graniczne w_net,fin: krokwie i płatwie l/200, nadproża i belki pod szczytem l/300, wsporniki l/150 [ZAŁ wg NA]. Analiza: belki ciągłe MES; krokwie w układzie połaci (q⊥ = q·cos²α); reakcje przekazywane łańcuchem krokwie → płatwie → słupki → fundamenty.

### 5.2 Ustrój przyjęty do sprawdzenia (z modelu)

- Dach główny: krokwie 8×20 C24 co 0,89 m na murłatach (ściany S0-01, S0-03), płatwiach pośrednich B4/B6 20×20 GL24h (y = 1,81 i 4,19) i płatwi kalenicowej B5 12×20 C24 (y = 3,00). Podpory płatwi według modelu: B4 na SL13, SL16, SL19, B5 na SL14, SL17, SL20, B6 na SL15, SL18, SL21. Słupki stoją w szczytach A i D oraz w ścianie C.
- Weranda: krokwie 8×20 co 0,95 m na murłatach B2/B3, płatwiach B7/B8 i płatwi kalenicowej B9. Płatwie werandy oparto na stolcach na belce czołowej B1 i w ścianie S0-01, a ich końce na wieszakach przy płatwiach B4/B5. Kosze przyjęto z krokwi 2×8×20 [ZAŁ].
- Elementy z dopiskiem [ZAŁ] nie są zwymiarowane w koncepcji. Przyjęte wartości to minimum, przy którym układ się zamyka.

### 5.3 Zestawienie wyników

| Poz. | Element | Przekrój | Klasa | η_max | Stan |
|---|---|---|---|---|---|
| `KR-1` | Krokiew dachu głównego 8×20 | 8×20 cm co 0,89 m | C24 | 11% | spełnione |
| `KR-2` | Krokiew werandy 8×20 | 8×20 cm co 0,95 m | C24 | 13% | spełnione |
| `KR-K` | Krokiew koszowa (kosz W; E symetrycznie) | 16×20 cm [ZAŁ: 2×8×20] | C24 | 7% | spełnione |
| `B2` | Murłata werandy (B3 symetrycznie) | 14×20 cm (model) | C24 | 9% | spełnione |
| `B7` | Płatew werandy w osi B (B8 w osi C symetrycznie) | 12×20 cm (model) | C24 | 22% | spełnione |
| `B9` | Płatew kalenicowa werandy | 12×20 cm (model) | C24 | 14% | spełnione |
| `B1` | Belka czołowa werandy (pod szczytem SZ-WER) | 14×20 cm (model) | C24 | 1% | spełnione |
| `B4` | Płatew pośrednia S (oś 4) | 20×20 cm (model) | GL24h | 76% | spełnione |
| `B5` | Płatew kalenicowa (oś 5) | 12×20 cm (model) | C24 | 77% | spełnione |
| `B6` | Płatew pośrednia N (oś 6) | 20×20 cm (model) | GL24h | 90% | spełnione |
| `SL1` | Słup werandy pod B1, B2 | 14×14 cm (model) | C24 | 7% | spełnione |
| `SL2` | Słup werandy pod B1 | 14×14 cm (model) | C24 | 13% | spełnione |
| `SL3` | Słup werandy pod B1 | 14×14 cm (model) | C24 | 5% | spełnione |
| `SL4` | Słup werandy pod B1 | 14×14 cm (model) | C24 | 13% | spełnione |
| `SL5` | Słup werandy pod B1, B3 | 14×14 cm (model) | C24 | 7% | spełnione |
| `SL7` | Stolec na belce B1 pod B7 | 14×14 cm (model) | C24 | 13% | spełnione |
| `SL8` | Stolec na belce B1 pod B9 | 14×14 cm (model) | C24 | 4% | spełnione |
| `SL9` | Stolec na belce B1 pod B8 | 14×14 cm (model) | C24 | 13% | spełnione |
| `SL10` | Słupek w ścianie S0-01 pod B7 | 14×14 cm (model) | C24 | 19% | spełnione |
| `SL11` | Stolec w ścianie S0-01 pod B9 | 14×14 cm (model) | C24 | 11% | spełnione |
| `SL12` | Słupek w ścianie S0-01 pod B8 | 14×14 cm (model) | C24 | 19% | spełnione |
| `SL13` | Stolec w szczycie A pod B4 | 14×14 cm (model) | C24 | 16% | spełnione |
| `SL14` | Słupek w szczycie A pod B5 | 14×14 cm (model) | C24 | 11% | spełnione |
| `SL15` | Słupek w szczycie A pod B6 | 14×14 cm (model) | C24 | 17% | spełnione |
| `SL16` | Słupek w ścianie C pod B4 | 14×14 cm (model) | C24 | 28% | spełnione |
| `SL17` | Słupek w ścianie C pod B5 | 14×14 cm (model) | C24 | 24% | spełnione |
| `SL18` | Słupek w ścianie C pod B6 | 14×14 cm (model) | C24 | 34% | spełnione |
| `SL19` | Stolec w szczycie D pod B4 | 14×14 cm (model) | C24 | 8% | spełnione |
| `SL20` | Słupek w szczycie D pod B5 | 14×14 cm (model) | C24 | 5% | spełnione |
| `SL21` | Stolec w szczycie D pod B6 | 14×14 cm (model) | C24 | 7% | spełnione |
| `N-O0-02` | Nadproże O0-02 w ścianie S0-01 — siła skupiona: stolec SL11 pod B9 | 14×20 cm [ZAŁ] | C24 | 13% | spełnione |
| `N-O0-07` | Nadproże O0-07 w ścianie S0-04 — siła skupiona: stolec SL13 pod B4 | 14×20 cm [ZAŁ] | C24 | 32% | spełnione |
| `N-O0-03` | Nadproże O0-03 w ścianie S0-02 — siła skupiona: stolec SL19 pod B4 | 14×20 cm [ZAŁ] | C24 | 15% | spełnione |
| `N-O0-04` | Nadproże O0-04 w ścianie S0-02 — siła skupiona: stolec SL21 pod B6 | 14×20 cm [ZAŁ] | C24 | 13% | spełnione |
| `N-O0-01` | Nadproże O0-01 w ścianie S0-01 — siła skupiona: krokiew koszowa W | 14×20 cm [ZAŁ] | C24 | 11% | spełnione |
| `N-O0-06` | Nadproże O0-06 w ścianie okapowej S0-03 — krokwie przez murłatę | 14×20 cm [ZAŁ] | C24 | 8% | spełnione |
| `N-O0-05` | Nadproże O0-05 w ścianie okapowej S0-03 — krokwie przez murłatę | 14×20 cm [ZAŁ] | C24 | 5% | spełnione |
| `SC-OK` | Słupek ściany okapowej (S0-03) — krokwie + wiatr | 14×14 co 1,08 m [ZAŁ] | C24 | 10% | spełnione |

### 5.4 Płatwie pośrednie — warianty i decyzja

Przekrój 12×20 C24 z koncepcji nie przenosi przęsła A–C. Słupek w osi B rozwiązywałby problem, ale stałby w pokoju dziennym (płatew S) i w holu przy łazience (płatew N). Przyjęto więc płatew z drewna klejonego bez słupka, o przekroju, który mieści się nad sufitem +2,70.

| Płatew | Wariant | Klasa | Przekrój | η_max | Miarodajne |
|---|---|---|---|---|---|
| B4 | koncepcja: podpory jak w modelu (A–C–D) | C24 | 12×20 | 129% | Ugięcie w_fin |
| B4 | koncepcja + słupek w osi B (x = 3,15) — odrzucony: słup w pokoju dziennym / holu | C24 | 12×20 | 31% | Zginanie σ_m,d |
| B4 | model: bez słupka w osi B — **przyjęty** | GL24h | 20×20 | 76% | Ugięcie w_fin |
| B6 | koncepcja: podpory jak w modelu (A–C–D) | C24 | 12×20 | 153% | Ugięcie w_fin |
| B6 | koncepcja + słupek w osi B (x = 3,15) — odrzucony: słup w pokoju dziennym / holu | C24 | 12×20 | 30% | Zginanie σ_m,d |
| B6 | model: bez słupka w osi B — **przyjęty** | GL24h | 20×20 | 90% | Ugięcie w_fin |

### 5.5 Szczegóły pozycji

**`KR-1` — Krokiew dachu głównego 8×20** · 8×20 cm co 0,89 m, C24 · belka ciągła: 0,59 | 2,40 | 3,58 (rzut od okapu), α = 16,0°

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,77 MPa | 11,08 MPa | 7% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,20 MPa | 1,85 MPa | 11% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 4,1 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 0,2 mm | 9,0 mm | 3% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x/y = 0,00: 1,67; 0,72; x/y = 1,81: 2,04; 0,88; x/y = 3,00: 0,43; 0,19

**`KR-2` — Krokiew werandy 8×20** · 8×20 cm co 0,95 m, C24 · belka ciągła: 0,21 | 2,03 | 3,25 (rzut od okapu), α = 17,6°

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,29 MPa | 14,77 MPa | 9% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,31 MPa | 2,46 MPa | 13% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 1,5 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 0,4 mm | 9,1 mm | 4% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x/y = 1,33: 1,16; 0,51; x/y = 3,15: 2,34; 1,03; x/y = 4,37: 0,42; 0,19

**`KR-K` — Krokiew koszowa (kosz W; E symetrycznie)** · 16×20 cm [ZAŁ: 2×8×20], C24 · rzut 4,84 m, α = 12,0°; podpory: murłata ściany S0-01 (s = 0,80), płatew B4 (s = 3,23), styk kalenic (s = 4,84); obciążenie od krokwi kulawek obu połaci, śnieg μ₂ = 1,25

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,73 MPa | 14,77 MPa | 5% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,18 MPa | 2,46 MPa | 7% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 5,4 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 0,4 mm | 12,2 mm | 3% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: murłata S0-01 (x = 1,65): 1,88; 1,10; płatew B4 (x = 3,29): 1,82; 1,01; styk kalenic (x = 4,37): 0,14; 0,05

*Krokwie koszowe nie są elementami modelu (schemat: belki poziome) — przekrój 2×8×20 [ZAŁ]. Obciążenie od krokwi kulawek jako połowa ich rozpiętości do najbliższej podpory [UPR].*

**`B2` — Murłata werandy (B3 symetrycznie)** · 14×20 cm (model), C24 · wspornik 0,49 m | przęsła 2,17 m — słup SL1 → wieszak przy ścianie S0-01

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,00 MPa | 11,08 MPa | 9% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,16 MPa | 1,85 MPa | 9% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 3,3 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 0,7 mm | 10,9 mm | 7% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: y = −2,30: 2,16; 0,87; y = −0,13: 1,11; 0,44

**`B7` — Płatew werandy w osi B (B8 w osi C symetrycznie)** · 12×20 cm (model), C24 · wspornik 0,49 m | przęsła 2,30 / 1,71 m — stolec SL7 na B1 → słupek SL10 w S0-01 → wieszak na B4

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,94 MPa | 11,08 MPa | 17% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,41 MPa | 1,85 MPa | 22% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 3,3 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 1,1 mm | 11,5 mm | 10% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: y = −2,30: 3,84; 1,63; y = 0,00: 5,55; 2,34; y = 1,71: 0,53; 0,21

*Koniec płatwi werandy na wieszaku stalowym na boku płatwi B4: wierzch 2,842, spód 2,642 (płatew B4: 2,715…2,915). B8 leży dodatkowo na koronie ściany C — przyjęto jak B7 (zachowawczo).*

**`B9` — Płatew kalenicowa werandy** · 12×20 cm (model), C24 · wspornik 0,49 m | przęsła 2,30 / 2,94 m — stolec SL8 na B1 → stolec SL11 nad drzwiami → wieszak na B5

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,51 MPa | 11,08 MPa | 14% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,23 MPa | 1,85 MPa | 12% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 3,3 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 1,4 mm | 14,7 mm | 9% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: y = −2,30: 1,29; 0,51; y = 0,00: 3,29; 1,30; y = 2,94: 1,00; 0,39

**`B1` — Belka czołowa werandy (pod szczytem SZ-WER)** · 14×20 cm (model), C24 · belka ciągła na słupach (przęsła 1,82 | 1,22 | 1,22 | 1,82 m); ciężar szczytu 0,30 kN/m² [ZAŁ]; stolce płatwi werandy nad słupami

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,10 MPa | 11,08 MPa | 1% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,03 MPa | 1,85 MPa | 1% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,0 mm | 6,1 mm | 0% | (7.2), NA [ZAŁ] |

**`B4` — Płatew pośrednia S (oś 4)** · 20×20 cm (model), GL24h · podpory: SL13 (x = 0,00) | SL16 (x = 5,59) | SL19 (x = 8,74); przęsła 5,59 / 3,15 m; wsporniki 0,55 / 0,55 m; siły skupione: kosze (x = 3,29, 5,45), płatwie werandy B7/B8 (x = 3,15, 5,59)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 5,83 MPa | 11,52 MPa | 51% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,66 MPa | 2,24 MPa | 30% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 3,7 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 21,3 mm | 28,0 mm | 76% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x = 0,00: 6,84; 2,74; x = 5,59: 12,01; 4,99; x = 8,74: 3,49; 1,34

**`B5` — Płatew kalenicowa (oś 5)** · 12×20 cm (model), C24 · podpory: SL14 (x = 0,00) | SL17 (x = 5,59) | SL20 (x = 8,74); przęsła 5,59 / 3,15 m; wsporniki 0,55 / 0,55 m; siła skupiona w styku kalenic x = 4,37: płatew B9 + 2 kosze (G 1,3 kN, S 0,5 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 6,15 MPa | 11,08 MPa | 56% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,56 MPa | 1,85 MPa | 30% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 3,7 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 21,4 mm | 28,0 mm | 77% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x = 0,00: 3,19; 1,24; x = 5,59: 7,25; 2,81; x = 8,74: 1,17; 0,46

**`B6` — Płatew pośrednia N (oś 6)** · 20×20 cm (model), GL24h · podpory: SL15 (x = 0,00) | SL18 (x = 5,59) | SL21 (x = 8,74); przęsła 5,59 / 3,15 m; wsporniki 0,55 / 0,55 m

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 7,38 MPa | 11,52 MPa | 64% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,63 MPa | 1,68 MPa | 37% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 3,7 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 25,0 mm | 28,0 mm | 90% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x = 0,00: 7,21; 2,83; x = 5,59: 14,52; 5,67; x = 8,74: 3,16; 1,25

**`SL1` — Słup werandy pod B1, B2** · 14×14 cm (model), C24 · przegubowy, L = 2,26 m (na bloku FB1a); usztywnienie zastrzałami + połączenie z budynkiem [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,04  | 1,00  | 4% | (6.23)/(6.24) |
| Docisk B1 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,12 MPa | 1,73 MPa | 7% | (6.3), l_ef = l + 2·30 mm |
| Docisk B2 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,12 MPa | 1,73 MPa | 7% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 2,48; 0,87

*L_cr = 2,26 m, λ = 56, λ_rel = 0,95, k_c = 0,727; N_Ed = 3,5 kN, M_Ed = 0,15 kNm (wiatr)*

**`SL2` — Słup werandy pod B1** · 14×14 cm (model), C24 · przegubowy, L = 2,26 m (na bloku FB2a); usztywnienie zastrzałami + połączenie z budynkiem [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,05  | 1,00  | 5% | (6.23)/(6.24) |
| Docisk B1 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,22 MPa | 1,73 MPa | 13% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 4,55; 1,63

*L_cr = 2,26 m, λ = 56, λ_rel = 0,95, k_c = 0,727; N_Ed = 7,7 kN, M_Ed = 0,09 kNm (wiatr)*

**`SL3` — Słup werandy pod B1** · 14×14 cm (model), C24 · przegubowy, L = 2,26 m (na bloku FB3a); usztywnienie zastrzałami + połączenie z budynkiem [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,03  | 1,00  | 3% | (6.23)/(6.24) |
| Docisk B1 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,09 MPa | 1,73 MPa | 5% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 1,92; 0,51

*L_cr = 2,26 m, λ = 56, λ_rel = 0,95, k_c = 0,727; N_Ed = 2,6 kN, M_Ed = 0,15 kNm (wiatr)*

**`SL4` — Słup werandy pod B1** · 14×14 cm (model), C24 · przegubowy, L = 2,26 m (na bloku FB4a); usztywnienie zastrzałami + połączenie z budynkiem [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,05  | 1,00  | 5% | (6.23)/(6.24) |
| Docisk B1 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,22 MPa | 1,73 MPa | 13% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 4,55; 1,63

*L_cr = 2,26 m, λ = 56, λ_rel = 0,95, k_c = 0,727; N_Ed = 7,7 kN, M_Ed = 0,09 kNm (wiatr)*

**`SL5` — Słup werandy pod B1, B3** · 14×14 cm (model), C24 · przegubowy, L = 2,26 m (na bloku FB5a); usztywnienie zastrzałami + połączenie z budynkiem [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,04  | 1,00  | 4% | (6.23)/(6.24) |
| Docisk B1 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,12 MPa | 1,73 MPa | 7% | (6.3), l_ef = l + 2·30 mm |
| Docisk B3 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,12 MPa | 1,73 MPa | 7% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 2,48; 0,87

*L_cr = 2,26 m, λ = 56, λ_rel = 0,95, k_c = 0,727; N_Ed = 3,5 kN, M_Ed = 0,15 kNm (wiatr)*

**`SL7` — Stolec na belce B1 pod B7** · 14×14 cm (model), C24 · przegubowy, L = 0,38 m (na belce B1)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,03  | 1,00  | 3% | (6.23)/(6.24) |
| Docisk B7 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,22 MPa | 1,73 MPa | 13% | (6.3), l_ef = l + 2·30 mm |
| Docisk stolca do B1 σ_c,90,d ≤ k_c,90·f_c,90,d | 0,19 MPa | 1,73 MPa | 11% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 3,87; 1,63

*L_cr = 0,38 m, λ = 9, λ_rel = 0,16, k_c = 1,000; N_Ed = 5,2 kN*

**`SL8` — Stolec na belce B1 pod B9** · 14×14 cm (model), C24 · przegubowy, L = 0,77 m (na belce B1)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,01  | 1,00  | 1% | (6.23)/(6.24) |
| Docisk B9 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,08 MPa | 1,73 MPa | 4% | (6.3), l_ef = l + 2·30 mm |
| Docisk stolca do B1 σ_c,90,d ≤ k_c,90·f_c,90,d | 0,07 MPa | 1,73 MPa | 4% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 1,36; 0,51

*L_cr = 0,77 m, λ = 19, λ_rel = 0,32, k_c = 0,995; N_Ed = 1,8 kN*

**`SL9` — Stolec na belce B1 pod B8** · 14×14 cm (model), C24 · przegubowy, L = 0,38 m (na belce B1)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,03  | 1,00  | 3% | (6.23)/(6.24) |
| Docisk B8 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,22 MPa | 1,73 MPa | 13% | (6.3), l_ef = l + 2·30 mm |
| Docisk stolca do B1 σ_c,90,d ≤ k_c,90·f_c,90,d | 0,19 MPa | 1,73 MPa | 11% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 3,87; 1,63

*L_cr = 0,38 m, λ = 9, λ_rel = 0,16, k_c = 1,000; N_Ed = 5,2 kN*

**`SL10` — Słupek w ścianie S0-01 pod B7** · 14×14 cm (model), C24 · przegubowy, L = 2,80 m (od płyty (żebro F1))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,07  | 1,00  | 7% | (6.23)/(6.24) |
| Docisk B7 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,33 MPa | 1,73 MPa | 19% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 5,79; 2,34

*L_cr = 2,80 m, λ = 69, λ_rel = 1,18, k_c = 0,561; N_Ed = 7,8 kN*

**`SL11` — Stolec w ścianie S0-01 pod B9** · 14×14 cm (model), C24 · przegubowy, L = 0,73 m (na nadprożu otworu O0-02)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,02  | 1,00  | 2% | (6.23)/(6.24) |
| Docisk B9 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,19 MPa | 1,73 MPa | 11% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 3,35; 1,30

*L_cr = 0,73 m, λ = 18, λ_rel = 0,31, k_c = 0,999; N_Ed = 4,5 kN*

**`SL12` — Słupek w ścianie S0-01 pod B8** · 14×14 cm (model), C24 · przegubowy, L = 2,80 m (od płyty (żebro F1))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,07  | 1,00  | 7% | (6.23)/(6.24) |
| Docisk B8 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,33 MPa | 1,73 MPa | 19% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 5,79; 2,34

*L_cr = 2,80 m, λ = 69, λ_rel = 1,18, k_c = 0,561; N_Ed = 7,8 kN*

**`SL13` — Stolec w szczycie A pod B4** · 14×14 cm (model), C24 · przegubowy, L = 0,42 m (na nadprożu otworu O0-07)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,05  | 1,00  | 5% | (6.23)/(6.24) |
| Docisk B4 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,33 MPa | 2,10 MPa | 16% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 6,88; 2,74

*L_cr = 0,42 m, λ = 10, λ_rel = 0,17, k_c = 1,000; N_Ed = 9,3 kN*

**`SL14` — Słupek w szczycie A pod B5** · 14×14 cm (model), C24 · przegubowy, L = 3,22 m (od płyty (żebro F4))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,05  | 1,00  | 5% | (6.23)/(6.24) |
| Docisk B5 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,19 MPa | 1,73 MPa | 11% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 3,46; 1,24

*L_cr = 3,22 m, λ = 80, λ_rel = 1,35, k_c = 0,454; N_Ed = 4,7 kN*

**`SL15` — Słupek w szczycie A pod B6** · 14×14 cm (model), C24 · przegubowy, L = 2,88 m (od płyty (żebro F4))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,10  | 1,00  | 10% | (6.23)/(6.24) |
| Docisk B6 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,36 MPa | 2,10 MPa | 17% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 7,45; 2,83

*L_cr = 2,88 m, λ = 71, λ_rel = 1,21, k_c = 0,541; N_Ed = 10,1 kN*

**`SL16` — Słupek w ścianie C pod B4** · 14×14 cm (model), C24 · przegubowy, L = 2,88 m (od płyty (żebro F5))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,16  | 1,00  | 16% | (6.23)/(6.24) |
| Docisk B4 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,59 MPa | 2,10 MPa | 28% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 12,25; 4,99

*L_cr = 2,88 m, λ = 71, λ_rel = 1,21, k_c = 0,541; N_Ed = 16,5 kN*

**`SL17` — Słupek w ścianie C pod B5** · 14×14 cm (model), C24 · przegubowy, L = 3,22 m (od płyty (żebro F5))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,12  | 1,00  | 12% | (6.23)/(6.24) |
| Docisk B5 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,42 MPa | 1,73 MPa | 24% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 7,51; 2,81

*L_cr = 3,22 m, λ = 80, λ_rel = 1,35, k_c = 0,454; N_Ed = 10,1 kN*

**`SL18` — Słupek w ścianie C pod B6** · 14×14 cm (model), C24 · przegubowy, L = 2,88 m (od płyty (żebro F5))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,19  | 1,00  | 19% | (6.23)/(6.24) |
| Docisk B6 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,71 MPa | 2,10 MPa | 34% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 14,76; 5,67

*L_cr = 2,88 m, λ = 71, λ_rel = 1,21, k_c = 0,541; N_Ed = 19,9 kN*

**`SL19` — Stolec w szczycie D pod B4** · 14×14 cm (model), C24 · przegubowy, L = 0,42 m (na nadprożu otworu O0-03)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,03  | 1,00  | 3% | (6.23)/(6.24) |
| Docisk B4 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,17 MPa | 2,10 MPa | 8% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 3,53; 1,34

*L_cr = 0,42 m, λ = 10, λ_rel = 0,17, k_c = 1,000; N_Ed = 4,8 kN*

**`SL20` — Słupek w szczycie D pod B5** · 14×14 cm (model), C24 · przegubowy, L = 3,22 m (od płyty (żebro F2))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,02  | 1,00  | 2% | (6.23)/(6.24) |
| Docisk B5 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,08 MPa | 1,73 MPa | 5% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 1,43; 0,46

*L_cr = 3,22 m, λ = 80, λ_rel = 1,35, k_c = 0,454; N_Ed = 1,9 kN*

**`SL21` — Stolec w szczycie D pod B6** · 14×14 cm (model), C24 · przegubowy, L = 0,42 m (na nadprożu otworu O0-04)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,02  | 1,00  | 2% | (6.23)/(6.24) |
| Docisk B6 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,15 MPa | 2,10 MPa | 7% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 3,19; 1,25

*L_cr = 0,42 m, λ = 10, λ_rel = 0,17, k_c = 1,000; N_Ed = 4,3 kN*

**`N-O0-02` — Nadproże O0-02 w ścianie S0-01 — siła skupiona: stolec SL11 pod B9** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,16 m, siła w odległości 0,57 m od podpory (G 3,3 kN, S 1,3 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,43 MPa | 11,08 MPa | 13% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,19 MPa | 1,85 MPa | 10% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,2 mm | 3,9 mm | 6% | (7.2), NA [ZAŁ] |

**`N-O0-07` — Nadproże O0-07 w ścianie S0-04 — siła skupiona: stolec SL13 pod B4** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,44 m, siła w odległości 0,61 m od podpory (G 6,9 kN, S 2,7 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 3,55 MPa | 11,08 MPa | 32% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,43 MPa | 1,85 MPa | 24% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,9 mm | 4,8 mm | 19% | (7.2), NA [ZAŁ] |

**`N-O0-03` — Nadproże O0-03 w ścianie S0-02 — siła skupiona: stolec SL19 pod B4** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,44 m, siła w odległości 0,99 m od podpory (G 3,5 kN, S 1,3 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,63 MPa | 11,08 MPa | 15% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,27 MPa | 1,85 MPa | 15% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,4 mm | 4,8 mm | 8% | (7.2), NA [ZAŁ] |

**`N-O0-04` — Nadproże O0-04 w ścianie S0-02 — siła skupiona: stolec SL21 pod B6** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,44 m, siła w odległości 0,45 m od podpory (G 3,2 kN, S 1,2 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,47 MPa | 11,08 MPa | 13% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,24 MPa | 1,85 MPa | 13% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,4 mm | 4,8 mm | 8% | (7.2), NA [ZAŁ] |

**`N-O0-01` — Nadproże O0-01 w ścianie S0-01 — siła skupiona: krokiew koszowa W** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,44 m, siła w odległości 0,25 m od podpory (G 1,9 kN, S 1,1 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,88 MPa | 14,77 MPa | 6% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,26 MPa | 2,46 MPa | 11% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,2 mm | 4,8 mm | 3% | (7.2), NA [ZAŁ] |

**`N-O0-06` — Nadproże O0-06 w ścianie okapowej S0-03 — krokwie przez murłatę** · 14×20 cm [ZAŁ], C24 · L = 1,44 m, q z reakcji krokwi

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,75 MPa | 11,08 MPa | 7% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,15 MPa | 1,85 MPa | 8% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,2 mm | 4,8 mm | 5% | (7.2), NA [ZAŁ] |

**`N-O0-05` — Nadproże O0-05 w ścianie okapowej S0-03 — krokwie przez murłatę** · 14×20 cm [ZAŁ], C24 · L = 0,79 m, q z reakcji krokwi

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,22 MPa | 11,08 MPa | 2% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,08 MPa | 1,85 MPa | 5% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,0 mm | 2,6 mm | 1% | (7.2), NA [ZAŁ] |

**`SC-OK` — Słupek ściany okapowej (S0-03) — krokwie + wiatr** · 14×14 co 1,08 m [ZAŁ], C24 · L = 2,35 m; w = 0,56 kN/m² (strefa D, kat. II)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,10  | 1,00  | 10% | (6.23)/(6.24) |

*L_cr = 2,35 m, λ = 58, λ_rel = 0,99, k_c = 0,698; N_Ed = 4,3 kN, M_Ed = 0,63 kNm (wiatr)*

### 5.6 Usztywnienie budynku (tarcze ścian)

| Kierunek wiatru | A [m²] | F_d [kN] | Σ L ścian bez otworów [m] | Zapotrzebowanie [kN/m] |
|---|---|---|---|---|
| wiatr na ścianę podłużną (N/S) → ściany szczytowe S0-02, S0-04 + ściana C | 27,2 | 24,4 | 12,28 | 1,99 |
| wiatr na szczyt (E/W) → ściany S0-01, S0-03 | 18,9 | 17,0 | 13,21 | 1,28 |

Nośność tarczowa ścian z poszyciem DWD 16 mm — do potwierdzenia wg ETA producenta płyty i łączników (c_pe,D − c_pe,E = 1,1 [UPR]).

### 5.7 Punkty podparcia na ścianach (stolce, końce płatwi, kosze)

| Ściana | Element podpierany | x; y [m] | G_k [kN] | S_k [kN] | Pod spodem |
|---|---|---|---|---|---|
| S0-01 | słupek SL10 pod B7 | 3,15; 0,00 | 5,8 | 2,3 | słupek ściany (pełny odcinek) |
| S0-01 | stolec SL11 pod B9 | 4,37; 0,00 | 3,3 | 1,3 | **otwór O0-02** (drzwi zewn, 1,02 m) → nadproże |
| S0-01 | słupek SL12 pod B8 | 5,59; 0,00 | 5,8 | 2,3 | słupek ściany (pełny odcinek) |
| S0-04 | stolec SL13 pod B4 | 0,00; 1,81 | 6,9 | 2,7 | **otwór O0-07** (okno, 1,30 m) → nadproże |
| S0-04 | słupek SL14 pod B5 | 0,00; 3,00 | 3,5 | 1,2 | słupek ściany (pełny odcinek) |
| S0-04 | słupek SL15 pod B6 | 0,00; 4,19 | 7,4 | 2,8 | słupek ściany (pełny odcinek) |
| S0-05 | słupek SL16 pod B4 | 5,59; 1,81 | 12,2 | 5,0 | słupek ściany (pełny odcinek) |
| S0-05 | słupek SL17 pod B5 | 5,59; 3,00 | 7,5 | 2,8 | słupek ściany (pełny odcinek) |
| S0-05 | słupek SL18 pod B6 | 5,59; 4,19 | 14,8 | 5,7 | słupek ściany (pełny odcinek) |
| S0-02 | stolec SL19 pod B4 | 8,74; 1,81 | 3,5 | 1,3 | **otwór O0-03** (okno, 1,30 m) → nadproże |
| S0-02 | słupek SL20 pod B5 | 8,74; 3,00 | 1,4 | 0,5 | słupek ściany (pełny odcinek) |
| S0-02 | stolec SL21 pod B6 | 8,74; 4,19 | 3,2 | 1,2 | **otwór O0-04** (okno, 1,30 m) → nadproże |
| S0-01 | krokiew koszowa W | 1,65; 0,00 | 1,9 | 1,1 | **otwór O0-01** (okno, 1,30 m) → nadproże |
| S0-01 | krokiew koszowa E | 7,09; 0,00 | 1,9 | 1,1 | słupek ściany (pełny odcinek) |

## 6. Ogólny silnik obliczeń `lamela.obliczenia.konstrukcja` — nie stosować

Silnik obliczeń repozytorium zakłada budynek murowano-żelbetowy. Jego wyniki **nie dotyczą tego budynku**, bo:

- liczy nadproża jako żelbetowe, a ściany jako murowe (PN-EN 1996);
- nie prowadzi obciążeń dachu spadzistego przez krokwie i płatwie do słupków;
- przyjmuje strefę śniegową 2 i D_min = 1,0 m z innego projektu (dla Lubrzy: strefa I, h_z = 0,8 m — §4).

W pierwszej wersji modelu trafny był tylko jego wniosek o zbyt płytkich blokach werandy. Skorygowano je w wersji 0.2.

## 7. Dalsze kroki

1. Projekt konstrukcji z obliczeniami połączeń:
   - wieszaki płatwi werandy przy płatwiach głównych;
   - stolce na nadprożach;
   - kotwy słupów werandy i podwalin;
   - zastrzały werandy, krokwie koszowe, kleszcze.
2. Nośność tarczowa ścian: potwierdzić z ETA płyty DWD albo dodać poszycie OSB (§5.6).
3. Opinia geotechniczna, a po niej sprawdzenie bloków i żeber na rzeczywistym gruncie.
4. Ścianki S0-07 i S0-08 pod płatwią: szczelina ugięciowa i mocowanie przesuwne.
5. Po każdej zmianie modelu ponownie wygenerować rysunki, IFC i tę weryfikację (README → „Odtworzenie”).
