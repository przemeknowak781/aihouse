# Obliczenia do audytu zgodności z WT — model v0.4

Wygenerowano skryptem `tools/krzemowa_dolina/audyt_przepisy.py` (2026-12-18). Założenia: rama okna 0,08 m na stronę; równonoc 2026-09-23, górowanie 12:51 CEST; 52.27° N, 15.43° E.

## Wysokości pomieszczeń (§ 67, § 71)

| Nr | Pomieszczenie | Pow. [m²] | h min [m] | h max [m] | h śr. (min+max)/2 [m] | h śr. po powierzchni [m] |
|---|---|---|---|---|---|---|
| 0.01 | Pokój dzienny z holem | 21,73 | 2,397 | 2,660 | 2,529 | 2,630 |
| 0.02 | Kuchnia | 4,98 | 2,393 | 2,660 | 2,527 | 2,584 |
| 0.03 | Łazienka | 3,80 | 2,392 | 2,660 | 2,526 | 2,582 |
| 0.04 | Pokój 1 | 8,32 | 2,395 | 2,660 | 2,527 | 2,616 |
| 0.05 | Pokój 2 | 8,35 | 2,397 | 2,660 | 2,529 | 2,617 |

## Okna — przesłanianie (§ 12) i powierzchnia w świetle ościeżnicy

| Otwór | Symbol | Ściana | Pomieszczenie | Wymiary [m] | A w świetle ościeżnicy [m²] | § 12 | Przeszkoda (d / h) |
|---|---|---|---|---|---|---|---|
| O0-01 | OD1 | S0-01 | 0.01 | 1,30 × 2,10 | 2,21 | **niespełniony** | DS2 (zadaszenie tarasu): 0,62 / 2,05 |
| O0-02 | DZ1 | S0-01 | 0.01 | 1,10 × 2,10 | 0,00 | **niespełniony** | DS2 (zadaszenie tarasu): 0,62 / 2,05 |
| O0-03 | OK1 | S0-02 | 0.05 | 1,30 × 1,18 | 1,16 | spełniony | — |
| O0-04 | OK1 | S0-02 | 0.04 | 1,30 × 1,18 | 1,16 | spełniony | — |
| O0-05 | OK2 | S0-03 | 0.03 | 0,65 × 1,18 | 0,50 | spełniony | — |
| O0-06 | OK1 | S0-03 | 0.02 | 1,30 × 1,18 | 1,16 | spełniony | — |
| O0-07 | OD2 | S0-04 | 0.01 | 1,80 × 2,10 | 3,18 | spełniony | — |

## Oświetlenie dzienne (§ 53) i nasłonecznienie (§ 56)

| Nr | Pomieszczenie | Pow. [m²] | Okna | ΣA okien [m²] | ΣA okien spełn. § 12 [m²] | A/F (wszystkie) | A/F (§ 12) | Nasłonecznienie [h] |
|---|---|---|---|---|---|---|---|---|
| 0.01 | Pokój dzienny z holem | 21,73 | O0-01, O0-07 | 5,39 | 3,18 | 1:4,0 | 1:6,8 | 5,8 |
| 0.02 | Kuchnia | 4,98 | O0-06 | 1,16 | 1,16 | 1:4,3 | 1:4,3 | 0,0 |
| 0.03 | Łazienka | 3,80 | O0-05 | 0,50 | 0,50 | 1:7,6 | 1:7,6 | 0,0 |
| 0.04 | Pokój 1 | 8,32 | O0-04 | 1,16 | 1,16 | 1:7,2 | 1:7,2 | 4,0 |
| 0.05 | Pokój 2 | 8,35 | O0-03 | 1,16 | 1,16 | 1:7,2 | 1:7,2 | 3,9 |

Pokój dzienny z kuchnią (przestrzeń otwarta): 26,71 m², okna spełniające § 12: 4,34 m² → 1:6,1.

## Drzwi (§ 58, § 70, § 74)

| Otwór | Typ | Między | Światło ościeżnicy (szac.) [m] | Otwieranie |
|---|---|---|---|---|
| O0-02 | drzwi_zewn | Pokój dzienny z holem | 0,94 × 2,02 | R prawa do_wewn |
| O0-08 | drzwi | Pokój dzienny z holem / Pokój 2 | 0,80 × 2,00 | R prawa do_wewn |
| O0-09 | drzwi | Pokój dzienny z holem / Pokój 1 | 0,80 × 2,00 | R lewa do_wewn |
| O0-10 | drzwi | Łazienka / Pokój dzienny z holem | 0,80 × 2,00 | R lewa na_zewn |

## Stopnie przy wejściu (§ 63–64)

| Element | Wysokość stopnia [m] | Szerokość biegu [m] | Głębokość stopnia [m] |
|---|---|---|---|
| T2 | 0,120 | 1,20 | 0,35 |
| T3 | 0,120 | 1,20 | 0,35 |
| T4 | 0,120 | 1,20 | 0,35 |
| teren | 0,130 | — | — |
