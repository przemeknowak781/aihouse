# Zgodność z przepisami — model v0.7 (uzupełnienie audytów v0.5 i v0.6)

**Data:** 2026-12-27. **Zakres:** wymagania, na które wpływają zmiany v0.7 (`uwagi_2012.md`, pkt 1): dach 40° z blachy, wyższe
ściany, dach tarasu 6°, okno stałe w kuchni, stolarka PVC. Tryb (zgłoszenie domu i tarasu) oraz sprawy E-01…E-09 z
`audyt_v06.md` obowiązują bez zmian. Obliczenia: `zgodnosc_obliczenia.md`, `../konstrukcja/`, `../energia/`.

## 1. Wielkości kontrolne

| Wymaganie | v0.6 | v0.7 | Wymóg | Wynik |
|---|---|---|---|---|
| MPZP: kąt dachu domu | 30° | 40° | ≤ 45° | spełnione |
| MPZP: pokrycie | dachówka czerwona | blacha, antracyt | czerwień, brąz, szarość, czerń; blacha dopuszczona | spełnione |
| MPZP: wysokość zabudowy | 6,38 m | 7,59 m | ≤ 12 m | spełnione |
| WT § 6: wysokość budynku | 5,95 m | 7,15 m | ≤ 12 m (budynek niski) | spełnione |
| PB art. 29 ust. 1 pkt 22 lit. b: dach tarasu | 48,15 m² | 48,35 m² | ≤ 50 m² | spełnione, zapas 1,65 m² |
| WT § 53: pokój dzienny z kuchnią | 1:6,5 | 1:7,0 | ≥ 1:8 | spełnione razem z otwartą kuchnią |
| WT § 53: pokój 1 / pokój 2 | 1:7,6 / 1:6,6 | bez zmian | ≥ 1:8 | spełnione |
| WT § 67: wysokość pokoi (min + max)/2 | 3,65 m | 4,29 m | ≥ 2,5 m | spełnione |
| WT § 152: wyrzutnia od okna kuchni | 3,10 m | 3,10 m | ≥ 3 m | spełnione |
| WT zał. 7: U_w okien | 0,71–0,82 | 0,72–0,84 | ≤ 0,90 | spełnione |
| WT zał. 7: EP | 64,2 (6 modułów PV) | 63,3 (8 modułów PV) | ≤ 70 | spełnione; bez PV 107,3 |
| Φ_HL | 2,05 kW | 2,21 kW | — | dobór pompy ciepła bez zmian |
| Konstrukcja | 47 pozycji ≤ 99 % | 47 pozycji ≤ 97 % | ≤ 100 % | spełnione orientacyjnie |

## 2. Co wykazała weryfikacja konstrukcji przed korektą

Lżejszy i bardziej stromy dach oraz wyższe ściany wymagały trzech korekt:

| Element | Przed korektą | Korekta | Po korekcie |
|---|---|---|---|
| Słupki szczytów przy kalenicy (5,66 m), wiatr | 138 % (ugięcie) | podwójne 2×6×14 powyżej 5,0 m | 95 % |
| Kotwy podstaw słupów tarasu | 106 % | obliczenie dla wąskiego trzonu (PN-EN 1992-4, h'_ef) i zbrojenie podłużne trzonu | 59 % |
| Odrywanie stopy FS7 przy wodzie w poziomie terenu | 104 % | stopy środkowe 135×135×30 i 220×60×50 | 97 % |

## 3. Nowe sprawy do potwierdzenia

| Nr | Sprawa | Co zrobić |
|---|---|---|
| E-10 | Pokoje 11 m² o wysokości do 4,89 m | Decyzja Inwestora: zostawić, obniżyć sufit albo antresola (wtedy ponownie § 67, § 53 i liczba kondygnacji) |
| E-11 | Blacha na deskowaniu: klasa B_ROOF(t1) | Deklaracja producenta (powłoka, grubość ≥ 0,5 mm) w PAB |
| E-12 | Śnieg na gładkiej blasze 40° | Płotki na obu okapach; mocowanie do rąbków i siły w PT. Bez nich śnieg spada na dach tarasu |
| E-13 | Okno N w kuchni jest stałe | Mycie z zewnątrz z poziomu terenu; przewietrzanie przez okno W; szyba wewnętrzna hartowana przy blacie |
| E-14 | Płyta grzejna na blacie N | Odległość od okna i zasłon wg instrukcji; szafki nad płytą z okapem w obiegu zamkniętym |
