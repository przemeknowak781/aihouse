# Wentylacja

## Wentylacja mechaniczna z odzyskiem ciepła — bilans powietrza i dobór centrali

**Podstawa:** PN-83/B-03430/Az3:2000 (przez WT § 147 ust. 1, § 149 ust. 1) [NZW]; WT § 148–154; rozp. (UE) 1253/2014

> Źródło strumieni: bilans projektowy (minima PN-83/B-03430/Az3 + nawiew 20 m³/h·os., rozdział nawiewu proporcjonalnie do powierzchni pokoi, min. 20 m³/h na pokój).

| Pom. | Nazwa | Rodzaj | A [m²] | V [m³] | Wywiew min [m³/h] | Wywiew [m³/h] | Nawiew [m³/h] | Transfer [m³/h] | n [h⁻¹] | Podstawa wywiewu |
|:---|:---|:---|---:|---:|---:|---:|---:|---:|---:|:---|
| 0.01 | Pokój dzienny z holem | pokoj | 19,1 | 74,3 | 0 | 0 | 37 | 0 | 0,50 | — |
| 0.02 | Kuchnia | kuchnia | 7,6 | 29,2 | 30 | 30 | 0 | 30 | 1,03 | kuchnia z kuchenką elektryczną, ≤ 3 osób |
| 0.03 | Łazienka | lazienka | 3,8 | 10,2 | 50 | 50 | 0 | 50 | 4,88 | łazienka |
| 0.04 | Pokój 1 | pokoj | 11,2 | 43,0 | 0 | 0 | 22 | 0 | 0,50 | — |
| 0.05 | Pokój 2 | pokoj | 11,2 | 43,1 | 0 | 0 | 22 | 0 | 0,50 | — |
|  | **Razem** |  |  |  | 80 | 80 | 80 |  |  |  |

Strumień projektowy q = max(Σ nawiewu; Σ wywiewu) = **80 m³/h**; okresowo (kuchnia 120 m³/h) 170 m³/h. Centrala:  — V_nom = 200 m³/h, η_t = 0,85, P_el = SFP·q = 24 W; kanał główny Ø100 mm (v ≤ 3 m/s).

| Sprawdzenie | Wartość | Wynik |
|:---|:---|:---|
| Nawiew ≥ 20 m³/h·os. (WT § 149 ust. 1) | 80 ≥ 60 m³/h | ✔ spełnia |
| Wywiew ≥ minima PN-B-03430/Az3 (WT § 149 ust. 1) | 80 ≥ 80 m³/h | ✔ spełnia |
| Bilans nawiew = wywiew (±10 %) | 80 / 80 m³/h | ✔ spełnia |
| Wydajność centrali ≥ strumień okresowy (kuchnia 120 m³/h) | 250 ≥ 170 m³/h | ✔ spełnia |
| Odzysk ciepła ≥ 50 % (WT § 151 — obowiązkowy od 500 m³/h) | q = 80 m³/h; η = 0,85 | ✔ spełnia |
| Odzysk ciepła ≥ cel projektu 0,85 [ZAŁ] | η = 0,85 | ✔ spełnia |
| SFP nawiewu z odzyskiem (WT § 154 ust. 10–11) | 0,54 ≤ 1,90 kW/(m³/s) | ✔ spełnia |
| SFP wywiewu z odzyskiem (WT § 154 ust. 10–11) | 0,54 ≤ 1,30 kW/(m³/s) | ✔ spełnia |
| Ekoprojekt (UE) 1253/2014: SEC ≤ −20 kWh/(m²·a), by-pass, napęd wielobiegowy | SEC = −38 kWh/(m²·a) (klasa ?) | ✔ spełnia |
| Czerpnia dachowa ≥ 6 m od wywiewek (WT § 152 ust. 4) | 6,33 m | ✔ spełnia |
| Wyrzutnia ścienna ≥ 3 m w poziomie od okien pokoi i kuchni w tej ścianie (WT 2026 § 152 ust. 5–6) | 3,10 m | ✔ spełnia |
| Czerpnia poza strumieniem wyrzutni ściennej (WT 2026 § 151 ust. 2; ≥ 3 m [ZAŁ]) | 4,74 m | ✔ spełnia |

* Strumienie w modelu (`went`) nie spełniają minimów lub bilansu — przyjęto bilans projektowy (poniżej); do przeniesienia do modelu.

**Założenia i dane wejściowe:**

* Liczba osób: 3 [PROG] — źródło: brief §4; wymagania.yaml wentylacja.liczba_osob
* Centrala: model; η_t = 0,85, SFP = 0,30 Wh/m³
* Podział mocy wentylatorów nawiew/wywiew 50/50 do sprawdzenia SFP [ZAŁ]

---
*Wygenerowano: 2026-12-27 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
