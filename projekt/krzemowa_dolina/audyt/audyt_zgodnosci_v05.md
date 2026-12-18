# Audyt zgodności z przepisami — Dom w Krzemowej Dolinie

**Obiekt:** budynek mieszkalny jednorodzinny wolno stojący, parterowy, szkieletowy drewniany (ZL IV, grupa N), z odrębnym przydomowym tarasem zadaszonym; dz. nr 412/189, obręb Mostki, gm. Lubrza (MPZP: MN1).
**Przedmiot audytu:** model i opracowanie v0.4 (2026-12-12). **Korekty:** model v0.5 (2026-12-18).
**Data audytu:** 2026-12-18.

## 1. Zakres i podstawy

Sprawdzono projekt względem rozporządzenia Ministra Finansów i Gospodarki z 20.11.2026 r. w sprawie warunków technicznych, jakim powinny odpowiadać budynki i ich usytuowanie (Dz.U. 2026 poz. 1579, w mocy od 1.12.2026 r. — „nowe WT”). Przegląd objął wszystkie działy dotyczące domu jednorodzinnego:

- dział II — usytuowanie, dojazdy, parkowanie, odpady, uzbrojenie, wody opadowe, zbiorniki;
- dział III — budynki i pomieszczenia: oświetlenie, nasłonecznienie, wejścia, schody, wysokości, łazienka, pomieszczenia techniczne;
- dział IV — instalacje: woda, kanalizacja, ogrzewanie, przewody kominowe, wentylacja, elektryka;
- dział VI — bezpieczeństwo pożarowe, w tym paleniska, odległości, fotowoltaika;
- dział VII — bezpieczeństwo użytkowania;
- dział VIII — higiena i zdrowie;
- dział IX — hałas;
- dział X z zał. 7 — oszczędność energii;
- dział XI — energia słoneczna.

Dla każdej niezgodności podano odpowiednik w rozporządzeniu z 12.04.2002 r. (t.j. Dz.U. 2022 poz. 1225 — „dawne WT”). Dawne WT można jeszcze stosować po złożeniu przez inwestora oświadczenia z art. 102a PB (do ok. 20.03.2028 r.).

Ustalenia z wcześniejszego audytu przed zgłoszeniem (MPZP, Prawo budowlane, taras jako obiekt odrębny) nadal obowiązują. Ich wartości zaktualizowano w pkt 6.

**Metoda:**

- Tekst rozporządzenia przejrzano paragraf po paragrafie. Każde wymaganie ma w załącznikach cytat z numerem paragrafu i wiersza tekstu Dz.U.
- Wielkości geometryczne policzono z modelu skryptem `tools/krzemowa_dolina/audyt_przepisy.py` (wyniki: `zgodnosc_obliczenia.md`). Obejmuje to:
  - wysokości pod skosami;
  - stosunek okien do podłogi przy przesłanianiu wg § 12;
  - nasłonecznienie w dniu równonocy (promienie do Słońca, przeszkody: zadaszenie tarasu, słupy, belki, okapy);
  - drzwi i stopnie.
- Pozostałe wielkości obliczono skryptami roboczymi; metoda jest opisana w sekcjach „Obliczenia” załączników.

**Oceny:**

- **NIESPEŁNIONE** — projekt przeczy wymaganiu;
- **DO POTWIERDZENIA** — wynik zależy od danych, których jeszcze nie ma (mapa, KW, opinia geotechniczna, wybór wyrobu), albo od interpretacji;
- **UZUPEŁNIĆ W PAB** — koncepcja nie rozstrzyga, trzeba to określić w projekcie architektoniczno-budowlanym lub technicznym;
- **SPEŁNIONE**;
- **NIE DOTYCZY** — podano tylko zwolnienia istotne dla domu jednorodzinnego.

## 2. Wynik

Sprawdzono **177 wymagań**:

