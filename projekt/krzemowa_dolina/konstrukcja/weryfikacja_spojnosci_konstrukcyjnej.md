# Weryfikacja spójności konstrukcyjnej — Dom w Krzemowej Dolinie

Model `budynek.yaml` w. 0.3 (2026-12-08) · koncepcja Inwestora (skany 11.11.2026: rzut, fundamenty, więźba, przekrój) · wygenerowano 2026-12-08 skryptem `tools/krzemowa_dolina/weryfikacja_konstrukcji.py`

> **Charakter dokumentu:** weryfikacja spójności koncepcji i modelu (drogi obciążeń, podparcia, zgodność rysunków) z orientacyjnym sprawdzeniem nośności. To nie jest projekt konstrukcji — wymaga weryfikacji i podpisu konstruktora z uprawnieniami. [ZAŁ] — założenie, [UPR] — uproszczenie.

## 1. Wynik

**Ustalenia:** 0 krytyczne (A), 6 istotne (B), 5 drobne (C). **Kontrole modelu:** 105 OK, 4 uwag, 0 błędów.

Najważniejsze:

1. **Model odwzorowuje ustrój nośny z koncepcji.** Dach jest płatwiowo-kleszczowy: płatew kalenicowa B5, płatwie pośrednie B4/B6 i 9 słupków lub stolców w szczytach i w ścianie C. Na werandzie płatwie B7/B8/B9 stoją na stolcach, a murłaty i belka czołowa na słupach. Każda belka ma w modelu jawnie zapisane podpory. Rysunki, model 3D i IFC wygenerowano ponownie.
2. **Płatwie pośrednie z drewna klejonego GL28h 20×24 zamiast 12×20 z koncepcji** przenoszą przęsło 5,59 m bez słupa w pokoju dziennym (η = 32% / 38%). Spód płatwi +2,675 = sufit +2,66. Płatew kalenicowa 12×20 C24: η = 65%. Krokwie: η = 9% (dach główny) / 10% (weranda). Wszystkie sprawdzone pozycje spełniają warunki.
3. **Posadowienie v0.3:** płyta PF1 ocieplona (XPS pod płytą, opaska przeciwmrozowa) — docisk do XPS η = 71%. Weranda na stopach 50×50×25 z trzonami 30×30 (spód −1,30): D = 0,81…0,85 m ≥ h_z = 0,80 m (teren projektowany), docisk η = 40% (q_Rd [ZAŁ]), stopy pomostu η = 62%. Tarcze ścian z OSB/3: η = 37% / 19%.
4. **Zastrzały werandy nie są elementem modelu** (tylko wizualizacja). Przy przyjętych 10×10 w przęsłach skrajnych η = 53% — trzeba je wprowadzić do modelu i rysunków. W projekcie konstrukcji zostaje też: węzły (wieszaki płatwi werandy, stolce na nadprożach, łańcuch kotwień na ssanie), krokwie koszowe, kotwy tarcz i opinia geotechniczna z ZWG (ustalenia B i C).

### 1.1 Korekty w modelu w. 0.3 (audyt przed zgłoszeniem) — wpływ na konstrukcję

- Ściana SZ1: płyta WF 160 od zewnątrz zamiast DWD 16, OSB/3 15 mm od wewnątrz jako tarcza, słupki 6×14 co ≤ 0,625 m; ciężar z warstw modelu 0,75 kN/m². Ściana C (SW1) też z OSB/3.
- Dach DSP1: WF 80 nad krokwiami + membrana, kontrłaty 40×60; pokrycie: dachówka ceramiczna płaska zakładkowa 0,50 kN/m² (zamiast karpiówki 0,95 kN/m² — wymaga ≈ 30°). Spód krokwi bez zmian; okap +2,58, kalenica +3,65, połacie werandy 18,2°. Ciężar dachu: 0,948 kN/m² połaci (dom), 0,746 kN/m² (weranda, okapy).
- Posadowienie: płyta PF1 ŻB 20 cm ocieplona (wierzch −0,095, XPS 2×10, pospółka 30 cm, opaska XPS) zamiast płyty z żebrami — słupki i ściany stoją bezpośrednio na płycie (§4.3). ±0,00 = 81,80 m n.p.m. (v0.2: 81,55); teren projektowany −0,45.
- Weranda: słupy 14×14 od +0,13 na podstawach stalowych RK 100×100×5 (SL22–SL26) z trzonów stóp 50×50 (spód −1,30) zamiast bloków; pomost 24,5 cm na legarach (przedni na wspornikach podstaw, tylny na stopach FP).
- Stolce nad oknami i drzwiami stoją na nadprożach 14×20 (spód stolca = nadproże + 0,20). Bez zmian w v0.3: więźba (krokwie 8×20, płatwie, słupki), podpory belek i schemat werandy z wersji 0.2.

| # | Waga | Temat | Ustalenie | Zalecenie | Odn. |
|---|---|---|---|---|---|
| 1 | **B** | Ssanie wiatru na dach werandy — łańcuch kotwień (K-B5) | c_p,net −1,55 (krawędź czołowa −2,06): W↑ do 3,1 kN na słup (SL4, A = 3,62 m²). Ciężar dachu nie równoważy ssania — siła w połączeniu słup ↔ podstawa T_d = 2,0 kN. Stopa z trzonem i gruntem: 0,9·G − 1,5·W↑ ≥ 2,5 kN; przy wyporze wody (ZWG w poziomie terenu) 0,7 kN. | Ciągły łańcuch kotwień: krokiew ↔ murłata/B1 (łączniki krokwiowe), B1 ↔ słup, słup ↔ podstawa (trzpień lub blachy z łącznikami na rozciąganie), podstawa ↔ trzon (kotwy wklejane). | §4.2 |
| 2 | **B** | Siły skupione na nadprożach | Słupki pod płatwiami wypadają nad otworami O0-02, O0-03, O0-04, O0-07 (jak w koncepcji); w modelu stoją na nadprożach 14×20 (stolce). Nad otworem O0-01 opiera się krokiew koszowa. Nadproża w koncepcji niezwymiarowane. | Nadproża 14×20 C24 wystarczają (η ≤ 27%) — podwójne słupki przy ościeżach, połączenie stolca / kosza z nadprożem (kotwy, płytki, wieszak); wrysować w projekcie konstrukcji. | §5 poz. N-… |
| 3 | **B** | Węzły płatwi werandy z płatwiami głównymi | Końce płatwi werandy dochodzą do lica płatwi głównych: B7 → B4, B8 → B4, B9 → B5 (różne poziomy spodów, §2). Siły w węzłach — §5 (reakcje). | Zaprojektować wieszaki stalowe (np. belkowe z blachą ≥ 2 mm, łączniki wg ETA) lub wymiany; sprawdzić docisk i rozwarstwienie płatwi głównej od siły z wieszaka. | §2, §5 |
| 4 | **B** | Krokwie koszowe — wymiar przyjęty, poza modelem | Kosz (rzut 4,95 m) opiera się na murłacie S0-01, na płatwi B4 i w styku kalenic. Przy 2×8×20: η = 6%. Schemat modelu nie opisuje belek pochyłych — kosze są w warstwie zastępczej połaci. | Zwymiarować krokwie koszowe w projekcie konstrukcji (min. 2×8×20 łączone gwoździami/śrubami). | §5 poz. KR-K |
| 5 | **B** | Zastrzały werandy — brak w modelu | Słupy werandy stoją przegubowo na podstawach stalowych; wzdłuż B1 bez zastrzałów weranda jest mechanizmem (K-B4). Zastrzały 10×10 w przęsłach skrajnych (geometria z wizualizacji) z siłą H_k = 3,6 kN: η = 53%; podstawa RK 100×100×5 [model]: η = 13%. | Dodać zastrzały do modelu (rysunki KD-AR, IFC) i do PT; połączenia zastrzał–słup i zastrzał–belka (wręby + śruby/łączniki na rozciąganie przy zmianie kierunku wiatru). | §5 poz. ZS-1, ST-1 |
| 6 | **B** | Brak danych geotechnicznych, płytka woda gruntowa | Opór podłoża pod stopami werandy q_Rd = 150 kPa i XPS na pospółce zagęszczonej przyjęte [ZAŁ]; teren: pierwszy poziom wodonośny ≤ 1 m p.p.t. (ONGEO) — spód stóp −1,30 może być pod ZWG. | Opinia geotechniczna (kat. I) z ZWG przed projektem budowlanym; przy ZWG nad spodem stóp — wypór (§4.2), drenaż opaskowy i warstwa odcinająca pod płytą. | §4 |
| 7 | **C** | Usztywnienie (tarcze) ścian szkieletowych — OSB/3 15 mm | Metoda A (PN-EN 1995-1-1 9.2.4.2), gwoździe 2,8×60 co 75 mm [ZAŁ]: η = 37% (szczyty + ściana C) i 19% (ściany podłużne). Siła w kotwie narożnej do 6,7 kN. | W PT: rozstaw gwoździ na obwodzie arkuszy, kotwy narożne (hold-down) na końcach pasm, kotwy podwalin na ścinanie, tarcza dachu (WF 80 nie jest tarczą — wiatrownice / stężenia połaci). | §5.6 |
| 8 | **C** | Docisk płyty do XPS pod słupkami i ścianami | Rozkład 45° przez płytę 20 cm: σ_d do 93 kPa (SL18) wobec f_cd = 130 kPa [ZAŁ] (η = 71%). | Potwierdzić w PT (płyta sprężysta na podłożu, przebicie pod słupkami, zbrojenie pasm pod ścianami). | §4.3 |
| 9 | **C** | Ścianka S0-07 pod płatwią B6 | Ścianka działowa stoi pod płatwią B6 bez słupka (podpory płatwi: A–C–D); ugięcie końcowe płatwi nad ścianką do 10,0 mm. | Szczelina pod sufitem ≥ 10 mm i mocowanie przesuwne ścianki (kątowniki z otworem fasolowym) — ścianka nie może podpierać płatwi. | §2, §5 |
| 10 | **C** | Ścianka S0-08 pod płatwią B6 | Ścianka działowa stoi pod płatwią B6 bez słupka (podpory płatwi: A–C–D); ugięcie końcowe płatwi nad ścianką do 10,0 mm. | Szczelina pod sufitem ≥ 10 mm i mocowanie przesuwne ścianki (kątowniki z otworem fasolowym) — ścianka nie może podpierać płatwi. | §2, §5 |
| 11 | **C** | Wieszaki B2/B3 przy ścianie S0-01 | Murłaty werandy dochodzą do lica ściany poniżej jej korony — oparcie wyłącznie na łączniku. | Wieszak stalowy do słupka ściany lub słupek pod belką w ścianie; reakcja G 0,7 kN + S 0,4 kN. | §5 poz. B2 |

## 2. Spójność geometryczna modelu (kontrole automatyczne)

