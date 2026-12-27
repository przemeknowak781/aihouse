# Dom w Krzemowej Dolinie — model 3D i rysunki z modelu

Działka nr **412/189**, obręb Mostki, gm. Lubrza (MPZP: MN1). Budynek mieszkalny jednorodzinny, parterowy, szkieletowy.

**Stan opracowania: wersja 0.7 (2026-12-27).** Wprowadzono wszystkie uwagi Inwestora z 19–20.12.2026 z pełnego pliku PDF
z adnotacjami: dach 40° z blachy antracytowej, wyższe ściany, dach tarasu 6°, okno stałe nad blatem kuchni, stolarka PVC;
wcześniej, w v0.6: dłuższy dom, taras 4 m, koza na środku, nowy układ okien i drzwi, nowe miejsce domu na działce
(odczyt uwag: [`audyt/uwagi_2012.md`](audyt/uwagi_2012.md), zgodność z przepisami: [`audyt/audyt_v07.md`](audyt/audyt_v07.md)
i [`audyt/audyt_v06.md`](audyt/audyt_v06.md)).
Opracowanie jest modelem koncepcyjnym i nie zastępuje projektu budowlanego ani projektu konstrukcji.

**Zgłoszenie.** Dom: art. 29 ust. 1 pkt 1 PB. Taras zadaszony ma teraz 43,05 m², więc też wymaga zgłoszenia
(art. 29 ust. 1 pkt 22 lit. b PB) — można złożyć je razem. Warunki, które wcześniej blokowały zgłoszenie, są spełnione:
- intensywność zabudowy wynosi 0,056 (wymagane ≥ 0,05);
- U ściany wynosi 0,16, a U dachu 0,14;
- EP wynosi 63,3 (wymagane ≤ 70).

Do złożenia zgłoszenia brakuje jeszcze:
- opinii geotechnicznej;
- mapy do celów projektowych z klauzulą;
- PAB;
- potwierdzenia dostępu do drogi w księdze wieczystej.

Szczegóły zawiera [`audyt/korekty_v03.md`](audyt/korekty_v03.md).

## Źródła (folder Google Drive „Krzemowa dolina”)
* `Adobe Scan 11 lis 2026.pdf` — rysunki podobnego rozwiązania, wskazane przez Inwestora jako wzór konstrukcji i wnętrza:
  rzut parteru, fundamenty, więźba, przekrój, elewacje S/W/E, instalacje. Ten sam plik jest pod linkiem Adobe
  z 06.12.2026.
* `20261113_180156.jpg` — szkic perspektywiczny; `IMG-20261113-WA0032(1).jpg` — zdjęcie referencyjne (dom z werandą).
* `Adobe Scan 13 lis 2026.pdf` — wypis i wyrys z MPZP.
* `Mostki 412-189 dxf.rar` — mapa do celów projektowych (DXF): obrys działki, rzędne terenu, kabel elektroenergetyczny nN
  i złącze w narożniku SE. Linii SN na mapie nie ma.

## Model (jedno źródło prawdy)
* `tools/krzemowa_dolina/buduj_model.py` to model parametryczny; wszystkie wymiary są w nagłówku skryptu. Skrypt zapisuje
  `model/krzemowa_dolina/{budynek,dzialka,arkusze,arkusze_pzt,wyposazenie}.yaml`. Schemat opisuje
  `docs/SCHEMAT_MODELU.md` (dach: §11, płyta ocieplona, pomost i PZT: §13).

