# Korekty v0.3 po audycie przed zgłoszeniem — Dom w Krzemowej Dolinie

| | |
|---|---|
| Model | `model/krzemowa_dolina/budynek.yaml` **v0.3**, rysunki rew. 3 (2026-12-08); generator `tools/krzemowa_dolina/buduj_model.py` |
| Podstawa | [`audyt_zgloszenie.md`](audyt_zgloszenie.md) i części A–D (2026-12-08) |
| Wyniki | rysunki `rysunki/` (KD-AR-01…09), `rysunki_pzt/` (KD-PZT-01…03, nowe), `energia/` (nowe), `konstrukcja/`, `model_3D/`, `wizualizacja/` |
| Data | 2026-12-08 |

Dokument zestawia ustalenia audytu i to, co z nimi zrobiono w modelu v0.3. Stan „usunięte” oznacza, że model i rysunki
spełniają wymaganie. Nie zastępuje to obliczeń w projekcie budowlanym (PAB) i technicznym (PT). Stan „poza modelem”
oznacza sprawę, której nie da się rozwiązać w modelu: badania, dokumenty, decyzje inwestora.

---

## 1. Wynik

Z pięciu blokad zgłoszenia **trzy usunięto w modelu**: intensywność, U przegród i EP. Dwie pozostałe wymagają działań poza
modelem:
- PZT jest gotowy w wersji koncepcyjnej, ale brakuje PAB i mapy z klauzulą;
- trzeba wykonać badania gruntu i opinię geotechniczną.

| # | Blokada z audytu | Stan v0.3 | Wartość w v0.3 |
|---|---|---|---|
| 1 | Brak projektu budowlanego (D-01, D-04) | **częściowo** — jest PZT, brakuje PAB i mapy z klauzulą | KD-PZT-01…03 na podkładzie mapy do celów projektowych (DXF); brak klauzuli lub oświadczenia geodety, wodociąg w 412/7 do naniesienia |
| 2 | Brak opinii geotechnicznej (K-A1, B-01, B-02) | **poza modelem** | model przyjmuje wariant odporny na wysoką wodę: płyta ocieplona na nasypie, ±0,00 podniesione o 0,25 m |
| 3 | Intensywność zabudowy < 0,05 (D-02) | **usunięte** | powierzchnia kondygnacji 60,72 m², I = 0,0506 (min. 59,98 m², zapas 0,74 m²) |
| 4 | U ściany i dachu > WT (C-01, C-02) | **usunięte** | SZ1 U = 0,156 (≤ 0,20); DSP1 U = 0,146 (≤ 0,15); POD-0 U = 0,118 (≤ 0,30) |
| 5 | EP > 70 (C-11, D-15) | **usunięte** | EP = 60,5 kWh/(m²·rok) przy EP_max 70: pompa ciepła R290, rekuperacja, PV 2,58 kWp, zasobnik c.w.u. 150 l klasy A |

Pozostałe sprawy sprzed PZT:
- **Dostęp do drogi (D-06)** — PZT pokazuje zjazd z drogi wewnętrznej 412/7 na podstawie zgody właściciela lub
  współwłaścicieli. Udział albo służebność trzeba potwierdzić w księdze wieczystej.
- **Limit 70 m² (D-03)** — przy ścieżce z art. 29 ust. 1 pkt 1 nie dotyczy. Dom ma teraz 60,72 m² powierzchni zabudowy
  bez werandy i ≈ 73,8 m² z werandą, więc wariant pkt 1a jest wykluczony.

**Wniosek:** wpływu na sam dom nie ma już żadna blokada. Zgłoszenie (art. 29 ust. 1 pkt 1) wymaga jeszcze:
1. opinii geotechnicznej i ewentualnej korekty posadowienia oraz ±0,00;
2. mapy do celów projektowych z klauzulą i PZT przeniesionego na nią;
3. PAB z oświadczeniami i uprawnieniami projektantów;
4. potwierdzenia dostępu do drogi w księdze wieczystej.