| Grupa | Element | Kontrola | Wartość w modelu | Wymaganie | Stan | Uwagi |
|---|---|---|---|---|---|---|
| Słupy | `SL1` | Słup werandy na podstawie stalowej SL22 | spód słupa 0,13 = wierzch SL22; nad pomostem 15 cm | oś i rzędna zgodne; drewno ≥ 15 cm nad pomostem | OK |  |
| Słupy | `SL2` | Słup werandy na podstawie stalowej SL23 | spód słupa 0,13 = wierzch SL23; nad pomostem 15 cm | oś i rzędna zgodne; drewno ≥ 15 cm nad pomostem | OK |  |
| Słupy | `SL3` | Słup werandy na podstawie stalowej SL24 | spód słupa 0,13 = wierzch SL24; nad pomostem 15 cm | oś i rzędna zgodne; drewno ≥ 15 cm nad pomostem | OK |  |
| Słupy | `SL4` | Słup werandy na podstawie stalowej SL25 | spód słupa 0,13 = wierzch SL25; nad pomostem 15 cm | oś i rzędna zgodne; drewno ≥ 15 cm nad pomostem | OK |  |
| Słupy | `SL5` | Słup werandy na podstawie stalowej SL26 | spód słupa 0,13 = wierzch SL26; nad pomostem 15 cm | oś i rzędna zgodne; drewno ≥ 15 cm nad pomostem | OK |  |
| Słupy | `SL6` | Element ustroju? | STAL_KOMIN, z 2,45…4,05 | — | INFO | Komin systemowy zapisany jako „słup” — nie jest elementem ustroju nośnego; przejście przez połać N wymaga wymianu i odstępu od drewna wg DTR komina. |
| Słupy | `SL7` | Stolec na belce B1 | spód stolca 2,25 = wierzch B1 | równe | OK |  |
| Słupy | `SL8` | Stolec na belce B1 | spód stolca 2,25 = wierzch B1 | równe | OK |  |
| Słupy | `SL9` | Stolec na belce B1 | spód stolca 2,25 = wierzch B1 | równe | OK |  |
| Słupy | `SL10` | Słupek w ścianie S0-01 — oparcie | wierzch płyty −0,095, w obrysie PF1 | płyta ocieplona pod słupkiem | OK | Siła skupiona na płycie — docisk do XPS (§4.3); przebicie płyty — w PT. |
| Słupy | `SL11` | Stolec w ścianie S0-01 — oparcie | nadproże otworu O0-02 (1,02 m), wierzch 2,30 | nadproże 14×20 pod stolcem | OK | Nadproże obciążone siłą skupioną — §5 poz. N-… |
| Słupy | `SL12` | Słupek w ścianie S0-01 — oparcie | wierzch płyty −0,095, w obrysie PF1 | płyta ocieplona pod słupkiem | OK | Siła skupiona na płycie — docisk do XPS (§4.3); przebicie płyty — w PT. |
| Słupy | `SL13` | Stolec w ścianie S0-04 — oparcie | nadproże otworu O0-07 (1,30 m), wierzch 2,30 | nadproże 14×20 pod stolcem | OK | Nadproże obciążone siłą skupioną — §5 poz. N-… |
| Słupy | `SL14` | Słupek w ścianie S0-04 — oparcie | wierzch płyty −0,095, w obrysie PF1 | płyta ocieplona pod słupkiem | OK | Siła skupiona na płycie — docisk do XPS (§4.3); przebicie płyty — w PT. |
| Słupy | `SL15` | Słupek w ścianie S0-04 — oparcie | wierzch płyty −0,095, w obrysie PF1 | płyta ocieplona pod słupkiem | OK | Siła skupiona na płycie — docisk do XPS (§4.3); przebicie płyty — w PT. |
| Słupy | `SL16` | Słupek w ścianie S0-05 — oparcie | wierzch płyty −0,095, w obrysie PF1 | płyta ocieplona pod słupkiem | OK | Siła skupiona na płycie — docisk do XPS (§4.3); przebicie płyty — w PT. |
| Słupy | `SL17` | Słupek w ścianie S0-05 — oparcie | wierzch płyty −0,095, w obrysie PF1 | płyta ocieplona pod słupkiem | OK | Siła skupiona na płycie — docisk do XPS (§4.3); przebicie płyty — w PT. |
| Słupy | `SL18` | Słupek w ścianie S0-05 — oparcie | wierzch płyty −0,095, w obrysie PF1 | płyta ocieplona pod słupkiem | OK | Siła skupiona na płycie — docisk do XPS (§4.3); przebicie płyty — w PT. |
| Słupy | `SL19` | Stolec w ścianie S0-02 — oparcie | nadproże otworu O0-03 (1,30 m), wierzch 2,30 | nadproże 14×20 pod stolcem | OK | Nadproże obciążone siłą skupioną — §5 poz. N-… |
| Słupy | `SL20` | Słupek w ścianie S0-02 — oparcie | wierzch płyty −0,095, w obrysie PF1 | płyta ocieplona pod słupkiem | OK | Siła skupiona na płycie — docisk do XPS (§4.3); przebicie płyty — w PT. |
| Słupy | `SL21` | Stolec w ścianie S0-02 — oparcie | nadproże otworu O0-04 (1,30 m), wierzch 2,30 | nadproże 14×20 pod stolcem | OK | Nadproże obciążone siłą skupioną — §5 poz. N-… |
| Słupy | `SL22` | Podstawa stalowa RK 100x100x5 — oparcie | spód −0,30 = wierzch trzonu FS1T (30×30); trzon na stopie FS1 50×50, spód −1,30 | trzon → stopa w osi słupa | OK |  |
| Słupy | `SL23` | Podstawa stalowa RK 100x100x5 — oparcie | spód −0,30 = wierzch trzonu FS2T (30×30); trzon na stopie FS2 50×50, spód −1,30 | trzon → stopa w osi słupa | OK |  |
| Słupy | `SL24` | Podstawa stalowa RK 100x100x5 — oparcie | spód −0,30 = wierzch trzonu FS3T (30×30); trzon na stopie FS3 50×50, spód −1,30 | trzon → stopa w osi słupa | OK |  |
| Słupy | `SL25` | Podstawa stalowa RK 100x100x5 — oparcie | spód −0,30 = wierzch trzonu FS4T (30×30); trzon na stopie FS4 50×50, spód −1,30 | trzon → stopa w osi słupa | OK |  |
| Słupy | `SL26` | Podstawa stalowa RK 100x100x5 — oparcie | spód −0,30 = wierzch trzonu FS5T (30×30); trzon na stopie FS5 50×50, spód −1,30 | trzon → stopa w osi słupa | OK |  |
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
| Belki | `B2` | Podparcie wg modelu (`podpory`) | słup SL1; wieszak przy S0-01; wsporniki 0,43 / 0,00 m | pod osią belki, rzędne zgodne | uwaga | Koniec belki przy licu ściany S0-01, wierzch 2,250 — 10 cm poniżej korony: oparcie tylko przez wieszak stalowy do słupka ściany (lub słupek pod belką). |
| Belki | `B3` | Podparcie wg modelu (`podpory`) | słup SL5; wieszak przy S0-01; wsporniki 0,43 / 0,00 m | pod osią belki, rzędne zgodne | uwaga | Koniec belki przy licu ściany S0-01, wierzch 2,250 — 10 cm poniżej korony: oparcie tylko przez wieszak stalowy do słupka ściany (lub słupek pod belką). |
| Belki | `B4` | Podparcie wg modelu (`podpory`) | słup SL13; słup SL16; słup SL19; wsporniki 0,63 / 0,63 m | pod osią belki, rzędne zgodne | OK |  |
| Belki | `B5` | Podparcie wg modelu (`podpory`) | słup SL14; słup SL17; słup SL20; wsporniki 0,63 / 0,63 m | pod osią belki, rzędne zgodne | OK |  |
| Belki | `B6` | Podparcie wg modelu (`podpory`) | słup SL15; słup SL18; słup SL21; wsporniki 0,63 / 0,63 m | pod osią belki, rzędne zgodne | OK |  |
| Belki | `B7` | Podparcie wg modelu (`podpory`) | słup SL7; słup SL10; wieszak na B4; wsporniki 0,43 / 0,00 m | pod osią belki, rzędne zgodne | OK | Koniec przy licu B4: wieszak stalowy na boku B4 (spód 2,650 / 2,675, wierzch 2,850 / 2,915). |
| Belki | `B8` | Podparcie wg modelu (`podpory`) | słup SL9; słup SL12; korona S0-05; wieszak na B4; wsporniki 0,43 / 0,00 m | pod osią belki, rzędne zgodne | OK | Koniec przy licu B4: wieszak stalowy na boku B4 (spód 2,650 / 2,675, wierzch 2,850 / 2,915). |
| Belki | `B9` | Podparcie wg modelu (`podpory`) | słup SL8; słup SL11; wieszak na B5; wsporniki 0,43 / 0,00 m | pod osią belki, rzędne zgodne | OK | Koniec przy licu B5: wieszak stalowy na boku B5 (spód 3,051 / 3,056, wierzch 3,251 / 3,256). |
| Belki | `B2` | Zasięg pod okap szczytu werandy | koniec y = −2,73; okap y = −2,83 | do krawędzi okapu (więźba) | OK |  |
| Belki | `B3` | Zasięg pod okap szczytu werandy | koniec y = −2,73; okap y = −2,83 | do krawędzi okapu (więźba) | OK |  |
| Belki | `B7` | Zasięg pod okap szczytu werandy | koniec y = −2,73; okap y = −2,83 | do krawędzi okapu (więźba) | OK |  |
| Belki | `B8` | Zasięg pod okap szczytu werandy | koniec y = −2,73; okap y = −2,83 | do krawędzi okapu (więźba) | OK |  |
| Belki | `B9` | Zasięg pod okap szczytu werandy | koniec y = −2,73; okap y = −2,83 | do krawędzi okapu (więźba) | OK |  |
| Fundamenty | `S0-01` | Ściana nośna na płycie PF1 (w obrysie, odległość od krawędzi) | szkielet 14 cm w obrysie; lico szkieletu od krawędzi płyty 5,9 cm | w obrysie; ≥ 5 cm (kotwy podwaliny) | OK | Płyta ocieplona bez żeber — obciążenie liniowe przez płytę na XPS (§4.3); kotwy podwaliny z odległością od krawędzi wg ETA kotwy. |
| Fundamenty | `S0-02` | Ściana nośna na płycie PF1 (w obrysie, odległość od krawędzi) | szkielet 14 cm w obrysie; lico szkieletu od krawędzi płyty 5,9 cm | w obrysie; ≥ 5 cm (kotwy podwaliny) | OK | Płyta ocieplona bez żeber — obciążenie liniowe przez płytę na XPS (§4.3); kotwy podwaliny z odległością od krawędzi wg ETA kotwy. |
| Fundamenty | `S0-03` | Ściana nośna na płycie PF1 (w obrysie, odległość od krawędzi) | szkielet 14 cm w obrysie; lico szkieletu od krawędzi płyty 5,9 cm | w obrysie; ≥ 5 cm (kotwy podwaliny) | OK | Płyta ocieplona bez żeber — obciążenie liniowe przez płytę na XPS (§4.3); kotwy podwaliny z odległością od krawędzi wg ETA kotwy. |
| Fundamenty | `S0-04` | Ściana nośna na płycie PF1 (w obrysie, odległość od krawędzi) | szkielet 14 cm w obrysie; lico szkieletu od krawędzi płyty 5,9 cm | w obrysie; ≥ 5 cm (kotwy podwaliny) | OK | Płyta ocieplona bez żeber — obciążenie liniowe przez płytę na XPS (§4.3); kotwy podwaliny z odległością od krawędzi wg ETA kotwy. |
| Fundamenty | `S0-05` | Ściana nośna na płycie PF1 (w obrysie, odległość od krawędzi) | szkielet 14 cm w obrysie; lico szkieletu od krawędzi płyty 12,9 cm | w obrysie; ≥ 5 cm (kotwy podwaliny) | OK | Ściana wewnętrzna na płycie bez żebra — docisk do XPS (§4.3), zginanie płyty w PT. |
| Ściany | `S0-01` | Słupki pod płatwiami w ścianie | SL10, SL11, SL12; SZ1 40,3 cm, warstwa konstr. 14 cm | słupek 14×14 w warstwie | OK |  |
| Ściany | `S0-04` | Słupki pod płatwiami w ścianie | SL13, SL14, SL15; SZ1 40,3 cm, warstwa konstr. 14 cm | słupek 14×14 w warstwie | OK |  |
| Ściany | `S0-05` | Słupki pod płatwiami w ścianie | SL16, SL17, SL18; SW1 17,9 cm, warstwa konstr. 14 cm | słupek 14×14 w warstwie | OK |  |
| Ściany | `S0-02` | Słupki pod płatwiami w ścianie | SL19, SL20, SL21; SZ1 40,3 cm, warstwa konstr. 14 cm | słupek 14×14 w warstwie | OK |  |
| Ściany | `S0-07` | Ścianka działowa pod płatwią B6 (bez słupka) | korona 2,660, spód płatwi 2,675 (między nimi sufit 15 mm) | szczelina ≥ ugięcie płatwi | uwaga | Ścianka nie może podpierać płatwi: mocowanie przesuwne do sufitu, szczelina ≥ w_fin płatwi (§1, §5). |
| Ściany | `S0-08` | Ścianka działowa pod płatwią B6 (bez słupka) | korona 2,660, spód płatwi 2,675 (między nimi sufit 15 mm) | szczelina ≥ ugięcie płatwi | uwaga | Ścianka nie może podpierać płatwi: mocowanie przesuwne do sufitu, szczelina ≥ w_fin płatwi (§1, §5). |
| Dach/ściany | `S0-01` | Korona ściany okapowej (szkielet, oczep) pod krokwiami | korona 2,354; spód krokwi 8×20 nad szkieletem: 2,377 | korona ≤ spód krokwi (murłata) | OK |  |
| Dach/ściany | `S0-03` | Korona ściany okapowej (szkielet, oczep) pod krokwiami | korona 2,354; spód krokwi 8×20 nad szkieletem: 2,377 | korona ≤ spód krokwi (murłata) | OK |  |
| Dach/ściany | `S0-01` | Profil korony ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/ściany | `S0-02` | Profil korony ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/ściany | `S0-04` | Profil korony ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/ściany | `S0-05` | Profil korony ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/ściany | `S0-08` | Profil korony ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/więźba | `B1` | Wierzch belki ↔ spód krokwi (szczyt werandy) | wierzch 2,250; spód krokwi 2,261…3,239; kolizja 0 mm | wierzch ≤ spód krokwi | OK |  |
| Dach/więźba | `B2` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 2,250; spód krokwi 2,251…2,251; kolizja 0 mm, szczelina min. 1 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B3` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 2,250; spód krokwi 2,251…2,251; kolizja 0 mm, szczelina min. 1 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B4` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 2,915; spód krokwi 2,915…2,915; kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B5` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 3,256; spód krokwi 3,256…3,256; kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B6` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 2,915; spód krokwi 2,915…2,915; kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B7` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 2,850; spód krokwi 2,850…2,850; kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B8` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 2,850; spód krokwi 2,850…2,850; kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B9` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 3,251; spód krokwi 3,251…3,251; kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK |  |
| Dach/sufit | `ST1` | Zasięg sufitu płaskiego ↔ płatwie pośrednie | y 1,706…4,286 | lica zewn. płatwi 1,706…4,286 (koncepcja: sufit na dolnej krawędzi płatwi) | OK |  |
| Dach/sufit | `ST1` | Sufit pod płatwiami | spód sufitu 2,660, wierzch 2,675; spód płatwi 2,675 | wierzch sufitu ≤ spód płatwi | OK |  |
| Dach/sufit | `ST1` | Skos przy licu płatwi | skos 2,843; sufit 2,660 | — | INFO | Lico płatwi widoczne na 18 cm między skosem a sufitem (jak w przekroju koncepcji). |
| Dach | `DS1` | Kalenica główna = kalenica werandy (kosze schodzą do punktu) | 3,652 / 3,652 | równe | OK |  |
| Dach | `B5/B9` | Płatew kalenicowa werandy w osi kalenicy werandy | x = 4,371; kalenica werandy x = 4,371 | równe | OK |  |
| Dach | `B5` | Płatew kalenicowa w osi kalenicy | y = 2,996; kalenica y = 2,996 | równe | OK |  |
| Komin | `SL6` | Wylot komina względem kalenicy (dach > 12°) | wylot 4,05, odl. od kalenicy 1,57 m | ≥ 3,32 | OK | Odległość od kalenicy tylko o 7,5 cm większa niż 1,5 m — przy przesunięciu komina bliżej kalenicy wymóg rośnie do +3,95. |
| Komin | `SL6` | Odstęp komina od płatwi (rzut) | 18 cm | wg DTR komina (zwykle 5–10 cm) | OK |  |
| Weranda | `T1` | Spód pomostu ↔ wierzch trzonów stóp FP (legar tylny) | pomost −0,020…−0,265; trzony FP1T…FP5T: −0,265…−0,265 | legar na trzonach (przekładka z papy, kotwa kątowa) | OK |  |
| Weranda | `T1` | Legar przedni pomostu | na wspornikach podstaw stalowych SL22, SL23, SL24, SL25, SL26 | wsporniki — element podstawy (PT) | INFO | Wsporniki legara nie są elementem modelu — reakcja legara przedniego obciąża podstawę mimośrodowo (§5, ST-1). |
| Trwałość | `PF1` | Podwalina nad terenem projektowanym (K-B8) | spód podwaliny −0,095; teren przy budynku min. −0,45 → 36 cm | ≥ 35 cm (strefa rozbryzgu) | OK |  |
| Trwałość | `SL1–SL5` | Słupy werandy nad terenem (K-B8) | spód słupów 0,13; teren −0,48 → 61 cm | ≥ 35 cm | OK |  |
| Dach | `DACHOWKA` | Ciężar pokrycia w modelu | 16,7 kN/m³ × 3 cm = 0,50 kN/m² | dachówka płaska zakładkowa ≈ 0,45–0,55 kN/m² | OK |  |
| Dach | `DSP1/DSP2` | Wysokość krokwi w warstwach dachu | 20 / 20 cm | 20 cm (więźba koncepcji) | OK |  |

Walidacja schematu modelu (`lamela.model`): Walidacja: 0 błędów, 0 ostrzeżeń, 2 informacji
  [INFO] budynek.yaml: stolarka: sekcja spoza schematu — ignorowana przez rdzeń modelu
  [INFO] budynek.yaml: energia: sekcja spoza schematu — ignorowana przez rdzeń modelu

## 3. Zgodność modelu z koncepcją (ustrój nośny)

| # | Element | Koncepcja (skany) | Model | Stan |
|---|---|---|---|---|
| K1 | Ustrój dachu głównego | płatwiowo-kleszczowy: płatew kalenicowa + 2 płatwie pośrednie (osie 4, 6 — ±1,19 m od kalenicy), kleszcze, murłaty; słupki w szczytach i na ścianie C | płatew kalenicowa B5, pośrednie B4/B6 (±1,19 m), słupki/stolce SL13–SL21 (9 szt.); kleszcze — warstwa zastępcza | OK |
| K2 | Płatew kalenicowa | 12×20 C24 | 12×20 C24 | OK |
| K3 | Płatwie pośrednie | 12×20 C24 (przęsło A–C 5,59 m — niewystarczające, §5.4) | 20×24 GL28h, spód +2,675 (sufit +2,66 na dolnej krawędzi) | zmiana |
| K4 | Krokwie | 8×20 cm co 0,89 m (81 + 8) | warstwa KROKWIE 20 cm (8×20 co 0,89) | OK |
| K5 | Krokwie werandy | 8×20 co 0,95 m (87 + 8), na murłatach i płatwiach werandy | warstwa KROKWIE_ODK 20 cm; murłaty B2/B3, płatwie B7/B8/B9 | OK |
| K6 | Krokwie koszowe | kosze W i E (więźba) — przekrój niepodany | warstwa zastępcza połaci (schemat modelu: belki poziome); w §5 przyjęto 2×8×20 | uwaga |
| K7 | Weranda — płatwie | płatwie na słupach osi B i C, płatew kalenicowa na słupie środkowym (więźba) | B7/B8 i B9 12×20 na stolcach SL7, SL8, SL9, SL10, SL11, SL12; końce na wieszakach przy B4 i B5 | OK |
| K8 | Weranda — murłaty | do krawędzi okapu szczytu (więźba) | B2/B3 od y = −2,73 (okap y = −2,83) | OK |
| K9 | Ściana C | rzut: 6 cm; fundamenty: żebro 24 cm + słupki | SW1 17,9 cm (nośna, słupki 14×14, OSB/3 — tarcza) na płycie PF1 bez żebra | zmiana |
| K10 | Słupek pod płatwią N w osi B | w przekroju — słupek od płatwi do podłogi (oś 6, ściana S0-07) | brak — B6 GL28h na podporach A–C–D | zmiana |
| K11 | Płyta fundamentowa | ŻB 20 cm C25/30, Ø10 co 15 górą i dołem; żebra 25 cm (obwód), 24 cm (oś C), spód −1,16 | PF1 ŻB 20 cm ocieplona: XPS 2×10 pod płytą, krawędź XPS, opaska 0,70×0,10 m; spód −0,295; żebra usunięte (audyt v0.3: mostek liniowy, ISO 13793) | zmiana |
| K12 | Fundamenty werandy | bloki 24×24×80 C25/30, spód −1,10 (przekrój) | stopy FS 50×50×25 + trzony 30×30, spód −1,30; podstawy stalowe RK 100×100×5; stopy FP 40×40 pod legarem pomostu | zmiana |
| K13 | Okap / kalenica / kąt | +2,51 / +3,53 / 16° | +2,58 / +3,65 / 16° (WF 80 nad krokwiami, spód krokwi bez zmian) | zmiana |
| K14 | Dach werandy | 16° (szkic), kosze do kalenicy głównej (więźba) | 18,21° — kalenice równe (uwaga w meta modelu) | uwaga |
| K15 | Słupy werandy | 14×14, rozstaw 162 / 109 / 109 / 162 (w świetle), zastrzały | 14×14 od +0,13 na podstawach stalowych, osie 1,82 / 1,22 / 1,22 / 1,82; zastrzały — brak w modelu (wizualizacja; w §5 poz. ZS-1 przyjęte 10×10 [ZAŁ]) | uwaga |
| K16 | Sufit | płaski +2,70 na dolnej krawędzi płatwi pośrednich | ST1 +2,66 między licami płatwi (y 1,71…4,29) | zmiana |
| K17 | Komin | wylot +3,95 | SL6 do +4,05 | OK |

Stan „zmiana” oznacza świadomą korektę koncepcji wynikającą z weryfikacji (§1.1, §5.4).

## 4. Posadowienie — przemarzanie, stopy werandy, docisk płyty do XPS

### 4.1 Głębokość posadowienia

Strefa przemarzania I (Lubrza, pow. świebodziński): h_z = 0,80 m (PN-81/B-03020). Teren projektowany (`dzialka.yaml`, `teren.w_widokach`), najniższy w promieniu 0,30 m od krawędzi stopy.

| Element | Teren | Spód | D | Wymaganie | Stan | Uwagi |
|---|---|---|---|---|---|---|
| `FP1` | −0,45 | −1,30 | 0,85 | ≥ 0,80 m | OK | Zapas tylko 5 cm — nie obniżać terenu przy werandzie. |
| `FP2` | −0,45 | −1,30 | 0,85 | ≥ 0,80 m | OK | Zapas tylko 5 cm — nie obniżać terenu przy werandzie. |
| `FP3` | −0,45 | −1,30 | 0,85 | ≥ 0,80 m | OK | Zapas tylko 5 cm — nie obniżać terenu przy werandzie. |
| `FP4` | −0,45 | −1,30 | 0,85 | ≥ 0,80 m | OK | Zapas tylko 5 cm — nie obniżać terenu przy werandzie. |
| `FP5` | −0,45 | −1,30 | 0,85 | ≥ 0,80 m | OK | Zapas tylko 5 cm — nie obniżać terenu przy werandzie. |
| `FS1` | −0,49 | −1,30 | 0,81 | ≥ 0,80 m | OK | Zapas tylko 1 cm — nie obniżać terenu przy werandzie. |
| `FS2` | −0,49 | −1,30 | 0,81 | ≥ 0,80 m | OK | Zapas tylko 1 cm — nie obniżać terenu przy werandzie. |
| `FS3` | −0,49 | −1,30 | 0,81 | ≥ 0,80 m | OK | Zapas tylko 1 cm — nie obniżać terenu przy werandzie. |
| `FS4` | −0,49 | −1,30 | 0,81 | ≥ 0,80 m | OK | Zapas tylko 1 cm — nie obniżać terenu przy werandzie. |
| `FS5` | −0,49 | −1,30 | 0,81 | ≥ 0,80 m | OK | Zapas tylko 1 cm — nie obniżać terenu przy werandzie. |
| `PF1` | −0,45 | −0,29 | −0,16 | PN-EN ISO 13793 (ochrona przed przemarzaniem izolacją) | INFO | Wymiar opaski (szerokość, grubość) wg ISO 13793 dla wskaźnika mrozowego F_d Lubrzy — w PT; podsypka niewysadzinowa (pospółka) i odwodnienie wokół płyty. Wymóg D ≥ h_z nie dotyczy płyty ocieplonej z opaską. |
| `FO1` | −0,45 | −0,90 | 0,34 | ≥ 30 cm [ZAŁ] | OK |  |

### 4.2 Stopy werandy — docisk i odrywanie

Docisk: σ_d = V_d / B² ≤ q_Rd = 150 kPa [ZAŁ — brak badań; do potwierdzenia opinią]; V_d — dach (łańcuch §5), pomost (g + q = 2,0 kN/m²), podstawa, trzon, stopa i grunt nad odsadzkami (18 kN/m³). Odrywanie: ssanie dachu werandy c_p,net = −1,55, w pasie krawędzi czołowej (d/10) −2,06 (audyt, część A), q_p = 0,544 kN/m², A — powierzchnia zbierania słupa; T_d = 1,5·W↑ − 0,9·G_dachu (połączenie słup ↔ podstawa), stopa: 0,9·G − 1,5·W↑ (bez i z wyporem wody przy ZWG w poziomie terenu [ZAŁ]).

| Słup | Stopa | D [m] | G_k [kN] | S_k; Q_k [kN] | V_d [kN] | σ_d [kPa] | η | A [m²] | W↑_k [kN] | T_d kotwy [kN] | 0,9G − 1,5W↑ [kN] | z wyporem [kN] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SL1 | FS1 | 0,81 | 6,5 | 0,8; 0,7 | 10,8 | 43 | 29% | 1,86 | 1,64 | 1,0 | 3,4 | 1,6 |
| SL2 | FS2 | 0,81 | 8,1 | 1,5; 1,7 | 14,9 | 60 | 40% | 3,62 | 3,14 | 2,0 | 2,5 | 0,7 |
| SL3 | FS3 | 0,81 | 6,3 | 0,5; 0,6 | 9,9 | 40 | 26% | 1,60 | 1,42 | 0,9 | 3,5 | 1,7 |
| SL4 | FS4 | 0,81 | 8,1 | 1,5; 1,7 | 14,9 | 60 | 40% | 3,62 | 3,14 | 2,0 | 2,5 | 0,7 |
| SL5 | FS5 | 0,81 | 6,5 | 0,8; 0,7 | 10,8 | 43 | 29% | 1,86 | 1,64 | 1,0 | 3,4 | 1,6 |

| Stopa pod legarem | D [m] | G_k [kN] | Q_k [kN] | V_d [kN] | σ_d [kPa] | η |
|---|---|---|---|---|---|---|
| FP1 | 0,85 | 3,5 | 2,7 | 8,7 | 54 | 36% |
| FP2 | 0,85 | 3,9 | 6,4 | 14,8 | 93 | 62% |
| FP3 | 0,85 | 3,5 | 2,5 | 8,4 | 52 | 35% |
| FP4 | 0,85 | 3,9 | 6,4 | 14,8 | 93 | 62% |
| FP5 | 0,85 | 3,5 | 2,7 | 8,7 | 54 | 36% |

Słupy werandy kotwić do podstaw na rozciąganie (łańcuch K-B5); podstawy — blacha z kotwami wklejanymi w trzonie. Przekładka z papy pod legarem nie przenosi sił poziomych — kątowniki do trzonów FP.

### 4.3 Płyta ocieplona — docisk do XPS 300

Rozkład 45° przez płytę 20 cm (szerokość b + 2h; przy krawędzi płyty ograniczona do odległości od krawędzi) [UPR — płyta sprężysta na podłożu rozkłada szerzej]; + ciężar płyty i podłogi oraz q = 2,0 kN/m². f_cd = 130 kPa [ZAŁ: XPS 300 — wytrzymałość długotrwała przy pełzaniu ≤ 2 % w 50 lat, wg DWU producenta].

| Miejsce | Opis | Pole [m²] | σ_k [kPa] | σ_d [kPa] | η |
|---|---|---|---|---|---|
| `S0-01` | ściana okapowa S0-01: krokwie + ściana (q_G 3,48 / q_S 0,93 kN/m), szer. rozkładu 0,40 m | 0,399 | 18 | 26 | 20% |
| `S0-03` | ściana okapowa S0-03: krokwie + ściana (q_G 3,48 / q_S 0,93 kN/m), szer. rozkładu 0,40 m | 0,399 | 18 | 26 | 20% |
| `SL10` | słupek SL10 w S0-01: N_k = 3,7 + 2,3 kN, pole 0,40×0,54 m | 0,215 | 39 | 56 | 43% |
| `SL12` | słupek SL12 w S0-01: N_k = 3,7 + 2,3 kN, pole 0,40×0,54 m | 0,215 | 39 | 56 | 43% |
| `SL14` | słupek SL14 w S0-04: N_k = 3,0 + 1,4 kN, pole 0,40×0,54 m | 0,215 | 31 | 45 | 34% |
| `SL15` | słupek SL15 w S0-04: N_k = 5,9 + 2,8 kN, pole 0,40×0,54 m | 0,215 | 52 | 73 | 56% |
| `SL16` | słupek SL16 w S0-05: N_k = 9,4 + 4,7 kN, pole 0,54×0,54 m | 0,292 | 57 | 80 | 62% |
| `SL17` | słupek SL17 w S0-05: N_k = 6,1 + 3,0 kN, pole 0,54×0,54 m | 0,292 | 39 | 56 | 43% |
| `SL18` | słupek SL18 w S0-05: N_k = 11,3 + 5,3 kN, pole 0,54×0,54 m | 0,292 | 66 | 93 | 71% |
| `SL20` | słupek SL20 w S0-02: N_k = 1,3 + 0,5 kN, pole 0,40×0,54 m | 0,215 | 20 | 29 | 22% |

## 5. Orientacyjne sprawdzenie nośności ustroju (model w. 0.3)

### 5.1 Obciążenia

| Pozycja | Wartość |
|---|---|
| Śnieg: strefa 1, A ≈ 82 m n.p.m. | s_k = 0,70 kN/m²; μ₁ = 0,8 → s = 0,560 kN/m²; kosz μ₂ = 1,256 → 0,879 kN/m² (PN-EN 1991-1-3 + NA) |
| Wiatr: strefa 1, v_b,0 = 22 m/s, kat. terenu II [ZAŁ] | q_b = 0,3025, q_p(3,6 m) = 0,544 kN/m² |
| Dach główny: Dachówka ceramiczna płaska zakładkowa (model: 16,7 kN/m³ × 3 cm) | 0,501 kN/m² |
| Dach główny: Łaty 30×50 co ok. 0,33 + kontrłaty 40×60 co 0,89 | 0,030 kN/m² |
| Dach główny: Membrana wysokoparoprzepuszczalna | 0,005 kN/m² |
| Dach główny: Płyta drzewnowłóknista WF 80 mm nadkrokwiowa (model: ρ = 230 kg/m³) | 0,181 kN/m² |
| Dach główny: Krokwie 8×20 C24 co 0,89 m | 0,076 kN/m² |
| Dach główny: Wełna mineralna 20 cm między krokwiami (ρ ≈ 35 kg/m³) | 0,070 kN/m² |
| Dach główny: Folia paroizolacyjna | 0,005 kN/m² |
| Dach główny: Ruszt 25×50 co 0,40 | 0,013 kN/m² |
| Dach główny: Boazeria 15 mm | 0,068 kN/m² |
| **Dach główny razem** | **0,948 kN/m² połaci = 0,986 kN/m² rzutu** |
| Weranda/okapy: Dachówka ceramiczna płaska zakładkowa | 0,501 kN/m² |
| Weranda/okapy: Łaty 30×50 + kontrłaty 40×60 co 0,95 | 0,030 kN/m² |
| Weranda/okapy: Membrana | 0,005 kN/m² |
| Weranda/okapy: Kontrłata podwyższająca 55 mm (szer. 60 mm [ZAŁ]) co 0,95 | 0,015 kN/m² |
| Weranda/okapy: Deskowanie pełne 25 mm (widoczne od spodu) | 0,125 kN/m² |
| Weranda/okapy: Krokwie 8×20 C24 co 0,95 m (odkryte) | 0,071 kN/m² |
| **Weranda razem** | **0,746 kN/m² połaci = 0,785 kN/m² rzutu** |
| Sufit płaski między płatwiami (boazeria, ruszt, kleszcze) [ZAŁ] | 0,12 kN/m² |
| Krokwie dachu głównego → murłata / płatew pośrednia / płatew kalenicowa (jedna strona) | G: 1,63 / 1,65 / 0,39; S: 0,93 / 0,94 / 0,22 kN/m |
| Krokwie werandy → murłata B2 / płatew B7 / płatew kalenicowa B9 (jedna strona) | G: 0,75 / 1,52 / 0,28; S: 0,54 / 1,09 / 0,20 kN/m |

Kombinacje PN-EN 1990 + NA: 6.10a (1,35G + 1,5·0,5S), 6.10b (0,85·1,35G + 1,5S); k_mod = 0,6 (G) / 0,8 (G+S, śnieg zachowawczo średniotrwały) [ZAŁ], γ_M = 1,3 (C24) / 1,25 (GL); k_def = 0,8 (kl. użytk. 2), ψ₂,S = 0. Ugięcia graniczne w_net,fin: krokwie i płatwie l/200, nadproża i belki pod szczytem l/300, wsporniki l/150 [ZAŁ wg NA]. Analiza: belki ciągłe MES; krokwie w układzie połaci (q⊥ = q·cos²α); reakcje przekazywane łańcuchem krokwie → płatwie → słupki → fundamenty.

### 5.2 Ustrój przyjęty do sprawdzenia (z modelu)

- Dach główny: krokwie 8×20 C24 co 0,89 m na murłatach (ściany S0-01, S0-03), płatwiach pośrednich B4/B6 20×24 GL28h (y = 1,81 i 4,19) i płatwi kalenicowej B5 12×20 C24 (y = 3,00). Podpory płatwi według modelu: B4 na SL13, SL16, SL19, B5 na SL14, SL17, SL20, B6 na SL15, SL18, SL21. Słupki stoją w szczytach A i D oraz w ścianie C.
- Weranda: krokwie 8×20 co 0,95 m na murłatach B2/B3, płatwiach B7/B8 i płatwi kalenicowej B9. Płatwie werandy oparto na stolcach na belce czołowej B1 i w ścianie S0-01, a ich końce na wieszakach przy płatwiach B4/B5. Kosze przyjęto z krokwi 2×8×20 [ZAŁ]. Słupy werandy stoją na podstawach stalowych (poz. ST-1), usztywnienie wzdłuż B1 — zastrzały (poz. ZS-1, przyjęte [ZAŁ]); pomost — poz. PM-1…PM-3.
- Ściany: słupki 6×14 co 0,625 m na podwalinie na płycie (poz. SC-OK), tarcze z OSB/3 (poz. TS-y, TS-x); posadowienie — poz. XPS, FS, FP (§4).
- Elementy z dopiskiem [ZAŁ] nie są zwymiarowane w koncepcji. Przyjęte wartości to minimum, przy którym układ się zamyka.

### 5.3 Zestawienie wyników

| Poz. | Element | Przekrój | Klasa | η_max | Stan |
|---|---|---|---|---|---|
| `KR-1` | Krokiew dachu głównego 8×20 | 8×20 cm co 0,89 m | C24 | 9% | spełnione |
| `KR-2` | Krokiew werandy 8×20 | 8×20 cm co 0,95 m | C24 | 10% | spełnione |
| `KR-K` | Krokiew koszowa (kosz W; E symetrycznie) | 16×20 cm [ZAŁ: 2×8×20] | C24 | 6% | spełnione |
| `B2` | Murłata werandy (B3 symetrycznie) | 14×20 cm (model) | C24 | 7% | spełnione |
| `B7` | Płatew werandy w osi B (B8 w osi C symetrycznie) | 12×20 cm (model) | C24 | 17% | spełnione |
| `B9` | Płatew kalenicowa werandy | 12×20 cm (model) | C24 | 10% | spełnione |
| `B1` | Belka czołowa werandy (pod szczytem SZ-WER) | 14×20 cm (model) | C24 | 1% | spełnione |
| `B4` | Płatew pośrednia S (oś 4) | 20×24 cm (model) | GL28h | 32% | spełnione |
| `B5` | Płatew kalenicowa (oś 5) | 12×20 cm (model) | C24 | 65% | spełnione |
| `B6` | Płatew pośrednia N (oś 6) | 20×24 cm (model) | GL28h | 38% | spełnione |
| `SL1` | Słup werandy pod B1, B2 | 14×14 cm (model) | C24 | 5% | spełnione |
| `SL2` | Słup werandy pod B1 | 14×14 cm (model) | C24 | 9% | spełnione |
| `SL3` | Słup werandy pod B1 | 14×14 cm (model) | C24 | 4% | spełnione |
| `SL4` | Słup werandy pod B1 | 14×14 cm (model) | C24 | 9% | spełnione |
| `SL5` | Słup werandy pod B1, B3 | 14×14 cm (model) | C24 | 5% | spełnione |
| `SL7` | Stolec na belce B1 pod B7 | 14×14 cm (model) | C24 | 9% | spełnione |
| `SL8` | Stolec na belce B1 pod B9 | 14×14 cm (model) | C24 | 3% | spełnione |
| `SL9` | Stolec na belce B1 pod B8 | 14×14 cm (model) | C24 | 9% | spełnione |
| `SL10` | Słupek w ścianie S0-01 pod B7 | 14×14 cm (model) | C24 | 14% | spełnione |
| `SL11` | Stolec w ścianie S0-01 pod B9 | 14×14 cm (model) | C24 | 8% | spełnione |
| `SL12` | Słupek w ścianie S0-01 pod B8 | 14×14 cm (model) | C24 | 14% | spełnione |
| `SL13` | Stolec w szczycie A pod B4 | 14×14 cm (model) | C24 | 16% | spełnione |
| `SL14` | Słupek w szczycie A pod B5 | 14×14 cm (model) | C24 | 10% | spełnione |
| `SL15` | Słupek w szczycie A pod B6 | 14×14 cm (model) | C24 | 17% | spełnione |
| `SL16` | Słupek w ścianie C pod B4 | 14×14 cm (model) | C24 | 27% | spełnione |
| `SL17` | Słupek w ścianie C pod B5 | 14×14 cm (model) | C24 | 21% | spełnione |
| `SL18` | Słupek w ścianie C pod B6 | 14×14 cm (model) | C24 | 32% | spełnione |
| `SL19` | Stolec w szczycie D pod B4 | 14×14 cm (model) | C24 | 8% | spełnione |
| `SL20` | Słupek w szczycie D pod B5 | 14×14 cm (model) | C24 | 4% | spełnione |
| `SL21` | Stolec w szczycie D pod B6 | 14×14 cm (model) | C24 | 8% | spełnione |
| `N-O0-02` | Nadproże O0-02 w ścianie S0-01 — siła skupiona: stolec SL11 pod B9 | 14×20 cm [ZAŁ] | C24 | 10% | spełnione |
| `N-O0-07` | Nadproże O0-07 w ścianie S0-04 — siła skupiona: stolec SL13 pod B4 | 14×20 cm [ZAŁ] | C24 | 27% | spełnione |
| `N-O0-03` | Nadproże O0-03 w ścianie S0-02 — siła skupiona: stolec SL19 pod B4 | 14×20 cm [ZAŁ] | C24 | 12% | spełnione |
| `N-O0-04` | Nadproże O0-04 w ścianie S0-02 — siła skupiona: stolec SL21 pod B6 | 14×20 cm [ZAŁ] | C24 | 11% | spełnione |
| `N-O0-01` | Nadproże O0-01 w ścianie S0-01 — siła skupiona: krokiew koszowa W | 14×20 cm [ZAŁ] | C24 | 9% | spełnione |
| `N-O0-06` | Nadproże O0-06 w ścianie okapowej S0-03 — krokwie przez murłatę | 14×20 cm [ZAŁ] | C24 | 8% | spełnione |
| `N-O0-05` | Nadproże O0-05 w ścianie okapowej S0-03 — krokwie przez murłatę | 14×20 cm [ZAŁ] | C24 | 4% | spełnione |
| `SC-OK` | Słupek ściany okapowej (S0-03) — krokwie + wiatr | 6×14 co 0,625 m (model: SZKIELET14) | C24 | 16% | spełnione |
| `TS-y` | Tarcze ścian — wiatr na ścianę podłużną (N/S, z werandą) → szczyty S0-02, S0-04 + ściana C | OSB/3 15 mm jednostronnie, gwoździe 2,8×60 co 75 mm [ZAŁ] | OSB/3 + C24 | 37% | spełnione |
| `TS-x` | Tarcze ścian — wiatr na szczyt (E/W) → ściany S0-01, S0-03 | OSB/3 15 mm jednostronnie, gwoździe 2,8×60 co 75 mm [ZAŁ] | OSB/3 + C24 | 19% | spełnione |
| `PM-1` | Kontrlegar pomostu werandy 5×10 na sztorc co 0,48 m | 5×10 cm | C24 | 50% | spełnione |
| `PM-2` | Legar tylny pomostu 2×5×12 na trzonach stóp FP | 2×5×12 = 10×12 cm [model: opis T1] | C24 | 48% | spełnione |
| `PM-3` | Legar przedni pomostu 2×5×12 na wspornikach podstaw słupów | 2×5×12 = 10×12 cm [model: opis T1] | C24 | 13% | spełnione |
| `ZS-1` | Zastrzały werandy w płaszczyźnie B1 + słup pod zastrzałem | 10×10 cm [ZAŁ — brak w modelu] | C24 | 53% | spełnione |
| `ST-1` | Podstawa stalowa słupa werandy (SL23 pod SL2) | RK 100×100×5 [model] | S235 | 13% | spełnione |
| `FS` | Stopy pod słupami werandy 50×50 (miarodajna FS2 pod SL2) | 50×50×25 + trzon 30×30 [model] | C25/30 | 40% | spełnione |
| `FP` | Stopy pod legarem pomostu 40×40 (miarodajna FP4) | 40×40×20 + trzon 25×25 [model] | C25/30 | 62% | spełnione |
| `XPS` | Płyta PF1 na XPS 300 — docisk (miarodajne: SL18) | płyta 20 cm na XPS 2×10 cm [model] | XPS 300 | 71% | spełnione |

### 5.4 Płatwie pośrednie — warianty i decyzja

Przekrój 12×20 C24 z koncepcji nie przenosi przęsła A–C. Słupek w osi B rozwiązywałby problem, ale stałby w pokoju dziennym (płatew S) i w holu przy łazience (płatew N). Przyjęto więc płatew z drewna klejonego bez słupka; sufit płaski +2,66 leży na jej dolnej krawędzi.

| Płatew | Wariant | Klasa | Przekrój | η_max | Miarodajne |
|---|---|---|---|---|---|
| B4 | koncepcja: podpory jak w modelu (A–C–D) | C24 | 12×20 | 99% | Ugięcie w_fin |
| B4 | koncepcja + słupek w osi B (x = 3,15) — odrzucony: słup w pokoju dziennym / holu | C24 | 12×20 | 24% | Zginanie σ_m,d |
| B4 | model: bez słupka w osi B — **przyjęty** | GL28h | 20×24 | 32% | Ugięcie w_fin |
| B6 | koncepcja: podpory jak w modelu (A–C–D) | C24 | 12×20 | 118% | Ugięcie w_fin |
| B6 | koncepcja + słupek w osi B (x = 3,15) — odrzucony: słup w pokoju dziennym / holu | C24 | 12×20 | 24% | Zginanie σ_m,d |
| B6 | model: bez słupka w osi B — **przyjęty** | GL28h | 20×24 | 38% | Ugięcie w_fin |

### 5.5 Szczegóły pozycji

**`KR-1` — Krokiew dachu głównego 8×20** · 8×20 cm co 0,89 m, C24 · belka ciągła: 0,73 | 2,54 | 3,73 (rzut od okapu), α = 16,0°

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,88 MPa | 14,77 MPa | 6% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,22 MPa | 2,46 MPa | 9% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,1 mm | 5,1 mm | 2% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 0,1 mm | 9,0 mm | 2% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x/y = 0,00: 1,45; 0,82; x/y = 1,81: 1,47; 0,84; x/y = 3,00: 0,35; 0,20

**`KR-2` — Krokiew werandy 8×20** · 8×20 cm co 0,95 m, C24 · belka ciągła: 0,21 | 2,03 | 3,25 (rzut od okapu), α = 18,2°

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,98 MPa | 14,77 MPa | 7% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,23 MPa | 2,46 MPa | 10% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 1,5 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 0,3 mm | 9,1 mm | 3% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x/y = 1,33: 0,72; 0,51; x/y = 3,15: 1,45; 1,03; x/y = 4,37: 0,26; 0,19

**`KR-K` — Krokiew koszowa (kosz W; E symetrycznie)** · 16×20 cm [ZAŁ: 2×8×20], C24 · rzut 4,95 m, α = 12,2°; podpory: murłata ściany S0-01 (s = 0,97), płatew B4 (s = 3,37), styk kalenic (s = 4,95); obciążenie od krokwi kulawek obu połaci, śnieg μ₂ = 1,26

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,55 MPa | 14,77 MPa | 4% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,15 MPa | 2,46 MPa | 6% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 6,6 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 0,2 mm | 12,0 mm | 2% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: murłata S0-01 (x = 1,76): 1,52; 1,23; płatew B4 (x = 3,33): 1,23; 0,92; styk kalenic (x = 4,37): 0,14; 0,07

*Krokwie koszowe nie są elementami modelu (schemat: belki poziome) — przekrój 2×8×20 [ZAŁ]. Obciążenie od krokwi kulawek jako połowa ich rozpiętości do najbliższej podpory [UPR].*

**`B2` — Murłata werandy (B3 symetrycznie)** · 14×20 cm (model), C24 · wspornik 0,43 m | przęsła 2,17 m — słup SL1 → wieszak przy ścianie S0-01

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,99 MPa | 14,77 MPa | 7% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,16 MPa | 2,46 MPa | 6% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 2,9 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 0,5 mm | 10,8 mm | 5% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: y = −2,30: 1,33; 0,82; y = −0,13: 0,66; 0,38

**`B7` — Płatew werandy w osi B (B8 w osi C symetrycznie)** · 12×20 cm (model), C24 · wspornik 0,43 m | przęsła 2,30 / 1,71 m — stolec SL7 na B1 → słupek SL10 w S0-01 → wieszak na B4

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,96 MPa | 14,77 MPa | 13% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,41 MPa | 2,46 MPa | 17% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 2,9 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 0,8 mm | 11,5 mm | 7% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: y = −2,30: 2,31; 1,55; y = 0,00: 3,49; 2,31; y = 1,71: 0,29; 0,16

*Koniec płatwi werandy na wieszaku stalowym na boku płatwi B4: wierzch 2,850, spód 2,650 (płatew B4: 2,675…2,915). B8 leży dodatkowo na koronie ściany C — przyjęto jak B7 (zachowawczo).*

**`B9` — Płatew kalenicowa werandy** · 12×20 cm (model), C24 · wspornik 0,43 m | przęsła 2,30 / 2,94 m — stolec SL8 na B1 → stolec SL11 nad drzwiami → wieszak na B5

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,52 MPa | 14,77 MPa | 10% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,23 MPa | 2,46 MPa | 9% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 2,9 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 1,0 mm | 14,7 mm | 7% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: y = −2,30: 0,80; 0,48; y = 0,00: 2,17; 1,31; y = 2,94: 0,66; 0,38

**`B1` — Belka czołowa werandy (pod szczytem SZ-WER)** · 14×20 cm (model), C24 · belka ciągła na słupach (przęsła 1,82 | 1,22 | 1,22 | 1,82 m); ciężar szczytu 0,30 kN/m² [ZAŁ]; stolce płatwi werandy nad słupami

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,11 MPa | 11,08 MPa | 1% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,03 MPa | 1,85 MPa | 1% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,0 mm | 6,1 mm | 0% | (7.2), NA [ZAŁ] |

**`B4` — Płatew pośrednia S (oś 4)** · 20×24 cm (model), GL28h · podpory: SL13 (x = 0,00) | SL16 (x = 5,59) | SL19 (x = 8,74); przęsła 5,59 / 3,15 m; wsporniki 0,63 / 0,63 m; siły skupione: kosze (x = 3,33, 5,41), płatwie werandy B7/B8 (x = 3,15, 5,59)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 4,38 MPa | 17,92 MPa | 24% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,45 MPa | 2,24 MPa | 20% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 4,2 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 8,9 mm | 28,0 mm | 32% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x = 0,00: 5,42; 2,68; x = 5,59: 9,13; 4,66; x = 8,74: 2,88; 1,38

**`B5` — Płatew kalenicowa (oś 5)** · 12×20 cm (model), C24 · podpory: SL14 (x = 0,00) | SL17 (x = 5,59) | SL20 (x = 8,74); przęsła 5,59 / 3,15 m; wsporniki 0,63 / 0,63 m; siła skupiona w styku kalenic x = 4,37: płatew B9 + 2 kosze (G 0,9 kN, S 0,5 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 6,95 MPa | 14,77 MPa | 47% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,63 MPa | 2,46 MPa | 26% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 4,2 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 18,1 mm | 28,0 mm | 65% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x = 0,00: 2,70; 1,36; x = 5,59: 5,79; 2,95; x = 8,74: 1,09; 0,54

**`B6` — Płatew pośrednia N (oś 6)** · 20×24 cm (model), GL28h · podpory: SL15 (x = 0,00) | SL18 (x = 5,59) | SL21 (x = 8,74); przęsła 5,59 / 3,15 m; wsporniki 0,63 / 0,63 m

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 5,40 MPa | 17,92 MPa | 30% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,55 MPa | 2,24 MPa | 25% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 4,2 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 10,5 mm | 28,0 mm | 38% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x = 0,00: 5,70; 2,78; x = 5,59: 11,07; 5,34; x = 8,74: 2,61; 1,29

**`SL1` — Słup werandy pod B1, B2** · 14×14 cm (model), C24 · przegubowy, L = 1,92 m (na podstawie stalowej SL22); usztywnienie: zastrzały (poz. ZS-1, brak w modelu) + połączenie z budynkiem [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,02  | 1,00  | 2% | (6.23)/(6.24) |
| Docisk B1 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,11 MPa | 2,31 MPa | 5% | (6.3), l_ef = l + 2·30 mm |
| Docisk B2 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,11 MPa | 2,31 MPa | 5% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 1,62; 0,82

*L_cr = 1,92 m, λ = 48, λ_rel = 0,81, k_c = 0,822; N_Ed = 2,5 kN, M_Ed = 0,11 kNm (wiatr)*

**`SL2` — Słup werandy pod B1** · 14×14 cm (model), C24 · przegubowy, L = 1,92 m (na podstawie stalowej SL23); usztywnienie: zastrzały (poz. ZS-1, brak w modelu) + połączenie z budynkiem [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,04  | 1,00  | 4% | (6.23)/(6.24) |
| Docisk B1 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,21 MPa | 2,31 MPa | 9% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 3,00; 1,55

*L_cr = 1,92 m, λ = 48, λ_rel = 0,81, k_c = 0,822; N_Ed = 5,8 kN, M_Ed = 0,06 kNm (wiatr)*

**`SL3` — Słup werandy pod B1** · 14×14 cm (model), C24 · przegubowy, L = 1,92 m (na podstawie stalowej SL24); usztywnienie: zastrzały (poz. ZS-1, brak w modelu) + połączenie z budynkiem [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,02  | 1,00  | 2% | (6.23)/(6.24) |
| Docisk B1 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,07 MPa | 1,73 MPa | 4% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 1,42; 0,48

*L_cr = 1,92 m, λ = 48, λ_rel = 0,81, k_c = 0,822; N_Ed = 2,0 kN, M_Ed = 0,11 kNm (wiatr)*

**`SL4` — Słup werandy pod B1** · 14×14 cm (model), C24 · przegubowy, L = 1,92 m (na podstawie stalowej SL25); usztywnienie: zastrzały (poz. ZS-1, brak w modelu) + połączenie z budynkiem [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,04  | 1,00  | 4% | (6.23)/(6.24) |
| Docisk B1 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,21 MPa | 2,31 MPa | 9% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 3,00; 1,55

*L_cr = 1,92 m, λ = 48, λ_rel = 0,81, k_c = 0,822; N_Ed = 5,8 kN, M_Ed = 0,06 kNm (wiatr)*

**`SL5` — Słup werandy pod B1, B3** · 14×14 cm (model), C24 · przegubowy, L = 1,92 m (na podstawie stalowej SL26); usztywnienie: zastrzały (poz. ZS-1, brak w modelu) + połączenie z budynkiem [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,02  | 1,00  | 2% | (6.23)/(6.24) |
| Docisk B1 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,11 MPa | 2,31 MPa | 5% | (6.3), l_ef = l + 2·30 mm |
| Docisk B3 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,11 MPa | 2,31 MPa | 5% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 1,62; 0,82

*L_cr = 1,92 m, λ = 48, λ_rel = 0,81, k_c = 0,822; N_Ed = 2,5 kN, M_Ed = 0,11 kNm (wiatr)*

**`SL7` — Stolec na belce B1 pod B7** · 14×14 cm (model), C24 · przegubowy, L = 0,40 m (na belce B1)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,02  | 1,00  | 2% | (6.23)/(6.24) |
| Docisk B7 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,21 MPa | 2,31 MPa | 9% | (6.3), l_ef = l + 2·30 mm |
| Docisk stolca do B1 σ_c,90,d ≤ k_c,90·f_c,90,d | 0,18 MPa | 2,31 MPa | 8% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 2,34; 1,55

*L_cr = 0,40 m, λ = 10, λ_rel = 0,17, k_c = 1,000; N_Ed = 5,0 kN*

**`SL8` — Stolec na belce B1 pod B9** · 14×14 cm (model), C24 · przegubowy, L = 0,80 m (na belce B1)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,01  | 1,00  | 1% | (6.23)/(6.24) |
| Docisk B9 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,07 MPa | 2,31 MPa | 3% | (6.3), l_ef = l + 2·30 mm |
| Docisk stolca do B1 σ_c,90,d ≤ k_c,90·f_c,90,d | 0,06 MPa | 2,31 MPa | 3% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 0,87; 0,48

*L_cr = 0,80 m, λ = 20, λ_rel = 0,34, k_c = 0,992; N_Ed = 1,7 kN*

**`SL9` — Stolec na belce B1 pod B8** · 14×14 cm (model), C24 · przegubowy, L = 0,40 m (na belce B1)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,02  | 1,00  | 2% | (6.23)/(6.24) |
| Docisk B8 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,21 MPa | 2,31 MPa | 9% | (6.3), l_ef = l + 2·30 mm |
| Docisk stolca do B1 σ_c,90,d ≤ k_c,90·f_c,90,d | 0,18 MPa | 2,31 MPa | 8% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 2,34; 1,55

*L_cr = 0,40 m, λ = 10, λ_rel = 0,17, k_c = 1,000; N_Ed = 5,0 kN*

**`SL10` — Słupek w ścianie S0-01 pod B7** · 14×14 cm (model), C24 · przegubowy, L = 2,75 m (od płyty PF1 (podwalina))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,05  | 1,00  | 5% | (6.23)/(6.24) |
| Docisk B7 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,32 MPa | 2,31 MPa | 14% | (6.3), l_ef = l + 2·30 mm |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,28 MPa | 2,31 MPa | 12% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 3,72; 2,31

*L_cr = 2,75 m, λ = 68, λ_rel = 1,15, k_c = 0,578; N_Ed = 7,7 kN*

**`SL11` — Stolec w ścianie S0-01 pod B9** · 14×14 cm (model), C24 · przegubowy, L = 0,75 m (na nadprożu otworu O0-02)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,02  | 1,00  | 2% | (6.23)/(6.24) |
| Docisk B9 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,19 MPa | 2,31 MPa | 8% | (6.3), l_ef = l + 2·30 mm |
| Docisk stolca do nadproża O0-02 σ_c,90,d ≤ k_c,90·f_c,90,d | 0,16 MPa | 2,31 MPa | 7% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 2,23; 1,31

*L_cr = 0,75 m, λ = 19, λ_rel = 0,32, k_c = 0,997; N_Ed = 4,5 kN*

**`SL12` — Słupek w ścianie S0-01 pod B8** · 14×14 cm (model), C24 · przegubowy, L = 2,75 m (od płyty PF1 (podwalina))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,05  | 1,00  | 5% | (6.23)/(6.24) |
| Docisk B8 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,32 MPa | 2,31 MPa | 14% | (6.3), l_ef = l + 2·30 mm |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,28 MPa | 2,31 MPa | 12% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 3,72; 2,31

*L_cr = 2,75 m, λ = 68, λ_rel = 1,15, k_c = 0,578; N_Ed = 7,7 kN*

**`SL13` — Stolec w szczycie A pod B4** · 14×14 cm (model), C24 · przegubowy, L = 0,38 m (na nadprożu otworu O0-07)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,04  | 1,00  | 4% | (6.23)/(6.24) |
| Docisk B4 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,37 MPa | 2,80 MPa | 13% | (6.3), l_ef = l + 2·30 mm |
| Docisk stolca do nadproża O0-07 σ_c,90,d ≤ k_c,90·f_c,90,d | 0,37 MPa | 2,31 MPa | 16% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 5,45; 2,68

*L_cr = 0,38 m, λ = 9, λ_rel = 0,16, k_c = 1,000; N_Ed = 10,3 kN*

**`SL14` — Słupek w szczycie A pod B5** · 14×14 cm (model), C24 · przegubowy, L = 3,15 m (od płyty PF1 (podwalina))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,05  | 1,00  | 5% | (6.23)/(6.24) |
| Docisk B5 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,23 MPa | 2,31 MPa | 10% | (6.3), l_ef = l + 2·30 mm |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,19 MPa | 2,31 MPa | 8% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 2,96; 1,36

*L_cr = 3,15 m, λ = 78, λ_rel = 1,32, k_c = 0,469; N_Ed = 5,4 kN*

**`SL15` — Słupek w szczycie A pod B6** · 14×14 cm (model), C24 · przegubowy, L = 2,77 m (od płyty PF1 (podwalina))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,08  | 1,00  | 8% | (6.23)/(6.24) |
| Docisk B6 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,39 MPa | 2,80 MPa | 14% | (6.3), l_ef = l + 2·30 mm |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,39 MPa | 2,31 MPa | 17% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 5,93; 2,78

*L_cr = 2,77 m, λ = 69, λ_rel = 1,16, k_c = 0,571; N_Ed = 11,0 kN*

**`SL16` — Słupek w ścianie C pod B4** · 14×14 cm (model), C24 · przegubowy, L = 2,77 m (od płyty PF1 (podwalina))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,12  | 1,00  | 12% | (6.23)/(6.24) |
| Docisk B4 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,63 MPa | 2,80 MPa | 23% | (6.3), l_ef = l + 2·30 mm |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,63 MPa | 2,31 MPa | 27% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 9,36; 4,66

*L_cr = 2,77 m, λ = 69, λ_rel = 1,16, k_c = 0,571; N_Ed = 17,7 kN*

**`SL17` — Słupek w ścianie C pod B5** · 14×14 cm (model), C24 · przegubowy, L = 3,15 m (od płyty PF1 (podwalina))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,10  | 1,00  | 10% | (6.23)/(6.24) |
| Docisk B5 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,47 MPa | 2,31 MPa | 21% | (6.3), l_ef = l + 2·30 mm |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,41 MPa | 2,31 MPa | 18% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 6,05; 2,95

*L_cr = 3,15 m, λ = 78, λ_rel = 1,32, k_c = 0,469; N_Ed = 11,4 kN*

**`SL18` — Słupek w ścianie C pod B6** · 14×14 cm (model), C24 · przegubowy, L = 2,77 m (od płyty PF1 (podwalina))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,15  | 1,00  | 15% | (6.23)/(6.24) |
| Docisk B6 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,75 MPa | 2,80 MPa | 27% | (6.3), l_ef = l + 2·30 mm |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,75 MPa | 2,31 MPa | 32% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 11,30; 5,34

*L_cr = 2,77 m, λ = 69, λ_rel = 1,16, k_c = 0,571; N_Ed = 21,0 kN*

**`SL19` — Stolec w szczycie D pod B4** · 14×14 cm (model), C24 · przegubowy, L = 0,38 m (na nadprożu otworu O0-03)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,02  | 1,00  | 2% | (6.23)/(6.24) |
| Docisk B4 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,19 MPa | 2,80 MPa | 7% | (6.3), l_ef = l + 2·30 mm |
| Docisk stolca do nadproża O0-03 σ_c,90,d ≤ k_c,90·f_c,90,d | 0,19 MPa | 2,31 MPa | 8% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 2,91; 1,38

*L_cr = 0,38 m, λ = 9, λ_rel = 0,16, k_c = 1,000; N_Ed = 5,4 kN*

**`SL20` — Słupek w szczycie D pod B5** · 14×14 cm (model), C24 · przegubowy, L = 3,15 m (od płyty PF1 (podwalina))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,02  | 1,00  | 2% | (6.23)/(6.24) |
| Docisk B5 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,08 MPa | 1,73 MPa | 4% | (6.3), l_ef = l + 2·30 mm |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,06 MPa | 1,73 MPa | 4% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 1,35; 0,54

*L_cr = 3,15 m, λ = 78, λ_rel = 1,32, k_c = 0,469; N_Ed = 1,8 kN*

**`SL21` — Stolec w szczycie D pod B6** · 14×14 cm (model), C24 · przegubowy, L = 0,38 m (na nadprożu otworu O0-04)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,02  | 1,00  | 2% | (6.23)/(6.24) |
| Docisk B6 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,18 MPa | 2,80 MPa | 6% | (6.3), l_ef = l + 2·30 mm |
| Docisk stolca do nadproża O0-04 σ_c,90,d ≤ k_c,90·f_c,90,d | 0,18 MPa | 2,31 MPa | 8% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 2,64; 1,29

*L_cr = 0,38 m, λ = 9, λ_rel = 0,16, k_c = 1,000; N_Ed = 5,0 kN*

**`N-O0-02` — Nadproże O0-02 w ścianie S0-01 — siła skupiona: stolec SL11 pod B9** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,16 m, siła w odległości 0,57 m od podpory (G 2,2 kN, S 1,3 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,43 MPa | 14,77 MPa | 10% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,19 MPa | 2,46 MPa | 8% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,2 mm | 3,9 mm | 4% | (7.2), NA [ZAŁ] |

**`N-O0-07` — Nadproże O0-07 w ścianie S0-04 — siła skupiona: stolec SL13 pod B4** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,44 m, siła w odległości 0,61 m od podpory (G 5,5 kN, S 2,7 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 3,92 MPa | 14,77 MPa | 27% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,48 MPa | 2,46 MPa | 19% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,7 mm | 4,8 mm | 16% | (7.2), NA [ZAŁ] |

**`N-O0-03` — Nadproże O0-03 w ścianie S0-02 — siła skupiona: stolec SL19 pod B4** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,44 m, siła w odległości 0,99 m od podpory (G 2,9 kN, S 1,4 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,83 MPa | 14,77 MPa | 12% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,30 MPa | 2,46 MPa | 12% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,3 mm | 4,8 mm | 7% | (7.2), NA [ZAŁ] |

**`N-O0-04` — Nadproże O0-04 w ścianie S0-02 — siła skupiona: stolec SL21 pod B6** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,44 m, siła w odległości 0,45 m od podpory (G 2,6 kN, S 1,3 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,69 MPa | 14,77 MPa | 11% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,28 MPa | 2,46 MPa | 11% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,3 mm | 4,8 mm | 7% | (7.2), NA [ZAŁ] |

**`N-O0-01` — Nadproże O0-01 w ścianie S0-01 — siła skupiona: krokiew koszowa W** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,44 m, siła w odległości 0,36 m od podpory (G 1,5 kN, S 1,2 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,06 MPa | 14,77 MPa | 7% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,22 MPa | 2,46 MPa | 9% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,2 mm | 4,8 mm | 4% | (7.2), NA [ZAŁ] |

**`N-O0-06` — Nadproże O0-06 w ścianie okapowej S0-03 — krokwie przez murłatę** · 14×20 cm [ZAŁ], C24 · L = 1,44 m, q z reakcji krokwi

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,94 MPa | 14,77 MPa | 6% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,20 MPa | 2,46 MPa | 8% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,2 mm | 4,8 mm | 5% | (7.2), NA [ZAŁ] |

**`N-O0-05` — Nadproże O0-05 w ścianie okapowej S0-03 — krokwie przez murłatę** · 14×20 cm [ZAŁ], C24 · L = 0,79 m, q z reakcji krokwi

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,28 MPa | 14,77 MPa | 2% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,11 MPa | 2,46 MPa | 4% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,0 mm | 2,6 mm | 1% | (7.2), NA [ZAŁ] |

**`SC-OK` — Słupek ściany okapowej (S0-03) — krokwie + wiatr** · 6×14 co 0,625 m (model: SZKIELET14), C24 · L = 2,45 m (podwalina −0,095 → oczep 2,354); w = 0,56 kN/m² (strefa D, kat. II); wyboczenie z płaszczyzny ściany (h = 14 cm) — w płaszczyźnie trzyma OSB [ZAŁ]; ciężar ściany SZ1 0,75 kN/m² (z warstw modelu)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,16  | 1,00  | 16% | (6.23)/(6.24) |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,17 MPa | 1,73 MPa | 10% | (6.3), l_ef = l + 2·30 mm |

*L_cr = 2,45 m, λ = 61, λ_rel = 1,03, k_c = 0,669; N_Ed = 2,9 kN, M_Ed = 0,39 kNm (wiatr)*

**`TS-y` — Tarcze ścian — wiatr na ścianę podłużną (N/S, z werandą) → szczyty S0-02, S0-04 + ściana C** · OSB/3 15 mm jednostronnie, gwoździe 2,8×60 co 75 mm [ZAŁ], OSB/3 + C24 · 9.2.4.2 metoda A: F_f,Rd = 0,465 kN (tryb (d), k_mod = 0,90), ×1,2 na obwodzie → 7,44 kN/m; Σ b_i·c_i = 11,42 m; S0-02: h 2,37, pasma 0,89 / 1,61 / 0,89; S0-04: h 2,37, pasma 3,64 / 1,05; S0-05: h 2,45, pasma 1,95 / 0,29 / 1,95 (pominięte < h/4: 0,29)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Nośność tarczowa F_v,Ed ≤ F_v,Rd | 31,5 kN | 85,0 kN | 37% | PN-EN 1995-1-1 9.2.4.2 (9.21)–(9.23) |

*Wiatr: A = 35,0 m², q_p = 0,544 kN/m², c_pe,D − c_pe,E = 1,1 [UPR], γ_Q = 1,5. Siła w kotwie narożnej (hold-down) pasma o pełnej szerokości: T_d ≈ F_v,Ed·h/Σb_i·c_i = 6,7 kN; kotwy podwaliny na ścinanie i kotwy narożne — w PT.*

**`TS-x` — Tarcze ścian — wiatr na szczyt (E/W) → ściany S0-01, S0-03** · OSB/3 15 mm jednostronnie, gwoździe 2,8×60 co 75 mm [ZAŁ], OSB/3 + C24 · 9.2.4.2 metoda A: F_f,Rd = 0,465 kN (tryb (d), k_mod = 0,90), ×1,2 na obwodzie → 7,44 kN/m; Σ b_i·c_i = 12,90 m; S0-01: h 2,45, pasma 1,47 / 1,10 / 3,85; S0-03: h 2,45, pasma 3,84 / 1,98 / 0,97

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Nośność tarczowa F_v,Ed ≤ F_v,Rd | 18,3 kN | 96,0 kN | 19% | PN-EN 1995-1-1 9.2.4.2 (9.21)–(9.23) |

*Wiatr: A = 20,4 m², q_p = 0,544 kN/m², c_pe,D − c_pe,E = 1,1 [UPR], γ_Q = 1,5. Siła w kotwie narożnej (hold-down) pasma o pełnej szerokości: T_d ≈ F_v,Ed·h/Σb_i·c_i = 3,5 kN; kotwy podwaliny na ścinanie i kotwy narożne — w PT.*

**`PM-1` — Kontrlegar pomostu werandy 5×10 na sztorc co 0,48 m** · 5×10 cm, C24 · wspornik 0,07 | przęsło 1,22 (legar przedni → tylny) | wspornik 0,79 m do szczeliny przy ścianie; g = 0,21 kN/m² [ZAŁ], q = 2,0 kN/m² [ZAŁ — kat. A]; kl. użytk. 2 (pod dachem)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 5,76 MPa | 14,77 MPa | 39% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,60 MPa | 2,46 MPa | 24% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 2,6 mm | 5,2 mm | 50% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/300 | 0,2 mm | 4,1 mm | 4% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: legar przedni [kN/m]: 0,09; 0,86; legar tylny [kN/m]: 0,34; 3,29

*Wspornik od strony ściany: kontrlegar bez podpory przy budynku (szczelina 2 cm) — przy większym wysięgu dodać legar przyścienny na trzecim rzędzie stóp lub wspornikach z płyty [UPR].*

**`PM-2` — Legar tylny pomostu 2×5×12 na trzonach stóp FP** · 2×5×12 = 10×12 cm [model: opis T1], C24 · belka ciągła, przęsła 1,82 / 1,22 / 1,22 / 1,82 m; q_G = 0,34 kN/m, q_Q = 3,29 kN/m (reakcje PM-1)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 7,10 MPa | 14,77 MPa | 48% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 1,09 MPa | 2,46 MPa | 44% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 2,4 mm | 6,1 mm | 39% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x = 1,33: 0,32; 2,66; x = 3,15: 0,76; 6,35; x = 4,37: 0,29; 2,46; x = 5,59: 0,76; 6,35; x = 7,41: 0,32; 2,66

**`PM-3` — Legar przedni pomostu 2×5×12 na wspornikach podstaw słupów** · 2×5×12 = 10×12 cm [model: opis T1], C24 · belka ciągła, przęsła 1,82 / 1,22 / 1,22 / 1,82 m; q_G = 0,09 kN/m, q_Q = 0,86 kN/m (reakcje PM-1)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,91 MPa | 14,77 MPa | 13% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,29 MPa | 2,46 MPa | 12% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,6 mm | 6,1 mm | 11% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x = 1,33: 0,11; 0,69; x = 3,15: 0,27; 1,65; x = 4,37: 0,10; 0,64; x = 5,59: 0,27; 1,65; x = 7,41: 0,11; 0,69

**`ZS-1` — Zastrzały werandy w płaszczyźnie B1 + słup pod zastrzałem** · 10×10 cm [ZAŁ — brak w modelu], C24 · zastrzały w przęsłach skrajnych (1,33–3,15 i 5,59–7,41), ramiona 0,53 / 0,60 m (wizualizacja), L = 0,80 m; słup przegubowy na podstawie, h = 1,92 m; H_k = 3,64 kN (wiatr wzdłuż x: A_dach = 3,08 m², c_f 1,3; słupy 1,34 m², c_f 2,0 [UPR]) + imperfekcja φ = 0,005 → 0,11 kN; 2 zastrzały czynne (tylko ściskanie)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zastrzał: ściskanie z wyboczeniem N_d/(k_c·A) ≤ f_c,0,d | 1,41 MPa | 14,54 MPa | 10% | (6.23), λ = 28, k_c = 0,959 |
| Wrąb zastrzału w słupie σ_c,α,d ≤ f_c,α,d (α = 49°) | 1,01 MPa | 4,06 MPa | 25% | (6.16) [UPR: powierzchnia czoła zastrzału] |
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,53  | 1,00  | 53% | (6.23)/(6.24) |

*L_cr = 1,92 m, λ = 48, λ_rel = 0,81, k_c = 0,822; N_Ed = 4,6 kN, M_Ed = 3,88 kNm (wiatr)*

*Słup SL4: moment w węźle zastrzału M_k = V_k·(h − a_v) = 2,53 kNm (V_k = 1,82 kN); siła w zastrzale N_k = 8,81 kN. Kierunek y: weranda połączona z budynkiem murłatami B2/B3 i płatwiami — zastrzały boczne przy SL1/SL5 konstrukcyjnie.*

**`ST-1` — Podstawa stalowa słupa werandy (SL23 pod SL2)** · RK 100×100×5 [model], S235 · wspornik utwierdzony w trzonie, h = 0,43 m; N_Ed = 8,5 kN, M_Ed = 1,46 kNm (siła z zastrzałów V_k·h + reakcja legara przedniego na mimośrodzie 10 cm [ZAŁ])

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| σ = N/A + M/W_el ≤ f_y/γ_M0 | 30 MPa | 235 MPa | 13% | PN-EN 1993-1-1 (6.1) [UPR: przekrój ostrokątny] |

**`FS` — Stopy pod słupami werandy 50×50 (miarodajna FS2 pod SL2)** · 50×50×25 + trzon 30×30 [model], C25/30 · V_d = 14,9 kN (dach + pomost + ciężar własny stopy, trzonu i gruntu); q_Rd = 150 kPa [ZAŁ — brak badań]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Docisk do podłoża σ_d ≤ q_Rd | 60 kPa | 150 kPa | 40% | PN-EN 1997-1 [ZAŁ q_Rd] |

**`FP` — Stopy pod legarem pomostu 40×40 (miarodajna FP4)** · 40×40×20 + trzon 25×25 [model], C25/30 · V_d = 14,8 kN (pomost g + q = 2,0 kN/m², ciężar własny); q_Rd = 150 kPa [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Docisk do podłoża σ_d ≤ q_Rd | 93 kPa | 150 kPa | 62% | PN-EN 1997-1 [ZAŁ q_Rd] |

**`XPS` — Płyta PF1 na XPS 300 — docisk (miarodajne: SL18)** · płyta 20 cm na XPS 2×10 cm [model], XPS 300 · rozkład 45° przez płytę [UPR], przy krawędzi ograniczony; płyta + podłoga 6,18 kN/m², q = 2,0 kN/m² [ZAŁ]; słupek SL18 w S0-05: N_k = 11,3 + 5,3 kN, pole 0,54×0,54 m

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Docisk do XPS σ_d ≤ f_cd | 93 kPa | 130 kPa | 71% | f_cd = 130 kPa [ZAŁ: XPS 300, pełzanie 2 % / 50 lat] |

### 5.6 Usztywnienie budynku (tarcze ścian z OSB/3)

PN-EN 1995-1-1 9.2.4.2, metoda A: OSB/3 15 mm od wewnątrz, gwoździe gładkie 2,8×60 co 75 mm na obwodzie arkusza [ZAŁ]. Łącznik (8.6): f_h,1 = 41,4 MPa (OSB, 8.22), f_h,2 = 21,1 MPa (C24), F_v,Rk = 0,672 kN (tryb (d), bez efektu liny), k_mod = 0,90, γ_M = 1,3 → F_f,Rd = 0,465 kN; ×1,2 (9.2.4.2(5)) / s → 7,44 kN/m. Pasma ścian między otworami: b_i ≥ h/4, c_i = min(1; b_i/b_0), b_0 = h/2; pasma z otworami pominięte.

| Kierunek wiatru | A [m²] | F_v,Ed [kN] | Σ b_i·c_i [m] | F_v,Ed/Σ [kN/m] | F_v,Rd [kN] | η | Kotwa narożna T_d [kN] |
|---|---|---|---|---|---|---|---|
| wiatr na ścianę podłużną (N/S, z werandą) → szczyty S0-02, S0-04 + ściana C | 35,0 | 31,5 | 11,42 | 2,75 | 85,0 | 37% | 6,7 |
| wiatr na szczyt (E/W) → ściany S0-01, S0-03 | 20,4 | 18,3 | 12,90 | 1,42 | 96,0 | 19% | 3,5 |

c_pe,D − c_pe,E = 1,1 [UPR]; siła z wysokości ściany i połowy wysokości dachu przypisana w całości tarczom (zachowawczo). Tarcza dachu: WF 80 i dachówka nie tworzą tarczy — wiatrownice / stężenia połaci w PT.

### 5.7 Punkty podparcia na ścianach (stolce, końce płatwi, kosze)

| Ściana | Element podpierany | x; y [m] | G_k [kN] | S_k [kN] | Pod spodem |
|---|---|---|---|---|---|
| S0-01 | słupek SL10 pod B7 | 3,15; 0,00 | 3,7 | 2,3 | słupek ściany (pełny odcinek) |
| S0-01 | stolec SL11 pod B9 | 4,37; 0,00 | 2,2 | 1,3 | **otwór O0-02** (drzwi zewn, 1,02 m) → nadproże |
| S0-01 | słupek SL12 pod B8 | 5,59; 0,00 | 3,7 | 2,3 | słupek ściany (pełny odcinek) |
| S0-04 | stolec SL13 pod B4 | 0,00; 1,81 | 5,5 | 2,7 | **otwór O0-07** (okno, 1,30 m) → nadproże |
| S0-04 | słupek SL14 pod B5 | 0,00; 3,00 | 3,0 | 1,4 | słupek ściany (pełny odcinek) |
| S0-04 | słupek SL15 pod B6 | 0,00; 4,19 | 5,9 | 2,8 | słupek ściany (pełny odcinek) |
| S0-05 | słupek SL16 pod B4 | 5,59; 1,81 | 9,4 | 4,7 | słupek ściany (pełny odcinek) |
| S0-05 | słupek SL17 pod B5 | 5,59; 3,00 | 6,1 | 3,0 | słupek ściany (pełny odcinek) |
| S0-05 | słupek SL18 pod B6 | 5,59; 4,19 | 11,3 | 5,3 | słupek ściany (pełny odcinek) |
| S0-02 | stolec SL19 pod B4 | 8,74; 1,81 | 2,9 | 1,4 | **otwór O0-03** (okno, 1,30 m) → nadproże |
| S0-02 | słupek SL20 pod B5 | 8,74; 3,00 | 1,3 | 0,5 | słupek ściany (pełny odcinek) |
| S0-02 | stolec SL21 pod B6 | 8,74; 4,19 | 2,6 | 1,3 | **otwór O0-04** (okno, 1,30 m) → nadproże |
| S0-01 | krokiew koszowa W | 1,76; 0,00 | 1,5 | 1,2 | **otwór O0-01** (okno, 1,30 m) → nadproże |
| S0-01 | krokiew koszowa E | 6,98; 0,00 | 1,5 | 1,2 | słupek ściany (pełny odcinek) |

## 6. Ogólny silnik obliczeń `lamela.obliczenia.konstrukcja` — nie stosować

Silnik obliczeń repozytorium zakłada budynek murowano-żelbetowy. Jego wyniki **nie dotyczą tego budynku**, bo:

- liczy nadproża jako żelbetowe, a ściany jako murowe (PN-EN 1996);
- nie prowadzi obciążeń dachu spadzistego przez krokwie i płatwie do słupków;
- przyjmuje strefę śniegową 2 i D_min = 1,0 m z innego projektu (dla Lubrzy: strefa I, h_z = 0,8 m — §4).

W pierwszej wersji modelu trafny był tylko jego wniosek o zbyt płytkich blokach werandy. Skorygowano je w wersji 0.2, a w wersji 0.3 bloki zastąpiono stopami z trzonami i podstawami stalowymi (§4.2).

## 7. Dalsze kroki

1. Model: dodać zastrzały werandy (płaszczyzna B1 i boczne) — dziś są tylko w wizualizacji; poz. ZS-1 liczona dla przekroju przyjętego.
2. Projekt konstrukcji z obliczeniami połączeń:
   - wieszaki płatwi werandy przy płatwiach głównych;
   - stolce na nadprożach;
   - łańcuch kotwień na ssanie: krokwie ↔ B1/murłaty ↔ słupy ↔ podstawy ↔ trzony (§4.2);
   - kotwy podwalin i kotwy narożne tarcz (§5.6), wsporniki legara przedniego na podstawach;
   - zastrzały werandy, krokwie koszowe, kleszcze, stężenia połaci.
3. Płyta ocieplona: płyta sprężysta na XPS (docisk pod słupkami, przebicie, zbrojenie pasm pod ścianami), opaska przeciwmrozowa wg PN-EN ISO 13793 (§4.1, §4.3).
4. Opinia geotechniczna z ZWG, a po niej sprawdzenie stóp (docisk, wypór) i podłoża płyty na rzeczywistym gruncie.
5. Ścianki S0-07 i S0-08 pod płatwią: szczelina ugięciowa i mocowanie przesuwne.
6. Po każdej zmianie modelu ponownie wygenerować rysunki, IFC i tę weryfikację (README → „Odtworzenie”).