| Ocena (stan v0.4) | Liczba |
|---|---:|
| NIESPEŁNIONE | 11 |
| DO POTWIERDZENIA | 22 |
| UZUPEŁNIĆ W PAB | 58 |
| SPEŁNIONE | 54 |
| NIE DOTYCZY | 32 |

Wszystkie 11 niezgodności usunięto w modelu v0.5 (tab. 1). Przy okazji rozstrzygnięto 7 pozycji z grupy „do potwierdzenia” i „do uzupełnienia”, bo wynikały z położenia elementów: A-04, A-11, A-13, B-15, C-05, C-08, C-18.

Model v0.5 przechodzi sprawdzenia automatyczne:

- walidacja modelu: 0 błędów, 0 ostrzeżeń;
- weryfikacja konstrukcyjna: 42 pozycje spełnione, 0 błędów;
- obliczenia kontrolne WT: tab. 2;
- charakterystyka energetyczna: EP = 61,0 ≤ 70 kWh/(m²·rok).

**Tabela 1. Niezgodności v0.4 i korekty v0.5**

| Nr | Przepis (nowe WT / dawne WT) | Niezgodność w v0.4 | Korekta v0.5 |
|---|---|---|---|
| P-01 | § 74 ust. 1–2 / § 79 ust. 1–2 | Drzwi łazienki otwierane do wewnątrz łazienki | Drzwi otwierane na zewnątrz, do holu, zawiasy od strony zachodniej — otwarte skrzydło nie zasłania drzwi do pokoju 1. Otwór 0,90 × 2,05 m, w świetle ościeżnicy ok. 0,80 × 2,00 m. W dolnej części skrzydła otwory ≥ 0,022 m² (spełnia oba akty) |
| P-02 | § 12 i § 53 ust. 2, 4 / § 13 i § 57 ust. 2 | Zadaszenie tarasu (odrębny obiekt) przesłania okno S i drzwi wejściowe pokoju dziennego: tylna krawędź +2,90 m leży 0,62 m od lica, przy wysokości przesłaniania 2,05 m. Pozostaje okno W: 2,21 m² na 21,73 m², czyli 1:9,8 < 1:8 | Okno W poszerzone do 1,80 × 2,10 m jako drzwi przesuwne HS (OD2): 3,18 m², czyli 1:6,8. Razem z otwartą kuchnią 1:6,1. Okno S zostaje jako okno dodatkowe (§ 53 ust. 4) |
| P-03 | § 58 ust. 1 / § 62 ust. 1 | Drzwi wejściowe: otwór 1,02 m daje w świetle ościeżnicy ok. 0,86 m < 0,90 m | Otwór 1,10 × 2,10 m, w świetle ościeżnicy ok. 0,94 × 2,02 m; próg ≤ 2 cm |
| P-04 | § 64 ust. 3, § 63 ust. 3 / — | Stopnie przy wejściu: wysokość 0,16 m > 0,15 m, głębokość 0,30 m < 0,32 m. Według dawnych WT spełnione (dom jednorodzinny: h ≤ 0,19 m) | 3 stopnie z bloków kamiennych i pomost: 4 × 0,12 m, głębokość 0,35 m, szerokość 1,20 m. Ostatnie podniesienie do terenu 0,13 m. Stopnie 4,33 m od granicy S. Powierzchnia tarasu ze stopniami 34,51 m² ≤ 35 m² |
| P-05 | § 72 / — | Ściany łazienki z boazerii świerkowej — nie są odporne na wilgoć do 2 m | Płytki ceramiczne do wysokości ≥ 2,0 m (w strefie natrysku do sufitu) na hydroizolacji podpłytkowej |
| A-01 | § 16 ust. 2 pkt 1 lit. a / § 19 ust. 2 | Miejsce postojowe 2,99 m od granicy z drogą 412/7 (wymagane 3 m, chyba że 412/7 ma w EGiB oznaczenie „dr”) | Miejsce przesunięte o 0,10 m — 3,09 m od granicy |
| A-02 | § 13 ust. 4 / § 14 ust. 1 | Zjazd i podjazd 2,50 m, wymagane 3 m; projekt zakładał dojazd wozu asenizacyjnego z podjazdu | Zjazd i podjazd 3,0 m. Zbiornik bezodpływowy opróżniany z drogi 412/7 (ok. 2,6 m od granicy, wąż ≤ 10 m) |
| B-01 | § 152 ust. 5 pkt 4, ust. 6 pkt 1; § 153 ust. 3 / § 152 ust. 9 | Wyrzutnia rekuperatora (powietrze z łazienki) na ścianie E bliżej niż 3 m od okien pokoi | Wyrzutnia na ścianie N przy łazience: 3,2 m od okna kuchni, poza strefą R290 jednostki pompy ciepła |
| B-02 | § 151 ust. 3 / § 152 ust. 3 | Na ścianie N nie da się spełnić ≥ 8 m od komina, wywiewki kanalizacyjnej i odpadów oraz ≥ 4 m od miejsca postojowego | Czerpnia na ścianie S w narożniku SE, pod zadaszeniem tarasu, dół +2,0 m. Odległości: komin 8,3 m, wywiewka kanalizacyjna 9,0 m, miejsce postojowe 8,6 m, odpady 15,5 m. Odpowietrzenie zbiornika przy jego wschodniej krawędzi (8,6 m). Wywiewka kanalizacyjna przez połać N nad kuchnią |
| C-01 | § 277 ust. 3–4 / § 265 ust. 3–4 | Komin kozy 0,14–0,19 m od płatwi B6, wymagane ≥ 0,30 m; rura przyłączeniowa 0,31 m od B6, wymagane ≥ 0,60 m; koza przy końcu blatu kuchni | Koza i komin w pokoju dziennym, w pasie między płatwią kalenicową B5 a płatwią B6. Lico komina 0,365 m od obu płatwi. Komin izolowany od wylotu kozy (+1,20 m), przejście przez krokwie w obramowaniu z wymianów. Koza ≥ 1,1 m od ścian, na cokole niepalnym, z pasem A1fl 0,5 m przed drzwiczkami. Wylot +4,10 m, czyli 0,45 m nad kalenicą |
| C-02 | zał. 7 pkt 2.1 / zał. 2 pkt 2.1 | Okno S: g = 0,50 > 0,35. Obliczenie nie uwzględniało zadaszenia tarasu, bo moduł zacienienia uznawał tylko okapy przy licu | Poprawiony moduł `lamela.obliczenia.energia.bryla`: zadaszenie odsunięte ≤ 1 m od lica liczone jak okap do dalszej krawędzi. Wynik F_sh,lato = 0,35, g·F_sh = 0,18 ≤ 0,35 |