| parametr | wartość |
|---|---|
| wymiary | 10,29 × 6,54 m po licach elewacji (10,00 × 6,25 po licach konstrukcji); taras (obiekt odrębny) 10,29 × 3,98 m, zadaszenie 11,21 × 4,29 m |
| ściany zewn. SZ1 | 40,3 cm: boazeria 20, ruszt instalacyjny 25, OSB/3 15, szkielet 6×14 C24 co ≤ 0,625 m z wełną 14, **WF 160**, pustka wentylowana 25, deska elewacyjna 18 — U = 0,16 |
| ściana C (oś C) | nośna, szkielet 14×14 z OSB/3 (tarcza) — gr. 17,9 cm, podpiera płatwie |
| dach | dwuspadowy **40°**, blacha na rąbek stojący, antracyt, na macie i deskowaniu 25 mm (kontrłaty 40); WF 80 nadkrokwiowo, krokwie 8×20 z wełną 20 — U = 0,14; okap +3,48, kalenica +6,61; 2 okna połaciowe 78×140 nad pokojem 2, płotki przeciwśniegowe na obu połaciach |
| więźba | płatew kalenicowa 12×20 C24, płatwie pośrednie **20×24 GL28h** (przęsła 5,59 i 4,15 m), krokwie 8×20 C24 co 0,89 m; słupki 14×14 w szczytach A, D i w ścianie C |
| taras zadaszony | obiekt odrębny, **zgłoszenie**: 2 rzędy po 4 słupy 14×14 na stalowych podstawach; belki podłużne 14×20 (B1, B7), poprzeczne 14×18 (B2, B3, B8, B9); krokwie 8×16 co ≈ 0,64 m, blacha na rąbek antracytowa, 6°; tylna krawędź 10 cm pod okapem domu, bez styku; pomost 40,95 m² + 3 stopnie 12/35 cm = 43,05 m² |
| pomieszczenia — wysokość | pokoje i kuchnia 3,69–4,89 m (skosy do płatwi pośrednich, między nimi płasko), łazienka 2,70 m z półką techniczną nad stropem |
| posadowienie | **płyta fundamentowa ocieplona** ŻB 20 cm na XPS 2×10 i pospółce 30 cm, krawędź XPS 10, opaska przeciwmrozowa XPS 10 × 0,70 m; stopy słupów tarasu 125×125×30 i 135×135×30 (przód), 160×60×30 i 220×60×50 (tył), trzony 30×30; stopy pomostu 40×40 (spód −1,40) |
| ±0,00 | **81,80 m n.p.m.**; teren istniejący przy budynku 81,2–81,6, projektowany 81,35 (−0,45) |
| pomieszczenia — powierzchnia | pokój dzienny z holem 19,11 · kuchnia 7,60 · łazienka 3,80 · pokój 1 11,15 · pokój 2 11,19 m² (PU 52,85 m²) |
| zabudowa / kubatura | budynek 67,26 m² (limit 70) / 371,9 m³; intensywność 0,056; wysokość wg § 6 WT 7,15 m; PBC 1036,63 m² (86,4 %) |
| położenie | północna część działki, równolegle do drogi 412/15: ściany 4,05 m od granicy N, 12,11 m od W, 17,38 m od S, 11,77 m od E |
| instalacje (energia) | pompa ciepła powietrze–woda R290, rekuperacja ≈ 200 m³/h (czerpnia na dachu), PV 8 × 430 Wp = 3,44 kWp, zasobnik c.w.u. 150 l; koza jako źródło uzupełniające |

### Zmiany w wersji 0.7 — pozostałe uwagi z pliku PDF Inwestora (2026-12-27)
1. **Dach domu 40°** (v0.6: 30°) i **blacha na rąbek, antracyt** na domu i tarasie (v0.6: dachówka czerwona, blacha
   czerwonobrązowa). Kalenica +6,61, wysokość wg WT 7,15 m.
2. **Dach tarasu 6°** (v0.6: 3°), jak na szkicu. Ściany wyższe o 0,36 m, żeby zmieścił się pod okapem. Kąt zmienia
   parametr `TAR_KAT`, a wysokość ścian `Z_KR0`: 3,31 dla 3°, 3,52 dla 6°, 3,80 dla 10°.
3. **Okno kuchni N: stałe 210/60**, jedna tafla między blatem a szafkami wiszącymi.
4. **Okna i drzwi z PVC** w okleinie antracytowej, drzwi tarasowe z zamkiem na klucz.
5. **PV 8 modułów** zamiast 6 — wyższy dom zużywa więcej ciepła (EP bez tej zmiany: 69,3).
6. **Konstrukcja:** podwójne słupki w szczytach powyżej 5,0 m, większe środkowe stopy tarasu.
7. **Rekuperator** zostaje; warianty bez niego są w `audyt/uwagi_2012.md`, pkt 2.
8. **Skutki:** EP 63,3, EU 81,6, Φ_HL 2,21 kW, kubatura 371,9 m³; PU, Pz i PBC bez zmian.

Silnik: opcje arkusza przekroju `osie_bez_opisow` (opis warstw nie zasłania kółek osi), `osie_do` (kółka osi nad dachem)
i `wysokosc_pod_skosem` (wysokość pomieszczenia mierzona do sufitu w miejscu wymiaru).

