# Weryfikacja spójności konstrukcyjnej — Dom w Krzemowej Dolinie

Model `budynek.yaml` w. 0.1 (2026-12-06) · koncepcja Inwestora (skany 11.11.2026: rzut, fundamenty, więźba, przekrój) · wygenerowano 2026-12-07 skryptem `tools/krzemowa_dolina/weryfikacja_konstrukcji.py`

> **Charakter dokumentu:** weryfikacja spójności koncepcji i modelu (drogi obciążeń, podparcia, zgodność rysunków) z orientacyjnym sprawdzeniem nośności. To nie jest projekt konstrukcji — wymaga weryfikacji i podpisu konstruktora z uprawnieniami. [ZAŁ] — założenie, [UPR] — uproszczenie.

## 1. Wynik

**Ustalenia:** 3 krytyczne (A), 6 istotne (B), 6 drobne (C). **Kontrole modelu:** 30 OK, 10 uwag, 11 błędów.

Najważniejsze:

1. **Model nie odwzorowuje ustroju nośnego dachu z koncepcji.** Koncepcja przewiduje dach płatwiowo-kleszczowy (płatwie 12×20 na słupkach), a model ma krokwie z jętkami, bez płatwi. Rysunki z modelu trzeba będzie uzupełnić.
2. **Przekrój 12×20 z koncepcji nie wystarcza: płatew pośrednia S** w zachodnim przęśle 5,59 m (płatew pośrednia S: ugięcie w_fin η = 128%). Przęsło obciąża dodatkowo styk z dachem werandy, czyli kosz i płatew werandy. Potrzebny jest słupek w osi B albo płatew z drewna klejonego (§5.4).
3. **Bloki fundamentowe werandy są powyżej strefy przemarzania** (D ≈ 0,7 m < 0,8 m), zarówno w koncepcji, jak i w modelu.
4. Ściana C ma podpierać płatwie (żebro i słupki na rzucie fundamentów), ale ma tylko 6 cm grubości. Końce płatwi wypadają nad oknami szczytów, a stolec płatwi werandy nad drzwiami wejściowymi.