**Ryzyko usunięte przy okazji (C-26):** U dachu wynosiło 0,146 bez poprawki na wkręty mocujące WF 80 nad krokwiami. Przy 3 wkrętach/m² wychodziło 0,151 > 0,15. W v0.5 między krokwiami jest wełna λ ≤ 0,033: U = 0,142, a z poprawką ΔU_f ≈ 0,005 ok. 0,147 ≤ 0,15.

**Tabela 2. Wielkości kontrolne v0.5** (`zgodnosc_obliczenia.md`)

| Wymaganie | Wartość | Wymóg | Wynik |
|---|---|---|---|
| § 67: wysokość pokoi przy stropie pochyłym (min + max)/2 | 2,53 m (min 2,39, max 2,66) | ≥ 2,5 m, min ≥ 1,9 m | spełnione (zapas 3 cm) |
| § 71 ust. 3: wysokość łazienki z wentylacją mechaniczną | min 2,39 m | ≥ 2,2 m | spełnione |
| § 53: okna / podłoga (okna spełniające § 12) | pokój dzienny 1:6,8; pokoje 1 i 2 1:7,2 | ≥ 1:8 | spełnione |
| § 56: nasłonecznienie 23.09, ±5 h od górowania | pokój dzienny 5,8 h (W); pokój 1 4,0 h, pokój 2 3,9 h (E) | ≥ 3 h w co najmniej jednym pokoju | spełnione |
| § 58, § 70, § 74: drzwi w świetle ościeżnicy | wejściowe 0,94 × 2,02; pokoje i łazienka 0,80 × 2,00; łazienka otwierana na zewnątrz | 0,9 × 2,0; 0,8 × 2,0 | spełnione |
| § 64 ust. 3: stopnie zewnętrzne | 0,12 / 0,35 m, 3 stopnie, szer. 1,20 | h ≤ 0,15; s ≥ 0,32; ≤ 10; szer. ≥ 1,2 | spełnione |
| § 151–152: czerpnia i wyrzutnia | jw. (tab. 1, B-01, B-02) | 8 m / 4 m / 3 m | spełnione |
| § 277 ust. 4: komin od drewna | 0,365 m od płatwi; krokwie — obramowanie z wymianów | ≥ 0,30 m (≥ 0,15 m z osłoną) | spełnione (krokwie — w PAB) |
| Zał. 7: U dachu / ściany / podłogi | 0,142 / 0,156 / 0,12 W/(m²K) | 0,15 / 0,20 / 0,30 | spełnione |
| Zał. 7: EP | 61,0 kWh/(m²·rok); bez PV 99,8 | ≤ 70 | spełnione (tylko z PV) |