### Zmiany w wersji 0.6 — uwagi Inwestora z 20.12.2026 (2026-12-27)
Pełna tabela oznaczeń, odczytów i odstępstw jest w `audyt/uwagi_2012.md`. Najważniejsze:
1. **Dom dłuższy o 1 m** — pokoje po ok. 11,2 m².
2. **Dach 30° zamiast 16°, ściany wyższe o 0,80 m** — kalenica +5,40 (było +3,65). Kąt zmienia parametr `KAT` w skrypcie modelu.
3. **Taras 4 m** — dach pod okapem domu; ponad 35 m², więc wymaga zgłoszenia.
4. **Koza i komin na środku domu** — czerpnia rekuperatora przeniesiona na dach, okładzina niepalna na ściance łazienki.
5. **Okna i drzwi** — S: okno, drzwi dwuskrzydłowe 200, okno pokoju 2; W: okno kuchni i drzwi 110 otwierane na zewnątrz;
   N: okno kuchni 210/75; E: tylko okno pokoju 1. Okno E pokoju 2 usunięte, w zamian dwa okna połaciowe (§ 53 WT).
6. **Nowe miejsce domu na działce** — północna część, przy linii zabudowy. Odległości od granic W i S przekraczają 12 m.
7. **Skutki:** EP 64,2 (było 61,0), EU 73,3, Φ_HL 2,05 kW, PU 52,85 m², Pz 67,26 m², PBC 86,4 %.

Rozszerzenia silnika `lamela`: okna połaciowe (model, rzuty, elewacje, IFC, energia), drzwi przeszklone, śnieg i wiatr na
stromszym dachu w weryfikacji, krótkie opisy nawierzchni na planie (`docs/SCHEMAT_MODELU.md`, §3 i §11).

### Zmiany w wersji 0.5 — audyt zgodności z WT 2026 (2026-12-18)
Inwestor zauważył, że drzwi WC otwierają się do środka. Pełny audyt projektu według nowych WT (Dz.U. 2026 poz. 1579)
— 177 wymagań, z odpowiednikami w dawnych WT — jest w `audyt/audyt_zgodnosci_v05.md` (+ PDF, załączniki P, A, B, C).
Wszystkie 11 niezgodności v0.4 usunięto:
1. **Drzwi łazienki** otwierane na zewnątrz, z otworami ≥ 0,022 m² w skrzydle (§ 74; dawne § 79).
2. **Okno W pokoju dziennego** 180/210 jako drzwi przesuwne HS — zadaszenie tarasu przesłania okno S (§ 12),
   więc oświetlenie 1:8 (§ 53) zapewniają okna W i kuchni: 1:6,8.
3. **Drzwi wejściowe** 110/210 (≥ 0,90 m w świetle ościeżnicy — § 58); **stopnie** 3 × 12/35 cm (§ 64 ust. 3).
4. **Ściany łazienki** z płytkami do ≥ 2,0 m (§ 72).
5. **Podjazd** 3,0 m (§ 13 ust. 4), **miejsce postojowe** ≥ 3 m od granicy (§ 16); szambo opróżniane z drogi 412/7.
6. **Czerpnia** na ścianie S w narożniku SE (≥ 8 m od komina, wywiewki, odpowietrzenia szamba, odpadów; ≥ 4 m od
   MP1), **wyrzutnia** na ścianie N (≥ 3 m od okna kuchni), wywiewka kanalizacyjna przez połać N (§ 151–152).
7. **Koza i komin** w pokoju dziennym między płatwiami B5 i B6 — ≥ 0,30 m od drewna (§ 277), koza ≥ 1,1 m od ścian,
   komin izolowany od wylotu kozy, wylot 0,45 m nad kalenicą; sofa naprzeciw kozy.
8. **Zacienienie okna S** przez zadaszenie tarasu — poprawiony moduł `lamela.obliczenia.energia.bryla` (zadaszenie
   odsunięte ≤ 1 m od lica = okap do dalszej krawędzi): g·F_sh = 0,18 ≤ 0,35.
9. **U dachu** z zapasem na łączniki WF 80: wełna λ ≤ 0,033 → U = 0,142.

Skutki: EP 61,0 (było 58,7 — realne zacienienie okna S i większe okno W), Φ_HL 1,64 kW, PBC 1047,79 m² (87,3 %),
taras ze stopniami 34,51 m² (≤ 35). Do rozstrzygnięcia w PAB (rozdz. 3–4 audytu) m.in.: **klasa EI 30 ścian SZ1**
(od niej zależy odległość ppoż. 6 m zamiast 12 m od granicy S — ściana stoi 8,98 m), odległość od lasu, dobór kozy
i komina, szafa techniczna na zasobnik i moduł PC, ławy kominiarskie i punkty kotwiące, instalacje elektryczne i PV.
Obliczenia kontrolne: `tools/krzemowa_dolina/audyt_przepisy.py` → `audyt/zgodnosc_obliczenia.md`.

