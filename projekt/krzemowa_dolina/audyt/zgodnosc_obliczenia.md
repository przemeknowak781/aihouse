# Obliczenia do audytu zgodności z WT — model v0.7

Wygenerowano skryptem `tools/krzemowa_dolina/audyt_przepisy.py` (2026-12-27). Założenia: rama okna 0,08 m na stronę; równonoc 2026-09-23, górowanie 12:51 CEST; 52.27° N, 15.43° E.

## Wysokości pomieszczeń (§ 67, § 71)

| Nr | Pomieszczenie | Pow. [m²] | h min [m] | h max [m] | h śr. (min+max)/2 [m] | h śr. po powierzchni [m] |
|---|---|---|---|---|---|---|
| 0.01 | Pokój dzienny z holem | 19,11 | 3,701 | 4,889 | 4,295 | 4,649 |
| 0.02 | Kuchnia | 7,60 | 3,685 | 4,889 | 4,287 | 4,544 |
| 0.03 | Łazienka | 3,80 | 2,700 | 2,700 | 2,700 | 2,700 |
| 0.04 | Pokój 1 | 11,15 | 3,693 | 4,889 | 4,291 | 4,583 |
| 0.05 | Pokój 2 | 11,19 | 3,701 | 4,889 | 4,295 | 4,588 |

## Okna — przesłanianie (§ 12) i powierzchnia w świetle ościeżnicy

| Otwór | Symbol | Ściana | Pomieszczenie | Wymiary [m] | A w świetle ościeżnicy [m²] | § 12 | Przeszkoda (d / h) |
|---|---|---|---|---|---|---|---|
| O0-01 | OK1 | S0-01 | 0.01 | 1,30 × 1,18 | 1,16 | **niespełniony** | DS2 (zadaszenie tarasu): 0,07 / 2,03 |
| O0-02 | DZ1 | S0-01 | 0.01 | 2,00 × 2,10 | 3,57 | **niespełniony** | DS2 (zadaszenie tarasu): 0,07 / 2,10 |
| O0-03 | OK1 | S0-01 | 0.05 | 1,30 × 1,18 | 1,16 | **niespełniony** | DS2 (zadaszenie tarasu): 0,07 / 2,03 |
| O0-04 | OK3 | S0-02 | 0.04 | 1,60 × 1,18 | 1,47 | spełniony | — |
| O0-05 | OK2 | S0-03 | 0.03 | 0,65 × 1,18 | 0,50 | spełniony | — |
| O0-06 | OK4 | S0-03 | 0.02 | 2,10 × 0,60 | 0,85 | spełniony | — |
| O0-07 | DZ2 | S0-04 | 0.01 | 1,10 × 2,10 | 1,82 | spełniony | DS2 (zadaszenie tarasu): 1,91 / 2,10 |
| O0-08 | OK1 | S0-04 | 0.02 | 1,30 × 1,18 | 1,16 | spełniony | — |
| OP-1 | OP1 | połać S | 0.05 | 0,78 × 1,40 | 0,84 | spełniony | — |
| OP-2 | OP1 | połać S | 0.05 | 0,78 × 1,40 | 0,84 | spełniony | — |

## Oświetlenie dzienne (§ 53) i nasłonecznienie (§ 56)

| Nr | Pomieszczenie | Pow. [m²] | Okna | ΣA okien [m²] | ΣA okien spełn. § 12 [m²] | A/F (wszystkie) | A/F (§ 12) | Nasłonecznienie [h] |
|---|---|---|---|---|---|---|---|---|
| 0.01 | Pokój dzienny z holem | 19,11 | O0-01, O0-02, O0-07 | 6,56 | 1,82 | 1:2,9 | 1:10,5 | 7,2 |
| 0.02 | Kuchnia | 7,60 | O0-06, O0-08 | 2,02 | 2,02 | 1:3,8 | 1:3,8 | 5,5 |
| 0.03 | Łazienka | 3,80 | O0-05 | 0,50 | 0,50 | 1:7,6 | 1:7,6 | 0,0 |
| 0.04 | Pokój 1 | 11,15 | O0-04 | 1,47 | 1,47 | 1:7,6 | 1:7,6 | 3,2 |
| 0.05 | Pokój 2 | 11,19 | O0-03, OP-1, OP-2 | 2,85 | 1,69 | 1:3,9 | 1:6,6 | 8,3 |

Pokój dzienny z kuchnią (przestrzeń otwarta): 26,71 m², okna spełniające § 12: 3,84 m² → 1:7,0.

## Drzwi (§ 58, § 70, § 74)

| Otwór | Typ | Między | Światło ościeżnicy (szac.) [m] | Otwieranie |
|---|---|---|---|---|
| O0-02 | drzwi_zewn | Pokój dzienny z holem | 1,84 × 2,02 (2 skrzydła po 0,92) | R prawa do_wewn |
| O0-07 | drzwi_zewn | Pokój dzienny z holem | 0,94 × 2,02 | R lewa na_zewn |
| O0-09 | drzwi | Pokój dzienny z holem / Pokój 2 | 0,80 × 2,00 | R prawa do_wewn |
| O0-10 | drzwi | Pokój dzienny z holem / Pokój 1 | 0,80 × 2,00 | R lewa do_wewn |
| O0-11 | drzwi | Łazienka / Pokój dzienny z holem | 0,80 × 2,00 | R lewa na_zewn |

## Stopnie przy wejściu (§ 63–64)

| Element | Wysokość stopnia [m] | Szerokość biegu [m] | Głębokość stopnia [m] |
|---|---|---|---|
| stopnie tarasu (S): T2 | 0,120 | 2,00 | 0,35 |
| stopnie tarasu (S): T3 | 0,120 | 2,00 | 0,35 |
| stopnie tarasu (S): T4 | 0,120 | 2,00 | 0,35 |
| stopnie tarasu (S): teren | 0,131 | — | — |
| podest i stopnie W: T5 (podest, od progu) | 0,020 | 1,50 | 1,33 |
| podest i stopnie W: T6 | 0,143 | 1,33 | 0,35 |
| podest i stopnie W: T7 | 0,144 | 1,33 | 0,35 |
| podest i stopnie W: teren | 0,143 | — | — |