## 2. Przyjęte decyzje (etap 0 planu działań)

Przyjęto warianty zalecane w audycie:

| Decyzja | Przyjęto | Alternatywa z audytu |
|---|---|---|
| Ścieżka zgłoszenia | art. 29 ust. 1 pkt 1 (z kierownikiem budowy, 21 dni na sprzeciw) | pkt 1a — wymagałby wariantu G4 |
| Geometria i ściany | **G1**: płyta drzewnowłóknista WF 160 od zewnątrz zamiast DWD 16, obrys 9,29 × 6,54 m | G2 (budynek gospodarczy), G3 (dom 9,70 m) |
| System ścian | szkielet z poszyciem usztywniającym OSB/3 15 od wewnątrz, słupki co ≤ 0,625 m | słupki z wpuszczanymi krawędziakami |
| Dach | **D-2**: WF 80 nadkrokwiowo, jednocześnie szczelne pokrycie wstępne | D-1 (wełna 8 cm podkrokwiowo) |
| Pokrycie | dachówka ceramiczna płaska zakładkowa, czerwona, dopuszczona przez producenta dla 16° | karpiówka na deskowaniu, blacha |
| Ogrzewanie i c.w.u. | pompa ciepła powietrze–woda R290, rekuperacja, PV; koza jako źródło uzupełniające | kominek z płaszczem wodnym, pellet |
| Posadowienie | płyta fundamentowa ocieplona od spodu (XPS) na nasypie, ±0,00 = 81,80 | płyta z żebrami (v0.2), ±0,00 = 81,55 |
| Warunki techniczne | nowe WT (Dz.U. 2026 poz. 1579) — zob. §5 | dawne WT z oświadczeniem z art. 102a PB |

## 3. Zmiany w modelu — ustalenia audytu

### 3.1. Geometria, przegrody, energia (części C i D)