## 3. Sprawy do potwierdzenia (dane i interpretacje)

Najważniejsze dla zgłoszenia są pierwsze dwa wiersze: odległości ze względów pożarowych.

| Nr | Przepis | Sprawa | Co zrobić |
|---|---|---|---|
| C-03 | § 283 ust. 1–4, § 284 ust. 1 | Ściana S stoi 8,98 m od granicy z niezabudowaną działką. Deska elewacyjna nie jest NRO, więc wymagane jest **6,0 m, jeśli ściana SZ1 ma klasę EI 30 (o↔i), albo 12,0 m bez wykazanej klasy** (wtedy niespełnione). Granica E przylega do drogi 412/7, więc § 284 ust. 1 jej nie dotyczy | W PAB wykazać EI 30 ściany SZ1: klasyfikacja systemu szkieletowego z płytą WF albo obliczenie wg PN-EN 1995-1-2. W razie potrzeby dodać płytę ogniochronną pod boazerię. Podać klasę BROOF(t1) dachówki (C-16) |
| C-04 | § 283 ust. 8–9 | Odległość od granicy lasu (kompleks > 0,5 ha) nieustalona. Wymagane ≥ 16 m przy ścianach EI 30; zwolnienie 4 m (ust. 9) jest niedostępne, bo ściany nie są NRO. Plan wyznacza linię zabudowy 12 m od lasu | Sprawdzić kontur Ls na mapie do celów projektowych |
| A-03 | § 13 ust. 1 | Dostęp do drogi publicznej przez drogi wewnętrzne 412/7 i 412/15 | Księga wieczysta: udział w drogach albo służebność; zgoda na zjazd |
| A-05 | § 22 ust. 1 | Brak warunków przyłączenia wody i energii; sieci wodociągowej nie ma na mapie | Warunki ZGK i Enea przed PAB |
| A-06 | § 24 | Niecka chłonna 2,12 m od granicy S, bez przelewu awaryjnego | Przelew awaryjny na własny teren (ku W) albo odsunięcie niecki (por. A-12) |
| A-07, B-12 | § 15 ust. 1 pkt 2; § 183 ust. 1 | Infrastruktura do ładowania pojazdów (ustawa o elektromobilności) — przy jednym miejscu obowiązek prawdopodobnie nie powstaje | Sprawdzić art. 12a ustawy; rura osłonowa do miejsca postojowego |
| A-08 | § 323 | Przeszklenia od posadzki (OD1, OD2) jako przezroczyste przegrody | Szkło bezpieczne (VSG/ESG); pasy kontrastowe, jeżeli przegroda zostanie tak zakwalifikowana |
| B-03 | § 149 ust. 9–10 | Koza w budynku z wentylacją mechaniczną | Koza z zamkniętą komorą spalania i powietrzem z zewnątrz; okap kuchenny tylko recyrkulacyjny; zrównoważenie centrali także przy ochronie przeciwzamrożeniowej |
| B-04, B-05, C-06 | § 142 ust. 2; § 278 ust. 4 | Skarpa od W prawie na wysokości wylotu komina; drzewa w promieniu 6 m od wylotu | Ocena kominiarza i obliczenie ciągu; w PZT strefa 6 m bez drzew |
| B-06 | § 130 ust. 3 | Wyrób kozy: ekoprojekt (UE 2015/1185), moc 3–5 kW, powietrze ≥ 10 m³/h·kW, uchwała antysmogowa | Dobór wyrobu w PAB |
| B-07 | § 146, § 148 | Strumienie wentylacji wg PN-EN 16798-1 (sypialnie ok. 40–50 m³/h) | Przeliczyć w PT; centrala 200 m³/h wystarcza |
| B-08 | § 351, § 354–355 | Hałas jednostki pompy ciepła przy oknie sypialni | Jednostka o znanym L_WA, tryb nocny; obliczenie wg PN-B-02151-2 |
| B-09 | § 341 | Radon — czy gmina jest w wykazie obszarów | Sprawdzić wykaz; niezależnie ciągła membrana pod płytą i uszczelnione przejścia |
| B-10 | § 343–344 | Płytka woda gruntowa, pod płytą tylko folia PE | Po opinii geotechnicznej: hydroizolacja (membrana lub papa) połączona z izolacją pod podwaliną |
| B-11 | § 348 | Nasiąkliwość pomostu tarasu (jeżeli przepis dotyczy tarasu naziemnego) | Deski antypoślizgowe o niskiej nasiąkliwości; stopnie z kamienia mrozoodpornego |
| P-06 | § 59 / § 63 | Brak przedsionka — wejście wprost do pokoju dziennego | Opisane rozwiązanie zastępcze: wejście w głębi zadaszenia 3,3 m, drzwi o klasie szczelności co najmniej 4 z uszczelką progową i samozamykaczem, wentylacja zrównoważona. Przedsionek — przy zmianie układu |
| P-17 | § 10 | Podtopienia i płytka woda gruntowa | Opinia geotechniczna przed PAB |

