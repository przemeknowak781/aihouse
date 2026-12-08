# Audyt przed zgłoszeniem budowy — Dom w Krzemowej Dolinie

| | |
|---|---|
| Obiekt | budynek mieszkalny jednorodzinny parterowy, szkieletowy, z werandą |
| Lokalizacja | dz. nr 412/189, obręb Mostki, gm. Lubrza; MPZP — teren MN1 (uchwała XXXV/286/22 z 27.06.2022) |
| Organ / nadzór | Starosta Świebodziński / PINB w Świebodzinie |
| Podstawa audytu | model `model/krzemowa_dolina/budynek.yaml` v0.2, rew. 2 (2026-12-07); rysunki KD-AR-01…09; raport `konstrukcja/weryfikacja_spojnosci_konstrukcyjnej.md`; materiały Inwestora (koncepcja, wypis i wyrys MPZP, mapa DXF, raport ONGEO) |
| Stan prawny | 2026-12-07 (teksty aktów pobrane z api.sejm.gov.pl / ELI) |
| Data | 2026-12-08 |

Raport zbiorczy z czterech niezależnych części audytu:

| Część | Zakres | Plik |
|---|---|---|
| A | układ konstrukcyjny (drewno, sztywność, odrywanie, weranda, pomost) | [czesci/A_konstrukcja.md](czesci/A_konstrukcja.md) |
| B | posadowienie (geotechnika, fundamenty, woda, przemarzanie) | [czesci/B_posadowienie.md](czesci/B_posadowienie.md) |
| C | ciągłość izolacji, U przegród, kondensacja, EP, wentylacja | [czesci/C_izolacje.md](czesci/C_izolacje.md) |
| D | procedura: kwalifikacja do zgłoszenia, MPZP, odległości, dokumenty | [czesci/D_zgloszenie.md](czesci/D_zgloszenie.md) |

Wagi: **A** — blokuje zgłoszenie albo powoduje sprzeciw; **B** — do rozwiązania w projekcie budowlanym (PAB) lub technicznym (PT)
przed budową; **C** — uwaga lub zalecenie. [ZAŁ] oznacza założenie audytora. Audyt ocenia koncepcję i model, a nie projekt
budowlany. Nie zastępuje sprawdzenia przez projektantów z uprawnieniami ani opinii geotechnicznej.

---

## 1. Werdykt

**W obecnym stanie domu nie da się zgłosić.** Tryb zgłoszenia jest jednak dla niego właściwy, a pozwolenie na budowę nie jest
potrzebne. Zalecana ścieżka to **art. 29 ust. 1 pkt 1 PB**: dom wolnostojący z obszarem oddziaływania w granicach działki, bez
limitu powierzchni, z kierownikiem budowy. Organ ma 21 dni na sprzeciw. Zgłoszenie można złożyć po usunięciu pięciu blokad
z tabeli poniżej. Żadna z nich nie wymaga zmiany charakteru domu.

| # | Blokada (waga A) | Stan | Skutek | Ustalenia |
|---|---|---|---|---|
| 1 | **Nie ma projektu budowlanego.** Brakuje PZT na mapie z klauzulą, PAB, oświadczeń i uprawnień. | Jest koncepcja 3D i rysunki z modelu. Mapa DXF nie ma widocznej klauzuli ani oświadczenia geodety (art. 34b). | Nie ma czego zgłosić. | D-01, D-04 |
| 2 | **Nie ma opinii geotechnicznej**, która jest obowiązkowym elementem PAB (art. 34 ust. 3 pkt 2 PB). | Nie ma żadnych badań. Przesłanki wskazują na warunki **złożone**: pierwszy poziom wodonośny ≤ 1 m p.p.t., stagnacja wody na 75 % działki (także pod domem), mapa geol.-inż. z opisem „torfy i grunty bagienne”. Spód żeber leży na 80,39 m n.p.m. | Projekt niekompletny. Możliwa II kategoria geotechniczna, zmiana posadowienia i rzędnej ±0,00. | K-A1, B-01, B-02, D-05 |
| 3 | **Niezgodność z MPZP: minimalna intensywność zabudowy 0,05** (§ 10 pkt 3, sprawdzone w wypisie). | Powierzchnia kondygnacji 9,00 × 6,25 = 56,25 m², więc I = 0,047. Minimum to 60,0 m². Weranda się nie wlicza (art. 2 pkt 33 upzp wyłącza tarasy). | Podstawa sprzeciwu (art. 30 ust. 6 pkt 2). | D-02 |
| 4 | **Niezgodność z WT: U ściany i dachu.** | Ściana SZ1: U = 0,28–0,33 przy wymaganiu ≤ 0,20. Dach DSP1: U = 0,19–0,21 przy wymaganiu ≤ 0,15. | PAB niezgodny z przepisami. Zmienia grubości przegród, obrys lub PU. | C-01, C-02 |
| 5 | **Niezgodność z WT: EP ≤ 70 kWh/(m²·rok).** | System z koncepcji (koza + elektryczny podgrzewacz c.w.u. 120 l) daje EP ≈ 97–118. | Trzeba wybrać źródło ciepła i c.w.u. przed PAB. | C-11, D-15 |

