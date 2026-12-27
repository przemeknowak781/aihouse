# Audyt regresji — model v0.6 względem v0.5

**Data:** 2026-12-27. **Pytanie:** czy zmiany z uwag Inwestora (`uwagi_2012.md`) i zmiany w silniku nie popsuły tego, co
działało wcześniej. **Punkt odniesienia:** v0.5 (stan przekazany 2026-12-18).

## 1. Wynik

**Zmiany v0.6 nie naruszyły wcześniejszych ustaleń konstrukcyjnych i przepisowych ani innych projektów w repozytorium.**
Znaleziono:

- 3 usterki wprowadzone w v0.6, wszystkie na rysunkach lub w opisach — poprawione (R-04, R-05, R-09);
- 5 błędów istniejących już w v0.5, z tego dwa w liczbach podanych w dokumentach — poprawione (R-01, R-02, R-03, R-06, R-10);
- 2 miejsca, w których v0.6 jest słabsze od v0.5, choć nadal zgodne z wymaganiami (R-07, R-08) — skutek układu wybranego
  przez Inwestora, opisane w `audyt_v06.md` jako E-08 i E-09.

| Nr | Ustalenie | Od kiedy | Stan |
|---|---|---|---|
| R-01 | **Kubatura brutto zaniżona.** Silnik liczył dach od innej rzędnej, niż kończył ściany, i gubił warstwę między nimi. Przy 16° brakowało 8,8 m³, przy 30° już 26,5 m³ | wcześniej | poprawione: **319,9 m³** (było 293,4). Kontrola z geometrii: 319,8 m³. Poprawna wartość dla v0.5 to 211,2, a nie 202,4 m³ |
| R-02 | **Legenda PZT: „±0,00 = 101,65”** i rzędne 101,25 / 101,35 — wartości innego projektu wpisane na stałe w silniku | wcześniej | poprawione: rzędne w legendzie z modelu (81,80 / 81,40 / 81,50) |
| R-03 | Załącznik obliczeniowy: brak udziału i λ wełny w dachu, stare położenie czerpni i wyrzutni, puste dane okien połaciowych, opis drzwi | częściowo wcześniej | poprawione |
| R-04 | Opis rynien wymieniał studzienkę SD2, której nie ma | v0.6 | poprawione |
| R-05 | Dojście U2 zachodziło 0,17 m² na miejsce postojowe | v0.6 | poprawione; PBC bez zmian |
| R-06 | Nazwa wełny w krokwiach: λ 0,035 zamiast 0,033 (obliczenia były poprawne) | wcześniej | poprawione |
| R-09 | **Elewacje N i S: granatowy pas na okapie** opisany jako membrana dachowa. Po poprawce orientacji ścian połaci wierzch membrany zasłaniał czoła łat | v0.6 | poprawione: czoło warstwy jest rysowane przed nachylonym wierzchem warstwy pod nią |
| R-10 | Opis „Boazeria świerkowa 20 mm” także przy warstwach 15 i 12 mm (sufit, ścianki) | wcześniej | poprawione: nazwa bez grubości, grubość podaje warstwa |
| R-07 | Pokój dzienny bez kuchni: okna spełniające § 12 1:10,5 (było 1:6,8). Z otwartą kuchnią 1:6,5 | v0.6 | spełnione jako jedno pomieszczenie (E-08) |
| R-08 | Niecka NC-W 1,90 m od ściany W (było 3,25 m) | v0.6 | do opinii geotechnicznej (E-09) |

## 2. Silnik — ten sam model, stary i nowy kod

Dwa drzewa plików różniły się wyłącznie kodem. Modele wzięto z v0.5.

| Wynik | Dom wielokondygnacyjny (`model/`) | Model testowy | Krzemowa Dolina v0.5 |
|---|---|---|---|
| Rysunki (DXF, porównanie wszystkich elementów) | 63 z 66 arkuszy identyczne; 3 arkusze PZT: symbol ±0,00 w legendzie w dwóch wierszach, a na PZT-03 dodatkowo inne miejsce tabeli | 9 z 9 identycznych | rzut parteru i dachu identyczne; przekroje, elewacje i PZT różnią się poprawkami kreskowania, kolejnością zasłaniania i symbolem w legendzie |
| Energia i fizyka budowli | identyczne | identyczne | EP 59,6 zamiast 61,0 — skosy i ściany pod połacią liczone teraz do rzeczywistego spodu dachu |
| Instalacje | identyczne | — | — |
| Model 3D (glTF, OBJ) | identyczne | identyczne | ta sama geometria; odwrócone ściany boczne połaci poprawione |
| IFC | ta sama geometria | ta sama geometria | ta sama geometria |

