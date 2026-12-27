# Weryfikacja spójności konstrukcyjnej — Dom w Krzemowej Dolinie

Model `budynek.yaml` w. 0.7 (2026-12-27) · koncepcja Inwestora (skany 11.11.2026: rzut, fundamenty, więźba, przekrój) · wygenerowano 2026-12-27 skryptem `tools/krzemowa_dolina/weryfikacja_konstrukcji.py`

> **Charakter dokumentu:** weryfikacja spójności koncepcji i modelu (drogi obciążeń, podparcia, zgodność rysunków) z orientacyjnym sprawdzeniem nośności. To nie jest projekt konstrukcji — wymaga weryfikacji i podpisu konstruktora z uprawnieniami. [ZAŁ] — założenie, [UPR] — uproszczenie.

## 1. Wynik

**Ustalenia:** 0 krytyczne (A), 7 istotne (B), 6 drobne (C). **Kontrole modelu:** 125 OK, 8 uwag, 0 błędów.

Najważniejsze:

1. **Model odwzorowuje ustrój nośny z koncepcji.** Dach domu jest płatwiowo-kleszczowy: płatew kalenicowa B5, płatwie pośrednie B4/B6 i 9 słupków lub stolców w szczytach i w ścianie C; połać płd. jest ciągła. Każda belka ma w modelu jawnie zapisane podpory.
2. **Płatwie pośrednie z drewna klejonego GL28h 20×24 zamiast 12×20 z koncepcji** przenoszą przęsło 5,59 m bez słupa w pokoju dziennym (η = 37% / 37%). Spód płatwi +4,904 = sufit +4,89. Płatew kalenicowa 12×20 C24: η = 51%. Krokwie: η = 9% (dach domu) / 68% (zadaszenie tarasu). Wszystkie sprawdzone pozycje spełniają warunki.
3. **Taras zadaszony 4 m na całą szerokość — obiekt odrębny od budynku.** Dach DS2 6° 48,35 m² wzdłuż połaci (≤ 50 m²), pomost ze stopniami 43,05 m² (zgłoszenie — art. 29 ust. 1 pkt 22 lit. b PB); dach 10,4 cm pod okapem domu, bez styku. Ustrój: krokwie 8×16 (η = 68%), belki B1/B7 (η = 47% / 51%), 8 słupów 14×14 (η ≤ 93%), zastrzały (η = 16% / 76%), podstawy (η = 24%), kotwy (η = 59%), pomost (η ≤ 55%). Wiata przy ścianie domu: ssanie c_f = −1,4 (φ = 1) — odrywanie stóp η = 59% (przy wyporze wody 97%).
4. **Posadowienie:** płyta PF1 ocieplona (XPS pod płytą, opaska przeciwmrozowa) — docisk do XPS η = 84%. Taras na stopach 220×60×50 / 160×60×30 / 135×135×30 / 125×125×30 z trzonami 30×30 (spód −1,40): D = 0,87…0,95 m ≥ h_z = 0,80 m (teren projektowany, zapas 7–15 cm), docisk η = 42% (q_Rd [ZAŁ]), stopy pomostu η = 72%. Tarcze ścian z OSB/3: η = 74% / 46%.
5. **Zastrzały i krokwie podwójne zadaszenia nie są elementami modelu** (tylko wizualizacja i niniejsze obliczenia [ZAŁ]) — trzeba je wprowadzić do modelu i rysunków. W projekcie konstrukcji zostaje też: węzły ram (przenikanie belek poprzecznych, §2), łańcuch kotwień na ssanie, stolce na nadprożach, kotwy tarcz i opinia geotechniczna z ZWG (ustalenia B i C).

### 1.1 Zmiany w modelu od w. 0.3 — wpływ na konstrukcję

- **v0.7 — dach domu 40° z blachy** (v0.6: 30° i dachówka): pokrycie z deskowaniem 0,209 kN/m² zamiast 0,50 kN/m², ściany wyższe o dalsze 0,36 m, zadaszenie tarasu 6° zamiast 3°. Lżejszy dach = większe znaczenie ssania wiatru; wyższy budynek = większe siły w tarczach ścian.
- **v0.6 i v0.7 — uwagi Inwestora z 19–20.12.2026.** Dach domu 40° (v0.5: 16°), ściany wyższe o 1,16 m, dom dłuższy o 1,00 m: okap +3,48, kalenica +6,61, sufit płaski +4,89. Rozpiętości płatwi 5,59 m i 4,15 m; słupki szczytów do 6,18 m. Doszły: parcie i ssanie wiatru na połać, słupek szczytu na wiatr (SC-SZ), strop nad łazienką (ST2), nadproża wszystkich otworów w ścianach okapowych, okna połaciowe w polach między krokwiami (bez wymianów).
- **v0.6 — taras 4 m**, dach DS2 6° niżej niż okap domu: krokwie 8×16 co 0,64 m (0,323 kN/m² połaci) na belkach B1 (spód +2,15) i B7 (spód +2,54), belki poprzeczne B2/B8/B9/B3; słupy SL11…SL18 14×14 od +0,13 na podstawach RK 100×100×5; stopy 220×60×50 / 160×60×30 / 135×135×30 / 125×125×30 (spód −1,40); słupy tylne przy ścianie domu, więc stopy tylne wydłużone wzdłuż ściany; śnieg z zaspą i zsuwem z dachu domu; pomost na legarach w 3 rzędach. Obiekt bez połączeń z budynkiem — usztywnienie wyłącznie zastrzałami.
- v0.3 — ściana SZ1: płyta WF 160 od zewnątrz zamiast DWD 16, OSB/3 15 mm od wewnątrz jako tarcza, słupki 6×14 co ≤ 0,625 m; ciężar z warstw modelu 0,75 kN/m². Ściana C (SW1) też z OSB/3.
- v0.3 — dach DSP1: WF 80 nad krokwiami + membrana, kontrłaty 40×60; pokrycie od v0.7: blacha na rąbek na deskowaniu 0,209 kN/m². Ciężar dachu: 0,637 kN/m² połaci.
- v0.3 — posadowienie: płyta PF1 ŻB 20 cm ocieplona (wierzch −0,095, XPS 2×10, pospółka 30 cm, opaska XPS) zamiast płyty z żebrami — słupki i ściany stoją bezpośrednio na płycie (§4.3). ±0,00 = 81,80 m n.p.m. (v0.2: 81,55); teren projektowany −0,45.
- Stolce nad oknami i drzwiami stoją na nadprożach 14×20 (spód stolca = nadproże + 0,20). Bez zmian: więźba domu (krokwie 8×20, płatwie, słupki) i podpory jej belek.

| # | Waga | Temat | Ustalenie | Zalecenie | Odn. |
|---|---|---|---|---|---|
| 1 | **B** | Ssanie wiatru na zadaszenie tarasu — łańcuch kotwień i stopy (K-B5) | Wiata jednospadowa 6° przy ścianie domu (φ = 1): c_f = −1,4, wypadkowa w d/4 od krawędzi nawietrznej — W↑_k do 11,3 kN na słup (SL13) wobec G_k dachu i słupa 3,8 kN. Krokiew ↔ belka: T_d do 2,53 kN; słup ↔ podstawa: T_d do 13,5 kN; kotwy podstawy η = 59%. Stopy z trzonem i gruntem równoważą ssanie. | Ciągły łańcuch kotwień: łączniki krokwiowe na każdej krokwi, B1/B7 ↔ słup (blachy/śruby), słup ↔ podstawa (trzpień lub blachy na rozciąganie), podstawa ↔ trzon (kotwy wklejane wg ETA). | §4.2, §5 poz. KT-1, FS |
| 2 | **B** | Zastrzały i krokwie podwójne zadaszenia — brak w modelu | Słupy tarasu stoją przegubowo na podstawach stalowych — bez zastrzałów zadaszenie jest mechanizmem w obu kierunkach (K-B4). Zastrzały 10×10 przy każdym słupie (geometria z wizualizacji): rama podłużna η = 16%, ramy poprzeczne η = 76%; słupy do η = 93%, podstawy RK 100×100×5 [model]: η = 24%. | Dodać zastrzały i krokwie podwójne nad słupami do modelu (rysunki, IFC) i do PT; połączenia zastrzał–słup i zastrzał–belka/krokiew z łącznikami na rozciąganie (zmiana kierunku wiatru); tarcza z deskowania dachu (gwoździe do krokwi) rozdziela siły na ramy. Mały zapas ram poprzecznych (belka B2, η = 76%) i słupów — w ramach pośrednich belka poprzeczna 14×20 pod krokwiami (jak B2/B3) zamiast krokwi podwójnej albo zastrzały o dłuższych ramionach. | §5 poz. ZS-1, ZS-2, ST-1 |
| 3 | **B** | Węzły ram zadaszenia — przenikanie belek i słupów w modelu | Belki ram skrajnych przy słupach tylnych przechodzących do belki tylnej: B2 ↔ SL15, B3 ↔ SL18, B8 ↔ SL16, B9 ↔ SL17. | W modelu i PT rozwiązać węzły: belki poprzeczne jako kleszcze 2× poniżej belki czołowej i obejmujące słupy tylne (śruby) albo wręby z osłabieniem przekroju — sprawdzić w PT. | §2 |
| 4 | **B** | Stopy tylne tarasu FS5–FS8 przy fundamencie domu | krawędź stopy 0 cm od krawędzi płyty/XPS, spód 60 cm poniżej spodu pospółki (−0,795); opaska XPS nad stopą: 60,0 cm. | Wykop stopy wchodzi w strefę podłoża płyty (nachylenie 1:1) i dochodzi do opaski — stopy tylne wykonać przed zasypaniem/w jednym wykopie z płytą (zagęszczenie warstwami) albo odsunąć rząd tylny; opaska XPS ciągła nad stopą. | §2 |
| 5 | **B** | Siły skupione na nadprożach | Słupki pod płatwiami wypadają nad otworami O0-04, O0-07, O0-08 (jak w koncepcji); w modelu stoją na nadprożach 14×20 (stolce). Nadproża w koncepcji niezwymiarowane. | Nadproża 14×20 C24 wystarczają (η ≤ 32%) — podwójne słupki przy ościeżach, połączenie stolca z nadprożem (kotwy, płytki); wrysować w projekcie konstrukcji. | §5 poz. N-… |
| 6 | **B** | Węzły belek na wieszakach | Końce belek dochodzą do lica innych belek: B2 → B1, B3 → B1, B8 → B1, B9 → B1. | Zaprojektować wieszaki stalowe (łączniki wg ETA), sprawdzić docisk i rozwarstwienie belki podpierającej. | §2, §5 |
| 7 | **B** | Brak danych geotechnicznych, płytka woda gruntowa | Opór podłoża pod stopami tarasu q_Rd = 150 kPa i XPS na pospółce zagęszczonej przyjęte [ZAŁ]; teren: pierwszy poziom wodonośny ≤ 1 m p.p.t. (ONGEO) — spód stóp −1,40 może być pod ZWG. | Opinia geotechniczna (kat. I) z ZWG przed projektem budowlanym; przy ZWG nad spodem stóp — wypór (§4.2), drenaż opaskowy i warstwa odcinająca pod płytą. | §4 |
| 8 | **C** | Taras zadaszony jako obiekt odrębny — zgłoszenie (art. 29 ust. 1 pkt 22 lit. b PB) | Dach 48,35 m² wzdłuż połaci (rzut 48,08 m²), pomost ze stopniami 43,05 m² (> 35 m² — taras wymaga zgłoszenia, dach ≤ 50 m²: zapas 1,65 m²); dach 10,4 cm pod okapem domu bez styku, szczelina przy elewacji: dach 3,0 cm, pomost 2,0 cm; żaden element w obrysie budynku. | Nie powiększać dachu tarasu (≤ 50 m²); bez połączeń z budynkiem (rynna, obróbki, pomost) — także w wykonawstwie. | §2 |
| 9 | **C** | Śnieg z dachu domu nad zadaszeniem tarasu | Zadaszenie leży 0,52 m pod okapem połaci płd. domu (40° > 15°) — zsuw śniegu i zaspa wg PN-EN 1991-1-3 5.3.6: μ_s = 0,60, μ_w = 1,49, μ₂ = 2,09 na długości l_s = 5,0 m; policzone (KR-T 68%, B7 51%). | Płotki śniegowe na połaci płd. domu (pas przy okapie), osłona rynny; w PT zaspa także dla śniegu wyjątkowego. | §5.1, poz. KR-T |
| 10 | **C** | Usztywnienie (tarcze) ścian szkieletowych — OSB/3 15 mm | Metoda A (PN-EN 1995-1-1 9.2.4.2), gwoździe 2,8×60 co 75 mm [ZAŁ]: η = 74% (szczyty + ściana C) i 46% (ściany podłużne). Siła w kotwie narożnej do 20,1 kN. | W PT: rozstaw gwoździ na obwodzie arkuszy, kotwy narożne (hold-down) na końcach pasm, kotwy podwalin na ścinanie, tarcza dachu (WF 80 nie jest tarczą — wiatrownice / stężenia połaci). | §5.6 |
| 11 | **C** | Docisk płyty do XPS pod słupkami i ścianami | Rozkład 45° przez płytę 20 cm: σ_d do 110 kPa (SL4) wobec f_cd = 130 kPa [ZAŁ] (η = 84%). | Potwierdzić w PT (płyta sprężysta na podłożu, przebicie pod słupkami, zbrojenie pasm pod ścianami). | §4.3 |
| 12 | **C** | Ścianka S0-07 pod płatwią B6 | Ścianka działowa stoi pod płatwią B6 bez słupka (podpory płatwi: A–C–D); ugięcie końcowe płatwi nad ścianką do 9,5 mm. | Szczelina pod sufitem ≥ 10 mm i mocowanie przesuwne ścianki (kątowniki z otworem fasolowym) — ścianka nie może podpierać płatwi. | §2, §5 |
| 13 | **C** | Ścianka S0-08 pod płatwią B6 | Ścianka działowa stoi pod płatwią B6 bez słupka (podpory płatwi: A–C–D); ugięcie końcowe płatwi nad ścianką do 9,5 mm. | Szczelina pod sufitem ≥ 10 mm i mocowanie przesuwne ścianki (kątowniki z otworem fasolowym) — ścianka nie może podpierać płatwi. | §2, §5 |

## 2. Spójność geometryczna modelu (kontrole automatyczne)