### Zmiany w wersji 0.4 — taras zadaszony (2026-12-12)
Inwestor chce taras na całą szerokość elewacji, jak na swojej wizualizacji. Taras zaprojektowano jako **przydomowy
taras naziemny zadaszony** — obiekt odrębny od budynku, zwolniony z pozwolenia i zgłoszenia (art. 29 ust. 2 pkt 31
lit. b PB: powierzchnia zabudowy ≤ 35 m² i powierzchnia dachu ≤ 35 m²). Dzięki temu nie wchodzi do powierzchni
zabudowy budynku (60,72 m² bez zmian).
1. **Taras:** pomost 9,29 × 3,58 m + stopnie = 33,97 m²; dach jednospadowy 5°, 10,21 × 3,30 m = 33,68 m² w rzucie,
   33,8 m² w połaci. Zapas do 35 m²: 1,0 m² (pomost) i 1,2 m² (dach).
2. **Odrębność konstrukcyjna:** własne słupy, belki, zastrzały i stopy; pomost 2 cm od ściany; krawędź dachu 0,16 m
   przed okapem domu (rynna domu i rynna tarasu osobno); żadnych połączeń z budynkiem.
3. **Dach domu:** zniknęła weranda z dachem poprzecznym i koszami — połacie N i S są ciągłe, szczyt S0-01 ma zwykłą
   koronę. PV (6 modułów) na ciągłej połaci S. Kubatura brutto 202,4 m³ (było 196,0: przestrzeń pod dawnymi połaciami
   werandy nad szczytem nie była liczona — teraz dach ciągły).
4. **MPZP:** § 6 ust. 2 wyłącza połacie nad tarasami z wymagań geometrii dachu; pokrycie czerwonobrązowe mieści się
   w § 6 ust. 1 pkt 1 lit. b. Linia zabudowy (4 m od KDW) dotyczy strony N — taras jest od S.
5. **Odległości od granicy S:** zadaszenie 5,06 m, pomost 5,37 m, stopnie 4,78 m (ściany 8,98 m).
6. **PZT:** PBC 1052,59 m² (87,7 %); dojście z płyt do stopni tarasu (U3), żwir pod pomostem (U7), kolektor deszczowy
   i studzienki SD1/SD2 przesunięte przed taras.
7. **Energia:** EP 58,7 (było 60,5), EU 62,0, EK 38,9, Φ_HL 1,62 kW — zniknęły kosze i szczyt pod werandą, zadaszenie
   tarasu liczone tylko jako element zacieniający okna S.
8. **Rzut dachu (silnik):** strzałki spadku z kątem, rzędne okapów i kalenicy/krawędzi górnej, etykieta dachu.
9. **Konstrukcja tarasu po weryfikacji:** stopy słupów ŻB 100×100×30 (ssanie wiatru na zadaszenie), belki poprzeczne
   14×20 w każdej ramie, stopnie z bloków kamiennych; wszystkie pozycje spełnione (szczegóły niżej).

Gdyby taras miał być większy niż 35 m² (przy dachu ≤ 50 m²), wymaga zgłoszenia (art. 29 ust. 1 pkt 22 PB).

### Zmiany w wersji 0.3 (po audycie przed zgłoszeniem)
1. **Ściany docieplone od zewnątrz (wariant G1).** Płyta WF 160 zastępuje DWD 16, a od wewnątrz jest OSB/3 15 (tarcze,
   szczelność). Obrys po licach elewacji ma 60,72 m², więc intensywność wynosi 0,0506 ≥ 0,05. U ściany = 0,156.
2. **Dach z WF 80 nadkrokwiowo.** Płyta tworzy też szczelne pokrycie wstępne pod membraną; kontrłaty mają 40 mm. U dachu
   = 0,146. Karpiówkę (spadek regułowy ≈ 30°) zastąpiła dachówka płaska zakładkowa dopuszczona dla 16°.
3. **Płatwie pośrednie GL28h 20×24.** Mają mniejsze ugięcie płatwi B6, która niesie sufit.
4. **Płyta fundamentowa ocieplona.** Płyta leży na nasypie, ±0,00 podniesiono z 81,55 na 81,80, a żebra usunięto.
   Drewno jest ≥ 35 cm nad terenem, izolacja obwodowa ma R = 2,94.
5. **Weranda.** Słupy stoją na stalowych podstawach na stopach 50×50 (spód −1,40). Kontrlegary pomostu są na sztorc,
   a między pomostem a ścianą jest szczelina 2 cm.