| ID | Ustalenie | Zmiana w v0.3 | Stan |
|---|---|---|---|
| D-02, C-01 | intensywność, U ściany | Ściana SZ1 40,3 cm: boazeria 20, ruszt instalacyjny 25, OSB/3 15 (szczelność, sd ≈ 3 m), szkielet 14 z wełną λ 0,035, **WF 160** (λ 0,045, hydrofobizowana — zarazem wiatroizolacja), pustka wentylowana 25, deska elewacyjna 18. Szkielet, osie i więźba bez zmian; lico elewacji przesunięte o 0,144 m. | usunięte |
| C-02, C-16 | U dachu, kontrłaty | DSP1: dachówka, łaty i kontrłaty 40 (pustka 40 mm), membrana klejona, **WF 80**, krokwie 8×20 z wełną 20, paroizolacja PE, ruszt 25, boazeria. Okapy 0,46 m od lica elewacji (krokwie i płatwie wydłużone o 0,144). | usunięte (zapas U 0,004 — zob. §6) |
| C-17 | pokrycie przy 16° | Karpiówkę w koronkę (spadek regułowy ≈ 30°) zastąpiono dachówką płaską zakładkową dopuszczoną dla 16° na szczelnym pokryciu wstępnym. Ciężar spadł z 0,95 do ≈ 0,50 kN/m². | usunięte (do potwierdzenia kartą producenta) |
| C-04, C-05, B-12, K-B8 | cokół, drewno przy gruncie | Płyta ocieplona: XPS 2×10 pod płytą, krawędź z XPS 10, opaska przeciwmrozowa XPS 10 × 0,70 m. Teren projektowany −0,45 (81,35), więc podwalina i deska elewacyjna są ≥ 35 cm nad terenem. Cokół z tynkiem mozaikowym na XPS. Izolacja obwodowa R = 2,94 (wymagane ≥ 2,0). | usunięte |
| B-09, C-18 | hydroizolacja | Pod płytą folia PE na XPS, warstwa kapilarnie odcinająca z pospółki 30 cm; drewno nie styka się z betonem poniżej terenu. Detal połączenia z podwaliną — w PT. | usunięte w modelu |
| C-06, B-17 | styk z pomostem | Szczelina 2 cm między pomostem a ścianą, progi DZ1/OD1 z uszczelką EPDM (≤ 2 cm). | usunięte |
| C-07 | mostki | Ψ według „dobrej praktyki” (izolacja ciągła WF, XPS pod płytą, ciepły montaż okien): H_TB = 7,5 W/K. | do potwierdzenia obliczeniem detali (ISO 10211) |
| C-12 | stolarka, g | Okna drewniane trzyszybowe (U_g 0,5, ciepła ramka): OD1 0,68, OK1 0,73, OK2 0,82 (było ≈ 1,1), DZ1 1,0. Okna E i W mają okiennice zewnętrzne. Okna S chroni dach werandy, który silnik liczy teraz jako okap. g ≤ 0,35 spełnione dla 6 z 6 okien. | usunięte |
| C-11, D-15 | EP | Pompa ciepła R290 (monoblok, jednostka przy ścianie N, ≥ 3 m od granicy, strefa R290 1,0 m). Zasobnik c.w.u. 150 l klasy A bez cyrkulacji. Rekuperacja η 85 %. **PV 6 × 430 Wp = 2,58 kWp** na połaciach S-W i S-E. EP = 60,5; **bez PV EP = 99,3**, więc PV jest niezbędna. Koza zostaje jako źródło uzupełniające. | usunięte |
| C-13, C-14 | szczelność | Warstwę szczelną tworzy OSB/3 ścian z klejonymi stykami i PE w dachu. Przyjęto n50 = 1,5 h⁻¹, próba przed odbiorem. | usunięte w modelu, próba na budowie |
| C-21 | wentylacja | Rekuperator ≈ 200 m³/h, czerpnia na ścianie N, wyrzutnia na ścianie E (≥ 3 m od siebie), kanały w ruszcie i nad sufitem. Strumień projektowy 80 m³/h. | usunięte |
| C-08 | przebicia płatwi | Czoła płatwi B4–B6 cofnięte 10 cm za krawędź połaci. Przejście płatwi werandy przez S0-01 — detal w PT. | częściowo |
| C-20, K-B7 | komin | Komin kozy przesunięty do środka pola między krokwiami. Przejście przez dach systemowe, izolowane; wylot ≈ 0,85 m nad połacią. | usunięte |

### 3.2. Posadowienie (część B)

| ID | Ustalenie | Zmiana w v0.3 | Stan |
|---|---|---|---|
| B-02, B-03, D-17 | ±0,00 | **±0,00 = 81,80 m n.p.m.** (+0,25 względem v0.2). Teren istniejący przy budynku 81,20–81,30, projektowany 81,35 na nasypie niewysadzinowym. | do potwierdzenia niwelacją i opinią |
| B-04 | głębokość posadowienia | Płyta ocieplona z opaską przeciwmrozową (PN-EN ISO 13793) zamiast żeber do −1,16. Żebra usunięto. Grubość i zasięg opaski wymiaruje się w PT. | rozwiązane wariantem z werdyktu B (pkt 3) |
| B-05, B-06, K-B10 | podpory werandy | Stopy słupów 50×50×25 z trzonami 30×30, spód −1,40, pobocznica gładka, zasypka niewysadzinowa. Stopy legara tylnego 40×40. Słupy na stalowych podstawach ocynkowanych (rura 100×100×5, blacha 200×200×12 z kotwami), drewno ≥ 15 cm nad pomostem. | usunięte w modelu |
| B-10, D-12 | odwodnienie | Opaska żwirowa 0,5 m i spadek ≥ 2 % od budynku. Niecka NC-W przechwytuje spływ ze skarpy W. Niecka chłonna NC-SE 15 m², V = 4,5 m³ (dachy ≈ 95 m²), ≥ 3 m od fundamentu. Rury spustowe do studzienek SD1/SD2. | usunięte w PZT; chłonność do potwierdzenia opinią |
| B-11 | zbrojenie | Opis płyty: C25/30, B500SP, siatki Ø10 co 15 górą i dołem, dozbrojenie pod ścianami — w PT. Uziom fundamentowy — w PT. | w PT |