## 4. Do uzupełnienia w projekcie budowlanym i technicznym

Wszystkie pozycje z załączników z oceną „UZUPEŁNIĆ W PAB”, pogrupowane:

1. **Dach i komin:**
   - stałe dojście do komina — ławy i stopnie kominiarskie od okapu N (§ 336 ust. 5: dach 16° = 28,7 % > 25 %, dachówka łamliwa);
   - hak drabinowy i punkty kotwiące (§ 336 ust. 6);
   - trójnik rewizyjny, obliczenie ciągu i oznaczenie komina wg PN-EN 1856-1;
   - przejście przez sufit i dach systemowe z osłoną boazerii (A-09, A-10, B-13, B-14, C-07, C-09, C-10).
2. **Instalacje sanitarne i grzewcze:**
   - wywiewka kanalizacyjna ponad dach;
   - wodomierz i zawór antyskażeniowy;
   - ciśnienie wody;
   - miejsce zasobnika c.w.u. i modułu pompy ciepła: szafa techniczna dostępna z poziomu podłogi, h ≥ 2 m — w domu nie ma pomieszczenia technicznego;
   - grzałka i temperatura c.w.u.;
   - regulacja temperatury w pomieszczeniach;
   - ochrona przewodów monobloku przed zamarzaniem (A-18, B-15–B-20).
