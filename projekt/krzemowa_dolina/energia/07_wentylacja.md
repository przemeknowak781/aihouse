# Wentylacja

## Wentylacja mechaniczna z odzyskiem ciepła — bilans powietrza i dobór centrali

**Podstawa:** PN-83/B-03430/Az3:2000 (przez WT § 147 ust. 1, § 149 ust. 1) [NZW]; WT § 148–154; rozp. (UE) 1253/2014

> Źródło strumieni: bilans projektowy (minima PN-83/B-03430/Az3 + nawiew 20 m³/h·os., rozdział nawiewu proporcjonalnie do powierzchni pokoi, min. 20 m³/h na pokój).

| Pom. | Nazwa | Rodzaj | A [m²] | V [m³] | Wywiew min [m³/h] | Wywiew [m³/h] | Nawiew [m³/h] | Transfer [m³/h] | n [h⁻¹] | Podstawa wywiewu |
|:---|:---|:---|---:|---:|---:|---:|---:|---:|---:|:---|
| 0.01 | Pokój dzienny z holem | pokoj | 21,7 | 57,6 | 0 | 0 | 40 | 0 | 0,69 | — |
| 0.02 | Kuchnia | kuchnia | 5,0 | 13,2 | 30 | 30 | 0 | 30 | 2,26 | kuchnia z kuchenką elektryczną, ≤ 3 osób |
| 0.03 | Łazienka | lazienka | 3,8 | 10,1 | 50 | 50 | 0 | 50 | 4,95 | łazienka |
| 0.04 | Pokój 1 | pokoj | 8,3 | 22,1 | 0 | 0 | 20 | 0 | 0,90 | — |
| 0.05 | Pokój 2 | pokoj | 8,3 | 22,2 | 0 | 0 | 20 | 0 | 0,90 | — |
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
| Czerpnia ścienna: dolna krawędź ≥ 2,0 m nad terenem (WT § 152 ust. 3) | 2,40 m | ✔ spełnia |
| Czerpnia ścienna ≥ 8 m od: miejsce gromadzenia odpadów (WT § 152 ust. 3) | 15,45 m | ✔ spełnia |
| Czerpnia ścienna ≥ 8 m od: wywiewka kanalizacyjna (WT § 152 ust. 3) | 9,01 m | ✔ spełnia |
| Czerpnia–wyrzutnia ≥ 10 m (wyrzut poziomy, WT § 152 ust. 10) | 7,39 m | ✘ NIE spełnia |

* Strumienie w modelu (`went`) nie spełniają minimów lub bilansu — przyjęto bilans projektowy (poniżej); do przeniesienia do modelu.

**Założenia i dane wejściowe:**

* Liczba osób: 3 [PROG] — źródło: brief §4; wymagania.yaml wentylacja.liczba_osob
* Centrala: model; η_t = 0,85, SFP = 0,30 Wh/m³
* Podział mocy wentylatorów nawiew/wywiew 50/50 do sprawdzenia SFP [ZAŁ]

---
*Wygenerowano: 2026-12-18 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