### 3.3. Konstrukcja (część A)

| ID | Ustalenie | Zmiana w v0.3 | Stan |
|---|---|---|---|
| K-B1, K-B2 | system ścian, tarcze | Szkielet z poszyciem OSB/3 15 od wewnątrz (tarcze ścian zewnętrznych). Ściana nośna C (SW1) z OSB/3 — tarcza, kotwy do płyty. | usunięte w modelu, kotwy w PT |
| K-C1 | płatew B6 | Płatwie pośrednie **GL28h 20×24** (były GL24h 20×20). | usunięte |
| K-B9 | pomost | Kontrlegary 5×10 na sztorc, pomost 24,5 cm. Legar przedni na wspornikach stalowych podstaw słupów (obciążenie pomostu wliczone w stopy 50×50), legar tylny na osobnych stopach 40×40 poza opaską przeciwmrozową. | usunięte |
| K-B4 | zastrzały werandy | Zastrzały 10×10 w płaszczyźnie belki B1 i murłat B2/B3 — w wizualizacji i w obliczeniach (η = 53 %). W modelu rysunkowym ich nie ma: schemat modelu nie obsługuje elementów pochyłych. | częściowo (zob. §4) |
| K-B5 | ssanie dachu werandy | Opisany łańcuch kotwień: krokiew → belka → słup → podstawa stalowa → stopa. Wymiarowanie łączników w PT. | w PT |
| K-B3, K-B6 | stężenia, odrywanie | Jętki 6×14, wiatrownice, oczep ciągły, łączniki krokwiowe, kotwy podwalin co ≤ 1,5 m, hold-down — opisane w modelu, nie modelowane. | w PT |
| K-C5 | front werandy | Wybrano wariant z belką B1 i murłatami 14×20 na słupach. | usunięte |

Wyniki weryfikacji konstrukcyjnej v0.3 — §4.

### 3.4. Zagospodarowanie i procedura (część D)

Nowe arkusze PZT (`rysunki_pzt/`, tom `tom_PZT.pdf`) powstają z modelu działki (`dzialka.yaml`, `arkusze_pzt.yaml`):
- **KD-PZT-01** — plan zagospodarowania 1:500, z zestawieniem wskaźników MPZP i odległości od granic;
- **KD-PZT-02** — plan szczegółowy 1:200, z wymiarami i rzędnymi;
- **KD-PZT-03** — rysunek koordynacyjny uzbrojenia 1:200, z kolizjami i odległościami między sieciami.

| ID | Ustalenie | Rozwiązanie w PZT v0.3 | Stan |
|---|---|---|---|
| D-01, D-04 | PZT na mapie | Podkład z mapy DXF; arkusz opisany jako mapa do celów projektowych z numerem zgłoszenia pracy geodezyjnej. | brakuje klauzuli lub oświadczenia geodety (art. 34b PB) i wodociągu z decyzji 220/2025 |
| D-02, D-21, D-22 | wskaźniki MPZP | Powierzchnia zabudowy 60,72 m² (5,06 % przy dopuszczalnych 60 %), PBC 89,8 % (≥ 30 %), intensywność 0,051 (0,05–0,60), wysokość zabudowy 4,58 m, wysokość wg WT 4,25 m (≤ 12 m), 1 kondygnacja, dach 16° i 18,2° (≤ 45°), linia zabudowy 4 m od dróg KDW zachowana z zapasem 5,33 m. | spełnione |
| D-06 | dostęp do drogi | Zjazd z drogi wewnętrznej 412/7 (szer. 2,5 m, kostka) na podstawie zgody właściciela lub współwłaścicieli. | do potwierdzenia w KW |
| D-08, D-23, D-24 | odległości, obszar oddziaływania | Ściany 8,98–22,58 m od granic, okapy i weranda ≥ 6,28 m. Obszar oddziaływania w granicach działki — opis na KD-PZT-01. | spełnione |
| D-09 | ścieki | Szczelny zbiornik SZ 8–10 m³ (≥ 5 m od okien i drzwi, ≥ 2 m od granicy, dojazd z podjazdu), kanalizacja PVC 160 ze studzienką SR1. | usunięte w PZT |
| D-10, D-11 | przyłącza | Woda PE 40 z sieci w 412/7. Kabel nN od złącza „e” w narożniku SE do rozdzielnicy RB. Przebiegi orientacyjne. | wnioski o warunki — poza modelem |
| D-13 | miejsce postojowe | MP1 2,5 × 5,0 m przy podjeździe, ≥ 3 m od granicy. | usunięte |
| D-14 | odpady | Osłona drewniana na 3 pojemniki: ≥ 10 m od okien i drzwi, ≥ 3 m od granicy (nowe WT). | usunięte |
| D-07 | wybór WT | Nowe WT — zob. §5. | częściowo (numeracja) |