Do tego dochodzą dwie sprawy, które trzeba potwierdzić, zanim powstanie PZT:
- **Dostęp do drogi publicznej.** Działka przylega tylko do dróg wewnętrznych 412/15 i 412/7. Trzeba potwierdzić udział
  w tych działkach albo służebność (księga wieczysta) — D-06.
- **Wariant „do 70 m²” (art. 29 ust. 1 pkt 1a).** Dom z werandą ma 70,18 m² powierzchni zabudowy, czyli o 0,18 m² za dużo
  — D-03. Przy wariancie zalecanym (pkt 1) problem nie występuje.

**Co jest w porządku** (sprawdzone, bez uwag blokujących):
- **MPZP.** Kąt dachu 16° i 17,6° jest zgodny, bo plan ustala tylko maksimum 45°, bez minimum. Zgodne są też: pokrycie
  (czerwona dachówka), wysokość 3,9 m (dopuszczalne ≤ 12 m), jedna kondygnacja, linie zabudowy (9,50 m przy wymaganych
  4,0 m), wskaźnik zabudowy (4,7 % przy dopuszczalnych 60 %), powierzchnia biologicznie czynna i szerokość elewacji
  frontowej — D-21, D-22.
- **Odległości.** Ściany stoją ≥ 9,12 m od granic, więc spełniają WT (4 m) i warunki ppoż. nawet w najgorszym przypadku
  (8 m). Obszar oddziaływania mieści się w działce — D-08, D-23, D-24.
- **Linia SN.** Na mapie jest tylko kabel nN poza działką, więc pas 15 m z § 17 MPZP nie dotyczy działki. Błędny opis
  „linia SN 15 kV” poprawiono w tej rewizji — D-20.
- **Konstrukcja.** Ścieżka obciążeń pionowych jest zamknięta, słupki stoją na żebrach, więźba płatwiowa nie ma rozporu.
  Układ jest wykonalny bez zmiany koncepcji — A, werdykt.
- **Fizyka budowli.** Podłoga na gruncie ma U = 0,26 (wymagane ≤ 0,30). Ściany i dach w obecnym układzie warstw nie
  kondensują pary. Węzeł ściana–płyta ma f_Rsi = 0,82 (wymagane ≥ 0,72) — C-03, C-04, C-14.

---

## 2. Która ścieżka zgłoszenia

| | **art. 29 ust. 1 pkt 1** (zalecany) | art. 29 ust. 1 pkt 1a (dom ≤ 70 m²) |
|---|---|---|
| Limit powierzchni | brak | powierzchnia zabudowy ≤ 70 m², do 2 kondygnacji, na własne potrzeby mieszkaniowe |
| Załączniki | PZT + PAB, oświadczenie o prawie do dysponowania | jak obok + oświadczenia z art. 30 ust. 2a pkt 6 i 7 (pod rygorem karnym) |
| Weryfikacja przez organ | tak, 21 dni na sprzeciw (lub zaświadczenie z ust. 5aa) | brak: organ nie sprawdza i nie wnosi sprzeciwu, budowa po doręczeniu |
| Kierownik budowy, dziennik | wymagane | niewymagane (inwestor przejmuje odpowiedzialność) |
| PT przed rozpoczęciem robót | tak | tak |
| Ryzyko | niskie: zgodność potwierdza organ | całe po stronie inwestora, weryfikacja przy kontroli PINB lub zakończeniu budowy |
| Ten dom dziś | blokady 1–5 | blokady 1–5 + **70,18 m² > 70** + „pułapka” z §3 |