| # | Waga | Temat | Ustalenie | Zalecenie | Odn. |
|---|---|---|---|---|---|
| 1 | **A** | Model ≠ koncepcja: ustrój dachu | Koncepcja (więźba, przekrój) to dach płatwiowo-kleszczowy z płatwią kalenicową i dwiema pośrednimi 12×20 na słupkach; model opisuje dach krokwiowo-jętkowy z krokwiami 8×18 i nie zawiera płatwi, słupków ani krokwi koszowych. Rysunki z modelu (przekroje, opis warstw) nie pokazują więc konstrukcji z koncepcji. | Uzupełnić model o płatwie (belki), słupki pod płatwiami, krokwie koszowe i płatwie werandy; zmienić krokwie na 8×20 w warstwach DSP1/DSP2 — następnie ponownie wygenerować rysunki. | §3, K1–K4 |
| 2 | **A** | Płatew pośrednia S 12×20 — przęsło 5,59 m nie spełnia warunków | Podpory wg koncepcji: szczyty i słupek w ścianie C — przęsło zachodnie 5,59 m, obciążone dodatkowo w strefie styku z dachem werandy (kosz, płatew werandy). Miarodajne: ugięcie w_fin 35,9 mm > 28,0 mm (η = 128%); zginanie η = 84%. | Warianty (§5.4): dodatkowy słupek w osi B (x = 3,15): η = 30%; bez słupka, GL24h 14×28: η = 39%; bez słupka, GL24h 16×32: η = 25%. Słupek w osi B stoi w pokoju dziennym (decyzja architektoniczna); bez słupka — drewno klejone o podanym przekroju lub większym. | §5 poz. PS |
| 3 | **A** | Bloki fundamentowe werandy powyżej strefy przemarzania | Spód bloków −1,00 przy terenie −0,26…−0,35 → D = 0,65…0,74 m < h_z = 0,80 m (strefa I). Koncepcja podaje spód −1,10 (D ≈ 0,78 m) — też poniżej h_z. | Spód bloków ≤ −1,15 (z zapasem −1,20): bloki 24×24×100 lub stopa 40×40 z trzpieniem stalowym — korekta modelu (FB*: spód, h). | §4 |
| 4 | **B** | Płatwie i stolce oparte nad otworami | Końce płatwi pośrednich wypadają nad oknami ścian szczytowych (O0-03, O0-04, O0-07), a stolec płatwi kalenicowej werandy nad drzwiami wejściowymi O0-02 (koncepcja ma ten sam układ). Siły skupione przejmują nadproża — w koncepcji niezwymiarowane. | Nadproża 14×20 C24 nad tymi otworami wystarczają (η ≤ 31%) pod warunkiem słupków (stolców) od nadproża do płatwi i podwójnych słupków przy ościeżach — wrysować w projekcie; alternatywnie przesunąć okna o ≥ 0,2 m. | §5 poz. N-… |
| 5 | **B** | Ściana C (i S0-07) za cienka na słupki pod płatwiami | Rzut fundamentów koncepcji ma żebro 24 cm i dwa słupki na osi C, przekrój — słupek pod płatwią N; ściany C i S0-07 mają w koncepcji i modelu 6 cm (stelaż 36 mm). | Ścianę C wykonać jako nośną ≥ 16–17 cm (słupki 14×14) albo słupki 14×14 pozostawić widoczne; S0-07 jak wyżej albo przenieść podparcie płatwi N na ścianę C i szczyty (przęsło 5,59 m — sprawdzić jak PS). | §2, §5 |
| 6 | **B** | Płatwie werandy — brak w modelu, nieokreślone oparcie za ścianą | Na rysunku więźby płatwie werandy na słupach osi B i C oraz płatew kalenicowa na słupie środkowym przechodzą nad ścianę S0-01; koncepcja nie określa stolców na ścianie ani węzła z płatwią pośrednią S (różnica poziomów ok. 10 cm) i z płatwią kalenicową główną. | Zaprojektować: stolce na koronie S0-01 (3 szt.), wieszaki/wymiany przy płatwi S i w styku kalenic; dodać płatwie werandy do modelu. | §5 poz. PW, PKW |
| 7 | **B** | Krokwie koszowe — brak wymiaru i podpory pośredniej | Kosz (rzut 4,84 m) opiera się na murłacie S0-01 nad oknem O0-01, na płatwi S i w styku kalenic. Przy 2×8×20: η = 7%. | Zwymiarować krokwie koszowe (min. 2×8×20 łączone gwoździami/śrubami), dodać do modelu. | §5 poz. KR-K |
| 8 | **B** | Korony ścian i murłaty werandy przy krokwiach 8×20 | Po zmianie krokwi z 8×18 (model) na 8×20 (koncepcja) korony ścian okapowych (+2,375) i wierzch B2/B3 (+2,28) kolidują ze spodem krokwi o ok. 1–2 cm. | Przy aktualizacji modelu obniżyć korony ścian okapowych i słupy werandy o 2 cm (okap +2,51 bez zmian) albo przyjąć wcięcie krokwi na murłacie (zaciosy ≤ h/4). | §2 |
| 9 | **B** | Usztywnienie (tarcze) ścian szkieletowych | Zapotrzebowanie na nośność tarczową: 2,0 kN/m (szczyty + ściana C, wiatr na ścianę podłużną) i 1,3 kN/m (ściany podłużne). Poszycie z płyty DWD 16 mm (miękka płyta pilśniowa) ma nośność tarczową zależną od ETA producenta i łączników — w koncepcji brak zastrzałów. | Potwierdzić nośność tarczową DWD wg ETA (rozstaw zszywek/gwoździ) albo dodać poszycie OSB/3 15 mm od wewnątrz lub zastrzały w ścianach szczytowych; kotwy podwaliny do płyty. | §5.6 |
| 10 | **C** | Płatew kalenicowa 12×20 — mały zapas | η = 76% (ugięcie w_fin); wynik zależy od sił w styku kalenic (płatew werandy, kosze) przyjętych w uproszczeniu. | Sprawdzić w projekcie konstrukcji po ustaleniu węzła styku kalenic. | §5 poz. PK |
| 11 | **C** | Ciężar pokrycia w modelu | Materiał DACHOWKA: 19 kN/m³ × 3 cm = 0,57 kN/m², a karpiówka w koronkę waży 0,90–0,95 kN/m² połaci. | W modelu przyjąć ciężar 0,95 kN/m² (np. ciezar: 31,7 kN/m³ dla d = 3 cm) — wpływa na zestawienia. | §5.1 |
| 12 | **C** | Murłaty werandy B2/B3 za krótkie (okap szczytu) | B2/B3 kończą się 7 cm przed osią słupów (y = −2,37), a okap szczytu werandy sięga y = −2,83 — krokwie szczytowe bez oparcia. | Wysunąć B2/B3 (i płatwie werandy) do y = −2,79 jak na więźbie. | §2 |
| 13 | **C** | Wieszaki B2/B3 przy ścianie S0-01 | Murłaty werandy dochodzą do lica ściany 10 cm poniżej jej korony — oparcie wyłącznie na łączniku. | Wieszak stalowy (np. BMF/Simpson) do słupka ściany lub słupek pod belką w ścianie; reakcja G 1,1 kN + S 0,4 kN. | §5 poz. B2 |
| 14 | **C** | Pomost werandy — niespójne grubości | Opis nawierzchni (deska 2,5 + kontrlegar 5 + legar 10 = 17,5 cm) ≠ model (15 cm) ≠ przekrój koncepcji (konstrukcja −0,02…−0,17, bloki do −0,30). | Ustalić układ warstw pomostu razem z korektą bloków (przemarzanie). | §2 |
| 15 | **C** | Brak danych geotechnicznych | Nośność bloków policzona dla przykładowego gruntu (piasek średni, φ' = 33°) — brak opinii geotechnicznej. | Opinia geotechniczna (kat. I) przed projektem budowlanym; sprawdzić poziom wody gruntowej. | §4 |

## 2. Spójność geometryczna modelu (kontrole automatyczne)

| Grupa | Element | Kontrola | Wartość w modelu | Wymaganie | Stan | Uwagi |
|---|---|---|---|---|---|---|
| Słupy | `SL1` | Oparcie na bloku FB1a | spód słupa −0,20, wierzch bloku −0,20 | równe | OK |  |
| Słupy | `SL2` | Oparcie na bloku FB2a | spód słupa −0,20, wierzch bloku −0,20 | równe | OK |  |
| Słupy | `SL3` | Oparcie na bloku FB3a | spód słupa −0,20, wierzch bloku −0,20 | równe | OK |  |
| Słupy | `SL4` | Oparcie na bloku FB4a | spód słupa −0,20, wierzch bloku −0,20 | równe | OK |  |
| Słupy | `SL5` | Oparcie na bloku FB5a | spód słupa −0,20, wierzch bloku −0,20 | równe | OK |  |
| Słupy | `SL6` | Element ustroju? | STAL_KOMIN, z 2,45…3,95 | — | INFO | Komin systemowy zapisany jako „słup” — nie jest elementem ustroju nośnego; przejście przez połać N wymaga wymianu i odstępu od drewna wg DTR komina. |
| Słupy | `SL1` | Element podpierany | B1, B2 | belka/płatew wg więźby | OK |  |
| Słupy | `SL2` | Element podpierany | B1 | belka/płatew wg więźby | uwaga | Wg więźby słup podpiera też płatew werandy (oś B) — w modelu brak płatwi. |
| Słupy | `SL3` | Element podpierany | B1 | belka/płatew wg więźby | uwaga | Wg więźby słup podpiera płatew kalenicową werandy — w modelu brak płatwi. |
| Słupy | `SL4` | Element podpierany | B1 | belka/płatew wg więźby | uwaga | Wg więźby słup podpiera też płatew werandy (oś C) — w modelu brak płatwi. |
| Słupy | `SL5` | Element podpierany | B1, B3 | belka/płatew wg więźby | OK |  |
| Belki | `B1` | Podparcie (początek) | słup SL1 (wysięg 0,07 m) | słup/ściana | OK |  |
| Belki | `B1` | Podparcie (koniec) | słup SL5 (wysięg 0,07 m) | słup/ściana | OK |  |
| Belki | `B2` | Podparcie (początek) | słup SL1 (wysięg 0,07 m) | słup/ściana | OK |  |
| Belki | `B2` | Podparcie (koniec) | lico ściany S0-01 (wierzch belki 2,280 < korona 2,375) | oparcie na koronie lub łącznik | uwaga | Belka dochodzi do lica ściany poniżej jej korony — oparcie tylko przez wieszak/łącznik stalowy do słupka ściany (lub słupek w ścianie pod belką); do zaprojektowania. |
| Belki | `B3` | Podparcie (początek) | słup SL5 (wysięg 0,07 m) | słup/ściana | OK |  |
| Belki | `B3` | Podparcie (koniec) | lico ściany S0-01 (wierzch belki 2,280 < korona 2,375) | oparcie na koronie lub łącznik | uwaga | Belka dochodzi do lica ściany poniżej jej korony — oparcie tylko przez wieszak/łącznik stalowy do słupka ściany (lub słupek w ścianie pod belką); do zaprojektowania. |
| Belki | `B2` | Zasięg murłaty pod okapem szczytu werandy | koniec y = −2,37; okap y = −2,83 | do krawędzi okapu (więźba) | uwaga | Krokwie skrajne (szczytowe) werandy nie mają oparcia — murłaty i płatwie werandy wysunąć o 0,46 m przed słupy (jak na rysunku więźby). |
| Belki | `B3` | Zasięg murłaty pod okapem szczytu werandy | koniec y = −2,37; okap y = −2,83 | do krawędzi okapu (więźba) | uwaga | Krokwie skrajne (szczytowe) werandy nie mają oparcia — murłaty i płatwie werandy wysunąć o 0,46 m przed słupy (jak na rysunku więźby). |
| Fundamenty | `S0-01` | Ściana nośna nad żebrem płyty | F1 0,25×0,80 m, mimośród osi 0,4 cm | żebro pod całą długością | OK |  |
| Fundamenty | `S0-02` | Ściana nośna nad żebrem płyty | F2 0,25×0,80 m, mimośród osi 0,4 cm | żebro pod całą długością | OK |  |
| Fundamenty | `S0-03` | Ściana nośna nad żebrem płyty | F3 0,25×0,80 m, mimośród osi 0,4 cm | żebro pod całą długością | OK |  |
| Fundamenty | `S0-04` | Ściana nośna nad żebrem płyty | F4 0,25×0,80 m, mimośród osi 0,4 cm | żebro pod całą długością | OK |  |
| Fundamenty | `S0-05` | Ściana nośna nad żebrem płyty | F5 0,24×0,80 m, mimośród osi 0,0 cm | żebro pod całą długością | OK |  |
| Ściany | `S0-05` | Ściana w osi C jako podpora płatwi (słupki wg fundamentów koncepcji) | SD1: 6 cm, stelaż 36 mm | słupki ≥ 14×14 cm w ścianie | **BŁĄD** | Żebro F5 i dwa słupki na rzucie fundamentów wskazują ścianę nośną, a ściana w modelu (i na rzucie koncepcji) ma 6 cm — słupek 14×14 się nie mieści. Ścianę C pogrubić do ≥ 16–17 cm lub słupki zostawić widoczne (do decyzji architektonicznej). |
| Ściany | `S0-07` | Ściana pod płatwią N (oś 6) — słupek w przekroju koncepcji | SD1: 6 cm, brak żebra pod ścianą | słupek ≥ 14×14 | uwaga | Płatew pośrednia N leży nad ścianą S0-07 (y = 4,19); słupek pod płatwią wymaga grubszej ściany; obciążenie punktowe ok. 10–15 kN przekazane na płytę 20 cm (bez żebra) — do sprawdzenia na przebicie. |
| Dach/ściany | `S0-01` | Korona ściany okapowej pod krokwiami | korona 2,375; spód krokwi 8×18: 2,381; 8×20: 2,360 | korona ≤ spód krokwi (murłata) | OK | Po zmianie krokwi na 8×20 (koncepcja) korona ściany koliduje z krokwią o 15 mm — obniżyć koronę/murłatę albo podnieść okap (rzędna +2,51). |
| Dach/ściany | `S0-03` | Korona ściany okapowej pod krokwiami | korona 2,375; spód krokwi 8×18: 2,381; 8×20: 2,360 | korona ≤ spód krokwi (murłata) | OK | Po zmianie krokwi na 8×20 (koncepcja) korona ściany koliduje z krokwią o 15 mm — obniżyć koronę/murłatę albo podnieść okap (rzędna +2,51). |
| Dach/ściany | `S0-02` | Profil korony szczytu ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/ściany | `S0-04` | Profil korony szczytu ↔ spód połaci (z wykończeniem) | maks. przekroczenie 0 mm | ≤ 0 | OK |  |
| Dach/weranda | `B2` | Wierzch murłaty werandy ↔ spód krokwi | wierzch 2,280; spód krokwi 8×18: 2,287; 8×20: 2,266 | wierzch ≤ spód krokwi | OK | Przy krokwiach 8×20 kolizja 14 mm — obniżyć słupy/belki werandy o tyle (lub wcięcie krokwi na murłacie). |
| Dach/weranda | `B3` | Wierzch murłaty werandy ↔ spód krokwi | wierzch 2,280; spód krokwi 8×18: 2,287; 8×20: 2,266 | wierzch ≤ spód krokwi | OK | Przy krokwiach 8×20 kolizja 14 mm — obniżyć słupy/belki werandy o tyle (lub wcięcie krokwi na murłacie). |
| Dach/sufit | `ST1` | Krawędź sufitu płaskiego ↔ skos (spód wykończenia) | spód sufitu 2,700; skos przy krawędzi 2,699 | styk | OK |  |
| Dach/sufit | `ST1` | Szerokość sufitu płaskiego ↔ płatwie pośrednie (koncepcja) | model y 1,13…4,86 (3,73 m) | koncepcja: między płatwiami y 1,81…4,19 (spód płatwi +2,70) | uwaga | W koncepcji sufit płaski mocowany do dolnej krawędzi płatwi pośrednich; w modelu sufit na jętkach jest szerszy o ok. 0,7 m z każdej strony — przy płatwiach 12×20 będą one widoczne pod skosem (+2,72…+2,92). |
| Dach | `DS1` | Kalenica główna = kalenica werandy (kosze schodzą do punktu) | 3,538 / 3,538 | równe | OK |  |
| Komin | `SL6` | Wylot komina względem kalenicy (dach > 12°) | wylot 3,95, odl. od kalenicy 1,57 m | ≥ 3,20 | OK | Odległość od kalenicy tylko o 7,5 cm większa niż 1,5 m — przy przesunięciu komina bliżej kalenicy wymóg rośnie do +3,84. |
| Weranda | `T1` | Spód pomostu ↔ wierzch bloków | pomost −0,02…−0,17; bloki −0,20 | legary 10×10 + papa na blokach | uwaga | Opis nawierzchni (2,5 + 5 + 10 = 17,5 cm) nie zgadza się z grubością pomostu w modelu (15 cm) ani z przekrojem koncepcji (spód konstrukcji −0,17, bloki do −0,30). |

Walidacja schematu modelu (`lamela.model`): Walidacja: brak uwag.

## 3. Zgodność modelu z koncepcją (ustrój nośny)

| # | Element | Koncepcja (skany) | Model | Stan |
|---|---|---|---|---|
| K1 | Ustrój dachu głównego | płatwiowo-kleszczowy: płatew kalenicowa 12×20 + 2 płatwie pośrednie 12×20 (osie 4, 6 — ±1,19 m od kalenicy), kleszcze/jętki, murłaty; słupki na ścianie C (rzut fundamentów) | krokwie + jętki („sufit płaski na jętkach”), płatwie i słupki nie modelowane | **BŁĄD** |
| K2 | Krokwie | 8×20 cm co 0,89 m (81 + 8) | warstwa KROKWIE 18 cm (opis: 8×18 co 0,89) | uwaga |
| K3 | Krokwie werandy | 8×20 co 0,95 m (87 + 8), oparte na murłatach i płatwiach werandy | warstwa KROKWIE_ODK 18 cm, rozstaw nieokreślony | uwaga |
| K4 | Weranda — płatwie | płatwie na słupach osi B i C oraz płatew kalenicowa na słupie środkowym (więźba) | tylko B1 (czołowa), B2/B3 (murłaty) — brak płatwi werandy | **BŁĄD** |
| K5 | Weranda — murłaty | do krawędzi okapu szczytu (więźba) | B2/B3 kończą się 7 cm przed osią słupów (y = −2,37), okap y = −2,83 | uwaga |
| K6 | Ściana C | rzut: 6 cm; fundamenty: żebro 24 cm + 2 słupki (C×4, C×5) | SD1 6 cm (stelaż 36 mm) + żebro F5 24×80 | **BŁĄD** |
| K7 | Słupek pod płatwią N | w przekroju — słupek od płatwi do podłogi (oś 6, ściana S0-07) | brak | uwaga |
| K8 | Płyta fundamentowa | ŻB 20 cm C25/30, Ø10 co 15 górą i dołem; żebra 25 cm (obwód), 24 cm (oś C), spód −1,16 | ZB_C25 20 cm; F1–F4 25×80, F5 24×80, spód −1,16 | OK |
| K9 | Bloki werandy | 24×24×80 C25/30, spód −1,10 (przekrój) | 24×24×80, spód −1,00 / wierzch −0,20 | uwaga |
| K10 | Okap / kalenica / kąt | +2,51 / +3,53 / 16° | +2,51 / +3,54 / 16° | OK |
| K11 | Dach werandy | 16° (szkic), kosze do kalenicy głównej (więźba) | 17,55° — kalenice równe (uwaga w meta modelu) | uwaga |
| K12 | Słupy werandy | 14×14, rozstaw 162 / 109 / 109 / 162 (w świetle), zastrzały | 14×14, osie 1,82 / 1,22 / 1,22 / 1,82; zastrzały tylko w wizualizacji | OK |
| K13 | Sufit | płaski +2,70 na dolnej krawędzi płatwi pośrednich | ST1 +2,70, szerokość 3,73 m (na jętkach) | uwaga |
| K14 | Komin | wylot +3,95 | SL6 do +3,95 | OK |

## 4. Fundamenty — głębokość posadowienia i bloki werandy

Strefa przemarzania I (Lubrza, pow. świebodziński): h_z = 0,80 m (PN-81/B-03020). Teren z mapy DXF (dzialka.yaml), po zewnętrznej stronie fundamentu.

| Element | Teren | Spód | D | Wymaganie | Stan | Uwagi |
|---|---|---|---|---|---|---|
| `F1` | −0,35 | −1,16 | 0,81 | ≥ 0,80 m | OK | Zapas tylko 1 cm — przy niwelacji terenu nie obniżać go przy budynku. |
| `F2` | −0,35 | −1,16 | 0,81 | ≥ 0,80 m | OK | Zapas tylko 1 cm — przy niwelacji terenu nie obniżać go przy budynku. |
| `F3` | −0,35 | −1,16 | 0,81 | ≥ 0,80 m | OK | Zapas tylko 1 cm — przy niwelacji terenu nie obniżać go przy budynku. |
| `F4` | −0,30 | −1,16 | 0,86 | ≥ 0,80 m | OK |  |
| `F5` | −0,35 | −1,16 | 0,81 | w obrysie ogrzewanym | OK |  |
| `FB1a` | −0,26 | −1,00 | 0,74 | ≥ 0,80 m | **BŁĄD** |  |
| `FB1b` | −0,33 | −1,00 | 0,67 | ≥ 0,80 m | **BŁĄD** |  |
| `FB2a` | −0,35 | −1,00 | 0,65 | ≥ 0,80 m | **BŁĄD** |  |
| `FB2b` | −0,35 | −1,00 | 0,65 | ≥ 0,80 m | **BŁĄD** |  |
| `FB3a` | −0,35 | −1,00 | 0,65 | ≥ 0,80 m | **BŁĄD** |  |
| `FB3b` | −0,35 | −1,00 | 0,65 | ≥ 0,80 m | **BŁĄD** |  |
| `FB4a` | −0,35 | −1,00 | 0,65 | ≥ 0,80 m | **BŁĄD** |  |
| `FB4b` | −0,35 | −1,00 | 0,65 | ≥ 0,80 m | **BŁĄD** |  |
| `FB5a` | −0,35 | −1,00 | 0,65 | ≥ 0,80 m | **BŁĄD** |  |
| `FB5b` | −0,35 | −1,00 | 0,65 | ≥ 0,80 m | **BŁĄD** |  |

**Bloki 24×24×80 pod słupami werandy:** nośność podłoża wg PN-EN 1997-1 zał. D (DA2*, γ_R;v = 1,4) dla przykładowego gruntu: piasek średni, φ' = 33°, γ = 18,5 kN/m³ [ZAŁ — brak badań]. Odrywanie: wiatr od spodu na dach werandy c_f = −0,9 [ZAŁ], q_p = 0,544 kN/m².

| Słup | Blok | D [m] | V_d [kN] | σ [kPa] | R_d [kN] | η | 0,9·G − 1,5·W↑ [kN] |
|---|---|---|---|---|---|---|---|
| SL1 | FB1a | 0,74 | 5,5 | 96 | 24,7 | 22% | 1,8 (docisk) |
| SL2 | FB2a | 0,65 | 9,1 | 158 | 22,0 | 41% | 2,5 (docisk) |
| SL3 | FB3a | 0,65 | 4,2 | 74 | 22,0 | 19% | 1,6 (docisk) |
| SL4 | FB4a | 0,65 | 9,1 | 158 | 22,0 | 41% | 2,5 (docisk) |
| SL5 | FB5a | 0,65 | 5,5 | 96 | 22,0 | 25% | 1,8 (docisk) |

Słupy werandy kotwić do bloków stalowymi kotwami (np. podstawa słupa na trzpieniu) — przekładka z papy nie przenosi sił poziomych.

## 5. Orientacyjne sprawdzenie nośności ustroju z koncepcji

### 5.1 Obciążenia

| Pozycja | Wartość |
|---|---|
| Śnieg: strefa 1, A ≈ 82 m n.p.m. | s_k = 0,70 kN/m²; μ₁ = 0,8 → s = 0,560 kN/m²; kosz μ₂ = 1,247 → 0,873 kN/m² (PN-EN 1991-1-3 + NA) |
| Wiatr: strefa 1, v_b,0 = 22 m/s, kat. terenu II [ZAŁ] | q_b = 0,3025, q_p(3,6 m) = 0,544 kN/m² |
| Dach główny: Dachówka ceramiczna karpiówka (koronkowa) [ZAŁ: 0,95 kN/m²; model: 19·0,03 = 0,57] | 0,950 kN/m² |
| Dach główny: Łaty 40×50 co ok. 0,15 + kontrłaty 25×50 co 0,89 | 0,062 kN/m² |
| Dach główny: Membrana wysokoparoprzepuszczalna | 0,005 kN/m² |
| Dach główny: Krokwie 8×20 C24 co 0,89 m | 0,076 kN/m² |
| Dach główny: Wełna mineralna 20 cm (ρ ≈ 35 kg/m³) | 0,070 kN/m² |
| Dach główny: Folia paroizolacyjna | 0,005 kN/m² |
| Dach główny: Ruszt 25×50 co 0,40 | 0,013 kN/m² |
| Dach główny: Boazeria 15 mm | 0,068 kN/m² |
| **Dach główny razem** | **1,248 kN/m² połaci = 1,298 kN/m² rzutu** |
| Weranda/okapy: Dachówka ceramiczna karpiówka (koronkowa) [ZAŁ] | 0,950 kN/m² |
| Weranda/okapy: Łaty + kontrłaty | 0,062 kN/m² |
| Weranda/okapy: Membrana | 0,005 kN/m² |
| Weranda/okapy: Deskowanie pełne 25 mm (widoczne od spodu) | 0,125 kN/m² |
| Weranda/okapy: Krokwie 8×20 C24 co 0,95 m (odkryte) | 0,071 kN/m² |
| **Weranda razem** | **1,212 kN/m² połaci = 1,271 kN/m² rzutu** |
| Sufit płaski między płatwiami (boazeria, ruszt, kleszcze) [ZAŁ] | 0,12 kN/m² |
| Krokwie dachu głównego → murłata / płatew pośrednia / płatew kalenicowa (jedna strona) | G: 1,87 / 2,30 / 0,48; S: 0,81 / 0,99 / 0,21 kN/m |
| Krokwie werandy → murłata B2 / płatew werandy / płatew kalenicowa werandy (jedna strona) | G: 1,22 / 2,47 / 0,45; S: 0,54 / 1,09 / 0,20 kN/m |

Kombinacje PN-EN 1990 + NA: 6.10a (1,35G + 1,5·0,5S), 6.10b (0,85·1,35G + 1,5S); k_mod = 0,6 (G) / 0,8 (G+S, śnieg zachowawczo średniotrwały) [ZAŁ], γ_M = 1,3 (C24) / 1,25 (GL); k_def = 0,8 (kl. użytk. 2), ψ₂,S = 0. Ugięcia graniczne w_net,fin: krokwie i płatwie l/200, nadproża i belki pod szczytem l/300, wsporniki l/150 [ZAŁ wg NA]. Analiza: belki ciągłe MES; krokwie w układzie połaci (q⊥ = q·cos²α); reakcje przekazywane łańcuchem krokwie → płatwie → słupki → fundamenty.

### 5.2 Ustrój przyjęty do sprawdzenia (z koncepcji)

- Dach główny: krokwie 8×20 C24 co 0,89 m na murłatach (ściany S0-01, S0-03), płatwiach pośrednich (y = 1,81 i 4,19) i płatwi kalenicowej (y = 3,00); płatwie 12×20 C24 oparte na słupkach w ścianach szczytowych (x = 0 i 8,74) i w ścianie C (x = 5,59); płatew N dodatkowo na ścianie S0-07/S0-08 (x = 3,15).
- Weranda: krokwie 8×20 co 0,95 m na murłatach B2/B3, płatwiach na słupach SL2/SL4 i płatwi kalenicowej na SL3; płatwie werandy przez ścianę S0-01 (stolce) do płatwi pośredniej S / kalenicy głównej [ZAŁ]; kosze z krokwi 2×8×20 [ZAŁ].
- Elementów z dopiskiem [ZAŁ] koncepcja nie wymiaruje — przyjęte wartości są minimalnymi, przy których układ się zamyka.

### 5.3 Zestawienie wyników

| Poz. | Element | Przekrój | Klasa | η_max | Stan |
|---|---|---|---|---|---|
| `KR-1` | Krokiew dachu głównego (koncepcja 8×20) | 8×20 cm co 0,89 m | C24 | 11% | spełnione |
| `KR-1a` | Krokiew 8×18 (model) w ustroju z koncepcji | 8×18 cm co 0,89 m | C24 | 12% | spełnione |
| `KR-2` | Krokiew werandy 8×20 | 8×20 cm co 0,95 m | C24 | 13% | spełnione |
| `KR-K` | Krokiew koszowa (kosz W; E symetrycznie) | 16×20 cm [ZAŁ: 2×8×20] | C24 | 7% | spełnione |
| `B2` | B2/B3 Murłata werandy (wysunięta do okapu szczytu) | 14×20 cm (model) | C24 | 9% | spełnione |
| `PW` | Płatew werandy (osie B i C, na słupach SL2/SL4) | 12×20 cm [ZAŁ: jak płatwie główne] | C24 | 22% | spełnione |
| `PKW` | Płatew kalenicowa werandy (x = 4,37) | 12×20 cm [ZAŁ] | C24 | 14% | spełnione |
| `B1` | Belka czołowa werandy (pod szczytem SZ-WER) | 14×20 cm (model) | C24 | 1% | spełnione |
| `PS` | Płatew pośrednia S (oś 4) | 12×20 cm (koncepcja) | C24 | 128% | **niespełnione** |
| `PK` | Płatew kalenicowa (oś 5) | 12×20 cm (koncepcja) | C24 | 76% | spełnione |
| `PN` | Płatew pośrednia N (oś 6) | 12×20 cm (koncepcja) | C24 | 30% | spełnione |
| `SZ-A/PS` | Słupek w szczycie A pod płatwią S | 14×14 cm [ZAŁ] | C24 | 23% | spełnione |
| `SZ-A/PK` | Słupek w szczycie A pod płatwią kalenicową | 14×14 cm [ZAŁ] | C24 | 11% | spełnione |
| `SZ-A/PN` | Słupek w szczycie A pod płatwią N | 14×14 cm [ZAŁ] | C24 | 16% | spełnione |
| `C/PS` | Słupek w ścianie C pod płatwią S (oś C×4) | 14×14 cm [ZAŁ] | C24 | 38% | spełnione |
| `C/PK` | Słupek w ścianie C pod płatwią kalenicową (oś C×5) | 14×14 cm [ZAŁ] | C24 | 24% | spełnione |
| `C/PN` | Słupek w ścianie C pod płatwią N (oś C×6) | 14×14 cm [ZAŁ] | C24 | 25% | spełnione |
| `B/PN` | Słupek w ścianie S0-07/S0-08 pod płatwią N (oś B×6) | 14×14 cm [ZAŁ] | C24 | 25% | spełnione |
| `SZ-D/PS` | Słupek w szczycie D pod płatwią S | 14×14 cm [ZAŁ] | C24 | 12% | spełnione |
| `SZ-D/PK` | Słupek w szczycie D pod płatwią kalenicową | 14×14 cm [ZAŁ] | C24 | 5% | spełnione |
| `SL1` | Słup werandy SL1 | 14×14 cm (model) | C24 | 7% | spełnione |
| `SL2` | Słup werandy SL2 | 14×14 cm (model) | C24 | 13% | spełnione |
| `SL3` | Słup werandy SL3 | 14×14 cm (model) | C24 | 5% | spełnione |
| `SL4` | Słup werandy SL4 | 14×14 cm (model) | C24 | 13% | spełnione |
| `SL5` | Słup werandy SL5 | 14×14 cm (model) | C24 | 7% | spełnione |
| `N-O0-03` | Nadproże O0-03 w ścianie S0-02 — siła skupiona: płatew pośrednia S (stolec) | 14×20 cm [ZAŁ] | C24 | 15% | spełnione |
| `N-O0-04` | Nadproże O0-04 w ścianie S0-02 — siła skupiona: płatew pośrednia N (stolec) | 14×20 cm [ZAŁ] | C24 | 20% | spełnione |
| `N-O0-07` | Nadproże O0-07 w ścianie S0-04 — siła skupiona: płatew pośrednia S (stolec) | 14×20 cm [ZAŁ] | C24 | 31% | spełnione |
| `N-O0-02` | Nadproże O0-02 w ścianie S0-01 — siła skupiona: płatew kalenicowa werandy (stolec) | 14×20 cm [ZAŁ] | C24 | 13% | spełnione |
| `N-O0-01` | Nadproże O0-01 w ścianie S0-01 — siła skupiona: krokiew koszowa W | 14×20 cm [ZAŁ] | C24 | 11% | spełnione |
| `N-O0-06` | Nadproże O0-06 w ścianie okapowej S0-03 — krokwie przez murłatę | 14×20 cm [ZAŁ] | C24 | 8% | spełnione |
| `N-O0-05` | Nadproże O0-05 w ścianie okapowej S0-03 — krokwie przez murłatę | 14×20 cm [ZAŁ] | C24 | 5% | spełnione |
| `SC-OK` | Słupek ściany okapowej (S0-03) — krokwie + wiatr | 14×14 co 1,08 m [ZAŁ] | C24 | 11% | spełnione |

### 5.4 Warianty naprawcze płatwi głównych

| Płatew | Wariant | Klasa | Przekrój | η_max | Miarodajne |
|---|---|---|---|---|---|
| PS | dodatkowy słupek w osi B (x = 3,15) | C24 | 12×20 | 30% | Zginanie σ_m,d |
| PS | bez słupka, GL24h 14×28 | GL24h | 14×28 | 39% | Ugięcie w_fin |
| PS | bez słupka, GL24h 16×32 | GL24h | 16×32 | 25% | Zginanie σ_m,d |
| PK | dodatkowy słupek w osi B (x = 3,15) | C24 | 12×20 | 16% | Zginanie σ_m,d |
| PK | bez słupka, GL24h 14×28 | GL24h | 14×28 | 24% | Zginanie σ_m,d |
| PK | bez słupka, GL24h 16×32 | GL24h | 16×32 | 17% | Zginanie σ_m,d |

### 5.5 Szczegóły pozycji

**`KR-1` — Krokiew dachu głównego (koncepcja 8×20)** · 8×20 cm co 0,89 m, C24 · belka ciągła: 0,59 | 2,40 | 3,58 (rzut od okapu), α = 16,0°

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,77 MPa | 11,08 MPa | 7% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,20 MPa | 1,85 MPa | 11% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 4,1 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 0,2 mm | 9,0 mm | 3% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x/y = 0,00: 1,67; 0,72; x/y = 1,81: 2,04; 0,88; x/y = 3,00: 0,43; 0,19

**`KR-1a` — Krokiew 8×18 (model) w ustroju z koncepcji** · 8×18 cm co 0,89 m, C24 · belka ciągła: 0,59 | 2,40 | 3,58 (rzut od okapu), α = 16,0°

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,95 MPa | 11,08 MPa | 9% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,22 MPa | 1,85 MPa | 12% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 4,1 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 0,3 mm | 9,0 mm | 4% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x/y = 0,00: 1,67; 0,72; x/y = 1,81: 2,04; 0,88; x/y = 3,00: 0,43; 0,19

**`KR-2` — Krokiew werandy 8×20** · 8×20 cm co 0,95 m, C24 · belka ciągła: 0,21 | 2,03 | 3,25 (rzut od okapu), α = 17,6°

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,29 MPa | 14,77 MPa | 9% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,31 MPa | 2,46 MPa | 13% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 1,5 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 0,4 mm | 9,1 mm | 4% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x/y = 1,33: 1,16; 0,51; x/y = 3,15: 2,34; 1,03; x/y = 4,37: 0,42; 0,19

**`KR-K` — Krokiew koszowa (kosz W; E symetrycznie)** · 16×20 cm [ZAŁ: 2×8×20], C24 · rzut 4,84 m, α = 12,0°; podpory: murłata ściany S0-01 (s = 0,80), płatew pośrednia S (s = 3,23), styk kalenic (s = 4,84); obciążenie od krokwi kulawek obu połaci, śnieg μ₂ = 1,25

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,73 MPa | 14,77 MPa | 5% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,18 MPa | 2,46 MPa | 7% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 5,4 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 0,4 mm | 12,2 mm | 3% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: murłata S0-01 (x = 1,65): 1,88; 1,10; płatew S (x = 3,29): 1,82; 1,01; styk kalenic (x = 4,37): 0,14; 0,05

*Wymiar krokwi koszowej nie wynika z koncepcji — przyjęto 2×8×20 [ZAŁ]. Obciążenie od krokwi kulawek jako połowa ich rozpiętości do najbliższej podpory [UPR].*

**`B2` — B2/B3 Murłata werandy (wysunięta do okapu szczytu)** · 14×20 cm (model), C24 · wspornik 0,53 m | przęsło 2,17 m (słup SL1 → wieszak przy ścianie S0-01)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,98 MPa | 11,08 MPa | 9% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,16 MPa | 1,85 MPa | 9% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 3,5 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 0,7 mm | 10,8 mm | 6% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: słup SL1: 2,23; 0,90; wieszak przy S0-01: 1,10; 0,43

**`PW` — Płatew werandy (osie B i C, na słupach SL2/SL4)** · 12×20 cm [ZAŁ: jak płatwie główne], C24 · wspornik 0,53 | SL2 → stolec na S0-01: 2,30 | → płatew pośrednia S: 1,81 m [ZAŁ: oparcie na wieszaku]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,93 MPa | 11,08 MPa | 17% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,41 MPa | 1,85 MPa | 22% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 3,5 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 1,1 mm | 11,5 mm | 10% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: słup SL2 (SL4): 3,97; 1,68; stolec na S0-01: 5,56; 2,34; płatew pośrednia S: 0,51; 0,20

*Koncepcja nie pokazuje, gdzie kończą się płatwie werandy za ścianą S0-01 — przyjęto oparcie na płatwi pośredniej S (wymian/wieszak). Różnica poziomów: wierzch płatwi werandy ok. +2,84, spód płatwi pośredniej S ok. +2,72 — wymaga rozwiązania węzła (np. płatew werandy pod płatwią S).*

**`PKW` — Płatew kalenicowa werandy (x = 4,37)** · 12×20 cm [ZAŁ], C24 · wspornik 0,53 | SL3 → stolec na S0-01 (nad drzwiami O0-02): 2,30 | → styk z płatwią kalenicową główną: 3,00 m

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,54 MPa | 11,08 MPa | 14% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,23 MPa | 1,85 MPa | 13% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 3,5 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 1,5 mm | 15,0 mm | 10% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: słup SL3: 1,33; 0,53; stolec nad drzwiami O0-02: 3,31; 1,31; płatew kalenicowa główna (x = 4,37): 0,98; 0,38

**`B1` — Belka czołowa werandy (pod szczytem SZ-WER)** · 14×20 cm (model), C24 · belka ciągła na SL1…SL5 (przęsła 1,82 | 1,22 | 1,22 | 1,82 m); ciężar szczytu 0,30 kN/m² [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 0,10 MPa | 11,08 MPa | 1% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,03 MPa | 1,85 MPa | 1% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,0 mm | 6,1 mm | 0% | (7.2), NA [ZAŁ] |

**`PS` — Płatew pośrednia S (oś 4)** · 12×20 cm (koncepcja), C24 · podpory: szczyt A (x = 0) | słupek w ścianie C (x = 5,59) | szczyt D (x = 8,74); przęsła 5,59 / 3,15 m; siły skupione: kosze (x = 3,29, 5,45), płatwie werandy (x = 3,15, 5,59)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 9,32 MPa | 11,08 MPa | 84% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 1,08 MPa | 2,46 MPa | 44% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 3,9 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 35,9 mm | 28,0 mm | **128%** | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x = 0,00: 6,76; 2,78; x = 5,59: 11,55; 4,95; x = 8,74: 3,53; 1,40

**`PK` — Płatew kalenicowa (oś 5)** · 12×20 cm (koncepcja), C24 · podpory jak PS; siła skupiona w styku kalenic x = 4,37: płatew werandy + 2 kosze (G 1,3 kN, S 0,5 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 6,11 MPa | 11,08 MPa | 55% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,56 MPa | 1,85 MPa | 30% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 3,9 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 21,3 mm | 28,0 mm | 76% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x = 0,00: 3,24; 1,26; x = 5,59: 7,21; 2,79; x = 8,74: 1,23; 0,48

**`PN` — Płatew pośrednia N (oś 6)** · 12×20 cm (koncepcja), C24 · podpory: szczyt A | słupek w ścianie S0-07/S0-08 (x = 3,15) | ściana C | szczyt D; przęsła 3,15 / 2,44 / 3,15 m

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 3,34 MPa | 11,08 MPa | 30% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,55 MPa | 1,85 MPa | 30% | (6.13), k_cr = 0,67 |
| Ugięcie wspornika w_fin ≤ l/150 | 0,0 mm | 3,9 mm | 0% | (7.2), NA [ZAŁ] |
| Ugięcie w_fin ≤ l/200 | 4,2 mm | 15,8 mm | 27% | (7.2), NA [ZAŁ] |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: x = 0,00: 4,81; 1,95; x = 3,15: 7,40; 2,97; x = 5,59: 7,40; 2,97; x = 8,74: 4,81; 1,95

**`SZ-A/PS` — Słupek w szczycie A pod płatwią S** · 14×14 cm [ZAŁ], C24 · przegubowy, L = 2,71 m (od płyty do spodu płatwi)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,08  | 1,00  | 8% | (6.23)/(6.24) |
| Docisk płatwi do słupka σ_c,90,d ≤ k_c,90·f_c,90,d | 0,39 MPa | 1,73 MPa | 23% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na fundament: 6,98; 2,78

*L_cr = 2,71 m, λ = 67, λ_rel = 1,14, k_c = 0,587; N_Ed = 9,4 kN*

**`SZ-A/PK` — Słupek w szczycie A pod płatwią kalenicową** · 14×14 cm [ZAŁ], C24 · przegubowy, L = 3,06 m (od płyty do spodu płatwi)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,05  | 1,00  | 5% | (6.23)/(6.24) |
| Docisk płatwi do słupka σ_c,90,d ≤ k_c,90·f_c,90,d | 0,20 MPa | 1,73 MPa | 11% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na fundament: 3,49; 1,26

*L_cr = 3,06 m, λ = 76, λ_rel = 1,28, k_c = 0,492; N_Ed = 4,7 kN*

**`SZ-A/PN` — Słupek w szczycie A pod płatwią N** · 14×14 cm [ZAŁ], C24 · przegubowy, L = 2,71 m (od płyty do spodu płatwi)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,06  | 1,00  | 6% | (6.23)/(6.24) |
| Docisk płatwi do słupka σ_c,90,d ≤ k_c,90·f_c,90,d | 0,28 MPa | 1,73 MPa | 16% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na fundament: 5,03; 1,95

*L_cr = 2,71 m, λ = 67, λ_rel = 1,14, k_c = 0,587; N_Ed = 6,8 kN*

**`C/PS` — Słupek w ścianie C pod płatwią S (oś C×4)** · 14×14 cm [ZAŁ], C24 · przegubowy, L = 2,71 m (od płyty do spodu płatwi)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,14  | 1,00  | 14% | (6.23)/(6.24) |
| Docisk płatwi do słupka σ_c,90,d ≤ k_c,90·f_c,90,d | 0,66 MPa | 1,73 MPa | 38% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na fundament: 11,77; 4,95

*L_cr = 2,71 m, λ = 67, λ_rel = 1,14, k_c = 0,587; N_Ed = 15,9 kN*

**`C/PK` — Słupek w ścianie C pod płatwią kalenicową (oś C×5)** · 14×14 cm [ZAŁ], C24 · przegubowy, L = 3,06 m (od płyty do spodu płatwi)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,11  | 1,00  | 11% | (6.23)/(6.24) |
| Docisk płatwi do słupka σ_c,90,d ≤ k_c,90·f_c,90,d | 0,42 MPa | 1,73 MPa | 24% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na fundament: 7,46; 2,79

*L_cr = 3,06 m, λ = 76, λ_rel = 1,28, k_c = 0,492; N_Ed = 10,1 kN*

**`C/PN` — Słupek w ścianie C pod płatwią N (oś C×6)** · 14×14 cm [ZAŁ], C24 · przegubowy, L = 2,71 m (od płyty do spodu płatwi)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,09  | 1,00  | 9% | (6.23)/(6.24) |
| Docisk płatwi do słupka σ_c,90,d ≤ k_c,90·f_c,90,d | 0,43 MPa | 1,73 MPa | 25% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na fundament: 7,62; 2,97

*L_cr = 2,71 m, λ = 67, λ_rel = 1,14, k_c = 0,587; N_Ed = 10,3 kN*

**`B/PN` — Słupek w ścianie S0-07/S0-08 pod płatwią N (oś B×6)** · 14×14 cm [ZAŁ], C24 · przegubowy, L = 2,71 m (od płyty do spodu płatwi)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,09  | 1,00  | 9% | (6.23)/(6.24) |
| Docisk płatwi do słupka σ_c,90,d ≤ k_c,90·f_c,90,d | 0,43 MPa | 1,73 MPa | 25% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na fundament: 7,62; 2,97

*L_cr = 2,71 m, λ = 67, λ_rel = 1,14, k_c = 0,587; N_Ed = 10,3 kN*

**`SZ-D/PS` — Słupek w szczycie D pod płatwią S** · 14×14 cm [ZAŁ], C24 · przegubowy, L = 2,71 m (od płyty do spodu płatwi)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,05  | 1,00  | 5% | (6.23)/(6.24) |
| Docisk płatwi do słupka σ_c,90,d ≤ k_c,90·f_c,90,d | 0,21 MPa | 1,73 MPa | 12% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na fundament: 3,76; 1,40

*L_cr = 2,71 m, λ = 67, λ_rel = 1,14, k_c = 0,587; N_Ed = 5,1 kN*

**`SZ-D/PK` — Słupek w szczycie D pod płatwią kalenicową** · 14×14 cm [ZAŁ], C24 · przegubowy, L = 3,06 m (od płyty do spodu płatwi)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,02  | 1,00  | 2% | (6.23)/(6.24) |
| Docisk płatwi do słupka σ_c,90,d ≤ k_c,90·f_c,90,d | 0,08 MPa | 1,73 MPa | 5% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na fundament: 1,48; 0,48

*L_cr = 3,06 m, λ = 76, λ_rel = 1,28, k_c = 0,492; N_Ed = 2,0 kN*

**`SL1` — Słup werandy SL1** · 14×14 cm (model), C24 · przegubowy, L = 2,28 m, usztywnienie zastrzałami + połączenie z budynkiem [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,04  | 1,00  | 4% | (6.23)/(6.24) |
| Docisk B2/B3 14×20 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,12 MPa | 1,73 MPa | 7% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na blok: 2,55; 0,90

*L_cr = 2,28 m, λ = 56, λ_rel = 0,96, k_c = 0,721; N_Ed = 3,6 kN, M_Ed = 0,15 kNm (wiatr)*

**`SL2` — Słup werandy SL2** · 14×14 cm (model), C24 · przegubowy, L = 2,28 m, usztywnienie zastrzałami + połączenie z budynkiem [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,06  | 1,00  | 6% | (6.23)/(6.24) |
| Docisk płatew 12×20 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,22 MPa | 1,73 MPa | 13% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na blok: 4,65; 1,68

*L_cr = 2,28 m, λ = 56, λ_rel = 0,96, k_c = 0,721; N_Ed = 7,9 kN, M_Ed = 0,09 kNm (wiatr)*

**`SL3` — Słup werandy SL3** · 14×14 cm (model), C24 · przegubowy, L = 2,28 m, usztywnienie zastrzałami + połączenie z budynkiem [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,03  | 1,00  | 3% | (6.23)/(6.24) |
| Docisk płatew 12×20 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,09 MPa | 1,73 MPa | 5% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na blok: 1,90; 0,53

*L_cr = 2,28 m, λ = 56, λ_rel = 0,96, k_c = 0,721; N_Ed = 2,6 kN, M_Ed = 0,15 kNm (wiatr)*

**`SL4` — Słup werandy SL4** · 14×14 cm (model), C24 · przegubowy, L = 2,28 m, usztywnienie zastrzałami + połączenie z budynkiem [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,06  | 1,00  | 6% | (6.23)/(6.24) |
| Docisk płatew 12×20 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,22 MPa | 1,73 MPa | 13% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na blok: 4,65; 1,68

*L_cr = 2,28 m, λ = 56, λ_rel = 0,96, k_c = 0,721; N_Ed = 7,9 kN, M_Ed = 0,09 kNm (wiatr)*

**`SL5` — Słup werandy SL5** · 14×14 cm (model), C24 · przegubowy, L = 2,28 m, usztywnienie zastrzałami + połączenie z budynkiem [ZAŁ]

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,04  | 1,00  | 4% | (6.23)/(6.24) |
| Docisk B2/B3 14×20 do słupa σ_c,90,d ≤ k_c,90·f_c,90,d | 0,12 MPa | 1,73 MPa | 7% | (6.3), l_ef = l + 2·30 mm |

Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: N_k na blok: 2,55; 0,90

*L_cr = 2,28 m, λ = 56, λ_rel = 0,96, k_c = 0,721; N_Ed = 3,6 kN, M_Ed = 0,15 kNm (wiatr)*

**`N-O0-03` — Nadproże O0-03 w ścianie S0-02 — siła skupiona: płatew pośrednia S (stolec)** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,44 m, siła w odległości 0,99 m od podpory (G 3,5 kN, S 1,4 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,63 MPa | 11,08 MPa | 15% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,27 MPa | 1,85 MPa | 15% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,4 mm | 4,8 mm | 8% | (7.2), NA [ZAŁ] |

**`N-O0-04` — Nadproże O0-04 w ścianie S0-02 — siła skupiona: płatew pośrednia N (stolec)** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,44 m, siła w odległości 0,45 m od podpory (G 4,8 kN, S 1,9 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 2,20 MPa | 11,08 MPa | 20% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,36 MPa | 1,85 MPa | 20% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,5 mm | 4,8 mm | 11% | (7.2), NA [ZAŁ] |

**`N-O0-07` — Nadproże O0-07 w ścianie S0-04 — siła skupiona: płatew pośrednia S (stolec)** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,44 m, siła w odległości 0,61 m od podpory (G 6,8 kN, S 2,8 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 3,49 MPa | 11,08 MPa | 31% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,43 MPa | 1,85 MPa | 23% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,9 mm | 4,8 mm | 19% | (7.2), NA [ZAŁ] |

**`N-O0-02` — Nadproże O0-02 w ścianie S0-01 — siła skupiona: płatew kalenicowa werandy (stolec)** · 14×20 cm [ZAŁ], C24 · belka swobodnie podparta L = 1,16 m, siła w odległości 0,57 m od podpory (G 3,3 kN, S 1,3 kN)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Zginanie σ_m,d ≤ f_m,d | 1,42 MPa | 11,08 MPa | 13% | PN-EN 1995-1-1 (6.11) |
| Ścinanie τ_d ≤ f_v,d | 0,19 MPa | 1,85 MPa | 10% | (6.13), k_cr = 0,67 |
| Ugięcie w_fin ≤ l/300 | 0,2 mm | 3,9 mm | 6% | (7.2), NA [ZAŁ] |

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

**`SC-OK` — Słupek ściany okapowej (S0-03) — krokwie + wiatr** · 14×14 co 1,08 m [ZAŁ], C24 · L = 2,38 m; w = 0,56 kN/m² (strefa D, kat. II)

| Warunek | Efekt | Nośność / limit | η | Podstawa |
|---|---|---|---|---|
| Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1 | 0,11  | 1,00  | 11% | (6.23)/(6.24) |

*L_cr = 2,38 m, λ = 59, λ_rel = 1,00, k_c = 0,692; N_Ed = 4,3 kN, M_Ed = 0,64 kNm (wiatr)*

### 5.6 Usztywnienie budynku (tarcze ścian)

| Kierunek wiatru | A [m²] | F_d [kN] | Σ L ścian bez otworów [m] | Zapotrzebowanie [kN/m] |
|---|---|---|---|---|
| wiatr na ścianę podłużną (N/S) → ściany szczytowe S0-02, S0-04 (+ ściana C) | 27,2 | 24,4 | 12,28 | 1,99 |
| wiatr na szczyt (E/W) → ściany S0-01, S0-03 | 18,9 | 17,0 | 13,21 | 1,28 |

Nośność tarczowa ścian z poszyciem DWD 16 mm — do potwierdzenia wg ETA producenta płyty i łączników (c_pe,D − c_pe,E = 1,1 [UPR]).

### 5.7 Punkty podparcia na ścianach (stolce, końce płatwi, kosze)

| Ściana | Element podpierany | x; y [m] | G_k [kN] | S_k [kN] | Pod spodem |
|---|---|---|---|---|---|
| S0-02 | płatew pośrednia S (stolec) | 8,74; 1,81 | 3,5 | 1,4 | **otwór O0-03** (okno, 1,30 m) → nadproże |
| S0-02 | płatew pośrednia N (stolec) | 8,74; 4,19 | 4,8 | 1,9 | **otwór O0-04** (okno, 1,30 m) → nadproże |
| S0-02 | płatew kalenicowa (stolec) | 8,74; 3,00 | 1,2 | 0,5 | słupek ściany (pełny odcinek) |
| S0-04 | płatew pośrednia S (stolec) | 0,00; 1,81 | 6,8 | 2,8 | **otwór O0-07** (okno, 1,30 m) → nadproże |
| S0-04 | płatew pośrednia N (stolec) | 0,00; 4,19 | 4,8 | 1,9 | słupek ściany (pełny odcinek) |
| S0-04 | płatew kalenicowa (stolec) | 0,00; 3,00 | 3,2 | 1,3 | słupek ściany (pełny odcinek) |
| S0-01 | płatew kalenicowa werandy (stolec) | 4,37; 0,00 | 3,3 | 1,3 | **otwór O0-02** (drzwi zewn, 1,02 m) → nadproże |
| S0-01 | płatew werandy W (stolec) | 3,15; 0,00 | 5,6 | 2,3 | słupek ściany (pełny odcinek) |
| S0-01 | płatew werandy E (stolec) | 5,59; 0,00 | 5,6 | 2,3 | słupek ściany (pełny odcinek) |
| S0-01 | krokiew koszowa W | 1,65; 0,00 | 1,9 | 1,1 | **otwór O0-01** (okno, 1,30 m) → nadproże |
| S0-01 | krokiew koszowa E | 7,09; 0,00 | 1,9 | 1,1 | słupek ściany (pełny odcinek) |

## 6. Wynik ogólnego silnika obliczeń `lamela.obliczenia.konstrukcja` — nie stosować

Silnik repozytorium uruchomiony na tym modelu (32 pozycje, 9 niespełnionych) zakłada budynek murowano-żelbetowy. Jego wyniki **nie dotyczą tego budynku**, bo:

- liczy nadproża jako żelbetowe, a ściany jako murowe (PN-EN 1996);
- nie obciąża ścian, słupów ani belek dachem spadzistym: ma tylko śnieg „dach płaski”, a słupy i ściany wychodzą z η = 0%;
- przyjmuje strefę śniegową 2 i D_min = 1,0 m z innego projektu. Jego „niespełnione” warunki dla F1–F4 to w całości D < 1,0 m. Dla Lubrzy (strefa I, h_z = 0,8 m) żebra F1–F4 spełniają warunek z niewielkim zapasem, patrz §4.

Jedyny wniosek tego silnika, który się potwierdza, dotyczy zbyt płytkich bloków werandy.

## 7. Dalsze kroki

1. Decyzja projektowa dla płatwi głównych: słupek w osi B albo drewno klejone (§5.4).
2. Aktualizacja modelu (`tools/krzemowa_dolina/buduj_model.py`):
   - płatwie, słupki, kosze i płatwie werandy jako belki i słupy;
   - krokwie 8×20;
   - ściana C nośna;
   - bloki werandy poniżej h_z;
   - murłaty werandy do okapu;
   - ciężar dachówki.
3. Ponowne wygenerowanie rysunków, IFC i tej weryfikacji.
4. Opinia geotechniczna oraz projekt konstrukcji z obliczeniami połączeń: stolce, wieszaki, kotwy słupów i podwaliny, zastrzały werandy.