## 4. Weryfikacja konstrukcyjna v0.3

Raport [`../konstrukcja/weryfikacja_spojnosci_konstrukcyjnej.md`](../konstrukcja/weryfikacja_spojnosci_konstrukcyjnej.md)
(i `.pdf`) przeliczono na modelu v0.3. Skrypt czyta z modelu:
- kąty dachu;
- ciężary pokrycia i ścian;
- płytę ocieploną;
- stopy i podstawy werandy.

Wynik: **0 ustaleń A, 6 B, 5 C**; kontrole geometrii: 105 OK, 0 błędów; **48 pozycji statycznych, wszystkie spełnione**.

| Element | η |
|---|---|
| Krokwie (dach główny / weranda) | 9 % / 10 % |
| Płatwie pośrednie GL28h 20×24 (B4 / B6) | 32 % / 38 % |
| Płatew kalenicowa 12×20 C24 | 65 % |
| Słupy i stolce | ≤ 32 % |
| Nadproża pod stolcami | ≤ 27 % |
| Tarcze ścian OSB/3 (szczyty ze ścianą C / podłużne) | 37 % / 19 % |
| Kontrlegary pomostu 5×10 na sztorc | 50 % |
| Zastrzały werandy 10×10 [ZAŁ] | 53 % |
| Podstawa stalowa RK 100×100×5 | 13 % |
| Docisk płyty do XPS 300 (pod słupkiem SL18) | 71 % |
| Stopy słupów werandy 50×50 (docisk / odrywanie / odrywanie przy wyporze wody) | 42 % / 61 % / 83 % |
| Stopy pod legarem 40×40 | 64 % |

Po przeliczeniu **spód stóp werandy obniżono z −1,30 do −1,40**. Przy terenie −0,49 przy stopniach zapas ponad
przemarzanie (h_z = 0,80 m) wynosił tylko 1–5 cm, teraz wynosi 11–15 cm.

Ustalenia B do projektu konstrukcji:
1. Łańcuch kotwień na ssanie dachu werandy: krokiew → belka → słup → podstawa → trzon. Siła w połączeniu słup–podstawa
   do 2,0 kN.
2. Siły skupione ze stolców na nadprożach: podwójne słupki przy ościeżach.
3. Wieszaki płatwi werandy przy płatwiach głównych.
4. Wymiarowanie krokwi koszowych (przyjęto 2×8×20).
5. **Zastrzały werandy nie są elementem modelu.** Schemat modelu ma tylko belki poziome, a elementy pochyłe wymagają
   rozszerzenia silnika `lamela`. Zastrzały są w wizualizacji i w obliczeniach. W PT trzeba je wrysować i zaprojektować
   połączenia na rozciąganie.
6. Brak danych geotechnicznych: q_Rd = 150 kPa i wytrzymałość XPS przyjęto [ZAŁ]; spód stóp może leżeć poniżej ZWG.