Zalecam pkt 1. Dom ma marginesy rzędu ułamka metra kwadratowego zarówno do 70 m², jak i do minimalnej intensywności.
Interpretacja werandy jest sporna, a konstrukcja szkieletowa z wieloma detalami szczelności skorzysta na kierowniku budowy.
Pkt 1a ma sens tylko przy korekcie geometrii z zapasem (wariant G4 w §3).

---

## 3. Kluczowa decyzja: geometria, intensywność i docieplenie ścian

Te trzy sprawy są ze sobą powiązane i trzeba je rozstrzygnąć jedną decyzją przed PAB:

- **Intensywność ≥ 0,05** (blokada 3) wymaga co najmniej 60,0 m² powierzchni kondygnacji, docelowo ≥ 60,5 m² (zapas na
  inwentaryzację geodezyjną ±0,5 m²).
- **Limit 70 m²** (tylko pkt 1a) dotyczy powierzchni zabudowy. Weranda prawdopodobnie się do niej wlicza: jest pod
  wspólnym dachem, połączona koszami, a słupy wyznaczają zewnętrzną krawędź budynku.
- **„Pułapka”.** Jeśli weranda się liczy, przekracza 70 m². Jeśli się nie liczy, nie spełnia minimum intensywności.
  Rozwiązanie musi działać przy obu interpretacjach.
- **Docieplenie ściany** (blokada 4) od zewnątrz powiększa obrys: pomaga intensywności, ale szkodzi limitowi 70 m².
  Od wewnątrz zmniejsza PU, ale obrysu nie zmienia.

| Wariant | Opis | Pow. kondygnacji / I | Pz z werandą | U ściany | PU | Ścieżka |
|---|---|---|---|---|---|---|
| **G1** (zalecany dla pkt 1) | Ściana docieplona od zewnątrz: **płyta drzewnowłóknista (WF) 160 mm zamiast DWD 16 mm**, czyli +14,4 cm na stronę. Obrys 9,29 × 6,54 m. | **60,7 m² / 0,0506** ✓ (zapas 0,7 m²) | 73,8 m² | **≈ 0,15** ✓ [szac.] | bez zmian (48,4 m²) | pkt 1 ✓; 1a ✗ |
| G2 | Docieplenie od wewnątrz (ruszt instalacyjny 8 cm, C-01 W-A) i **parterowy budynek gospodarczy ≥ 3,0 × 2,0 m** w tym samym czasie (art. 29 ust. 1 pkt 14 lit. a, osobne zgłoszenie) | 62,25 m² / 0,052 ✓ | 70,18 m² | 0,185 ✓ | −2,3 m² | pkt 1 ✓ |
| G3 | Dom wydłużony do 9,70 m (+0,70 m) i docieplenie od wewnątrz | 60,6 m² / 0,0505 ✓ | 74,6 m² | 0,185 ✓ | ≈ +1,7 m² | pkt 1 ✓ |
| G4 (dla pkt 1a) | G2 (budynek gospodarczy) i **weranda płytsza: 2,24 → ≤ 2,05 m** (6,22 × 2,05 = 12,75 m²) | 62,25 m² / 0,052 ✓ | **69,0 m²** ✓ | 0,185 ✓ | −2,3 m² | pkt 1 ✓; 1a ✓ |

Uwagi do wariantów:
- **G1** jednym ruchem usuwa blokady 3 i 4 i nie zabiera PU.
  - Szacunek U = 0,146 W/(m²K): metoda kresów PN-EN ISO 6946, udział drewna 0,20, wełna 14 cm λ 0,035, WF λ 0,045,
    pustka wentylowana. Potwierdzić w PB i sprawdzić Glaserem.
  - Usztywnienie ściany (K-B1, K-B2) przejmuje wtedy poszycie od wewnątrz, np. OSB/3 15 mm z klejonymi stykami. Pełni
    ono też rolę warstwy szczelnej powietrznie.
  - Okap maleje o 14 cm, więc krokwie i płatwie trzeba wydłużyć.
  - Zapas intensywności wynosi tylko 0,7 m². Jeśli finalna grubość docieplenia będzie mniejsza, trzeba dodać budynek
    gospodarczy (G2).