6. **Komin kozy** jest w polu między krokwiami. **Okna** są drewniane, trzyszybowe (U_w ≤ 0,82), a okna E i W mają
   okiennice.
7. **Energia: EP = 60,5 ≤ 70** dzięki pompie ciepła, rekuperacji, PV 2,58 kWp i zasobnikowi klasy A. Obliczenia są
   w `energia/`.
8. **PZT (nowe arkusze KD-PZT-01…03).** Elementy zagospodarowania:
   - teren projektowany;
   - zjazd z drogi wewnętrznej 412/7;
   - miejsce postojowe, osłona na odpady (≥ 10 m od okien);
   - szczelny zbiornik na ścieki;
   - niecki chłonne i odwodnienie;
   - przyłącza;
   - pompa ciepła ze strefą R290;
   - tabela wskaźników MPZP i odległości od granic.

Wersja 0.2 (2026-12-07, po weryfikacji konstrukcyjnej) wprowadziła:
- więźbę płatwiowo-kleszczową jak w koncepcji;
- płatwie pośrednie z drewna klejonego bez słupka w osi B;
- nośną ścianę C;
- szczyt S0-01 pod dachem werandy;
- poprawki werandy.

## Wyniki
* **`opracowanie/Dom_w_Krzemowej_Dolinie_koncepcja.pdf`** — opracowanie do przekazania (29 stron, zakładki, klikalny
  spis zawartości) w układzie dokumentacji projektowej:
  1. strona tytułowa z metryką (zamierzenie, lokalizacja, kategoria, stadium) i pustą tabelą podpisów; spis zawartości;
  2. I. część opisowa (`opracowanie/opis_opracowania.md`) — rozdziały 1–8, tabele numerowane, wyliczenia „1)”;
  3. II. część rysunkowa — wykaz rysunków i arkusze KD-PZT-01…03, KD-AR-01…09 w formatach oryginalnych;
  4. III. załączniki — załącznik nr 1: obliczenia z zakresu fizyki budowli i charakterystyki energetycznej, składane
     z modelu i `energia/wyniki.json` (wykres bilansu rysowany czarno-biało z `EP_miesiecznie`).

  Skład: A4, Liberation Sans 10 pt, tekst justowany, margines na oprawę 25 mm, nagłówek stron, numeracja
  „Strona X z Y” (bez strony tytułowej i arkuszy rysunkowych), twarde spacje (liczba–jednostka, „=”, jednoliterowe
  spójniki). Bez materiałów roboczych (weryfikacja konstrukcyjna, audyt, korekty zostają w repozytorium), bez odwołań
  do plików i identyfikatorów ustaleń; pola bez danych (inwestor, jednostka projektowa, projektanci) są puste.
  Arkusze generuje się w trybie `wspolne.wydanie: true` (`arkusze.yaml`, `arkusze_pzt.yaml`): bez notki o źródle,
  kodów materiałów i kolorów hex w legendach; tabela zmian w tabliczce (rew. 0–4).
* **`rysunki/`** — 9 arkuszy (DXF, PDF, PNG; rewizja 4) i `tom_widoki.pdf` ze spisem rysunków:
  * KD-AR-01…08: rzut parteru, rzut dachu, przekroje A-A i B-B, 4 elewacje (1:50);
  * KD-AR-09: wizualizacje — 3 widoki fotorealistyczne i aksonometria rozwarstwiona.

  Elewacje pokazują podział deski elewacyjnej. Rzut pokazuje deski pomostu i stopni.
* **`rysunki_pzt/`** — projekt zagospodarowania terenu, `tom_PZT.pdf`:
  * KD-PZT-01 — plan zagospodarowania 1:500, z wskaźnikami MPZP, odległościami od granic i obszarem oddziaływania;
  * KD-PZT-02 — plan szczegółowy 1:200, z wymiarami i rzędnymi terenu projektowanego;
  * KD-PZT-03 — rysunek koordynacyjny uzbrojenia 1:200.
* **`energia/`** — fizyka budowli i charakterystyka energetyczna, zestawienie `00_zestawienie.md`:
  * U przegród;
  * grunt;
  * g okien;
  * mostki;
  * Glaser;
  * ciągłość warstw;
  * wentylacja;
  * Φ_HL = 2,21 kW;
  * EP;
  * analiza alternatyw.
* **`model_3D/`**:
  * `krzemowa_dolina.glb` (podgląd 3D) i `obj/`;
  * `krzemowa_dolina.ifc` (IFC4 do ArchiCAD/Revit/BlenderBIM, georeferencja PL-2000/5);
  * `rendery/` (szybkie rendery robocze).