## 5. Warunki techniczne

Model sprawdzono według wymagań, które w nowych WT (Dz.U. 2026 poz. 1579) i dawnych WT są takie same, oraz według dwóch
wymagań, które dodają tylko nowe WT:
- miejsce na odpady ≥ 10 m od okien i drzwi;
- izolacja obwodowa podłogi na gruncie R ≥ 2,0.

Projekt spełnia więc oba zestawy WT.

Uwaga: arkusze i raporty z biblioteki `lamela` (tabele PZT, obliczenia energetyczne) cytują paragrafy według **numeracji
WT z 2002 r.**, z adnotacją o art. 102a PB. Przykłady: „WT § 12” (odległości), „WT § 329” (EP), „WT zał. 2” (U). Przy
nowych WT trzeba w PAB przenumerować odwołania; zmiana w bibliotece to osobne zadanie. Przy dawnych WT trzeba dołączyć do
zgłoszenia oświadczenie inwestora z art. 102a PB (dopuszczalne do ok. 20.03.2028).

## 6. Do potwierdzenia i ryzyka

- **Zapas U dachu jest mały:** 0,146 przy wymaganiu 0,15. Zmiana WF 80 na cieńszą płytę, wełna o λ > 0,035 albo
  krokwie gęściej niż co 0,89 m spowodują przekroczenie. Bezpieczniejszy zapas daje WF 100 albo wełna λ 0,032 między
  krokwiami. Grubość dachu rośnie wtedy o 2 cm i trzeba ją sprawdzić przy okapach i koszach.
- **Zapas intensywności: 0,74 m²** (geodezyjna inwentaryzacja ±0,5 m²). Docieplenie WF nie może być cieńsze niż 160 mm.
  W razie zmiany trzeba dodać budynek gospodarczy (wariant G2).
- **EP zależy od PV:** bez instalacji PV EP = 99,3. Moc ≥ 2,5 kWp i jej autokonsumpcję trzeba potwierdzić w projekcie
  instalacji. Dane pompy ciepła i rekuperatora w bibliotece są przykładowe.
- **Rzędna ±0,00 = 81,80 i nasyp** zależą od opinii geotechnicznej. Przy pierwszym poziomie wody ≤ 1 m p.p.t. płyta
  ocieplona na nasypie jest właściwa. Przy gruntach organicznych pod obrysem może być konieczna wymiana gruntu lub
  posadowienie pośrednie.
- **Dachówka zakładkowa dla 16°** — karta techniczna producenta i warunki gwarancji (pokrycie wstępne, kontrłaty 40 mm).
- **Mapa:** klauzula lub oświadczenie geodety, naniesienie wodociągu, niwelacja obrysu i pasa 5 m.
- **Księga wieczysta:** udział w 412/7 i 412/15 albo służebność drogowa.
- **Detale do PT:**
  - węzeł płatwi werandy na S0-01 (granica dachu ciepłego i zimnego);
  - przejście komina przez dach;
  - połączenie hydroizolacji płyty z podwaliną;
  - kotwy i łączniki na ssanie;
  - Ψ węzłów obliczone metodą ISO 10211.

## 7. Następne kroki

1. Inwestor: badania podłoża i opinia geotechniczna (≥ 4 otwory, pomiar wody w okresie wysokich stanów); mapa
   z klauzulą; KW; wnioski o warunki przyłączenia (Enea, gmina lub ZGK).
2. Architekt: po opinii korekta posadowienia i ±0,00 w modelu (parametry `ZERO_ABS`, `Z_TER` i warstwy płyty
   w `buduj_model.py`), przeniesienie PZT na mapę z klauzulą, PAB z charakterystyką energetyczną.
3. Konstruktor: PT konstrukcji (lista w części A audytu), z wymiarowaniem połączeń werandy i tarcz.
4. Zgłoszenie do Starosty Świebodzińskiego (art. 29 ust. 1 pkt 1, z oświadczeniem o prawie do dysponowania
   nieruchomością na cele budowlane).