- **G2 i G4.** Budynek gospodarczy musi spełniać MPZP:
  - szerokość elewacji frontowej 3,0–20,0 m;
  - wysokość ≤ 6,0 m;
  - jedna kondygnacja;
  - dach ≤ 45° w czerwieni, brązie, szarości lub czerni.

  Trzeba go zbudować razem z domem, bo intensywność sprawdza się dla stanu zrealizowanego. Wiata nie wystarczy: nie ma
  ścian, więc nie ma kondygnacji.
- **Nie zalecam** obniżania samej werandy bez rozwiązania intensywności. Nie zalecam też liczenia na to, że organ wliczy
  werandę do intensywności — byłoby to sprzeczne z art. 2 pkt 33 upzp.

---

## 4. Ustalenia zbiorcze

### 4.1. Waga A — przed złożeniem zgłoszenia

| ID | Temat | Co zrobić | Kto |
|---|---|---|---|
| D-01, D-04 | Projekt budowlany, mapa | Uzyskać mapę do celów projektowych z klauzulą lub oświadczeniem geodety, uzupełnioną o wodociąg z decyzji 220/2025. Opracować PZT i PAB. | geodeta, architekt |
| K-A1, B-01, B-02, D-05 | Badania gruntu i opinia geotechniczna | ≥ 4 otwory do 5–6 m p.p.t. (NW, SE, oś C, weranda), sondowania DPL/DPSH, zwierciadło nawiercone i ustalone, wysadzinowość, przepuszczalność. Opinia z kategorią geotechniczną. Przy II kategorii także dokumentacja badań podłoża i projekt geotechniczny przed PT. | geotechnik |
| B-03, D-17 | Rzędna ±0,00 | Odrzucić 95,55 z koncepcji (inna lokalizacja). Przyjąć roboczo 81,55 m n.p.m. Zrobić niwelację obrysu i pasa 5 m. Decyzję podjąć po opinii; możliwe podniesienie o 0,2–0,4 m na nasypie niewysadzinowym. | geodeta, architekt |
| D-02, D-03 | Intensywność i 70 m² | Wybrać wariant G1–G4 (§3). | inwestor, architekt |
| C-01, C-02 | U ściany i dachu | Ściana: G1 (WF 160 od zewnątrz) albo W-A (ruszt 8 cm od wewnątrz, z przeniesieniem paroizolacji pod boazerię). Dach: D-2 (WF 80 mm nadkrokwiowo, U 0,142–0,147, zarazem pokrycie wstępne przy 16°) albo D-1 (8 cm wełny podkrokwiowo). | architekt |
| C-11, D-15 | EP ≤ 70 | (a) Rekuperacja, pompa ciepła powietrze/woda z c.w.u. i PV 1–2 kWp → EP ≈ 51–67. Albo (b) kominek z płaszczem wodnym lub kocioł na pellet dla ogrzewania i c.w.u. → EP ≈ 59–71. Koza może zostać tylko jako źródło uzupełniające. Jednostka zewnętrzna pompy ciepła ≥ 3 m od granicy. | inwestor, instalator, architekt |
| D-06 | Dostęp do drogi publicznej | Sprawdzić KW: udział w 412/15 i 412/7 albo służebność drogowa. Uzyskać zgodę właścicieli na zjazd z drogi wewnętrznej. | inwestor |

### 4.2. Waga B — rozwiązania w PAB i PT

**Konstrukcja (część A):**
- **System ścian (K-B1).** Koncepcja ma słupki z wpuszczanymi krawędziakami, model ma szkielet z wełną. Decyzję trzeba
  podjąć przed PAB, bo zmienia warstwy przegród. Zalecany szkielet z poszyciem usztywniającym na słupkach co ≤ 0,625 m,
  co jest spójne z G1.
- **Tarcze i stężenia (K-B2, K-B3).**
  - Ściana C ma dziś tylko boazerię, a musi być tarczą: OSB/3 z jednej strony i kotwy do żebra F5.
  - Dach potrzebuje wiatrownic w każdej połaci, jętek 6×14 przy każdej parze krokwi i ciągłego oczepu.
  - Bez tego oczep 14×14 na rozpiętości 8,74 m ma wykorzystanie η = 135 %.