* **`wizualizacja/`** — wizualizacje fotorealistyczne (opis niżej).
* **`konstrukcja/weryfikacja_spojnosci_konstrukcyjnej.{md,pdf,json}`** — weryfikacja spójności konstrukcyjnej (opis niżej).
* **`audyt/`** — audyt przed zgłoszeniem i korekty v0.3 (opis niżej).

## Weryfikacja spójności konstrukcyjnej (`konstrukcja/`)
Skrypt `tools/krzemowa_dolina/weryfikacja_konstrukcji.py` sprawdza model i koncepcję na trzech poziomach:
1. **Spójność geometryczna modelu:**
   - oparcia słupów, belek i ścian;
   - korony ścian pod krokwiami;
   - podparcie ścian nośnych przez płytę;
   - punkty podparcia płatwi nad otworami;
   - posadowienie.
2. **Zgodność modelu z koncepcją:** ustrój dachu odczytany z więźby i przekroju, przekroje, rzędne, podparcia.
3. **Orientacyjna nośność ustroju odczytanego z modelu** wg PN-EN 1995-1-1: przekroje, klasy drewna i podpory pochodzą
   z `budynek.yaml`. Skrypt liczy:
   - belki ciągłe metodą MES;
   - łańcuch reakcji: krokwie → płatwie → słupki → nadproża i fundamenty;
   - warianty płatwi pośrednich.

Wynik dla wersji 0.7:
* **Kontrole modelu:** 125 OK, 8 uwag, 0 błędów. **Pozycje statyczne:** 47, wszystkie spełnione.
* **Ustalenia:** 0 krytycznych (A), 7 istotnych (B), 6 drobnych (C).
* **Wykorzystanie — dom:** płatwie pośrednie GL28h 20×24 37 %; płatew kalenicowa 51 %; krokwie 9 %; słupki szczytu na
  wiatr 95 % (pojedyncze do 5,0 m, wyższe podwójne); tarcze OSB/3 74 % i 46 %; docisk płyty do XPS 84 %.
* **Wykorzystanie — taras** (śnieg z zaspą i zsuwem z dachu domu, wiatr φ = 1): krokwie 8×16 68 %; belki B1 / B7
  47 % / 51 %; słupy 14×14 ≤ 93 %; zastrzały 16 % / 76 %; kotwy 59 %; docisk stóp 42 %; odrywanie stóp 59 %, a przy wodzie
  gruntowej w poziomie terenu 97 %; pomost ≤ 55 %, jego stopy 72 %.

Do rozstrzygnięcia w projekcie konstrukcji (ustalenia B i C raportu):
* łańcuch kotwień na ssanie zadaszenia: łączniki krokwiowe, B1/B7 ↔ słup, słup ↔ podstawa, kotwy wklejane wg ETA;
* zastrzały i belki poprzeczne — zastrzały są tylko w wizualizacji i obliczeniach, bo schemat modelu nie obsługuje
  elementów pochyłych;
* węzły: belki poprzeczne przy słupach tylnych (kleszcze albo wrąb — w modelu przekroje nachodzą), wieszaki na B1;
* stopy tylne FS5–FS8 przy krawędzi płyty domu — wykonać przed nasypem i płytą;
* mocowanie płotków przeciwśniegowych do rąbków blachy na obu połaciach domu;
* stolce na nadprożach, kotwy tarcz i rozstaw gwoździ OSB;
* ścianki S0-07 i S0-08 pod płatwią: szczelina i mocowanie przesuwne;
* opinia geotechniczna z poziomem wody gruntowej (od niej zależy też wielkość stóp tarasu).

Ogólny silnik `lamela.obliczenia.konstrukcja` dotyczy budynków murowano-żelbetowych i do tego domu się nie stosuje
(uzasadnienie w §6 raportu). Raport nie zastępuje projektu konstrukcji.

## Audyt zgodności z przepisami (`audyt/audyt_zgodnosci_v05.*`, `audyt/audyt_v06.md`, `audyt/audyt_v07.md`, `audyt/zgodnosc/`)
* `audyt_v07.md` — uzupełnienie dla v0.7: wielkości kontrolne, korekty konstrukcji, sprawy E-10…E-14;
* `audyt_regresji_v06.md` — porównanie v0.6 z v0.5: silnik na innych projektach, wcześniejsze ustalenia, dokumenty;
* `audyt_v06.md` — uzupełnienie po uwagach Inwestora: tryb dla tarasu, wielkości kontrolne v0.6, nowe sprawy do potwierdzenia;
* `audyt_zgodnosci_v05.md` / `.pdf` — wynik, niezgodności v0.4 i korekty v0.5, sprawy do potwierdzenia i do PAB,
  różnice nowe/dawne WT, aktualizacja MPZP i PB;
