# Dom w Krzemowej Dolinie — model 3D i rysunki z modelu

Działka nr **412/189**, obręb Mostki, gm. Lubrza (MPZP: MN1). Budynek mieszkalny jednorodzinny, parterowy, szkieletowy.

**Stan opracowania: wersja 0.5 (2026-12-18).** Model, rysunki AR, PZT, IFC, obliczenia energetyczne,
wizualizacje i weryfikacja konstrukcyjna uwzględniają korekty po audycie przed zgłoszeniem (v0.3), taras zadaszony
na całą szerokość elewacji południowej (v0.4) oraz korekty po audycie zgodności z WT 2026 (v0.5 — `audyt/audyt_zgodnosci_v05.md`).
Opracowanie jest modelem koncepcyjnym i nie zastępuje projektu budowlanego ani projektu konstrukcji.

**Zgłoszenie (art. 29 ust. 1 pkt 1 PB).** Z pięciu blokad wskazanych w audycie trzy usunięto w modelu:
- intensywność zabudowy wynosi 0,051 (wymagane ≥ 0,05);
- U ściany wynosi 0,156, a U dachu 0,146;
- EP wynosi 61,0 (wymagane ≤ 70).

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
| wymiary | 9,29 × 6,54 m po licach elewacji (szkielet i osie jak w v0.2: 9,00 × 6,25 po licach konstrukcji); taras (obiekt odrębny) 9,29 × 3,58 m, zadaszenie 10,21 × 3,30 m |
| ściany zewn. SZ1 | 40,3 cm: boazeria 20, ruszt instalacyjny 25, OSB/3 15, szkielet 6×14 C24 co ≤ 0,625 m z wełną 14, **WF 160**, pustka wentylowana 25, deska elewacyjna 18 — U = 0,156 |
| ściana C (oś C) | nośna, szkielet 14×14 z OSB/3 (tarcza) — gr. 17,9 cm, podpiera płatwie |
| dach | dwuspadowy 16°, dachówka ceramiczna płaska zakładkowa (≈ 0,50 kN/m²); WF 80 nadkrokwiowo, krokwie 8×20 z wełną 20 — U = 0,146; okap +2,58, kalenica +3,65; połacie N i S ciągłe (bez koszy) |
| więźba | płatwiowo-kleszczowa: płatew kalenicowa 12×20 C24, płatwie pośrednie **20×24 GL28h** (±1,19 m od kalenicy), krokwie 8×20 C24 co 0,89 m (wydłużone o 0,144 m); słupki 14×14 w szczytach A, D i w ścianie C, nad oknami szczytów stolce na nadprożach |
| taras zadaszony | obiekt odrębny (art. 29 ust. 2 pkt 31 lit. b PB): 2 rzędy po 4 słupy 14×14 od +0,13 na stalowych podstawach (oś 1 = rząd przedni, tylny rząd 0,80 m od lica); belki 14×20 (B1 przód, B7 tył; poprzeczne w każdej ramie: B2, B3 skrajne, B8, B9 pośrednie — od słupa tylnego do lica B1); krokwie 8×16 co ≈ 0,64 m, deskowanie, blacha na rąbek czerwonobrązowa, 5°, okap +2,61, krawędź tylna +2,90 (0,16 m przed rynną domu); zastrzały 10×10; pomost 33,25 m² na legarach i stopach 40×40; 3 stopnie z bloków kamiennych 12/35 cm — razem 34,51 m² |
| sufit | skosy od ścian do płatwi pośrednich, między płatwiami płaski |
| posadowienie | **płyta fundamentowa ocieplona** ŻB 20 cm na XPS 2×10 i pospółce 30 cm, krawędź XPS 10, opaska przeciwmrozowa XPS 10 × 0,70 m; słupy tarasu na stopach ŻB 100×100×30 z trzonami 30×30 (ciężar na ssanie wiatru), pomost na stopach 40×40 z trzonami 25×25 (spód −1,40) |
| ±0,00 | **81,80 m n.p.m.**; teren istniejący przy budynku 81,20–81,30, projektowany 81,35 (−0,45) |
| pomieszczenia | pokój dzienny z holem 21,73 · kuchnia 4,98 · łazienka 3,80 · pokój 1 8,32 · pokój 2 8,35 m² (PU 47,18 m²) |
| zabudowa / kubatura | budynek 60,72 m² / 202,4 m³ (taras poza Pz i kubaturą budynku); intensywność 0,051; wysokość wg § 6 WT 4,25 m; PBC 1047,79 m² (87,3 %) |
| instalacje (energia) | pompa ciepła powietrze–woda R290, rekuperacja ≈ 200 m³/h, PV 6 × 430 Wp = 2,58 kWp, zasobnik c.w.u. 150 l; koza jako źródło uzupełniające |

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
* **`opracowanie/Dom_w_Krzemowej_Dolinie_koncepcja.pdf`** — opracowanie do przekazania (28 stron, zakładki, klikalny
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
  kodów materiałów i kolorów hex w legendach, jedna rewizja „0 — wydanie”.
* **`rysunki/`** — 9 arkuszy (DXF, PDF, PNG; wydanie — rewizja 0) i `tom_widoki.pdf` ze spisem rysunków:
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
  * Φ_HL = 1,64 kW;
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

Wynik dla wersji 0.4 (taras zadaszony):
* **Kontrole modelu:** 114 OK, 7 uwag, 0 błędów (v0.5). **Pozycje statyczne:** 42, wszystkie spełnione.
* **Ustalenia:** 0 krytycznych (A), 7 istotnych (B), 6 drobnych (C).
* **Wykorzystanie — dom:**
  * płatwie pośrednie GL28h 20×24: η = 38 %;
  * płatew kalenicowa: 57 %;
  * krokwie: 9 %;
  * tarcze OSB/3: 31 % i 19 %;
  * docisk płyty do XPS: 71 %.
* **Wykorzystanie — taras** (wiatr: wiata jednospadowa 5° przy ścianie, φ = 1, c_f = +0,4 / −1,4; śnieg: zaspa
  z dachu domu μ₂ = 1,08 przy krawędzi tylnej):
  * krokwie 8×16: 26 %; belki B1 / B7: 18 % / 17 %;
  * słupy 14×14: 77–79 %; zastrzały ram podłużnych 13 %, ram poprzecznych z belkami 46 %;
  * podstawy stalowe 21 %, kotwy w trzonie 79 % (ssanie: słup–podstawa T_d do 8,4 kN);
  * stopy 100×100×30: docisk 28 %, odrywanie 55 % (94 % przy wyporze wody z ZWG w poziomie terenu);
  * nadproże okna W (OD2 180, stolec SL1): 33 %;
  * stopy pomostu 40×40: 58 %; legary i kontrlegary: 32–57 %.
* **Zmiany po weryfikacji** (pierwsza wersja zadaszenia miała stopy 50×50 — odrywanie 147 %, 205 % z wyporem):
  stopy słupów powiększone do 100×100×30, belki poprzeczne w każdej ramie (zamiast krokwi podwójnych w ramach
  pośrednich — ramy z 95 % na 46 %, słupy z 90 % na 79 %), belki poprzeczne kończą się przy licu B1 (bez przenikania),
  stopnie kamienne zamiast drewnianych tuż nad terenem.

Do rozstrzygnięcia w projekcie konstrukcji (ustalenia B i C raportu):
* łańcuch kotwień na ssanie zadaszenia: łączniki krokwiowe, B1/B7 ↔ słup, słup ↔ podstawa, kotwy wklejane wg ETA;
* zastrzały i belki poprzeczne — zastrzały są tylko w wizualizacji i obliczeniach, bo schemat modelu nie obsługuje
  elementów pochyłych;
* węzły: belki poprzeczne przy słupach tylnych (kleszcze albo wrąb — w modelu przekroje nachodzą), wieszaki na B1;
* stopy tylne FS5–FS8 w strefie 1:1 krawędzi płyty domu — wykonać przed nasypem i płytą;
* płotki przeciwśniegowe na połaci płd. domu (śnieg zsuwa się na zadaszenie i do szczeliny);
* stolce na nadprożach, kotwy tarcz i rozstaw gwoździ OSB;
* ścianki S0-07 i S0-08 pod płatwią: szczelina i mocowanie przesuwne;
* opinia geotechniczna z poziomem wody gruntowej (od niej zależy też wielkość stóp tarasu).

Ogólny silnik `lamela.obliczenia.konstrukcja` dotyczy budynków murowano-żelbetowych i do tego domu się nie stosuje
(uzasadnienie w §6 raportu). Raport nie zastępuje projektu konstrukcji.

## Audyt zgodności z przepisami (`audyt/audyt_zgodnosci_v05.*`, `audyt/zgodnosc/`)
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

Skrypt: `tools/krzemowa_dolina/wizualizacja.py`; tekstury proceduralne generuje `tekstury.py` (m.in. dachówka
zakładkowa).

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
   z budynkiem (ani konstrukcyjne, ani pokrycia). Powierzchnie mają zapas ≈ 1 m² do 35 m² — przy zmianach wymiarów
   pomostu lub okapów trzeba je sprawdzić ponownie. Powierzchnię zabudowy tarasu liczy się jak dla budynku wg
   PN-ISO 9836 — rzut pomostu ze stopniami (34,51 m² od v0.5), bez występów dachu. Przy interpretacji ostrej (suma rzutów
   pomostu i dachu) wychodzi 39,6 m² — wtedy taras wymaga zgłoszenia z art. 29 ust. 1 pkt 22 (dach 33,7 m² ≤ 50 m²),
   które można złożyć razem ze zgłoszeniem domu; Pz budynku (60,72 m²) się nie zmienia w żadnym wariancie.
   Interpretację warto potwierdzić w starostwie.
3. **Położenie domu na działce** jest wstępne: wschodnia, płaska część działki, ściany 8,98 m i więcej od granic, linia
   zabudowy 4 m od dróg KDW. Pas 15 m z MPZP § 17 nie dotyczy działki, bo na mapie jest tylko kabel nN.
4. **Warunki techniczne.** Model spełnia wymagania nowych WT (Dz.U. 2026 poz. 1579): U, EP, odpady ≥ 10 m od okien,
   izolacja obwodowa R ≥ 2,0. Arkusze i obliczenia z biblioteki `lamela` cytują jednak numerację paragrafów WT z 2002 r.
   (art. 102a PB). W PAB trzeba ją przenumerować albo dołączyć oświadczenie z art. 102a (`audyt/korekty_v03.md` §5).
5. **Zapasy są małe:**
   - U dachu 0,146 przy wymaganiu 0,15;
   - intensywność ma zapas 0,74 m²;
   - EP bez PV wynosi 99,8.

   Zmiany materiałów trzeba sprawdzać ponownie (`audyt/korekty_v03.md` §6).
6. **Nie modelowano:**
   - pojedynczych krokwi, krokwi koszowych, kleszczy, łat i kontrłat (to warstwy zastępcze połaci);
   - jętek, wiatrownic, łączników i kotew (opisane w modelu, do PT);
   - instalacji.

   Zastrzały i pojedyncze krokwie tarasu są tylko w wizualizacji i w obliczeniach weryfikacji.
7. **Dane wyrobów** (pompa ciepła, rekuperator, okna, płyty WF) pochodzą z biblioteki przykładowej `lamela`. Trzeba je
   zastąpić danymi wybranych wyrobów w PAB.