- **Weranda (K-B4, K-B5, K-C5).**
  - Wzdłuż belki B1 weranda jest dziś mechanizmem. Potrzebne są zastrzały w płaszczyźnie B1 i w płaszczyznach bocznych,
    a słupy trzeba liczyć jako przesuwne (η ≈ 33 %).
  - Ssanie dachu werandy jest większe, niż przyjęto (c_p,net średnio −1,55, przy czole −2,06, zamiast −0,9). Potrzebny
    łańcuch połączeń na rozciąganie od krokwi aż do stopy, z kotwą słupa w stopie.
  - Model i koncepcja różnią się frontem werandy (słupy ciągłe vs belka B1 ze stolcami). Trzeba wybrać jedną wersję.
- **Odrywanie dachu głównego (K-B6).** Okapy i wysięgi szczytowe są obciążone ssaniem −0,67 kN/m². Potrzebne są łączniki
  krokwiowe przy każdej krokwi, kotwy podwalin co ≤ 1,5 m i kotwy na unoszenie (hold-down) na końcach odcinków ścian.
- **Komin SL6 (K-B7, C-20).** Koliduje z drugą krokwią od szczytu W. Rozwiązania: wymian z systemowym przejściem przez
  dach izolowany albo przesunięcie komina na x ≈ 0,79.
- **Pomost werandy (K-B9).** Kontrlegary leżą w modelu na płask i mają η = 123 %. Trzeba je postawić na sztorc albo dodać
  środkowy rząd podpór. Legary nie mogą leżeć na podporach słupów.
- **Płatew B6 (K-C1).** Ugięcie jest bliskie l/250. Rozważyć GL28h 20×24.

**Posadowienie (część B):**
- **Głębokość (B-04).** Spód żeber powinien leżeć ≥ 0,90 m poniżej terenu projektowanego (≤ 80,30 m n.p.m.). Dziś zapas
  wynosi 1 cm, przy dokładności rzędnych ±0,1 m.
- **Podpory werandy (B-05, B-06, K-B10).**
  - Bloki 24×24 trzeba zastąpić stopami ≥ 40×40, lepiej 50×50, z trzonem 30×30 i spodem około −1,30.
  - Pobocznica powinna być gładka, a wokół trzonu zasypka niewysadzinowa.
  - Raport konstrukcyjny pominął pomost: z nim η wynosi 50–194 % zależnie od gruntu.
- **Izolacje fundamentu (B-09, C-18).** Papa na płycie musi być połączona z przekładką pod podwaliną i z izolacją pionową
  krawędzi płyty i żeber. Pod płytą potrzebna jest warstwa odcinająca kapilarnie.
- **Odwodnienie (B-10, D-12).**
  - Spadek terenu od budynku i opaska żwirowa.
  - Niecka przechwytująca wodę u podnóża skarpy W, 3,34 m od narożnika NW.
  - Rozsączanie lub retencja po stronie SE, ≥ 3 m od fundamentu, dobrane według opinii.
- **Zbrojenie (B-11).** Żebra potrzebują dołem min. 3Ø12 (A_s,min 3,05 cm²), otuliny 40–75 mm i uziomu fundamentowego.
- **Wariant ocieplonej płyty (B, werdykt pkt 3).** Jeśli opinia potwierdzi wysoką wodę, rozważyć płytę ocieploną od spodu,
  wyniesioną nasypem. Daje ok. 30 % mniej betonu, usuwa mostek na krawędzi i trzyma posadowienie nad wodą.

**Izolacje i energia (część C):**
- **Cokół i drewno przy gruncie (C-04, C-05, B-12, K-B8).**
  - XPS 10 cm na krawędzi płyty i żebrach (R = 2,86) spełnia wymaganie izolacji obwodowej R ≥ 2,0 i redukuje ψ z 0,06 do
    0,014.
  - Podwalina i deska elewacyjna muszą być ≥ 30 cm nad terenem, a dziś są 9–19 cm. Rozwiązania: podnieść ±0,00, obniżyć
    teren albo dać cokół żelbetowy.
  - Kamień tylko na XPS poniżej podwaliny.
- **Styk z pomostem i progi (C-06, B-17).** Szczelina ≥ 20 mm między pomostem a ścianą, obróbka ≥ 15 cm nad pomostem,
  progi DZ1/OD1 uszczelnione EPDM.