* `zgodnosc/` — załączniki z pełnymi listami (P: pomieszczenia, oświetlenie, wejście, schody; A: zagospodarowanie,
  wymagania ogólne, bezpieczeństwo użytkowania; B: instalacje, higiena, hałas; C: ppoż., energia, PV) i PDF;
* `zgodnosc_obliczenia.md` / `.json` — obliczenia z modelu (`tools/krzemowa_dolina/audyt_przepisy.py`).

## Audyt przed zgłoszeniem (`audyt/`)
* `audyt_zgloszenie.md` / `.pdf` — raport zbiorczy dla modelu v0.2:
  - werdykt;
  - porównanie ścieżek (art. 29 ust. 1 pkt 1 i 1a);
  - warianty geometrii G1–G4;
  - ustalenia według wag;
  - plan działań.
* `czesci/` — części szczegółowe, razem w `audyt_czesci_A-D.pdf`:
  - `A_konstrukcja.md` — układ konstrukcyjny;
  - `B_posadowienie.md` — geotechnika, fundamenty;
  - `C_izolacje.md` — U, ciągłość izolacji, EP, wentylacja;
  - `D_zgloszenie.md` — procedura, MPZP, odległości, dokumenty.
* **`korekty_v03.md`** — co z ustaleń audytu wprowadzono w v0.3 (tabele według ID), wyniki, warunki techniczne, ryzyka
  i następne kroki.

## Wizualizacja fotorealistyczna (`wizualizacja/`)
Blender 5 (moduł `bpy`, `pip install bpy`), Cycles CPU. Niebo jest fizyczne, a Słońce stoi w położeniu astronomicznym
dla daty i godziny widoku, z uwzględnieniem obrotu budynku na działce. Teren pochodzi z mapy DXF.
* `wiz_01_ogrod_SW_wieczor.jpg` — od ogrodu (SW), wrzesień, ok. 16:45, światła we wnętrzu;
* `wiz_02_taras.jpg` — taras zadaszony od SE, sierpień, 10:00;
* `wiz_03_dron_SE.jpg` — z lotu ptaka od SE, czerwiec, 11:30.

Skrypt: `tools/krzemowa_dolina/wizualizacja.py`; tekstury proceduralne generuje `tekstury.py`. Rąbki blachy na
dachach są modelowane w skrypcie wizualizacji.

Nawierzchnie, pompa ciepła, osłona na odpady i właz zbiornika pochodzą z modelu działki (PZT). Tylko w wizualizacji są:
- pojedyncze krokwie zadaszenia tarasu (w modelu warstwa zastępcza) i zastrzały 10×10;
- rynny i rury spustowe;
- meble (wg `wyposazenie.yaml`) i fotele na tarasie;
- trawa i las sosnowy w tle — aranżacja poglądowa; według mapy topograficznej otoczenie działki to łąki i lasy.

```bash
python3 tools/krzemowa_dolina/wizualizacja.py --out projekt/krzemowa_dolina/wizualizacja --podglad      # podgląd ~2 min
python3 tools/krzemowa_dolina/wizualizacja.py --out projekt/krzemowa_dolina/wizualizacja --size 2400x1500 --samples 128
# tylko postprodukcja z zapisanych EXR (bez renderu, kilka sekund): jaśniej/ciemniej, siła i zasięg bloomu, kontrast
python3 tools/krzemowa_dolina/wizualizacja.py --out projekt/krzemowa_dolina/wizualizacja --tylko-post --cel 0.22 --bloom 0.6
```
Postprodukcja:
- ekspozycja automatyczna (średnia logarytmiczna luminancji);
- bloom (kompozytor Blendera, Glare/Bloom);
- tone mapping AgX „High Contrast”.

Pliki EXR (render liniowy) zostają lokalnie, w repozytorium są tylko JPG.