**IFC poprawiło się:** w starym kodzie wszystkie bryły miały ściany boczne zwrócone do środka (584 z 584, 196 z 196
i 202 z 202). W nowym wszystkie są poprawne, także 238 z 238 w IFC v0.6. Pliki IFC pozostałych projektów w repozytorium
pochodzą ze starego kodu i wymagałyby ponownego eksportu.

**Testy:** 28/28 model 3D, 24/24 fizyka, 26/26 mostki, 24/24 instalacje, 31/31 konstrukcja, 12/12 rysunki konstrukcyjne,
wskaźniki i spis rysunków zaliczone, 30/31 formaty arkuszy. Jedyny niezaliczony test wymaga modułu `markdown`, którego nie
ma w środowisku; tak samo wypada na kodzie v0.5.

## 3. Wcześniejsze korekty — czy nadal obowiązują

| Ustalenie | v0.5 | v0.6 | Ocena |
|---|---|---|---|
| P-01 drzwi łazienki na zewnątrz, nie zasłaniają pokoju 1 | tak | tak | bez zmian |
| P-02 oświetlenie pokoju dziennego | 1:6,8; z kuchnią 1:6,1 | 1:10,5; z kuchnią 1:6,5 | zob. R-07 |
| P-03 drzwi wejściowe ≥ 0,90 m w świetle | 0,94 m | 0,92 m (jedno skrzydło z dwóch) | spełnione |
| P-04 stopnie zewnętrzne | 0,12 / 0,35 m | S 0,12 / 0,35 m; W 0,143 / 0,35 m | spełnione |
| P-05 płytki w łazience do ≥ 2,0 m | tak | tak | bez zmian |
| A-01 miejsce postojowe od granicy | 3,09 m | 3,09 m | bez zmian |
| A-02 zjazd i podjazd | 3,0 m | 3,0 m | bez zmian |
| A-06 niecka chłonna od granicy | 2,12 m | 7,44 m | lepiej |
| B-01 wyrzutnia od okna kuchni | 3,19 m | 3,11 m | spełnione (≥ 3 m) |
| B-02 czerpnia | w ścianie, ≥ 8 m od komina i wywiewki | na dachu: 6,14 m od komina, 6,33 m od wywiewki | spełnione (dla dachu ≥ 6 m) |
| C-01 komin od płatwi | 0,365 m | 0,365 m | bez zmian; koza bliżej ścianki — okładzina niepalna (E-03) |
| C-02 ochrona okien przed słońcem | g ≤ 0,35 | g ≤ 0,35, także okna połaciowe z markizą | spełnione |
| C-03 odległość od działki niezabudowanej | 8,98 m (wymagała EI 30) | 12,11 m | lepiej — EI 30 z tego tytułu niepotrzebne |
| D-02 intensywność ≥ 0,05 | 0,051 | 0,056 | lepiej |
| Linia zabudowy | zapas 5,33 m | zapas 0,05 m | spełnione, wymaga tyczenia (E-01) |
| Pompa ciepła: otwory / granica | 1,73 / 9,83 m | 2,11 / 3,11 m | spełnione (≥ 1,0 / ≥ 3,0 m) |
| Zbiornik na ścieki (środek) od okien | 6,89 m | 18,09 m | lepiej |
| U ściany / dachu / podłogi | 0,156 / 0,142 / 0,118 | 0,156 / 0,142 / 0,118 | bez zmian |
| EP | 61,0 | 64,2 | spełnione (≤ 70) |
| Konstrukcja | 42 pozycje, najwyżej 94 % | 47 pozycji, najwyżej 99 % | spełnione; żadna pozycja nie zniknęła |

Zapasy mniejsze niż w v0.5: stopy tarasu na odrywanie 99 % (przy wodzie w poziomie terenu), docisk do XPS 91 %, kotwy
podstaw słupów 91 %, linia zabudowy 5 cm, EP 5,8 kWh/(m²·rok).

## 4. Dokumenty

- Bez zmian względem v0.5: na przekroju B-B widać komin bez kozy, bo przekroje nie rysują wyposażenia; moduły fotowoltaiczne
  są opisane, ale nie narysowane na rzucie dachu. Do uzupełnienia na etapie PAB.
- Wszystkie uwagi U-01…U-12 są w modelu. Żaden plik z v0.5 nie zniknął.
- Skan tekstu wszystkich PDF do przekazania: brak odwołań do plików, wersji i audytów, brak wartości z v0.5.
- Liczby w opisie zgadzają się z modelem i obliczeniami: powierzchnie, odległości, wysokości, PBC (niezależnie z geometrii
  1036,64 wobec 1036,63 m²), EP, Φ_HL. Wyjątkiem była kubatura (R-01).