- **Przebicia przegród (C-08, C-09, C-10).** Detale w PB:
  - płatwie B4–B6 przez szczyty (czoła cofnąć ≥ 10 cm za krawędź połaci);
  - płatwie werandy B7–B9 przez S0-01 i granica dachu ciepłego i zimnego, czyli najtrudniejszy węzeł (rozważyć
    przerwanie B7–B9 na ścianie);
  - zamknięcie pól międzykrokwiowych nad koroną ścian.
- **Szczelność i paroizolacja (C-13, C-14).**
  - Warstwa instalacyjna od wewnątrz.
  - Pasy PE nad płatwiami ułożone przed montażem krokwi.
  - Próba szczelności n50 ≤ 1,5 h⁻¹ przy rekuperacji.
  - Przy dociepleniu od wewnątrz (W-A) paroizolację przenieść pod boazerię.
- **Elewacja i dach.**
  - Pustka wentylowana ściany (C-15) z wlotami, wylotami i siatkami.
  - Kontrłaty dachu ≥ 40 mm (C-16).
  - Kosze ze spadkiem 12° na pełnym deskowaniu (C-19).
- **Pokrycie (C-17).** Karpiówka w koronkę przy 16° jest zwykle poniżej spadku regułowego producentów (≈ 30°). MPZP nie
  ma tu ograniczeń. Trzeba wybrać jedno:
  - dachówkę dopuszczoną przez producenta przy 16°;
  - karpiówkę na pełnym deskowaniu ze szczelnym pokryciem wstępnym (np. WF z D-2), jeśli producent to dopuszcza;
  - blachę w odcieniu czerwieni (dopuszczona przez MPZP).
- **Stolarka (C-12).** U_w ≤ 0,9 (dziś OK2 ma ≈ 1,1), drzwi ≤ 1,3, klasa szczelności 3. Okna E i W potrzebują osłon
  zewnętrznych, żeby spełnić g ≤ 0,35. Zacienienie okien S przez werandę trzeba wykazać.
- **Wentylacja (C-21).** Zalecana rekuperacja z czerpnią i wyrzutnią poza połacią. Kominek musi mieć zewnętrzne
  doprowadzenie powietrza do spalania.

**Procedura i zagospodarowanie (część D):**
- **Warunki techniczne (D-07).** Trzeba wybrać zestaw WT — szczegóły w §5.
- **Ścieki (D-09).** Wyłącznie szczelne szambo ≤ 10 m³: ≥ 5 m od okien i drzwi, ≥ 2 m od granicy, z dojazdem. Plan nie
  dopuszcza przydomowej oczyszczalni.
- **Przyłącza (D-10, D-11).** Warunki przyłączenia wody (gmina lub ZGK, od 412/7) i energii (Enea, nN do złącza
  w narożniku SE). Uzgodnienie linii SN nie jest potrzebne.
- **Zagospodarowanie (D-13, D-14).** Co najmniej 1 miejsce postojowe ≥ 3 m od granicy (chyba że droga ma oznaczenie „dr”).
  Miejsce na odpady: przy nowych WT ≥ 10 m od okien i ≥ 3 m od granicy.
- **Projektanci (D-18).** Architekt z uprawnieniami bez ograniczeń. Konstruktor bez ograniczeń, jeśli opinia wykaże
  warunki złożone.

### 4.3. Waga C (wybrane)

- **Obciążenia klimatyczne (K-C7).** Strefy I/I/I potwierdzone (śnieg, wiatr, przemarzanie).
- **Ochrona ppoż. (K-C8, D-08).** Klasa ZL IV, bez wymagań odporności ogniowej. W PAB podać klasy reakcji na ogień
  okładzin.
- **Strefa klimatyczna (C-24).** Prawdopodobnie strefa I (θ_e = −16 °C), do potwierdzenia. Obciążenie cieplne domu po
  poprawkach: ≈ 1,8–2,9 kW.
- **Archeologia, środowisko, radon (D-25, D-26, B-18).**
  - Działka leży poza strefą archeologiczną, ale stanowisko jest 13 m dalej. Rozważyć zapytanie do konserwatora zabytków.
  - Decyzja środowiskowa nie jest potrzebna.
  - Szczelne szambo wymagane ze względu na zbiornik wód podziemnych (GZWP).
  - Sprawdzić wykaz gmin zagrożonych radonem.