## Odtworzenie
Arkusz KD-AR-09 wstawia gotowe obrazy, więc rysunki generuje się po modelu 3D (aksonometria) i po wizualizacjach.
```bash
python3 tools/krzemowa_dolina/buduj_model.py
PYTHONPATH=src python3 -m lamela.pipeline --budynek model/krzemowa_dolina/budynek.yaml --dzialka model/krzemowa_dolina/dzialka.yaml \
    --out projekt/krzemowa_dolina/model_3D --nazwa krzemowa_dolina --views abcde --size 1800x1125
python3 tools/krzemowa_dolina/wizualizacja.py --out projekt/krzemowa_dolina/wizualizacja --size 2400x1500 --samples 128  # ~1,5 h
PYTHONPATH=src python3 tools/generuj_widoki.py --budynek model/krzemowa_dolina/budynek.yaml --out projekt/krzemowa_dolina/rysunki
PYTHONPATH=src python3 tools/generuj_widoki.py --budynek model/krzemowa_dolina/budynek.yaml \
    --arkusze model/krzemowa_dolina/arkusze_pzt.yaml --out projekt/krzemowa_dolina/rysunki_pzt          # PZT
PYTHONPATH=src python3 -m lamela.obliczenia.fizyka_energia --budynek model/krzemowa_dolina/budynek.yaml \
    --dzialka model/krzemowa_dolina/dzialka.yaml --out projekt/krzemowa_dolina/energia             # U, Glaser, EP
PYTHONPATH=src python3 tools/eksport_ifc.py --budynek model/krzemowa_dolina/budynek.yaml --dzialka model/krzemowa_dolina/dzialka.yaml \
    --out projekt/krzemowa_dolina/model_3D/krzemowa_dolina.ifc --geo0 5526665.31 5791308.94
PYTHONPATH=src python3 tools/krzemowa_dolina/weryfikacja_konstrukcji.py --pdf      # weryfikacja konstrukcyjna (~10 s)
PYTHONPATH=src python3 tools/krzemowa_dolina/opracowanie_pdf.py      # PDF do przekazania (~15 s, na końcu)
```

## Założenia i sprawy do potwierdzenia
1. **Rzędna ±0,00 = 81,80** (v0.2: 81,55; koncepcja: 95,55, czyli inna lokalizacja). Płyta ocieplona leży na nasypie
   niewysadzinowym. Rzędną trzeba potwierdzić niwelacją obrysu i opinią geotechniczną (pierwszy poziom wodonośny
   ≤ 1 m p.p.t. według ONGEO).
2. **Taras zadaszony** jest obiektem odrębnym tylko wtedy, gdy na budowie nie powstanie żadne połączenie
   z budynkiem (ani konstrukcyjne, ani pokrycia). Od v0.6 wymaga zgłoszenia; granicą jest powierzchnia dachu 50 m²
   (zapas 1,85 m²). Powierzchnię zabudowy tarasu liczy się jako rzut pomostu ze stopniami, bez występów dachu
   (PN-ISO 9836) — warto to potwierdzić w starostwie.
3. **Położenie domu na działce** odczytano ze szkicu Inwestora (prostokąt na planie). Dom stoi 0,85 m na wschód od szkicu,
   żeby zachować 12 m od granicy W i ominąć stopę skarpy. Ściana N leży 5 cm za linią zabudowy. Pas 15 m z MPZP § 17
   nie dotyczy działki, bo na mapie jest tylko kabel nN.
4. **Warunki techniczne.** Model spełnia wymagania nowych WT (Dz.U. 2026 poz. 1579): U, EP, odpady ≥ 10 m od okien,
   izolacja obwodowa R ≥ 2,0. Arkusze i obliczenia z biblioteki `lamela` cytują jednak numerację paragrafów WT z 2002 r.
   (art. 102a PB). W PAB trzeba ją przenumerować albo dołączyć oświadczenie z art. 102a (`audyt/korekty_v03.md` §5).
5. **Zapasy są małe:**
   - U dachu 0,14 przy wymaganiu 0,15;
   - powierzchnia zabudowy ma zapas 2,74 m² do 70 m²;
   - EP bez PV wynosi 101,0.

   Zmiany materiałów trzeba sprawdzać ponownie (`audyt/korekty_v03.md` §6).
6. **Nie modelowano:**
   - pojedynczych krokwi, krokwi koszowych, kleszczy, łat i kontrłat (to warstwy zastępcze połaci);
   - jętek, wiatrownic, łączników i kotew (opisane w modelu, do PT);
   - instalacji.

   Zastrzały i pojedyncze krokwie tarasu są tylko w wizualizacji i w obliczeniach weryfikacji.
7. **Dane wyrobów** (pompa ciepła, rekuperator, okna, płyty WF) pochodzą z biblioteki przykładowej `lamela`. Trzeba je
   zastąpić danymi wybranych wyrobów w PAB.