| Grupa | Element | Kontrola | Wartość w modelu | Wymaganie | Stan | Uwagi |
|---|---|---|---|---|---|---|
| Słupy | `SL1` | Stolec w ścianie S0-04 — oparcie | nadproże otworu O0-07 (1,10 m), wierzch 2,30 | nadproże 14×20 pod stolcem | OK | Nadproże obciążone siłą skupioną — §5 poz. N-… |
| Słupy | `SL2` | Słupek w ścianie S0-04 — oparcie | wierzch płyty −0,095, w obrysie PF1 | płyta ocieplona pod słupkiem | OK | Siła skupiona na płycie — docisk do XPS (§4.3); przebicie płyty — w PT. |
| Słupy | `SL3` | Stolec w ścianie S0-04 — oparcie | nadproże otworu O0-08 (1,30 m), wierzch 2,30 | nadproże 14×20 pod stolcem | OK | Nadproże obciążone siłą skupioną — §5 poz. N-… |
| Słupy | `SL4` | Słupek w ścianie S0-05 — oparcie | wierzch płyty −0,095, w obrysie PF1 | płyta ocieplona pod słupkiem | OK | Siła skupiona na płycie — docisk do XPS (§4.3); przebicie płyty — w PT. |
| Słupy | `SL5` | Słupek w ścianie S0-05 — oparcie | wierzch płyty −0,095, w obrysie PF1 | płyta ocieplona pod słupkiem | OK | Siła skupiona na płycie — docisk do XPS (§4.3); przebicie płyty — w PT. |
| Słupy | `SL6` | Słupek w ścianie S0-05 — oparcie | wierzch płyty −0,095, w obrysie PF1 | płyta ocieplona pod słupkiem | OK | Siła skupiona na płycie — docisk do XPS (§4.3); przebicie płyty — w PT. |
| Słupy | `SL7` | Słupek w ścianie S0-02 — oparcie | wierzch płyty −0,095, w obrysie PF1 | płyta ocieplona pod słupkiem | OK | Siła skupiona na płycie — docisk do XPS (§4.3); przebicie płyty — w PT. |
| Słupy | `SL8` | Słupek w ścianie S0-02 — oparcie | wierzch płyty −0,095, w obrysie PF1 | płyta ocieplona pod słupkiem | OK | Siła skupiona na płycie — docisk do XPS (§4.3); przebicie płyty — w PT. |
| Słupy | `SL9` | Stolec w ścianie S0-02 — oparcie | nadproże otworu O0-04 (1,60 m), wierzch 2,30 | nadproże 14×20 pod stolcem | OK | Nadproże obciążone siłą skupioną — §5 poz. N-… |
| Słupy | `SL10` | Element ustroju? | STAL_KOMIN, z 1,20…7,06 | — | INFO | Komin systemowy zapisany jako „słup” — nie jest elementem ustroju nośnego; przejście przez połać N wymaga wymianu i odstępu od drewna wg DTR komina. |
| Słupy | `SL11` | Słup tarasu na podstawie stalowej SL19 | spód słupa 0,13 = wierzch SL19; nad pomostem 15 cm | oś i rzędna zgodne; drewno ≥ 15 cm nad pomostem (K-B8) | OK |  |
| Słupy | `SL12` | Słup tarasu na podstawie stalowej SL20 | spód słupa 0,13 = wierzch SL20; nad pomostem 15 cm | oś i rzędna zgodne; drewno ≥ 15 cm nad pomostem (K-B8) | OK |  |
| Słupy | `SL13` | Słup tarasu na podstawie stalowej SL21 | spód słupa 0,13 = wierzch SL21; nad pomostem 15 cm | oś i rzędna zgodne; drewno ≥ 15 cm nad pomostem (K-B8) | OK |  |
| Słupy | `SL14` | Słup tarasu na podstawie stalowej SL22 | spód słupa 0,13 = wierzch SL22; nad pomostem 15 cm | oś i rzędna zgodne; drewno ≥ 15 cm nad pomostem (K-B8) | OK |  |
| Słupy | `SL15` | Słup tarasu na podstawie stalowej SL23 | spód słupa 0,13 = wierzch SL23; nad pomostem 15 cm | oś i rzędna zgodne; drewno ≥ 15 cm nad pomostem (K-B8) | OK |  |
| Słupy | `SL16` | Słup tarasu na podstawie stalowej SL24 | spód słupa 0,13 = wierzch SL24; nad pomostem 15 cm | oś i rzędna zgodne; drewno ≥ 15 cm nad pomostem (K-B8) | OK |  |
| Słupy | `SL17` | Słup tarasu na podstawie stalowej SL25 | spód słupa 0,13 = wierzch SL25; nad pomostem 15 cm | oś i rzędna zgodne; drewno ≥ 15 cm nad pomostem (K-B8) | OK |  |
| Słupy | `SL18` | Słup tarasu na podstawie stalowej SL26 | spód słupa 0,13 = wierzch SL26; nad pomostem 15 cm | oś i rzędna zgodne; drewno ≥ 15 cm nad pomostem (K-B8) | OK |  |
| Słupy | `SL19` | Podstawa stalowa RK 100x100x5 — oparcie | spód −0,30 = wierzch trzonu FS1T (30×30); trzon na stopie FS1 125×125, spód −1,40 | trzon → stopa w osi słupa | OK |  |
| Słupy | `SL20` | Podstawa stalowa RK 100x100x5 — oparcie | spód −0,30 = wierzch trzonu FS2T (30×30); trzon na stopie FS2 135×135, spód −1,40 | trzon → stopa w osi słupa | OK |  |
| Słupy | `SL21` | Podstawa stalowa RK 100x100x5 — oparcie | spód −0,30 = wierzch trzonu FS3T (30×30); trzon na stopie FS3 135×135, spód −1,40 | trzon → stopa w osi słupa | OK |  |
| Słupy | `SL22` | Podstawa stalowa RK 100x100x5 — oparcie | spód −0,30 = wierzch trzonu FS4T (30×30); trzon na stopie FS4 125×125, spód −1,40 | trzon → stopa w osi słupa | OK |  |
| Słupy | `SL23` | Podstawa stalowa RK 100x100x5 — oparcie | spód −0,30 = wierzch trzonu FS5T (30×30); trzon na stopie FS5 160×60, spód −1,40 | trzon → stopa w osi słupa | OK |  |
| Słupy | `SL24` | Podstawa stalowa RK 100x100x5 — oparcie | spód −0,30 = wierzch trzonu FS6T (30×30); trzon na stopie FS6 220×60, spód −1,40 | trzon → stopa w osi słupa | OK |  |
| Słupy | `SL25` | Podstawa stalowa RK 100x100x5 — oparcie | spód −0,30 = wierzch trzonu FS7T (30×30); trzon na stopie FS7 220×60, spód −1,40 | trzon → stopa w osi słupa | OK |  |
| Słupy | `SL26` | Podstawa stalowa RK 100x100x5 — oparcie | spód −0,30 = wierzch trzonu FS8T (30×30); trzon na stopie FS8 160×60, spód −1,40 | trzon → stopa w osi słupa | OK |  |
| Słupy | `SL1` | Element podpierany | B4 | belka/płatew nad słupem | OK |  |
| Słupy | `SL2` | Element podpierany | B5 | belka/płatew nad słupem | OK |  |
| Słupy | `SL3` | Element podpierany | B6 | belka/płatew nad słupem | OK |  |
| Słupy | `SL4` | Element podpierany | B4 | belka/płatew nad słupem | OK |  |
| Słupy | `SL5` | Element podpierany | B5 | belka/płatew nad słupem | OK |  |
| Słupy | `SL6` | Element podpierany | B6 | belka/płatew nad słupem | OK |  |
| Słupy | `SL7` | Element podpierany | B4 | belka/płatew nad słupem | OK |  |
| Słupy | `SL8` | Element podpierany | B5 | belka/płatew nad słupem | OK |  |
| Słupy | `SL9` | Element podpierany | B6 | belka/płatew nad słupem | OK |  |
| Słupy | `SL11` | Element podpierany | B1 | belka/płatew nad słupem | OK |  |
| Słupy | `SL12` | Element podpierany | B1 | belka/płatew nad słupem | OK |  |
| Słupy | `SL13` | Element podpierany | B1 | belka/płatew nad słupem | OK |  |
| Słupy | `SL14` | Element podpierany | B1 | belka/płatew nad słupem | OK |  |
| Słupy | `SL15` | Element podpierany | B7 | belka/płatew nad słupem | OK |  |
| Słupy | `SL16` | Element podpierany | B7 | belka/płatew nad słupem | OK |  |
| Słupy | `SL17` | Element podpierany | B7 | belka/płatew nad słupem | OK |  |
| Słupy | `SL18` | Element podpierany | B7 | belka/płatew nad słupem | OK |  |
| Belki | `B1` | Podparcie wg modelu (`podpory`) | słup SL11; słup SL12; słup SL13; słup SL14; wsporniki 0,43 / 0,43 m | pod osią belki, rzędne zgodne | OK |  |
| Belki | `B2` | Podparcie wg modelu (`podpory`) | bok słupa SL15; wieszak na B1; wsporniki 0,07 / 0,00 m | pod osią belki, rzędne zgodne | uwaga | SL15 przechodzi obok belki do +2,54 (B7) — połączenie boczne (śruby, wieszak); w modelu przekroje słupa i belki nachodzą na siebie: w PT kleszcze 2× obejmujące słup albo wrąb w słupie. Koniec przy licu B1: wieszak stalowy na boku B1 (spód 2,150 / 2,150, wierzch 2,330 / 2,350). |
| Belki | `B3` | Podparcie wg modelu (`podpory`) | bok słupa SL18; wieszak na B1; wsporniki 0,07 / 0,00 m | pod osią belki, rzędne zgodne | uwaga | SL18 przechodzi obok belki do +2,54 (B7) — połączenie boczne (śruby, wieszak); w modelu przekroje słupa i belki nachodzą na siebie: w PT kleszcze 2× obejmujące słup albo wrąb w słupie. Koniec przy licu B1: wieszak stalowy na boku B1 (spód 2,150 / 2,150, wierzch 2,330 / 2,350). |
| Belki | `B4` | Podparcie wg modelu (`podpory`) | słup SL1; słup SL4; słup SL7; wsporniki 0,63 / 0,63 m | pod osią belki, rzędne zgodne | OK |  |
| Belki | `B5` | Podparcie wg modelu (`podpory`) | słup SL2; słup SL5; słup SL8; wsporniki 0,63 / 0,63 m | pod osią belki, rzędne zgodne | OK |  |
| Belki | `B6` | Podparcie wg modelu (`podpory`) | słup SL3; słup SL6; słup SL9; wsporniki 0,63 / 0,63 m | pod osią belki, rzędne zgodne | OK |  |
| Belki | `B7` | Podparcie wg modelu (`podpory`) | słup SL15; słup SL16; słup SL17; słup SL18; wsporniki 0,43 / 0,43 m | pod osią belki, rzędne zgodne | OK |  |
| Belki | `B8` | Podparcie wg modelu (`podpory`) | bok słupa SL16; wieszak na B1; wsporniki 0,07 / 0,00 m | pod osią belki, rzędne zgodne | uwaga | SL16 przechodzi obok belki do +2,54 (B7) — połączenie boczne (śruby, wieszak); w modelu przekroje słupa i belki nachodzą na siebie: w PT kleszcze 2× obejmujące słup albo wrąb w słupie. Koniec przy licu B1: wieszak stalowy na boku B1 (spód 2,150 / 2,150, wierzch 2,330 / 2,350). |
| Belki | `B9` | Podparcie wg modelu (`podpory`) | bok słupa SL17; wieszak na B1; wsporniki 0,07 / 0,00 m | pod osią belki, rzędne zgodne | uwaga | SL17 przechodzi obok belki do +2,54 (B7) — połączenie boczne (śruby, wieszak); w modelu przekroje słupa i belki nachodzą na siebie: w PT kleszcze 2× obejmujące słup albo wrąb w słupie. Koniec przy licu B1: wieszak stalowy na boku B1 (spód 2,150 / 2,150, wierzch 2,330 / 2,350). |
| Belki | `B1` | Zasięg pod krawędzie boczne zadaszenia (krokwie skrajne) | końce x = −0,633 / 10,375; krawędzie połaci −0,733 / 10,475 → 10 / 10 cm | czoło belki ≤ 15 cm za krawędzią (C-08) | OK | Krokiew skrajna w osi ≥ 14 cm od krawędzi połaci (na belce), deskowanie wysunięte wspornikowo, wiatrownica. |
| Belki | `B7` | Zasięg pod krawędzie boczne zadaszenia (krokwie skrajne) | końce x = −0,633 / 10,375; krawędzie połaci −0,733 / 10,475 → 10 / 10 cm | czoło belki ≤ 15 cm za krawędzią (C-08) | OK | Krokiew skrajna w osi ≥ 14 cm od krawędzi połaci (na belce), deskowanie wysunięte wspornikowo, wiatrownica. |
| Fundamenty | `S0-01` | Ściana nośna na płycie PF1 (w obrysie, odległość od krawędzi) | szkielet 14 cm w obrysie; lico szkieletu od krawędzi płyty 5,9 cm | w obrysie; ≥ 5 cm (kotwy podwaliny) | OK | Płyta ocieplona bez żeber — obciążenie liniowe przez płytę na XPS (§4.3); kotwy podwaliny z odległością od krawędzi wg ETA kotwy. |
| Fundamenty | `S0-02` | Ściana nośna na płycie PF1 (w obrysie, odległość od krawędzi) | szkielet 14 cm w obrysie; lico szkieletu od krawędzi płyty 5,9 cm | w obrysie; ≥ 5 cm (kotwy podwaliny) | OK | Płyta ocieplona bez żeber — obciążenie liniowe przez płytę na XPS (§4.3); kotwy podwaliny z odległością od krawędzi wg ETA kotwy. |
| Fundamenty | `S0-03` | Ściana nośna na płycie PF1 (w obrysie, odległość od krawędzi) | szkielet 14 cm w obrysie; lico szkieletu od krawędzi płyty 5,9 cm | w obrysie; ≥ 5 cm (kotwy podwaliny) | OK | Płyta ocieplona bez żeber — obciążenie liniowe przez płytę na XPS (§4.3); kotwy podwaliny z odległością od krawędzi wg ETA kotwy. |
| Fundamenty | `S0-04` | Ściana nośna na płycie PF1 (w obrysie, odległość od krawędzi) | szkielet 14 cm w obrysie; lico szkieletu od krawędzi płyty 5,9 cm | w obrysie; ≥ 5 cm (kotwy podwaliny) | OK | Płyta ocieplona bez żeber — obciążenie liniowe przez płytę na XPS (§4.3); kotwy podwaliny z odległością od krawędzi wg ETA kotwy. |
| Fundamenty | `S0-05` | Ściana nośna na płycie PF1 (w obrysie, odległość od krawędzi) | szkielet 14 cm w obrysie; lico szkieletu od krawędzi płyty 12,9 cm | w obrysie; ≥ 5 cm (kotwy podwaliny) | OK | Ściana wewnętrzna na płycie bez żebra — docisk do XPS (§4.3), zginanie płyty w PT. |
| Ściany | `S0-04` | Słupki pod płatwiami w ścianie | SL1, SL2, SL3; SZ1 40,3 cm, warstwa konstr. 14 cm | słupek 14×14 w warstwie | OK |  |
| Ściany | `S0-05` | Słupki pod płatwiami w ścianie | SL4, SL5, SL6; SW1 17,9 cm, warstwa konstr. 14 cm | słupek 14×14 w warstwie | OK |  |
| Ściany | `S0-02` | Słupki pod płatwiami w ścianie | SL7, SL8, SL9; SZ1 40,3 cm, warstwa konstr. 14 cm | słupek 14×14 w warstwie | OK |  |
| Ściany | `S0-07` | Ścianka działowa pod płatwią B6 (bez słupka) | korona 4,889, spód płatwi 4,904 (między nimi sufit 15 mm) | szczelina ≥ ugięcie płatwi | uwaga | Ścianka nie może podpierać płatwi: mocowanie przesuwne do sufitu, szczelina ≥ w_fin płatwi (§1, §5). |
| Ściany | `S0-08` | Ścianka działowa pod płatwią B6 (bez słupka) | korona 4,889, spód płatwi 4,904 (między nimi sufit 15 mm) | szczelina ≥ ugięcie płatwi | uwaga | Ścianka nie może podpierać płatwi: mocowanie przesuwne do sufitu, szczelina ≥ w_fin płatwi (§1, §5). |
| Dach/ściany | `S0-01` | Korona ściany okapowej (szkielet, oczep) pod krokwiami | korona 3,569; spód krokwi 8×20 nad szkieletem: 3,570 | korona ≤ spód krokwi (murłata) | OK |  |
| Dach/ściany | `S0-03` | Korona ściany okapowej (szkielet, oczep) pod krokwiami | korona 3,569; spód krokwi 8×20 nad szkieletem: 3,570 | korona ≤ spód krokwi (murłata) | OK |  |
| Dach/ściany | `S0-02` | Profil korony ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/ściany | `S0-04` | Profil korony ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/ściany | `S0-05` | Profil korony ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/ściany | `S0-08` | Profil korony ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/więźba | `B1` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 2,350; spód krokwi 2,350…2,350 (zadaszenie DS2); kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B2` | Wierzch belki ↔ spód krokwi (rama poprzeczna) | wierzch 2,330; spód krokwi 2,363…2,747 (zadaszenie DS2); kolizja 0 mm | wierzch ≤ spód krokwi | OK | Belka ramy poprzecznej (zastrzały) pod krokwiami podwójnymi; krokwie opierają się na B1 i B7. |
| Dach/więźba | `B3` | Wierzch belki ↔ spód krokwi (rama poprzeczna) | wierzch 2,330; spód krokwi 2,363…2,747 (zadaszenie DS2); kolizja 0 mm | wierzch ≤ spód krokwi | OK | Belka ramy poprzecznej (zastrzały) pod krokwiami podwójnymi; krokwie opierają się na B1 i B7. |
| Dach/więźba | `B4` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 5,144; spód krokwi 5,144…5,144; kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B5` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 6,142; spód krokwi 6,142…6,142; kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B6` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 5,144; spód krokwi 5,144…5,144; kolizja 0 mm, szczelina min. 0 mm | wierzch = spód krokwi | OK |  |
| Dach/więźba | `B7` | Wierzch belki ↔ spód krokwi (oparcie krokwi) | wierzch 2,740; spód krokwi 2,745…2,745 (zadaszenie DS2); kolizja 0 mm, szczelina min. 5 mm | wierzch = spód krokwi | OK | Szczelina 5 mm (rzędna belki zaokrąglona w dół do 1 cm) — podkładka lub zacios krokwi na belce. |
| Dach/więźba | `B8` | Wierzch belki ↔ spód krokwi (rama poprzeczna) | wierzch 2,330; spód krokwi 2,363…2,747 (zadaszenie DS2); kolizja 0 mm | wierzch ≤ spód krokwi | OK | Belka ramy poprzecznej (zastrzały) pod krokwiami podwójnymi; krokwie opierają się na B1 i B7. |
| Dach/więźba | `B9` | Wierzch belki ↔ spód krokwi (rama poprzeczna) | wierzch 2,330; spód krokwi 2,363…2,747 (zadaszenie DS2); kolizja 0 mm | wierzch ≤ spód krokwi | OK | Belka ramy poprzecznej (zastrzały) pod krokwiami podwójnymi; krokwie opierają się na B1 i B7. |
| Dach/sufit | `ST1` | Zasięg sufitu płaskiego ↔ płatwie pośrednie | y 1,706…4,286 | lica zewn. płatwi 1,706…4,286 (koncepcja: sufit na dolnej krawędzi płatwi) | OK |  |
| Dach/sufit | `ST1` | Sufit pod płatwiami | spód sufitu 4,889, wierzch 4,904; spód płatwi 4,904 | wierzch sufitu ≤ spód płatwi | OK |  |
| Dach/sufit | `ST1` | Skos przy licu płatwi | skos 5,005; sufit 4,889 | — | INFO | Lico płatwi widoczne na 12 cm między skosem a sufitem (jak w przekroju koncepcji). |
| Dach | `B5` | Płatew kalenicowa w osi kalenicy | y = 2,996; kalenica y = 2,996 | równe | OK |  |
| Komin | `SL10` | Wylot komina względem kalenicy (dach > 12°) | wylot 7,06, odl. od kalenicy 0,58 m | ≥ 6,91 | OK |  |
| Komin | `SL10` | Odstęp komina od płatwi (rzut) | 41 cm | ≥ 30 cm od drewna nieosłoniętego (WT 2026 § 277 ust. 4) | OK | Między krokwiami (81 cm w świetle) komin w osi pola: (61 − 0)/2 = 31 cm do krokwi — rozstaw krokwi dostosować do komina. |
| Dach | `OP-1` | Okno połaciowe w polu między krokwiami | szerokość 0,78 m; światło między krokwiami 0,81 m | szer. ≤ światło pola | OK | Układ krokwi z krokwią w x = 6,75 i 7,64 m; wymiany poprzeczne 8×20 nad i pod oknem. |
| Dach | `OP-2` | Okno połaciowe w polu między krokwiami | szerokość 0,78 m; światło między krokwiami 0,81 m | szer. ≤ światło pola | OK | Układ krokwi z krokwią w x = 7,64 i 8,53 m; wymiany poprzeczne 8×20 nad i pod oknem. |
| Taras | `T1` | Spód pomostu ↔ wierzch trzonów stóp FP (legary) | pomost −0,020…−0,265; trzony FP1T…FP19T (3 rzędy legarów): −0,265…−0,265 | legar na trzonach (przekładka z papy, kotwa kątowa) | OK |  |
| Taras | `T1` | Legary przedni i tylny pomostu przy słupach | na wspornikach podstaw stalowych SL19, SL20, SL21, SL22, SL23, SL24, SL25, SL26 | wsporniki — element podstawy (PT) | INFO | Wsporniki legarów nie są elementem modelu — reakcja legara obciąża podstawę mimośrodowo (§5, ST-1). |
| Trwałość | `PF1` | Podwalina nad terenem projektowanym (K-B8) | spód podwaliny −0,095; teren przy budynku min. −0,46 → 36 cm | ≥ 35 cm (strefa rozbryzgu) | OK |  |
| Dach | `BLACHA_RAB` | Ciężar pokrycia domu w modelu (blacha, mata, deskowanie) | 0,209 kN/m² | blacha na rąbek z deskowaniem ≈ 0,15–0,25 kN/m² | OK |  |
| Dach | `DSP1/DSP2/DSP3` | Wysokość krokwi w warstwach dachu (dom / okapy domu / zadaszenie tarasu) | 20 / 20 / 16 cm | 20 / 20 cm (więźba koncepcji) / 16 cm (krokwie 8×16) | OK |  |
| Kolizje | `belki/słupy` | Przenikanie elementów (rzut i rzędne) | brak | brak przenikania | OK |  |
| Taras — zgłoszenie | `DS1/DS2` | Dach zadaszenia bez styku z dachem domu (szczelina pod okapem) | zadaszenie wsunięte pod okap domu na 43 cm; szczelina pionowa min. 10,4 cm; spód rynny Ø125 domu ≈ 37 cm nad zadaszeniem [ZAŁ] | brak połączenia, ≥ 5 cm | OK | Szczelina osłonięta obróbką mocowaną wyłącznie do ściany domu; czyszczenie rynny z drabiny znad zadaszenia (deskowanie nośne dla obsługi — PT). |
| Taras — zgłoszenie | `DS2` | Szczelina krawędzi tylnej zadaszenia przy elewacji | 3,0 cm | ≥ 2 cm | OK |  |
| Taras — zgłoszenie | `T1` | Szczelina pomostu przy elewacji (brak połączenia z budynkiem) | 2,0 cm | ≥ 2 cm | OK |  |
| Taras — zgłoszenie | `taras` | Elementy tarasu poza obrysem budynku (rzut) | 57 elementów (pomost, stopnie, dach, słupy, podstawy, belki, trzony); w obrysie: brak; najbliżej elewacji 2,0 cm | żaden element w obrysie budynku | OK |  |
| Taras — zgłoszenie | `DS2` | Powierzchnia dachu tarasu (wzdłuż połaci) — art. 29 ust. 1 pkt 22 lit. b PB | 48,35 m² (zapas 1,65 m²) | ≤ 50 m² | OK | rzut 48,08 m²; 11,21 × 4,29 m, α = 6° |
| Taras — zgłoszenie | `T1–T4` | Powierzchnia pomostu ze stopniami — tryb formalny | 43,05 m² | > 35 m² → zgłoszenie (nie zwolnienie z ust. 2 pkt 31) | OK | T1 40,95 + T2 0,70 + T3 0,70 + T4 0,70 m² |
| Taras — geometria | `B1/B2/B3/B7/B8/B9` | Prześwit pod belkami nad pomostem | B1 2,17; B2 2,17; B3 2,17; B7 2,56; B8 2,17; B9 2,17 m | ≥ 2,20 m [ZAŁ] | uwaga | Wynika ze szkicu Inwestora (krawędź przednia zadaszenia +2,54, taras 4 m); przejście ≥ 2,0 m zachowane. Zastrzały (brak w modelu) — dolne węzły na słupach +1,57…+1,96, w pasie ≤ 0,62 m od osi słupów (przejście między słupami w świetle zastrzałów). |
| Trwałość | `T1` | Konstrukcja pomostu (legary) nad terenem (K-B8) | spód legarów −0,265; teren pod pomostem min. −0,48 → 21 cm | ≥ 15 cm, przestrzeń przewietrzana | OK |  |
| Trwałość | `T2` | Stopień kamienny/betonowy na podbudowie | wierzch −0,14; teren −0,49 | materiał odporny na wilgoć gruntu | OK |  |
| Trwałość | `T3` | Stopień kamienny/betonowy na podbudowie | wierzch −0,26; teren −0,50 | materiał odporny na wilgoć gruntu | OK |  |
| Trwałość | `T4` | Stopień kamienny/betonowy na podbudowie | wierzch −0,38; teren −0,51 | materiał odporny na wilgoć gruntu | OK |  |
| Trwałość | `T5` | Stopień kamienny/betonowy na podbudowie | wierzch −0,02; teren −0,45 | materiał odporny na wilgoć gruntu | OK |  |
| Trwałość | `T6` | Stopień kamienny/betonowy na podbudowie | wierzch −0,16; teren −0,45 | materiał odporny na wilgoć gruntu | OK |  |
| Trwałość | `T7` | Stopień kamienny/betonowy na podbudowie | wierzch −0,31; teren −0,45 | materiał odporny na wilgoć gruntu | OK |  |
| Taras — geometria | `FS5–FS8` | Stopy tylne przy fundamencie domu (płyta, krawędź XPS, opaska) | krawędź stopy 0 cm od krawędzi płyty/XPS, spód 60 cm poniżej spodu pospółki (−0,795); opaska XPS nad stopą: 60,0 cm | poza strefą 1:1 pod krawędzią płyty, opaska nienaruszona | uwaga | Wykop stopy wchodzi w strefę podłoża płyty (nachylenie 1:1) i dochodzi do opaski — stopy tylne wykonać przed zasypaniem/w jednym wykopie z płytą (zagęszczenie warstwami) albo odsunąć rząd tylny; opaska XPS ciągła nad stopą. |

Walidacja schematu modelu (`lamela.model`): Walidacja: 0 błędów, 0 ostrzeżeń, 2 informacji
  [INFO] budynek.yaml: stolarka: sekcja spoza schematu — ignorowana przez rdzeń modelu
  [INFO] budynek.yaml: energia: sekcja spoza schematu — ignorowana przez rdzeń modelu

## 3. Zgodność modelu z koncepcją (ustrój nośny)

| # | Element | Koncepcja (skany) | Model | Stan |
|---|---|---|---|---|
| K1 | Ustrój dachu głównego | płatwiowo-kleszczowy: płatew kalenicowa + 2 płatwie pośrednie (osie 4, 6 — ±1,19 m od kalenicy), kleszcze, murłaty; słupki w szczytach i na ścianie C | płatew kalenicowa B5, pośrednie B4/B6 (±1,19 m), słupki/stolce SL1–SL9 (9 szt.); kleszcze — warstwa zastępcza | OK |
| K2 | Płatew kalenicowa | 12×20 C24 | 12×20 C24 | OK |
| K3 | Płatwie pośrednie | 12×20 C24 (przęsło A–C 5,59 m — niewystarczające, §5.4) | 20×24 GL28h, spód +4,904 (sufit +4,89 na dolnej krawędzi) | zmiana |
| K4 | Krokwie | 8×20 cm co 0,89 m (81 + 8) | warstwa KROKWIE 20 cm (8×20 co 0,89) | OK |
| K5 | Dach od południa | dach poprzeczny 16° nad częścią elewacji płd. (więźba, szkic) | połać płd. domu ciągła; taras zadaszony na całą szerokość (wizualizacja Inwestora) — obiekt odrębny: dach DS2 6° z blachy na rąbek, 11,21 × 4,29 m, 10,4 cm pod okapem domu, bez styku | zmiana |
| K6 | Ściana C | rzut: 6 cm; fundamenty: żebro 24 cm + słupki | SW1 17,9 cm (nośna, słupki 14×14, OSB/3 — tarcza) na płycie PF1 bez żebra | zmiana |
| K7 | Słupek pod płatwią N w osi B | w przekroju — słupek od płatwi do podłogi (oś 6, ściana S0-07) | brak — B6 GL28h na podporach A–C–D | zmiana |
| K8 | Płyta fundamentowa | ŻB 20 cm C25/30, Ø10 co 15 górą i dołem; żebra 25 cm (obwód), 24 cm (oś C), spód −1,16 | PF1 ŻB 20 cm ocieplona: XPS 2×10 pod płytą, krawędź XPS, opaska 0,70×0,10 m; spód −0,295; żebra usunięte (audyt v0.3: mostek liniowy, ISO 13793) | zmiana |
| K9 | Fundamenty słupów od południa | bloki 24×24×80 C25/30, spód −1,10 (przekrój) | stopy FS 220×60×50 / 160×60×30 / 135×135×30 / 125×125×30 + trzony 30×30, spód −1,40; podstawy stalowe RK 100×100×5; stopy FP 40×40 pod legarami pomostu (19 szt.) | zmiana |
| K10 | Okap / kalenica / kąt | +2,51 / +3,53 / 16° | +3,48 / +6,61 / 40° (uwagi Inwestora z 19–20.12.2026: ściany wyższe, dach bardziej stromy) | zmiana |
| K11 | Słupy od południa | 14×14, rozstaw 162 / 109 / 109 / 162 (w świetle), zastrzały | 14×14, 4 + 4 (rzędy y = −4,20 / −0,44), od +0,13 na podstawach stalowych, osie 2,82 / 3,45 / 3,87 m; zastrzały — brak w modelu (wizualizacja; §5 poz. ZS-1, ZS-2 przyjęte 10×10 [ZAŁ]) | uwaga |
| K12 | Sufit | płaski +2,70 na dolnej krawędzi płatwi pośrednich | ST1 +4,89 między licami płatwi (y 1,71…4,29) | zmiana |
| K13 | Komin | wylot +3,95 | SL10 do +7,06 | OK |

Stan „zmiana” oznacza świadomą korektę koncepcji wynikającą z weryfikacji (§1.1, §5.4).

## 4. Posadowienie — przemarzanie, stopy tarasu, docisk płyty do XPS

### 4.1 Głębokość posadowienia

Strefa przemarzania I (Lubrza, pow. świebodziński): h_z = 0,80 m (PN-81/B-03020). Teren projektowany (`dzialka.yaml`, `teren.w_widokach`), najniższy w promieniu 0,30 m od krawędzi stopy.

| Element | Teren | Spód | D | Wymaganie | Stan | Uwagi |
|---|---|---|---|---|---|---|
| `FP1` | −0,49 | −1,40 | 0,91 | ≥ 0,80 m | OK |  |
| `FP2` | −0,49 | −1,40 | 0,91 | ≥ 0,80 m | OK |  |
| `FP3` | −0,49 | −1,40 | 0,91 | ≥ 0,80 m | OK |  |
| `FP4` | −0,49 | −1,40 | 0,91 | ≥ 0,80 m | OK |  |
| `FP5` | −0,49 | −1,40 | 0,91 | ≥ 0,80 m | OK |  |
| `FP6` | −0,45 | −1,40 | 0,95 | ≥ 0,80 m | OK |  |
| `FP7` | −0,45 | −1,40 | 0,95 | ≥ 0,80 m | OK |  |
| `FP8` | −0,45 | −1,40 | 0,95 | ≥ 0,80 m | OK |  |
| `FP9` | −0,45 | −1,40 | 0,95 | ≥ 0,80 m | OK |  |
| `FP10` | −0,45 | −1,40 | 0,95 | ≥ 0,80 m | OK |  |
| `FP11` | −0,45 | −1,40 | 0,95 | ≥ 0,80 m | OK |  |
| `FP12` | −0,45 | −1,40 | 0,95 | ≥ 0,80 m | OK |  |
| `FP13` | −0,45 | −1,40 | 0,95 | ≥ 0,80 m | OK |  |
| `FP14` | −0,45 | −1,40 | 0,95 | ≥ 0,80 m | OK |  |
| `FP15` | −0,45 | −1,40 | 0,95 | ≥ 0,80 m | OK |  |
| `FP16` | −0,49 | −1,40 | 0,91 | ≥ 0,80 m | OK |  |
| `FP17` | −0,49 | −1,40 | 0,91 | ≥ 0,80 m | OK |  |
| `FP18` | −0,48 | −1,40 | 0,92 | ≥ 0,80 m | OK |  |
| `FP19` | −0,45 | −1,40 | 0,95 | ≥ 0,80 m | OK |  |
| `FS1` | −0,50 | −1,40 | 0,90 | ≥ 0,80 m | OK |  |
| `FS2` | −0,51 | −1,40 | 0,89 | ≥ 0,80 m | OK |  |
| `FS3` | −0,51 | −1,40 | 0,89 | ≥ 0,80 m | OK |  |
| `FS4` | −0,50 | −1,40 | 0,90 | ≥ 0,80 m | OK |  |
| `FS5` | −0,47 | −1,40 | 0,93 | ≥ 0,80 m | OK |  |
| `FS6` | −0,51 | −1,40 | 0,89 | ≥ 0,80 m | OK |  |
| `FS7` | −0,53 | −1,40 | 0,87 | ≥ 0,80 m | OK |  |
| `FS8` | −0,47 | −1,40 | 0,93 | ≥ 0,80 m | OK |  |
| `PF1` | −0,45 | −0,29 | — | PN-EN ISO 13793 (ochrona przed przemarzaniem izolacją) | INFO | Wymiar opaski (szerokość, grubość) wg ISO 13793 dla wskaźnika mrozowego F_d Lubrzy — w PT; podsypka niewysadzinowa (pospółka) i odwodnienie wokół płyty. Wymóg D ≥ h_z nie dotyczy płyty ocieplonej z opaską. |
| `FO1` | −0,45 | −0,90 | 0,34 | ≥ 30 cm [ZAŁ] | OK |  |

### 4.2 Stopy tarasu — docisk i odrywanie

Docisk: σ_d = V_d / A′ ≤ q_Rd = 150 kPa [ZAŁ — brak badań; do potwierdzenia opinią]; V_d — zadaszenie (łańcuch §5: krokwie → B1/B7 → słupy), pomost (g + q = 2,0 kN/m²), podstawa, trzon, stopa i grunt nad odsadzkami (18 kN/m³), wiatr ψ₀ = 0,6. Odrywanie: zadaszenie jest wiatą wolnostojącą (PN-EN 1991-1-4 §7.3, dach jednospadowy α = 6°) — c_f = +0,4 / −1,4 przy φ = 1 (ściana domu za zadaszeniem blokuje przepływ pod dachem), wypadkowa w d/4 od krawędzi nawietrznej; krokwie — strefy krawędziowe c_p,net B/C; q_p = 0,539 kN/m². T_d = 1,5·W↑ − 0,9·G (połączenie słup ↔ podstawa i kotwy w trzonie), stopa: 0,9·G − 1,5·W↑ (bez i z wyporem wody przy ZWG w poziomie terenu [ZAŁ]); A_min — najmniejszy rzut stopy (ta sama głębokość i grubość), przy którym 0,9·G ≥ 1,5·W↑. Docisk z mimośrodem od sił poziomych ram (bez odporu gruntu na trzonie).

| Słup | Stopa | D [m] | G_k [kN] | S_k; Q_k [kN] | V_d [kN] | σ_d [kPa] | η | W↑_k [kN] | T_d słup [kN] | T_d kotwy [kN] | 0,9G − 1,5W↑ [kN] | z wyporem [kN] | A stopy / A_min (z wyporem) [m²] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SL11 | FS1 | 0,90 | 30,5 | 3,4; 1,0 | 48,5 | 36 | 24% | 4,25 | 5,0 | 4,8 | 21,1 | 8,5 | 1,56 / 1,56 (1,56) |
| SL12 | FS2 | 0,89 | 36,7 | 7,0; 1,9 | 64,4 | 39 | 26% | 8,69 | 10,4 | 10,1 | 20,0 | 5,3 | 1,82 / 1,82 (1,82) |
| SL13 | FS3 | 0,89 | 37,5 | 9,2; 1,9 | 69,5 | 42 | 28% | 11,33 | 13,5 | 13,3 | 16,8 | 2,1 | 1,82 / 1,82 (1,82) |
| SL14 | FS4 | 0,90 | 30,9 | 4,4; 0,9 | 50,7 | 38 | 25% | 5,43 | 6,4 | 6,2 | 19,6 | 7,1 | 1,56 / 1,56 (1,56) |
| SL15 | FS5 | 0,93 | 20,3 | 4,0; 1,1 | 35,6 | 62 | 41% | 3,91 | 4,4 | 4,2 | 12,4 | 4,4 | 0,96 / 0,96 (0,96) |
| SL16 | FS6 | 0,89 | 29,2 | 8,1; 2,4 | 56,2 | 57 | 38% | 7,98 | 9,4 | 9,0 | 14,3 | 3,6 | 1,32 / 1,32 (1,32) |
| SL17 | FS7 | 0,87 | 29,4 | 10,5; 2,4 | 60,9 | 60 | 40% | 10,41 | 12,3 | 12,0 | 10,9 | 0,5 | 1,32 / 1,32 (1,32) |
| SL18 | FS8 | 0,93 | 20,7 | 5,1; 1,0 | 38,0 | 63 | 42% | 4,99 | 5,7 | 5,5 | 11,2 | 3,1 | 0,96 / 0,96 (0,96) |

| Stopa pod legarem | D [m] | G_k [kN] | Q_k [kN] | V_d [kN] | σ_d [kPa] | η |
|---|---|---|---|---|---|---|
| FP1 | 0,91 | 3,8 | 2,5 | 8,9 | 55 | 37% |
| FP2 | 0,91 | 3,7 | 1,8 | 7,6 | 47 | 32% |
| FP3 | 0,91 | 3,7 | 1,8 | 7,6 | 47 | 32% |
| FP4 | 0,91 | 3,7 | 2,0 | 7,9 | 49 | 33% |
| FP5 | 0,91 | 3,7 | 2,3 | 8,4 | 53 | 35% |
| FP6 | 0,95 | 3,8 | 2,9 | 9,5 | 60 | 40% |
| FP7 | 0,95 | 4,4 | 7,6 | 17,3 | 108 | 72% |
| FP8 | 0,95 | 4,1 | 5,8 | 14,3 | 89 | 59% |
| FP9 | 0,95 | 4,1 | 5,3 | 13,5 | 84 | 56% |
| FP10 | 0,95 | 4,1 | 5,3 | 13,5 | 84 | 56% |
| FP11 | 0,95 | 4,1 | 5,8 | 14,3 | 89 | 59% |
| FP12 | 0,95 | 4,2 | 5,9 | 14,5 | 91 | 60% |
| FP13 | 0,95 | 4,3 | 6,8 | 16,0 | 100 | 67% |
| FP14 | 0,95 | 3,8 | 2,7 | 9,2 | 58 | 38% |
| FP15 | 0,95 | 3,9 | 2,8 | 9,3 | 58 | 39% |
| FP16 | 0,91 | 3,7 | 1,8 | 7,6 | 47 | 32% |
| FP17 | 0,91 | 3,7 | 1,7 | 7,5 | 47 | 31% |
| FP18 | 0,92 | 3,7 | 2,1 | 8,2 | 51 | 34% |
| FP19 | 0,95 | 3,8 | 2,5 | 8,9 | 55 | 37% |

Słupy tarasu kotwić do podstaw na rozciąganie (łańcuch K-B5: krokwie ↔ belki ↔ słupy ↔ podstawy ↔ trzony); podstawy — blacha z kotwami wklejanymi w trzonie (poz. ST-1, KT-1). Taras nie ma połączeń z budynkiem — siły poziome przenoszą wyłącznie zastrzały (poz. ZS-1, ZS-2) i zginanie słupów. Przekładka z papy pod legarem nie przenosi sił poziomych — kątowniki do trzonów FP.

### 4.3 Płyta ocieplona — docisk do XPS 300

Rozkład 45° przez płytę 20 cm (szerokość b + 2h; przy krawędzi płyty ograniczona do odległości od krawędzi) [UPR — płyta sprężysta na podłożu rozkłada szerzej]; + ciężar płyty i podłogi oraz q = 2,0 kN/m². f_cd = 130 kPa [ZAŁ: XPS 300 — wytrzymałość długotrwała przy pełzaniu ≤ 2 % w 50 lat, wg DWU producenta].

| Miejsce | Opis | Pole [m²] | σ_k [kPa] | σ_d [kPa] | η |
|---|---|---|---|---|---|
| `S0-01` | ściana okapowa S0-01: krokwie + ściana (q_G 4,14 / q_S 1,46 kN/m), szer. rozkładu 0,40 m | 0,399 | 21 | 30 | 23% |
| `S0-03` | ściana okapowa S0-03: krokwie + ściana (q_G 4,14 / q_S 1,46 kN/m), szer. rozkładu 0,40 m | 0,399 | 21 | 30 | 23% |
| `SL2` | słupek SL2 w S0-04: N_k = 2,7 + 1,7 kN, pole 0,40×0,54 m | 0,215 | 34 | 48 | 37% |
| `SL4` | słupek SL4 w S0-05: N_k = 10,7 + 9,0 kN, pole 0,54×0,54 m | 0,292 | 77 | 110 | 84% |
| `SL5` | słupek SL5 w S0-05: N_k = 5,1 + 3,5 kN, pole 0,54×0,54 m | 0,292 | 39 | 56 | 43% |
| `SL6` | słupek SL6 w S0-05: N_k = 10,7 + 9,0 kN, pole 0,54×0,54 m | 0,292 | 77 | 110 | 84% |
| `SL7` | słupek SL7 w S0-02: N_k = 3,8 + 3,0 kN, pole 0,40×0,54 m | 0,215 | 45 | 64 | 49% |
| `SL8` | słupek SL8 w S0-02: N_k = 2,0 + 1,2 kN, pole 0,40×0,54 m | 0,215 | 28 | 40 | 31% |

## 5. Orientacyjne sprawdzenie nośności ustroju (model w. 0.7)

### 5.1 Obciążenia

| Pozycja | Wartość |
|---|---|
| Śnieg: strefa 1, A ≈ 82 m n.p.m. | s_k = 0,70 kN/m²; μ₁ = 0,8 → s = 0,560 kN/m²; zadaszenie tarasu 6°: μ₁ = 0,8, przy ścianie domu μ₂ = μ_s + μ_w = 0,60 + 1,49 = 2,09 → 1,461 kN/m², zanik na l_s = 5,0 m (dach niższy, 5.3.6) (PN-EN 1991-1-3 + NA) |
| Wiatr: strefa 1, v_b,0 = 22 m/s, kat. terenu II [ZAŁ] | q_b = 0,3025, q_p(7,11 m) = 0,641 kN/m² (dom), q_p(3,45 m) = 0,539 kN/m² (zadaszenie tarasu) |
| Wiatr na połać 40° (tabl. 7.4a) | parcie c_pe − c_pi = 0,8, ssanie −1,0 |
| Dach główny: Blacha stalowa na rąbek stojący (model: 78,5 kN/m³ × 1 mm) | 0,079 kN/m² |
| Dach główny: Mata strukturalna 8 mm | 0,008 kN/m² |
| Dach główny: Deskowanie pełne 25 mm | 0,123 kN/m² |
| Dach główny: Kontrłaty 40×60 co 0,89 | 0,011 kN/m² |
| Dach główny: Membrana wysokoparoprzepuszczalna | 0,005 kN/m² |
| Dach główny: Płyta drzewnowłóknista WF 80 mm nadkrokwiowa (model: ρ = 230 kg/m³) | 0,181 kN/m² |
| Dach główny: Krokwie 8×20 C24 co 0,89 m | 0,076 kN/m² |
| Dach główny: Wełna mineralna 20 cm między krokwiami (ρ ≈ 35 kg/m³) | 0,070 kN/m² |
| Dach główny: Folia paroizolacyjna | 0,005 kN/m² |
| Dach główny: Ruszt 25×50 co 0,40 | 0,013 kN/m² |
| Dach główny: Boazeria 15 mm | 0,068 kN/m² |
| **Dach główny razem** | **0,637 kN/m² połaci = 0,831 kN/m² rzutu** |
| Zadaszenie tarasu: Blacha stalowa na rąbek stojący (model: 78,5 kN/m³ × 1 mm) | 0,079 kN/m² |
| Zadaszenie tarasu: Mata strukturalna 8 mm z membraną (model: ρ = 100 kg/m³) | 0,008 kN/m² |
| Zadaszenie tarasu: Deskowanie pełne 25 mm (model: ρ = 500 kg/m³) | 0,123 kN/m² |
| Zadaszenie tarasu: Krokwie 8×16 C24 co 0,64 m (odkryte; nad słupami podwójne) | 0,084 kN/m² |
| Zadaszenie tarasu: Obróbki blacharskie, rynna, łączniki [ZAŁ] | 0,030 kN/m² |
| **Zadaszenie tarasu razem** | **0,323 kN/m² połaci = 0,325 kN/m² rzutu** |
| Wiatr na zadaszenie — wiata jednospadowa 6°, φ = 1 (PN-EN 1991-1-4 tabl. 7.6) | c_f = +0,4 / −1,4; c_p,net A 0,9 / −1,7, B 2,2 / −2,3, C 1,4 / −2,5; tarcie c_fr = 0,04 / 0,02 |
| Sufit płaski między płatwiami (boazeria, ruszt, kleszcze) [ZAŁ] | 0,12 kN/m² |
| Krokwie dachu głównego → murłata / płatew pośrednia / płatew kalenicowa (jedna strona) | G: 1,38 / 1,39 / 0,33; S + 0,6·W: 1,46 / 1,48 / 0,29 kN/m (w tym wiatr 0,6·W: 0,53 / 0,54 / 0,06) |
| Krokwie zadaszenia → B1 / B7 (pas 1 m) | G: 0,74 / 0,65; S: 2,14 / 2,47; W↓: 0,80 / 0,73; W↑: −2,65 / −2,43 kN/m (wiatr: obwiednia dwóch położeń wypadkowej) |

Kombinacje PN-EN 1990 + NA: 6.10a (1,35G + 1,5·0,5S), 6.10b (0,85·1,35G + 1,5S); na zadaszeniu tarasu także z wiatrem (ψ₀,W = 0,6): 6.10b z wiodącym śniegiem lub wiatrem oraz ssanie 1,0G + 1,5W↑ (UPL: 0,9G − 1,5W↑); k_mod = 0,6 (G) / 0,8 (G+S, śnieg zachowawczo średniotrwały) / 0,9 (z wiatrem) [ZAŁ], γ_M = 1,3 (C24) / 1,25 (GL); k_def = 0,8 (kl. użytk. 2), ψ₂,S = 0. Ugięcia graniczne w_net,fin: krokwie i płatwie l/200, nadproża i belki pod szczytem l/300, wsporniki l/150 [ZAŁ wg NA]. Analiza: belki ciągłe MES; krokwie w układzie połaci (q⊥ = q·cos²α); reakcje przekazywane łańcuchem krokwie → płatwie → słupki → fundamenty.

### 5.2 Ustrój przyjęty do sprawdzenia (z modelu)

- Dach główny: krokwie 8×20 C24 co 0,89 m na murłatach (ściany S0-01, S0-03), płatwiach pośrednich B4/B6 20×24 GL28h (y = 1,81 i 4,19) i płatwi kalenicowej B5 12×20 C24 (y = 3,00). Podpory płatwi według modelu: B4 na SL1, SL4, SL7, B5 na SL2, SL5, SL8, B6 na SL3, SL6, SL9. Słupki stoją w szczytach A i D oraz w ścianie C.
- Zadaszenie tarasu DS2: krokwie 8×16 C24 co 0,64 m (poz. KR-T) na belce przedniej B1 (14×20, oś słupów y = −4,20) i tylnej B7 (14×20, y = −0,44); obie ciągłe na 4 słupach ze wspornikami na boki. Słupy SL11…SL18 14×14 na podstawach stalowych (poz. ST-1, KT-1) i stopach FS (§4.2). Usztywnienie: zastrzały w płaszczyznach B1 i B7 (poz. ZS-1) i ramy poprzeczne w osiach skrajnych z belkami B2/B8/B9/B3 (poz. ZS-2) — przyjęte [ZAŁ], w modelu ich brak. Pomost — poz. PM-1…PM-3.
- Ściany: słupki 6×14 co 0,625 m na podwalinie na płycie (poz. SC-OK), tarcze z OSB/3 (poz. TS-y, TS-x); posadowienie — poz. XPS, FS, FP (§4).
- Elementy z dopiskiem [ZAŁ] nie są zwymiarowane w koncepcji. Przyjęte wartości to minimum, przy którym układ się zamyka.

### 5.3 Zestawienie wyników

| Poz. | Element | Przekrój | Klasa | η_max | Stan |
|---|---|---|---|---|---|
| `KR-1` | Krokiew dachu głównego 8×20 | 8×20 cm co 0,89 m | C24 | 9% | spełnione |
| `B4` | Płatew pośrednia S (oś 4) | 20×24 cm (model) | GL28h | 37% | spełnione |
| `B5` | Płatew kalenicowa (oś 5) | 12×20 cm (model) | C24 | 51% | spełnione |
| `B6` | Płatew pośrednia N (oś 6) | 20×24 cm (model) | GL28h | 37% | spełnione |
| `SL1` | Stolec w szczycie A pod B4 | 14×14 cm (model) | C24 | 19% | spełnione |
| `SL2` | Słupek w szczycie A pod B5 | 14×14 cm (model) | C24 | 50% | spełnione |
| `SL3` | Stolec w szczycie A pod B6 | 14×14 cm (model) | C24 | 19% | spełnione |
| `SL4` | Słupek w ścianie C pod B4 | 14×14 cm (model) | C24 | 49% | spełnione |
| `SL5` | Słupek w ścianie C pod B5 | 14×14 cm (model) | C24 | 30% | spełnione |
| `SL6` | Słupek w ścianie C pod B6 | 14×14 cm (model) | C24 | 49% | spełnione |
| `SL7` | Słupek w szczycie D pod B4 | 14×14 cm (model) | C24 | 38% | spełnione |
| `SL8` | Słupek w szczycie D pod B5 | 14×14 cm (model) | C24 | 47% | spełnione |
| `SL9` | Stolec w szczycie D pod B6 | 14×14 cm (model) | C24 | 13% | spełnione |
| `N-O0-07` | Nadproże O0-07 w ścianie S0-04 — siła skupiona: stolec SL1 pod B4 | 14×20 cm [ZAŁ] | C24 | 28% | spełnione |
| `N-O0-08` | Nadproże O0-08 w ścianie S0-04 — siła skupiona: stolec SL3 pod B6 | 14×20 cm [ZAŁ] | C24 | 32% | spełnione |
| `N-O0-04` | Nadproże O0-04 w ścianie S0-02 — siła skupiona: stolec SL9 pod B6 | 14×20 cm [ZAŁ] | C24 | 25% | spełnione |
| `N-O0-01` | Nadproże O0-01 w ścianie okapowej S0-01 — krokwie przez murłatę | 14×20 cm [ZAŁ] | C24 | 9% | spełnione |
| `N-O0-02` | Nadproże O0-02 w ścianie okapowej S0-01 — krokwie przez murłatę | 14×20 cm [ZAŁ] | C24 | 16% | spełnione |
| `N-O0-03` | Nadproże O0-03 w ścianie okapowej S0-01 — krokwie przez murłatę | 14×20 cm [ZAŁ] | C24 | 9% | spełnione |
| `N-O0-05` | Nadproże O0-05 w ścianie okapowej S0-03 — krokwie przez murłatę | 14×20 cm [ZAŁ] | C24 | 5% | spełnione |
| `N-O0-06` | Nadproże O0-06 w ścianie okapowej S0-03 — krokwie przez murłatę | 14×20 cm [ZAŁ] | C24 | 18% | spełnione |
| `SC-OK` | Słupek ściany okapowej (S0-03) — krokwie + wiatr | 6×14 co 0,625 m (model: SZKIELET14) | C24 | 42% | spełnione |
| `SC-SZ` | Słupek ściany szczytowej przy kalenicy (S0-02, S0-04) — wiatr | 2×6×14 co 0,625 m (model: SZKIELET14) | C24 | 95% | blisko granicy |
| `ST2` | Belka stropu nad łazienką (półka techniczna) | 6×10 cm co 0,50 m (opis materiału) | C24 | 47% | spełnione |
| `TS-y` | Tarcze ścian — wiatr na ścianę podłużną (N/S) → szczyty S0-02, S0-04 + ściana C | OSB/3 15 mm jednostronnie, gwoździe 2,8×60 co 75 mm [ZAŁ] | OSB/3 + C24 | 74% | spełnione |
| `TS-x` | Tarcze ścian — wiatr na szczyt (E/W) → ściany S0-01, S0-03 | OSB/3 15 mm jednostronnie, gwoździe 2,8×60 co 75 mm [ZAŁ] | OSB/3 + C24 | 46% | spełnione |
| `XPS` | Płyta PF1 na XPS 300 — docisk (miarodajne: SL4) | płyta 20 cm na XPS 2×10 cm [model] | XPS 300 | 84% | spełnione |
| `KR-T` | Krokiew zadaszenia tarasu 8×16 (pas krawędziowy) | 8×16 cm co 0,64 m [model: DSP3] | C24 | 68% | spełnione |
| `B1` | Belka czołowa zadaszenia (przód) | 14×20 cm (model) | C24 | 47% | spełnione |
| `B7` | Belka tylna zadaszenia | 14×20 cm (model) | C24 | 51% | spełnione |
| `PM-1` | Kontrlegar pomostu 5×10 na sztorc co 0,48 m | 5×10 cm | C24 | 55% | spełnione |
| `PM-2` | Legar pośredni pomostu 2×5×12 na stopach FP (y = −2,32) | 2×5×12 = 10×12 cm [model: opis T1] | C24 | 49% | spełnione |
| `PM-3` | Legar pomostu 2×5×12 w rzędzie słupów (stopy FP i wsporniki podstaw) (y = −0,44) | 2×5×12 = 10×12 cm [model: opis T1] | C24 | 18% | spełnione |
| `ZS-1` | Zastrzały ram podłużnych (płaszczyzny B1, B7) | 10×10 cm [ZAŁ — brak w modelu] | C24 | 16% | spełnione |
| `ZS-2` | Zastrzały ram poprzecznych + belki B2/B8/B9/B3 | 10×10 cm [ZAŁ — brak w modelu] | C24 | 76% | spełnione |
| `SL11` | Słup tarasu (przedni) pod B1 | 14×14 cm (model) | C24 | 89% | spełnione |
| `SL12` | Słup tarasu (przedni) pod B1 | 14×14 cm (model) | C24 | 92% | blisko granicy |
| `SL13` | Słup tarasu (przedni) pod B1 | 14×14 cm (model) | C24 | 93% | blisko granicy |
| `SL14` | Słup tarasu (przedni) pod B1 | 14×14 cm (model) | C24 | 90% | spełnione |
| `SL15` | Słup tarasu (tylny) pod B7 | 14×14 cm (model) | C24 | 89% | spełnione |
| `SL16` | Słup tarasu (tylny) pod B7 | 14×14 cm (model) | C24 | 91% | blisko granicy |
| `SL17` | Słup tarasu (tylny) pod B7 | 14×14 cm (model) | C24 | 93% | blisko granicy |
| `SL18` | Słup tarasu (tylny) pod B7 | 14×14 cm (model) | C24 | 90% | spełnione |
| `ST-1` | Podstawa stalowa słupa tarasu (SL25 pod SL17) | RK 100×100×5 [model] | S235 | 24% | spełnione |
| `KT-1` | Kotwy podstawy w trzonie (miarodajne SL13) | 4 × M12 kl. 5.8 wklejane, h_ef = 120 mm, rozstaw 140 mm [ZAŁ] | 5.8 / C25/30 | 59% | spełnione |
| `FS` | Stopy pod słupami tarasu (docisk: FS8 pod SL18) | 220×60×50 / 160×60×30 / 135×135×30 / 125×125×30 + trzon 30×30 [model] | C25/30 | 97% | blisko granicy |
| `FP` | Stopy pod legarami pomostu 40×40 (miarodajna FP7) | 40×40×20 + trzon 25×25 [model] | C25/30 | 72% | spełnione |

### 5.4 Płatwie pośrednie — warianty i decyzja

Przekrój 12×20 C24 z koncepcji nie przenosi przęsła A–C. Słupek w osi B rozwiązywałby problem, ale stałby w pokoju dziennym (płatew S) i w holu przy łazience (płatew N). Przyjęto więc płatew z drewna klejonego bez słupka; sufit płaski +4,89 leży na jej dolnej krawędzi.

| Płatew | Wariant | Klasa | Przekrój | η_max | Miarodajne |
|---|---|---|---|---|---|
| B4 | koncepcja: podpory jak w modelu (A–C–D) | C24 | 12×20 | 113% | Ugięcie w_fin |
| B4 | koncepcja + słupek w osi B (x = 3,15) — odrzucony: słup w pokoju dziennym / holu | C24 | 12×20 | 50% | Ugięcie w_fin |
| B4 | model: bez słupka w osi B — **przyjęty** | GL28h | 20×24 | 37% | Zginanie σ_m,d |
| B6 | koncepcja: podpory jak w modelu (A–C–D) | C24 | 12×20 | 113% | Ugięcie w_fin |
| B6 | koncepcja + słupek w osi B (x = 3,15) — odrzucony: słup w pokoju dziennym / holu | C24 | 12×20 | 50% | Ugięcie w_fin |
| B6 | model: bez słupka w osi B — **przyjęty** | GL28h | 20×24 | 37% | Zginanie σ_m,d |

### 5.5 Szczegóły pozycji

**`KR-1` — Krokiew dachu głównego 8×20** · 8×20 cm co 0,89 m, C24 · belka ciągła: 0,73 | 2,54 | 3,73 (rzut od okapu), α = 40,0°

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,23 MPa | 16,62 MPa | 7% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,24 MPa | 2,77 MPa | 9% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,2 mm | 6,4 mm | 3% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 0,2 mm | 9,0 mm | 3% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x/y = 0,00: 1,22; 0,82; x/y = 1,81: 1,24; 0,84; x/y = 3,00: 0,29; 0,20

*Wiatr na połać: parcie 0,53 / ssanie −0,64 kN/m² (prostopadle). Łącznik krokwi na odrywanie: T_d = 0,92 kN; łączniki krokwiowe i tak na każdej krokwi (pas okapu, naroża).*

**`B4` — Płatew pośrednia S (oś 4)** · 20×24 cm (model), GL28h · podpory: SL1 (x = 0,00) | SL4 (x = 5,59) | SL7 (x = 9,74); przęsła 5,59 / 4,15 m; wsporniki 0,63 / 0,63 m

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 6,62 MPa | 17,92 MPa | 37% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,64 MPa | 2,24 MPa | 29% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 4,2 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 10,0 mm | 28,0 mm | 36% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x = 0,00: 4,87; 4,31; x = 5,59: 10,25; 8,96; x = 9,74: 3,36; 2,98

**`B5` — Płatew kalenicowa (oś 5)** · 12×20 cm (model), C24 · podpory: SL2 (x = 0,00) | SL5 (x = 5,59) | SL8 (x = 9,74); przęsła 5,59 / 4,15 m; wsporniki 0,63 / 0,63 m

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 6,63 MPa | 14,77 MPa | 45% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,53 MPa | 2,46 MPa | 22% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 4,2 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 14,2 mm | 28,0 mm | 51% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x = 0,00: 2,22; 1,67; x = 5,59: 4,62; 3,48; x = 9,74: 1,54; 1,16

**`B6` — Płatew pośrednia N (oś 6)** · 20×24 cm (model), GL28h · podpory: SL3 (x = 0,00) | SL6 (x = 5,59) | SL9 (x = 9,74); przęsła 5,59 / 4,15 m; wsporniki 0,63 / 0,63 m

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 6,62 MPa | 17,92 MPa | 37% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,64 MPa | 2,24 MPa | 29% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 4,2 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 10,0 mm | 28,0 mm | 36% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x = 0,00: 4,87; 4,31; x = 5,59: 10,25; 8,96; x = 9,74: 3,36; 2,98

**`SL1` — Stolec w szczycie A pod B4** · 14×14 cm (model), C24 · przegubowy, L = 2,60 m (na nadprożu otworu O0-07)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,13  | 1,00  | 13% | (6.23)/(6.24) |
| Docisk B4 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,44 MPa | 2,80 MPa | 16% | (6.3), l_ef = l + 2·30 mm |
| Docisk stolca do nadproża O0-07 σ_c,90,d ≤ k_c,90·f_c,90,d | 0,44 MPa | 2,31 MPa | 19% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 5,09; 4,31

*L_cr = 2,60 m, λ = 64, λ_rel = 1,09, k_c = 0,621; N_Ed = 12,3 kN, M_Ed = 0,34 kNm (wiatr)*

**`SL2` — Słupek w szczycie A pod B5** · 14×14 cm (model), C24 · przegubowy, L = 6,04 m (od płyty PF1 (podwalina))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,50  | 1,00  | 50% | (6.23)/(6.24) |
| Docisk B5 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,23 MPa | 2,31 MPa | 10% | (6.3), l_ef = l + 2·30 mm |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,20 MPa | 2,31 MPa | 9% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 2,72; 1,67

*L_cr = 6,04 m, λ = 149, λ_rel = 2,53, k_c = 0,144; N_Ed = 4,4 kN, M_Ed = 3,01 kNm (wiatr)*

**`SL3` — Stolec w szczycie A pod B6** · 14×14 cm (model), C24 · przegubowy, L = 2,60 m (na nadprożu otworu O0-08)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,13  | 1,00  | 13% | (6.23)/(6.24) |
| Docisk B6 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,44 MPa | 2,80 MPa | 16% | (6.3), l_ef = l + 2·30 mm |
| Docisk stolca do nadproża O0-08 σ_c,90,d ≤ k_c,90·f_c,90,d | 0,44 MPa | 2,31 MPa | 19% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 5,09; 4,31

*L_cr = 2,60 m, λ = 64, λ_rel = 1,09, k_c = 0,621; N_Ed = 12,3 kN, M_Ed = 0,34 kNm (wiatr)*

**`SL4` — Słupek w ścianie C pod B4** · 14×14 cm (model), C24 · przegubowy, L = 5,00 m (od płyty PF1 (podwalina))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,49  | 1,00  | 49% | (6.23)/(6.24) |
| Docisk B4 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,92 MPa | 2,80 MPa | 33% | (6.3), l_ef = l + 2·30 mm |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,92 MPa | 2,31 MPa | 40% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 10,66; 8,96

*L_cr = 5,00 m, λ = 124, λ_rel = 2,10, k_c = 0,206; N_Ed = 25,7 kN*

**`SL5` — Słupek w ścianie C pod B5** · 14×14 cm (model), C24 · przegubowy, L = 6,04 m (od płyty PF1 (podwalina))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,30  | 1,00  | 30% | (6.23)/(6.24) |
| Docisk B5 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,46 MPa | 2,31 MPa | 20% | (6.3), l_ef = l + 2·30 mm |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,40 MPa | 2,31 MPa | 17% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 5,12; 3,48

*L_cr = 6,04 m, λ = 149, λ_rel = 2,53, k_c = 0,144; N_Ed = 11,1 kN*

**`SL6` — Słupek w ścianie C pod B6** · 14×14 cm (model), C24 · przegubowy, L = 5,00 m (od płyty PF1 (podwalina))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,49  | 1,00  | 49% | (6.23)/(6.24) |
| Docisk B6 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,92 MPa | 2,80 MPa | 33% | (6.3), l_ef = l + 2·30 mm |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,92 MPa | 2,31 MPa | 40% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 10,66; 8,96

*L_cr = 5,00 m, λ = 124, λ_rel = 2,10, k_c = 0,206; N_Ed = 25,7 kN*

**`SL7` — Słupek w szczycie D pod B4** · 14×14 cm (model), C24 · przegubowy, L = 5,00 m (od płyty PF1 (podwalina))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,38  | 1,00  | 38% | (6.23)/(6.24) |
| Docisk B4 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,31 MPa | 2,80 MPa | 11% | (6.3), l_ef = l + 2·30 mm |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,31 MPa | 2,31 MPa | 14% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 3,77; 2,98

*L_cr = 5,00 m, λ = 124, λ_rel = 2,10, k_c = 0,206; N_Ed = 6,6 kN, M_Ed = 2,06 kNm (wiatr)*

**`SL8` — Słupek w szczycie D pod B5** · 14×14 cm (model), C24 · przegubowy, L = 6,04 m (od płyty PF1 (podwalina))

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,47  | 1,00  | 47% | (6.23)/(6.24) |
| Docisk B5 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,17 MPa | 2,31 MPa | 7% | (6.3), l_ef = l + 2·30 mm |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,15 MPa | 2,31 MPa | 6% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 2,04; 1,16

*L_cr = 6,04 m, λ = 149, λ_rel = 2,53, k_c = 0,144; N_Ed = 3,2 kN, M_Ed = 3,01 kNm (wiatr)*

**`SL9` — Stolec w szczycie D pod B6** · 14×14 cm (model), C24 · przegubowy, L = 2,60 m (na nadprożu otworu O0-04)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,11  | 1,00  | 11% | (6.23)/(6.24) |
| Docisk B6 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,31 MPa | 2,80 MPa | 11% | (6.3), l_ef = l + 2·30 mm |
| Docisk stolca do nadproża O0-04 σ_c,90,d ≤ k_c,90·f_c,90,d | 0,31 MPa | 2,31 MPa | 13% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podporę: 3,57; 2,98

*L_cr = 2,60 m, λ = 64, λ_rel = 1,09, k_c = 0,621; N_Ed = 6,3 kN, M_Ed = 0,56 kNm (wiatr)*

**`N-O0-07` — Nadproże O0-07 w ścianie S0-04 — siła skupiona: stolec SL1 pod B4** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,24 m, siła w odległości 0,38 m od podpory (G 5,1 kN, S 4,3 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 3,52 MPa | 14,77 MPa | 24% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,68 MPa | 2,46 MPa | 28% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,4 mm | 4,1 mm | 10% | (7.2), NA [ZAŁ] |

**`N-O0-08` — Nadproże O0-08 w ścianie S0-04 — siła skupiona: stolec SL3 pod B6** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,44 m, siła w odległości 1,16 m od podpory (G 5,1 kN, S 4,3 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 3,04 MPa | 14,77 MPa | 21% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,80 MPa | 2,46 MPa | 32% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,5 mm | 4,8 mm | 10% | (7.2), NA [ZAŁ] |

**`N-O0-04` — Nadproże O0-04 w ścianie S0-02 — siła skupiona: stolec SL9 pod B6** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,74 m, siła w odległości 0,60 m od podpory (G 3,6 kN, S 3,0 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 3,67 MPa | 14,77 MPa | 25% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,46 MPa | 2,46 MPa | 19% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,9 mm | 5,8 mm | 16% | (7.2), NA [ZAŁ] |

**`N-O0-01` — Nadproże O0-01 w ścianie okapowej S0-01 — krokwie przez murłatę** · 14×20 cm [ZAŁ], C24 · L = 1,44 m, q z reakcji krokwi

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,08 MPa | 14,77 MPa | 7% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,22 MPa | 2,46 MPa | 9% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,2 mm | 4,8 mm | 5% | (7.2), NA [ZAŁ] |

**`N-O0-02` — Nadproże O0-02 w ścianie okapowej S0-01 — krokwie przez murłatę** · 14×20 cm [ZAŁ], C24 · L = 2,14 m, q z reakcji krokwi

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 2,39 MPa | 14,77 MPa | 16% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,33 MPa | 2,46 MPa | 14% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 1,1 mm | 7,1 mm | 15% | (7.2), NA [ZAŁ] |

**`N-O0-03` — Nadproże O0-03 w ścianie okapowej S0-01 — krokwie przez murłatę** · 14×20 cm [ZAŁ], C24 · L = 1,44 m, q z reakcji krokwi

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,08 MPa | 14,77 MPa | 7% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,22 MPa | 2,46 MPa | 9% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,2 mm | 4,8 mm | 5% | (7.2), NA [ZAŁ] |

**`N-O0-05` — Nadproże O0-05 w ścianie okapowej S0-03 — krokwie przez murłatę** · 14×20 cm [ZAŁ], C24 · L = 0,79 m, q z reakcji krokwi

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,33 MPa | 14,77 MPa | 2% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,12 MPa | 2,46 MPa | 5% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,0 mm | 2,6 mm | 1% | (7.2), NA [ZAŁ] |

**`N-O0-06` — Nadproże O0-06 w ścianie okapowej S0-03 — krokwie przez murłatę** · 14×20 cm [ZAŁ], C24 · L = 2,24 m, q z reakcji krokwi

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 2,62 MPa | 14,77 MPa | 18% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,35 MPa | 2,46 MPa | 14% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 1,3 mm | 7,5 mm | 18% | (7.2), NA [ZAŁ] |

**`SC-OK` — Słupek ściany okapowej (S0-03) — krokwie + wiatr** · 6×14 co 0,625 m (model: SZKIELET14), C24 · L = 3,66 m (podwalina −0,095 → oczep 3,569); w = 0,71 kN/m² (strefa D, kat. II); wyboczenie z płaszczyzny ściany (h = 14 cm) — w płaszczyźnie trzyma OSB [ZAŁ]; ciężar ściany SZ1 0,75 kN/m² (z warstw modelu)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,42  | 1,00  | 42% | (6.23)/(6.24) |
| Docisk słupka do podwaliny σ_c,90,d ≤ k_c,90·f_c,90,d | 0,21 MPa | 1,73 MPa | 12% | (6.3), l_ef = l + 2·30 mm |

*L_cr = 3,66 m, λ = 91, λ_rel = 1,54, k_c = 0,363; N_Ed = 3,7 kN, M_Ed = 1,11 kNm (wiatr)*

**`SC-SZ` — Słupek ściany szczytowej przy kalenicy (S0-02, S0-04) — wiatr** · 2×6×14 co 0,625 m (model: SZKIELET14), C24 · L = 5,66 m (ciągły od podwaliny do krokwi szczytowej, bez podpory w poziomie sufitu [ZAŁ]); w = 0,71 kN/m²

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,48  | 1,00  | 48% | (6.23)/(6.24) |
| Ugięcie od wiatru w ≤ l/200 | 19,5 mm | 28,3 mm | 69% | (7.2), NA [ZAŁ] |
| Ugięcie najdłuższego słupka pojedynczego (l = 5,00 m) ≤ l/200 | 23,8 mm | 25,0 mm | 95% | (7.2), NA [ZAŁ] |

*L_cr = 5,66 m, λ = 140, λ_rel = 2,37, k_c = 0,163; N_Ed = 3,1 kN, M_Ed = 2,65 kNm (wiatr)*

**`ST2` — Belka stropu nad łazienką (półka techniczna)** · 6×10 cm co 0,50 m (opis materiału), C24 · swobodnie podparta L = 1,69 m (krótszy kierunek) na ściankach działowych z podwaliną; g = 0,45, q = 1,50 kN/m² [ZAŁ: centrala wentylacyjna, schowek — bez pobytu ludzi]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 4,94 MPa | 14,77 MPa | 33% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,44 MPa | 2,46 MPa | 18% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/250 | 3,2 mm | 6,8 mm | 47% | (7.2), NA [ZAŁ] |

**`TS-y` — Tarcze ścian — wiatr na ścianę podłużną (N/S) → szczyty S0-02, S0-04 + ściana C** · OSB/3 15 mm jednostronnie, gwoździe 2,8×60 co 75 mm [ZAŁ], OSB/3 + C24 · 9.2.4.2 metoda A: F_f,Rd = 0,465 kN (tryb (d), k_mod = 0,90), ×1,2 na obwodzie → 7,44 kN/m; Σ b_i·c_i = 10,01 m; S0-02: h 3,44, pasma 3,65 / 0,74 (pominięte < h/4: 0,74); S0-04: h 3,44, pasma 0,72 / 1,85 / 1,02 (pominięte < h/4: 0,72); S0-05: h 3,67, pasma 1,95 / 0,29 / 1,95 (pominięte < h/4: 0,29)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Nośność tarczowa F_v,Ed ≤ F_v,Rd | 54,9 kN | 74,5 kN | 74% | PN-EN 1995-1-1 9.2.4.2 (9.21)–(9.23) |

*Wiatr: A = 51,9 m², q_p = 0,641 kN/m², c_pe,D − c_pe,E = 1,1 [UPR], γ_Q = 1,5. Siła w kotwie narożnej (hold-down) pasma o pełnej szerokości: T_d ≈ F_v,Ed·h/Σb_i·c_i = 20,1 kN; kotwy podwaliny na ścinanie i kotwy narożne — w PT.*

**`TS-x` — Tarcze ścian — wiatr na szczyt (E/W) → ściany S0-01, S0-03** · OSB/3 15 mm jednostronnie, gwoździe 2,8×60 co 75 mm [ZAŁ], OSB/3 + C24 · 9.2.4.2 metoda A: F_f,Rd = 0,465 kN (tryb (d), k_mod = 0,90), ×1,2 na obwodzie → 7,44 kN/m; Σ b_i·c_i = 10,24 m; S0-01: h 3,66, pasma 0,82 / 1,01 / 1,86 / 1,45 (pominięte < h/4: 0,82); S0-03: h 3,66, pasma 4,84 / 1,83 / 0,32 (pominięte < h/4: 0,32)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Nośność tarczowa F_v,Ed ≤ F_v,Rd | 34,9 kN | 76,1 kN | 46% | PN-EN 1995-1-1 9.2.4.2 (9.21)–(9.23) |

*Wiatr: A = 33,0 m², q_p = 0,641 kN/m², c_pe,D − c_pe,E = 1,1 [UPR], γ_Q = 1,5. Siła w kotwie narożnej (hold-down) pasma o pełnej szerokości: T_d ≈ F_v,Ed·h/Σb_i·c_i = 12,5 kN; kotwy podwaliny na ścinanie i kotwy narożne — w PT.*

**`XPS` — Płyta PF1 na XPS 300 — docisk (miarodajne: SL4)** · płyta 20 cm na XPS 2×10 cm [model], XPS 300 · rozkład 45° przez płytę [UPR], przy krawędzi ograniczony; płyta + podłoga 6,18 kN/m², q = 2,0 kN/m² [ZAŁ]; słupek SL4 w S0-05: N_k = 10,7 + 9,0 kN, pole 0,54×0,54 m

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Docisk do XPS σ_d ≤ f_cd | 110 kPa | 130 kPa | 84% | f_cd = 130 kPa [ZAŁ: XPS 300, pełzanie 2 % / 50 lat] |

**`KR-T` — Krokiew zadaszenia tarasu 8×16 (pas krawędziowy)** · 8×16 cm co 0,64 m [model: DSP3], C24 · na B7 i B1: przęsło 3,76 m, wsporniki 0,39 (okap) / 0,14 m (rzut, α = 6°); g = 0,325 kN/m², s = 0,69…1,46 kN/m² (okap → krawędź tylna, μ₂ = 2,09, l_s = 5,0 m); wiatr c_p,net = +2,2 / −2,5 (strefy B/C, φ = 1) na całej długości [ZAŁ — zachowawczo]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 9,96 MPa | 16,62 MPa | 60% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,67 MPa | 2,77 MPa | 24% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 2,6 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 12,9 mm | 18,8 mm | 68% | (7.2), NA [ZAŁ] |
| Zwichrowanie przy ssaniu σ_m,d ≤ k_crit·f_m,d | 5,59 MPa | 16,62 MPa | 34% | (6.33), λ_rel,m = 0,62, k_crit = 1,00 |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: B1: 0,48; 1,37; B7: 0,42; 1,58

*Łącznik krokiew ↔ belka na ssanie: T_d = 1,5·W↑ − 1,0·G = 2,53 kN (B1) / 2,22 kN (B7) na krokiew w pasie krawędziowym — łączniki krokwiowe na każdej krokwi (K-B5). Krokwie podwójne nad słupami — poz. ZS-2.*

**`B1` — Belka czołowa zadaszenia (przód)** · 14×20 cm (model), C24 · belka ciągła na słupach SL11, SL12, SL13, SL14; przęsła 2,82 / 3,45 / 3,87 m; wsporniki 0,43 / 0,43 m; q z krokwi: G 0,76, S 2,18, W↓ 0,81, W↑ −2,70 kN/m (c_f = +0,4 / −1,4)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 7,88 MPa | 16,62 MPa | 47% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,92 MPa | 2,77 MPa | 33% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 2,9 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 6,2 mm | 19,4 mm | 32% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: SL11 (x = −0,20): 1,38; 3,44; SL12 (x = 2,62): 2,81; 7,03; SL13 (x = 6,07): 3,67; 9,16; SL14 (x = 9,95): 1,76; 4,39

*Ssanie na słupy W↑_k: SL11 4,25 kN, SL12 8,69 kN, SL13 11,33 kN, SL14 5,43 kN. Krawędź górna stężona krokwiami co 0,64 m (zwichrowanie przy ssaniu — dolna krawędź nad podporami, h/b = 1,43 — pomijalne).*

**`B7` — Belka tylna zadaszenia** · 14×20 cm (model), C24 · belka ciągła na słupach SL15, SL16, SL17, SL18; przęsła 2,82 / 3,45 / 3,87 m; wsporniki 0,43 / 0,43 m; q z krokwi: G 0,66, S 2,51, W↓ 0,74, W↑ −2,48 kN/m (c_f = +0,4 / −1,4)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 8,40 MPa | 16,62 MPa | 51% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,98 MPa | 2,77 MPa | 35% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 2,9 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 6,3 mm | 19,4 mm | 33% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: SL15 (x = −0,20): 1,23; 3,96; SL16 (x = 2,62): 2,51; 8,09; SL17 (x = 6,07): 3,27; 10,55; SL18 (x = 9,95): 1,57; 5,05

*Ssanie na słupy W↑_k: SL15 3,91 kN, SL16 7,98 kN, SL17 10,41 kN, SL18 4,99 kN. Krawędź górna stężona krokwiami co 0,64 m (zwichrowanie przy ssaniu — dolna krawędź nad podporami, h/b = 1,43 — pomijalne).*

**`PM-1` — Kontrlegar pomostu 5×10 na sztorc co 0,48 m** · 5×10 cm, C24 · na 3 legarach: wspornik 0,07 (przód) | przęsła 1,88 / 1,88 | wspornik 0,15 m do szczeliny przy elewacji; g = 0,21 kN/m² [ZAŁ], q = 2,0 kN/m² [ZAŁ — kat. A]; kl. użytk. 2 (pod dachem)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 8,18 MPa | 14,77 MPa | 55% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,81 MPa | 2,46 MPa | 33% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 1,0 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/300 | 2,0 mm | 6,3 mm | 32% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; Q) [kN]: legar y = −4,20 [kN/m]: 0,16; 1,56; legar y = −2,32 [kN/m]: 0,48; 4,68; legar y = −0,44 [kN/m]: 0,18; 1,73

**`PM-2` — Legar pośredni pomostu 2×5×12 na stopach FP (y = −2,32)** · 2×5×12 = 10×12 cm [model: opis T1], C24 · belka ciągła, przęsła 1,41 / 1,41 / 1,15 / 1,15 / 1,15 / 1,29 / 1,29 / 1,29 m, wsporniki 0,07 / 0,07 m; q_G = 0,48 kN/m, q_Q = 4,68 kN/m (reakcje PM-1)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 6,89 MPa | 14,77 MPa | 47% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 1,20 MPa | 2,46 MPa | 49% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 1,1 mm | 4,7 mm | 23% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; Q) [kN]: x = −0,20: 0,33; 2,92; x = 1,21: 0,87; 7,61; x = 2,62: 0,66; 5,79; x = 3,77: 0,61; 5,29; x = 4,92: 0,61; 5,29; x = 6,07: 0,66; 5,78; x = 7,36: 0,68; 5,91; x = 8,65: 0,78; 6,82; x = 9,95: 0,31; 2,72

**`PM-3` — Legar pomostu 2×5×12 w rzędzie słupów (stopy FP i wsporniki podstaw) (y = −0,44)** · 2×5×12 = 10×12 cm [model: opis T1], C24 · belka ciągła, przęsła 1,41 / 1,41 / 1,33 / 0,79 / 1,33 / 1,33 / 1,25 / 1,29 m, wsporniki 0,07 / 0,07 m; q_G = 0,18 kN/m, q_Q = 1,73 kN/m (reakcje PM-1)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 2,49 MPa | 14,77 MPa | 17% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,45 MPa | 2,46 MPa | 18% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,4 mm | 4,7 mm | 9% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; Q) [kN]: x = −0,20: 0,14; 1,09; x = 1,21: 0,37; 2,75; x = 2,62: 0,32; 2,38; x = 3,95: 0,23; 1,76; x = 4,74: 0,23; 1,73; x = 6,07: 0,32; 2,44; x = 7,40: 0,28; 2,11; x = 8,65: 0,33; 2,48; x = 9,95: 0,13; 1,01

**`ZS-1` — Zastrzały ram podłużnych (płaszczyzny B1, B7)** · 10×10 cm [ZAŁ — brak w modelu], C24 · przy każdym słupie w stronę sąsiednich przęseł (wizualizacja), ramiona 0,58 / 0,62 m, L = 0,85 m; słupy przegubowe na podstawach; H_k = 6,23 kN (wiatr wzdłuż okapu: czoło boczne dachu 1,07 m² × 1,30, belka B2 0,68 m² × 2,00, słupy 2,48 m² × 2,00, tarcie: pokrycie i spód z krokwiami 96,16 m² × 0,04) + imperfekcja φ = 0,005 → 0,53 kN; H/2 na rząd (tarcza deskowania [ZAŁ]), 3 zastrzały ściskane w rzędzie → V_k = 1,04 kN na słup

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zastrzał: ściskanie z wyboczeniem N_d/(k_c·A) ≤ f_c,0,d | 0,98 MPa | 14,54 MPa | 7% | (6.23), λ = 29, k_c = 0,951 |
| Wrąb zastrzału w słupie σ_c,α,d ≤ f_c,α,d (α = 47°) | 0,68 MPa | 4,21 MPa | 16% | (6.16) [UPR: powierzchnia czoła zastrzału] |

*Miarodajny słup SL15: siła w zastrzale N_k = 5,91 kN, składowa pozioma w węźle F_h = 4,31 kN, moment w słupie w węźle zastrzału M_k = 1,90 kNm (słupy — poz. SL11…SL18).*

**`ZS-2` — Zastrzały ram poprzecznych + belki B2/B8/B9/B3** · 10×10 cm [ZAŁ — brak w modelu], C24 · przy każdym słupie w stronę drugiego rzędu: do belek poprzecznych B2/B8/B9/B3 w każdej ramie; H_k = 11,84 kN (wiatr prostopadle do okapu: czoło dachu przy okapie z rynną 2,80 m² × 1,30, belka B1 2,20 m² × 2,00, słupy 2,48 m² × 2,00, tarcie: pokrycie i spód 96,16 m² × 0,02, składowa pozioma ssania c_f = −1,4 (α = 6°) 5,03 m² × 1,40) + imperfekcja 0,53 kN; 4 ram, w każdej 1 zastrzał ściskany → V_k = 2,96 kN

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zastrzał: ściskanie z wyboczeniem N_d/(k_c·A) ≤ f_c,0,d | 2,29 MPa | 14,54 MPa | 16% | (6.23), λ = 29, k_c = 0,951 |
| Wrąb zastrzału w słupie σ_c,α,d ≤ f_c,α,d (α = 47°) | 1,59 MPa | 4,21 MPa | 38% | (6.16) [UPR: powierzchnia czoła zastrzału] |
| Belka B2: siły z zastrzału N/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,76  | 1,00  | 76% | (6.23), k_c = 0,347 |

*Miarodajny słup SL11 (belka B2): ramiona zastrzału 0,58 / 0,62 m, N_k = 14,12 kN, F_h = 10,31 kN, M_k w słupie = 4,26 kNm. Wiatr od południa: czynne zastrzały słupów tylnych, od północy — przednich. Węzły zastrzałów z łącznikami na rozciąganie (zmiana kierunku wiatru).*

**`SL11` — Słup tarasu (przedni) pod B1** · 14×14 cm (model), C24 · przegubowy, L = 2,02 m (na podstawie stalowej SL19); zastrzały (poz. ZS-1, ZS-2 — brak w modelu [ZAŁ]); M_k w węźle zastrzału 1,50 (rama podłużna) / 4,26 kNm (poprzeczna) + imperfekcja

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,89  | 1,00  | 89% | (6.23)/(6.24) |
| Ssanie: rozciąganie + zginanie σ_t,d/f_t,0,d + σ_m,d/f_m,d ≤ 1 | 0,89  | 1,00  | 89% | (6.17) [UPR: ssanie i moment jednocześnie] |
| Docisk B1 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,25 MPa | 2,31 MPa | 11% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podstawę: 1,54; 3,44; W↓; W↑: 1,28; −4,25

*L_cr = 2,02 m, λ = 50, λ_rel = 0,85, k_c = 0,796; N_Ed = 4,4 kN, M_Ed = 6,58 kNm (wiatr)*

**`SL12` — Słup tarasu (przedni) pod B1** · 14×14 cm (model), C24 · przegubowy, L = 2,02 m (na podstawie stalowej SL20); zastrzały (poz. ZS-1, ZS-2 — brak w modelu [ZAŁ]); M_k w węźle zastrzału 1,50 (rama podłużna) / 4,26 kNm (poprzeczna) + imperfekcja

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,90  | 1,00  | 90% | (6.23)/(6.24) |
| Ssanie: rozciąganie + zginanie σ_t,d/f_t,0,d + σ_m,d/f_m,d ≤ 1 | 0,92  | 1,00  | 92% | (6.17) [UPR: ssanie i moment jednocześnie] |
| Docisk B1 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,50 MPa | 2,31 MPa | 22% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podstawę: 2,98; 7,03; W↓; W↑: 2,61; −8,69

*L_cr = 2,02 m, λ = 50, λ_rel = 0,85, k_c = 0,796; N_Ed = 8,7 kN, M_Ed = 6,58 kNm (wiatr)*

**`SL13` — Słup tarasu (przedni) pod B1** · 14×14 cm (model), C24 · przegubowy, L = 2,02 m (na podstawie stalowej SL21); zastrzały (poz. ZS-1, ZS-2 — brak w modelu [ZAŁ]); M_k w węźle zastrzału 1,50 (rama podłużna) / 4,26 kNm (poprzeczna) + imperfekcja

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,92  | 1,00  | 92% | (6.23)/(6.24) |
| Ssanie: rozciąganie + zginanie σ_t,d/f_t,0,d + σ_m,d/f_m,d ≤ 1 | 0,93  | 1,00  | 93% | (6.17) [UPR: ssanie i moment jednocześnie] |
| Docisk B1 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,65 MPa | 2,31 MPa | 28% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podstawę: 3,84; 9,16; W↓; W↑: 3,40; −11,33

*L_cr = 2,02 m, λ = 50, λ_rel = 0,85, k_c = 0,796; N_Ed = 11,3 kN, M_Ed = 6,58 kNm (wiatr)*

**`SL14` — Słup tarasu (przedni) pod B1** · 14×14 cm (model), C24 · przegubowy, L = 2,02 m (na podstawie stalowej SL22); zastrzały (poz. ZS-1, ZS-2 — brak w modelu [ZAŁ]); M_k w węźle zastrzału 1,50 (rama podłużna) / 4,26 kNm (poprzeczna) + imperfekcja

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,89  | 1,00  | 89% | (6.23)/(6.24) |
| Ssanie: rozciąganie + zginanie σ_t,d/f_t,0,d + σ_m,d/f_m,d ≤ 1 | 0,90  | 1,00  | 90% | (6.17) [UPR: ssanie i moment jednocześnie] |
| Docisk B1 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,31 MPa | 2,31 MPa | 14% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podstawę: 1,92; 4,39; W↓; W↑: 1,63; −5,43

*L_cr = 2,02 m, λ = 50, λ_rel = 0,85, k_c = 0,796; N_Ed = 5,5 kN, M_Ed = 6,58 kNm (wiatr)*

**`SL15` — Słup tarasu (tylny) pod B7** · 14×14 cm (model), C24 · przegubowy, L = 2,41 m (na podstawie stalowej SL23); zastrzały (poz. ZS-1, ZS-2 — brak w modelu [ZAŁ]); M_k w węźle zastrzału 1,90 (rama podłużna) / 4,26 kNm (poprzeczna) + imperfekcja

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,89  | 1,00  | 89% | (6.23)/(6.24) |
| Ssanie: rozciąganie + zginanie σ_t,d/f_t,0,d + σ_m,d/f_m,d ≤ 1 | 0,89  | 1,00  | 89% | (6.17) [UPR: ssanie i moment jednocześnie] |
| Docisk B7 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,28 MPa | 2,31 MPa | 12% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podstawę: 1,63; 3,96; W↓; W↑: 1,17; −3,91

*L_cr = 2,41 m, λ = 60, λ_rel = 1,01, k_c = 0,681; N_Ed = 4,8 kN, M_Ed = 6,58 kNm (wiatr)*

**`SL16` — Słup tarasu (tylny) pod B7** · 14×14 cm (model), C24 · przegubowy, L = 2,41 m (na podstawie stalowej SL24); zastrzały (poz. ZS-1, ZS-2 — brak w modelu [ZAŁ]); M_k w węźle zastrzału 1,90 (rama podłużna) / 4,26 kNm (poprzeczna) + imperfekcja

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,91  | 1,00  | 91% | (6.23)/(6.24) |
| Ssanie: rozciąganie + zginanie σ_t,d/f_t,0,d + σ_m,d/f_m,d ≤ 1 | 0,91  | 1,00  | 91% | (6.17) [UPR: ssanie i moment jednocześnie] |
| Docisk B7 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,55 MPa | 2,31 MPa | 24% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podstawę: 2,91; 8,09; W↓; W↑: 2,39; −7,98

*L_cr = 2,41 m, λ = 60, λ_rel = 1,01, k_c = 0,681; N_Ed = 9,4 kN, M_Ed = 6,58 kNm (wiatr)*

**`SL17` — Słup tarasu (tylny) pod B7** · 14×14 cm (model), C24 · przegubowy, L = 2,41 m (na podstawie stalowej SL25); zastrzały (poz. ZS-1, ZS-2 — brak w modelu [ZAŁ]); M_k w węźle zastrzału 1,90 (rama podłużna) / 4,26 kNm (poprzeczna) + imperfekcja

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,93  | 1,00  | 93% | (6.23)/(6.24) |
| Ssanie: rozciąganie + zginanie σ_t,d/f_t,0,d + σ_m,d/f_m,d ≤ 1 | 0,93  | 1,00  | 93% | (6.17) [UPR: ssanie i moment jednocześnie] |
| Docisk B7 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,72 MPa | 2,31 MPa | 31% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podstawę: 3,68; 10,55; W↓; W↑: 3,12; −10,41

*L_cr = 2,41 m, λ = 60, λ_rel = 1,01, k_c = 0,681; N_Ed = 12,1 kN, M_Ed = 6,58 kNm (wiatr)*

**`SL18` — Słup tarasu (tylny) pod B7** · 14×14 cm (model), C24 · przegubowy, L = 2,41 m (na podstawie stalowej SL26); zastrzały (poz. ZS-1, ZS-2 — brak w modelu [ZAŁ]); M_k w węźle zastrzału 1,90 (rama podłużna) / 4,26 kNm (poprzeczna) + imperfekcja

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,90  | 1,00  | 90% | (6.23)/(6.24) |
| Ssanie: rozciąganie + zginanie σ_t,d/f_t,0,d + σ_m,d/f_m,d ≤ 1 | 0,89  | 1,00  | 89% | (6.17) [UPR: ssanie i moment jednocześnie] |
| Docisk B7 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,35 MPa | 2,31 MPa | 15% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na podstawę: 1,97; 5,05; W↓; W↑: 1,50; −4,99

*L_cr = 2,41 m, λ = 60, λ_rel = 1,01, k_c = 0,681; N_Ed = 6,0 kN, M_Ed = 6,58 kNm (wiatr)*

**`ST-1` — Podstawa stalowa słupa tarasu (SL25 pod SL17)** · RK 100×100×5 [model], S235 · wspornik utwierdzony w trzonie, h = 0,43 m; N_Ed = 26,7 kN, M_Ed = 2,38 kNm (V_d = 4,57 kN z ram × h + legar na mimośrodzie 10 cm [ZAŁ]); ssanie: N_t,Ed = 12,0 kN

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie: σ = N/A + M/W_el ≤ f_y/γ_M0 | 55 MPa | 235 MPa | 24% | PN-EN 1993-1-1 (6.1) [UPR] |
| Ssanie: σ = N_t/A + M/W_el ≤ f_y/γ_M0 | 42 MPa | 235 MPa | 18% | PN-EN 1993-1-1 (6.1) [UPR] |

**`KT-1` — Kotwy podstawy w trzonie (miarodajne SL13)** · 4 × M12 kl. 5.8 wklejane, h_ef = 120 mm, rozstaw 140 mm [ZAŁ], 5.8 / C25/30 · rozciąganie od ssania T_d = 1,5·W↑ − 0,9·G (dach, słup, podstawa, legar) + moment M = V_d·h; trzon 30×30, odległość od krawędzi c = 80 mm

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Kotwa skrajna: F_t,Ed ≤ F_t,Rd (stal) | 10,3 kN | 30,3 kN | 34% | PN-EN 1993-1-8 tabl. 3.4 |
| Grupa: N_Ed ≤ N_Rd,c (stożek betonu) | 20,7 kN | 35,1 kN | 59% | PN-EN 1992-4 (7.1) z h'_ef = 53 mm (wąski trzon), k₁ = 7,7, ψ_s,N = 1,00, A_c,N/A⁰_c,N = 3,52 |

*Połączenie słup ↔ podstawa na ssanie: T_d = 1,5·W↑ − 0,9·G do 13,5 kN (blachy/trzpień z łącznikami na rozciąganie). Trzon zbroić podłużnie na siłę ssania (przekazanie z kotew na stopę). Nośność na wyrywanie (przyczepność) i rozłupanie trzonu — wg ETA kotwy w PT.*

**`FS` — Stopy pod słupami tarasu (docisk: FS8 pod SL18)** · 220×60×50 / 160×60×30 / 135×135×30 / 125×125×30 + trzon 30×30 [model], C25/30 · V_d = 38,0 kN (dach, pomost, podstawa, trzon, stopa i grunt); q_Rd = 150 kPa [ZAŁ — brak badań]; ssanie wiaty c_f = −1,4 (φ = 1)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Docisk do podłoża σ_d ≤ q_Rd (z mimośrodem od sił poziomych) | 63 kPa | 150 kPa | 42% | PN-EN 1997-1 [ZAŁ q_Rd] |
| Odrywanie stopy FS7 (ciężar własny z gruntem): 1,5·W↑ ≤ 0,9·G | 15,6 kN | 26,5 kN | 59% | PN-EN 1990 (UPL), bez oporu bocznego gruntu |
| Odrywanie FS7 przy wyporze (ZWG w poziomie terenu [ZAŁ]) | 15,6 kN | 16,1 kN | 97% | PN-EN 1990 (UPL) |

**`FP` — Stopy pod legarami pomostu 40×40 (miarodajna FP7)** · 40×40×20 + trzon 25×25 [model], C25/30 · V_d = 17,3 kN (pomost g + q = 2,0 kN/m², ciężar własny); q_Rd = 150 kPa [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Docisk do podłoża σ_d ≤ q_Rd | 108 kPa | 150 kPa | 72% | PN-EN 1997-1 [ZAŁ q_Rd] |

### 5.6 Usztywnienie budynku (tarcze ścian z OSB/3)

PN-EN 1995-1-1 9.2.4.2, metoda A: OSB/3 15 mm od wewnątrz, gwoździe gładkie 2,8×60 co 75 mm na obwodzie arkusza [ZAŁ]. Łącznik (8.6): f_h,1 = 41,4 MPa (OSB, 8.22), f_h,2 = 21,1 MPa (C24), F_v,Rk = 0,672 kN (tryb (d), bez efektu liny), k_mod = 0,90, γ_M = 1,3 → F_f,Rd = 0,465 kN; ×1,2 (9.2.4.2(5)) / s → 7,44 kN/m. Pasma ścian między otworami: b_i ≥ h/4, c_i = min(1; b_i/b_0), b_0 = h/2; pasma z otworami pominięte.

| Kierunek wiatru | A [m²] | F_v,Ed [kN] | Σ b_i·c_i [m] | F_v,Ed/Σ [kN/m] | F_v,Rd [kN] | η | Kotwa narożna T_d [kN] |
|---|---|---|---|---|---|---|---|
| wiatr na ścianę podłużną (N/S) → szczyty S0-02, S0-04 + ściana C | 51,9 | 54,9 | 10,01 | 5,48 | 74,5 | 74% | 20,1 |
| wiatr na szczyt (E/W) → ściany S0-01, S0-03 | 33,0 | 34,9 | 10,24 | 3,41 | 76,1 | 46% | 12,5 |

c_pe,D − c_pe,E = 1,1 [UPR]; siła z wysokości ściany i połowy wysokości dachu przypisana w całości tarczom (zachowawczo). Tarcza dachu: WF 80 na kontrłatach nie tworzy tarczy, deskowania pod blachą nie liczono — wiatrownice / stężenia połaci w PT.

### 5.7 Punkty podparcia na ścianach (stolce, końce płatwi)

| Ściana | Element podpierany | x; y [m] | G_k [kN] | S_k [kN] | Pod spodem |
|---|---|---|---|---|---|
| S0-04 | stolec SL1 pod B4 | 0,00; 1,81 | 5,1 | 4,3 | **otwór O0-07** (drzwi zewn, 1,10 m) → nadproże |
| S0-04 | słupek SL2 pod B5 | 0,00; 3,00 | 2,7 | 1,7 | słupek ściany (pełny odcinek) |
| S0-04 | stolec SL3 pod B6 | 0,00; 4,19 | 5,1 | 4,3 | **otwór O0-08** (okno, 1,30 m) → nadproże |
| S0-05 | słupek SL4 pod B4 | 5,59; 1,81 | 10,7 | 9,0 | słupek ściany (pełny odcinek) |
| S0-05 | słupek SL5 pod B5 | 5,59; 3,00 | 5,1 | 3,5 | słupek ściany (pełny odcinek) |
| S0-05 | słupek SL6 pod B6 | 5,59; 4,19 | 10,7 | 9,0 | słupek ściany (pełny odcinek) |
| S0-02 | słupek SL7 pod B4 | 9,74; 1,81 | 3,8 | 3,0 | słupek ściany (pełny odcinek) |
| S0-02 | słupek SL8 pod B5 | 9,74; 3,00 | 2,0 | 1,2 | słupek ściany (pełny odcinek) |
| S0-02 | stolec SL9 pod B6 | 9,74; 4,19 | 3,6 | 3,0 | **otwór O0-04** (okno, 1,60 m) → nadproże |

## 6. Ogólny silnik obliczeń `lamela.obliczenia.konstrukcja` — nie stosować

Silnik obliczeń repozytorium zakłada budynek murowano-żelbetowy. Jego wyniki **nie dotyczą tego budynku**, bo:

- liczy nadproża jako żelbetowe, a ściany jako murowe (PN-EN 1996);
- nie prowadzi obciążeń dachu spadzistego przez krokwie i płatwie do słupków;
- przyjmuje strefę śniegową 2 i D_min = 1,0 m z innego projektu (dla Lubrzy: strefa I, h_z = 0,8 m — §4).

W pierwszej wersji modelu trafny był tylko jego wniosek o zbyt płytkich blokach fundamentowych słupów od południa. Skorygowano je w wersji 0.2, w wersji 0.3 zastąpiono stopami z trzonami i podstawami stalowymi, a w wersjach 0.4–0.6 — stopami słupów tarasu zadaszonego (§4.2).

## 7. Dalsze kroki

1. Model: dodać zastrzały tarasu (płaszczyzny B1 i B7, ramy poprzeczne) i krokwie podwójne nad B2/B3 — dziś są tylko w wizualizacji; poz. ZS-1 i ZS-2 liczone dla przekrojów przyjętych. Rozwiązać węzły przenikania belek (§2, „Kolizje”).
2. Projekt konstrukcji z obliczeniami połączeń:
   - węzły ram tarasu: B2/B3 ↔ słupy (kleszcze lub wrąb), B1/B7 ↔ słupy, zastrzały (wręby, śruby);
   - stolce na nadprożach;
   - łańcuch kotwień na ssanie: krokwie ↔ B1/B7 ↔ słupy ↔ podstawy ↔ trzony ↔ stopy (§4.2);
   - kotwy podwalin i kotwy narożne tarcz (§5.6), wsporniki legara przedniego na podstawach;
   - kleszcze, stężenia połaci domu, rynna między dachem domu a zadaszeniem tarasu.
3. Płyta ocieplona: płyta sprężysta na XPS (docisk pod słupkami, przebicie, zbrojenie pasm pod ścianami), opaska przeciwmrozowa wg PN-EN ISO 13793 (§4.1, §4.3).
4. Opinia geotechniczna z ZWG, a po niej sprawdzenie stóp (docisk, wypór) i podłoża płyty na rzeczywistym gruncie.
5. Ścianki S0-07 i S0-08 pod płatwią: szczelina ugięciowa i mocowanie przesuwne.
6. Po każdej zmianie modelu ponownie wygenerować rysunki, IFC i tę weryfikację (README → „Odtworzenie”).