3. **Wentylacja:**
   - centrala poza sypialniami, z dostępem do filtrów;
   - kanały nad sufitem płaskim (ruszt 25 mm ich nie zmieści);
   - izolacja kanałów w strefie drewna;
   - otwory transferowe w drzwiach, w łazience ok. 140 cm² netto (B-21, B-22, B-33, C-11, C-12).
4. **Instalacja elektryczna i PV:**
   - wyłączniki RCD i ograniczniki przepięć;
   - uziom otokowy poza warstwą XPS;
   - analiza ryzyka piorunowego;
   - osobne obwody;
   - przewody w rurach osłonowych;
   - dla PV: trasa DC, wyłączenie awaryjne < 30 V DC (np. mikrofalowniki), miejsce falownika, moduły wg PN-EN IEC 61730-2, oznakowanie (A-17, B-23–B-28, C-20–C-25).
5. **Ochrona przeciwpożarowa:**
   - klasy reakcji na ogień WF i XPS (co najmniej E);
   - gazoszczelne przejścia przyłączy;
   - miejsce składu drewna opałowego (≥ 8 m od budynku, jeżeli jest wiatą lub stosem);
   - szerokości drzwi w świetle ościeżnicy w zestawieniu stolarki (C-13–C-17, C-19).
6. **Wilgoć, materiały, akustyka:**
   - przekładka pod podwaliną;
   - cokół ściany S przy pomoście (drewno 7,5 cm poniżej pomostu);
   - f_Rsi węzłów;
   - niskoemisyjna OSB i lakiery;
   - hałas centrali i pralki przy sypialni (B-29–B-33, C-28, C-29).
7. **Zagospodarowanie i bezpieczeństwo użytkowania:**
   - bilans retencji dla opadu ponadnormatywnego: niecka 4,5 m³, a opad 60 min przy p = 1 % daje ok. 5,7 m³;
   - włazy w płaszczyźnie nawierzchni (SR1 w miejscu postojowym — klasa B125);
   - antypoślizgowość pomostu, stopni i gresu;
   - okiennice ryglowane od wewnątrz;
   - miejsce dla rowerów — np. pod zadaszeniem tarasu (A-12, A-14–A-16, A-19).
8. **Energia:**
   - otuliny wg zał. 7 pkt 1.5;
   - detale szczelności;
   - cel n50 ≤ 1,0 h⁻¹;
   - jednoznaczny wybór reżimu WT — nowe albo dawne z oświadczeniem z art. 102a; załącznik energetyczny cytuje dziś numerację dawnych WT (C-27, C-30, C-31).

## 5. Nowe a dawne WT — różnice istotne dla tego domu

Inwestor może wybrać dawne WT (art. 102a PB, do ok. 20.03.2028 r.). Różnice ważne dla tego projektu:

- **Stopnie zewnętrzne:** w dawnych WT dla domu jednorodzinnego h ≤ 0,19 m, bez wymogu szerokości. Nowe WT: h ≤ 0,15 m, s ≥ 0,32 m. Wersja v0.5 spełnia oba akty.
- **Ściany łazienki:** nowe WT wymagają do 2 m powierzchni zmywalnych i odpornych na wilgoć (§ 72); dawne nie miały takiego przepisu dla mieszkań. Otwory w drzwiach łazienki: w dawnych WT ≥ 0,022 m² zawsze, w nowych — „wymagany dopływ powietrza”. Przyjęto 0,022 m².
- **Odpady:** nowe WT wymagają ≥ 10 m od okien, ≥ 3 m od granicy i osłony z wyrobów A1, A2,d0 lub B,d0. Dawne WT nie ustalały odległości dla zabudowy jednorodzinnej.
- **Miejsce dla rowerów** (§ 15) i **drabina dachowa z punktami kotwiącymi** (§ 336 ust. 6) — tylko w nowych WT.
- **C.w.u.:** dawne WT (§ 120 ust. 2a) wymagają okresowej dezynfekcji termicznej 70–80 °C także w domu jednorodzinnym; nowe z tego zwalniają.
- **Izolacja obwodowa podłogi na gruncie R ≥ 2,0** — tylko w nowych WT (spełniona: XPS 10 cm, R = 2,94).
- **Bez różnic:** U i EP, odległości od granic (4 m / 3 m), odległości ppoż. (§ 271–272 dawne = § 283–284 nowe), przesłanianie okien i oświetlenie 1:8, drzwi wejściowe 0,9 m, drzwi łazienki na zewnątrz, wymagania dla palenisk i kominów (dawne § 265 = nowe § 277).