- **Świadectwo energetyczne (C §6).** Prawdopodobnie niewymagane, bo PU < 50 m². Nie zwalnia to z wykazania EP i U
  w projekcie.
- **Taras zadaszony jako osobny obiekt (D-29).** Taras naziemny zadaszony ≤ 35 m² nie wymaga zgłoszenia (art. 29 ust. 2
  pkt 31). Tutaj nie ma to zastosowania, bo dach werandy jest częścią więźby domu.

---

## 5. Rozbieżności między częściami audytu i ich rozstrzygnięcie

| Temat | Rozbieżność | Rozstrzygnięcie |
|---|---|---|
| Reżim WT | Część C liczyła według WT z 2002 r. (t.j. Dz.U. 2022 poz. 1225, „WT 2021”). Części B i D stosują nowe WT. | **Nowe WT: rozp. MFiG z 20.11.2026, Dz.U. 2026 poz. 1579, ogłoszone 30.11.2026, w mocy od 1.12.2026** (§ 395; sprawdzone w tekście aktu). Dawne WT można stosować tylko na podstawie oświadczenia inwestora z art. 102a PB, przez 18 miesięcy od 20.09.2026 (do ok. 20.03.2028). § 394 nowych WT dotyczy tylko spraw wszczętych wcześniej. **Wymagania U (0,20 / 0,15 / 0,30; okna 0,9; drzwi 1,3) i EP ≤ 70 są w obu aktach takie same**, więc ustalenia C pozostają aktualne, zmienia się tylko numeracja paragrafów. Różnice praktyczne: miejsce na odpady (nowe WT: ≥ 10 m od okien) i izolacja obwodowa podłogi R ≥ 2,0 (spełni ją XPS 10 cm z C-04). Etykiety „WT 2021” w modelu i README trzeba zaktualizować w wersji v0.3. |
| Podpory werandy | Raport konstrukcyjny podaje η = 33 %, część B 50–194 %. | Raport pominął pomost i mimośród. Obowiązuje część B: stopy ≥ 40×40, lepiej 50×50 (η ≈ 47 % nawet przy φ 28° i wodzie). |
| Ssanie dachu werandy | Raport: c_f −0,9. Część A: c_p,net −1,55 (czoło −2,06). Część B: −1,5. | Przyjąć wartości z części A (weranda działa jak okap przy ścianie). Łańcuch kotwień z K-B5 i stopy z B-05 dają zapas także przy wyporze wody. |
| Waga opinii geotechnicznej | Raport konstrukcyjny (ustalenie 8): C. | Podniesiona do **A**: jest obowiązkowa w PAB i są przesłanki warunków złożonych. |
| Pomost | Model: kontrlegary 10×5 na płask. Koncepcja: 5 cm szerokości (na sztorc). | Na sztorc lub z dodatkowym rzędem podpór (K-B9). Model do poprawy. |
| Linia SN 15 kV | Model i README podawały napowietrzną linię SN z pasem 15 m. | Mapa DXF ma tylko kabel nN (warstwa GULEPR, opis „eN”) i złącze „e”. **Poprawiono w tej rewizji** (`buduj_model.py`, `dzialka.yaml`, README). Uzgodnienie z Enea dotyczące SN jest zbędne. |
| ±0,00 | Koncepcja: 95,55. Model: 81,55. | 81,55 (PL-EVRF2007-NH z mapy) roboczo. Ostateczna wartość po opinii i niwelacji. |

---

## 6. Plan działań — w kolejności

**Etap 0 — decyzje inwestora** (tydzień):
1. Ścieżka zgłoszenia: **pkt 1** (zalecana) albo 1a.
2. Wariant geometrii G1–G4 (§3) i docieplenie ścian (od zewnątrz albo od wewnątrz).
3. System ścian: szkielet z poszyciem usztywniającym (zalecany) albo słupki z krawędziakami (K-B1).
4. Źródło ciepła i c.w.u. (C-11): pompa ciepła z rekuperacją i PV albo biomasa z płaszczem wodnym.
5. Pokrycie dachu przy 16° (C-17).
6. Warunki techniczne: nowe (domyślnie) albo dawne z oświadczeniem z art. 102a.