## 6. Prawo budowlane i plan miejscowy — aktualizacja wartości v0.5

| Wymaganie | v0.5 | Wymóg | Wynik |
|---|---|---|---|
| Taras zadaszony — art. 29 ust. 2 pkt 31 lit. b PB | pomost ze stopniami 34,51 m²; dach 33,7 m² w rzucie (33,8 m² w połaci) | ≤ 35 m² / ≤ 35 m² | spełnione (zapas 0,49 m² i 1,2 m²); przy interpretacji ostrej (suma rzutów) — zgłoszenie z art. 29 ust. 1 pkt 22 |
| Pz budynku (art. 29 ust. 1 pkt 1a PB, ścieżka ≤ 70 m²) | 60,72 m² | ≤ 70 m² | spełnione |
| MPZP § 10 pkt 3 — intensywność | 0,051 | 0,05–0,6 | spełnione |
| MPZP § 10 pkt 4–5 — Pz / PBC | 5,06 % / 87,3 % (1047,79 m²) | ≤ 60 % / ≥ 30 % | spełnione |
| MPZP § 10 pkt 2 — linia zabudowy 4 m od KDW | lico 5,33 m za linią | nieprzekraczalna | spełnione |
| MPZP § 10 pkt 7–9, § 6 ust. 1–2 — wysokość, kondygnacje, dach, kolor | 4,25 m; 1; 16° (taras 5° — § 6 ust. 2); czerwień / czerwonobrązowy | ≤ 12 m; ≤ 2; ≤ 45°; czerwień, brąz, szarość, czerń | spełnione |
| MPZP § 10 pkt 10 — miejsca postojowe | 1 | ≥ 1 | spełnione |
| PB art. 29 ust. 4 pkt 3 lit. c — PV | 2,58 kWp | uzgodnienie z rzeczoznawcą ppoż. dopiero powyżej 6,5 kW | nie dotyczy |
| Obszar oddziaływania (art. 3 pkt 20 PB) | w granicach działki — przy wykazaniu EI 30 ściany SZ1 (C-03) | — | spełnione warunkowo |

## 7. Załączniki

- **P** — `zgodnosc/P_pomieszczenia_oswietlenie_wejscie.md`: § 10–12, § 53–75 (pomieszczenia, oświetlenie, nasłonecznienie, wejście, schody, łazienka); 18 pozycji.
- **A** — `zgodnosc/A_zagospodarowanie_ogolne_bezpieczenstwo.md`: dział II rozdz. 2–9, dział III rozdz. 1, 9, 10, dział VII; 42 pozycje.
- **B** — `zgodnosc/B_instalacje_higiena_halas.md`: dział IV, VIII, IX; 57 pozycji.
- **C** — `zgodnosc/C_ppoz_energia_fotowoltaika.md`: dział I (klasyfikacja), VI, X z zał. 7, XI; 60 pozycji.
- **Obliczenia kontrolne** — `zgodnosc_obliczenia.md` i `.json` (skrypt `tools/krzemowa_dolina/audyt_przepisy.py`).

Audyt dotyczy koncepcji i nie zastępuje sprawdzenia projektu budowlanego. Wartości wyrobów (okna, kozy, pompy ciepła, komina) są przykładowe i trzeba je potwierdzić danymi wybranych wyrobów.