**Etap 1 — dane wejściowe** (2–6 tygodni, równolegle):

7. Mapa do celów projektowych z klauzulą, uzupełniona o wodociąg (geodeta). Do tego niwelacja obrysu i pasa 5 m.
8. Badania podłoża i opinia geotechniczna z kategorią (B-01). Pomiar wody najlepiej w okresie wysokich stanów.
9. Księga wieczysta: dojazd 412/15 i 412/7. Wypis z EGiB: oznaczenie „dr” dróg i klasy gleb.
10. Wnioski o warunki przyłączenia: Enea (nN) oraz gmina lub ZGK (woda).

**Etap 2 — korekta modelu (v0.3).** Model jest jedynym źródłem rysunków, więc wprowadzić do niego:
- geometrię według wybranego wariantu;
- warstwy SZ1 i DSP1;
- posadowienie według opinii, w tym stopy werandy;
- cokół ≥ 30 cm;
- stężenia, zastrzały i jętki;
- pomost na sztorc;
- komin z wymianem;
- stolarkę z U_w i osłonami;
- elementy PZT: szambo, parking, odpady, rozsączanie, przyłącza, wiata lub budynek gospodarczy w G2/G4;
- aktualizację etykiet WT.

**Etap 3 — projekt budowlany:**
11. PZT na mapie z zestawieniem wskaźników MPZP, z wykazaną **intensywnością**, obszarem oddziaływania i rzędnymi.
12. PAB: opis z charakterystyką energetyczną i ekologiczną, opinia geotechniczna, sposób posadowienia, ppoż., dostępność.
13. Oświadczenia projektantów, kopie uprawnień i zaświadczeń z izby (albo wpis w CRUB).

**Etap 4 — zgłoszenie** do Starosty Świebodzińskiego, papierowo albo przez e-Budownictwo:
14. Złożyć zgłoszenie z oświadczeniem o prawie do dysponowania nieruchomością. W pkt 1 odczekać 21 dni albo uzyskać
    zaświadczenie z art. 30 ust. 5aa. Budynek gospodarczy (G2/G4) zgłosić równolegle.

**Etap 5 — przed rozpoczęciem robót:**
15. Projekt techniczny:
    - konstrukcja z obliczeniami (lista w A, Obliczenia pkt 12);
    - instalacje;
    - charakterystyka energetyczna;
    - przy II kategorii także dokumentacja geotechniczna.
16. Kierownik budowy i dziennik (EDB) — w pkt 1.
17. Zawiadomienie PINB z oświadczeniem projektanta o PT.
18. Wytyczenie geodezyjne budynku.

**Etap 6 — po budowie:**
19. Inwentaryzacja geodezyjna.
20. Zawiadomienie o zakończeniu budowy (art. 54).

---

## 7. Czego audyt nie rozstrzyga (do potwierdzenia)

- **Orzecznictwo o werandach.** Czy zadaszona weranda na słupach wlicza się do powierzchni zabudowy przy pkt 1a.
  Orzecznictwo NSA/WSA jest niejednolite, a bazy CBOSA nie sprawdzono. Przy zalecanym pkt 1 sprawa jest bez znaczenia.
- **Definicje upzp.** Czy definicje z art. 2 pkt 31–33 upzp (reforma 2023) stosuje się do planu z 27.06.2022.
  Rozstrzygnięcie nie zmienia wniosku, bo w każdej praktyce weranda bez ścian nie jest kondygnacją.
- **Normy i formularze.** Polska wersja PN-ISO 9836:2022 oraz aktualne oznaczenie formularza e-Budownictwo dla pkt 1a.
- **Numeracja paragrafów.** Odwołania do paragrafów WT w częściach A i C trzeba przenieść na nowe WT, jeśli inwestor nie
  wybierze dawnych.
- **Dane producentów i mapy:**
  - minimalny spadek karpiówki;
  - deklaracje płyt WF, OSB i DWD jako poszycia usztywniającego;
  - strefa klimatyczna i stacja meteorologiczna do obliczenia EP;
  - wykaz gmin zagrożonych radonem.
- **Szacunki audytu.** Wszystkie szacunki (U dla G1, EP, siły od wiatru, nośność podpór) są orientacyjne i podlegają
  obliczeniom w PB i PT.
