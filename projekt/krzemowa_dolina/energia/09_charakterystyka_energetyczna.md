# Charakterystyka energetyczna

## Charakterystyka energetyczna — A: PC R290 + PV + rekuperacja

**Podstawa:** rozp. MIiR z 27.02.2015 (Dz.U. 2015 poz. 376 ze zm., ost. Dz.U. 2023 poz. 697) — metoda obliczeniowa miesięczna; WT § 328–329 (EP_max); RPB § 23 pkt 11 lit. a–d

> System: pompa ciepła powietrze–woda (R290) + ogrzewanie podłogowe 35/28 °C z regulacją pokojową + c.w.u. z PC (zasobnik) + wentylacja z odzyskiem + PV.

### Współczynniki strat ciepła

| Składnik | H [W/K] |
|:---|---:|
| ściany zewnętrzne | 16,99 |
| okna i drzwi balkonowe | 13,23 |
| drzwi zewnętrzne | 0,00 |
| dachy/stropodachy | 9,47 |
| stropy nad powietrzem zewn. | 0,00 |
| grunt (f_g1·f_g2·G_w·A·U) | 2,90 |
| przestrzenie nieogrzewane (b_u) | 0,00 |
| mostki cieplne H_TB | 8,92 |
| **H_tr razem** | **51,51** |
| H_ve = 0,34·[(1 − η_oc)·V_su + V_x] (V_su = 80 m³/h, η_oc = 0,85, V_x = 24,8 m³/h) | 12,27 |

A_f = 52,85 m²; V = 236,3 m³; θ_int,H = 20,17 °C; C_m = 8,7 MJ/K; τ = 38,0 h; a_H = 3,53.

### Bilans miesięczny [kWh]

| Wielkość | I | II | III | IV | V | VI | VII | VIII | IX | X | XI | XII | Rok |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| θ_e [°C] | 0,2 | −1,8 | 2,7 | 8,3 | 13,0 | 16,8 | 18,2 | 18,4 | 13,5 | 7,0 | 2,2 | −0,1 |  |
| Q_tr | 767 | 759 | 668 | 442 | 276 | 124 | 74 | 69 | 247 | 504 | 668 | 778 | 5 376 |
| Q_ve | 183 | 181 | 159 | 105 | 66 | 30 | 18 | 16 | 59 | 120 | 159 | 185 | 1 281 |
| Q_int | 267 | 241 | 267 | 259 | 267 | 259 | 267 | 267 | 259 | 267 | 259 | 267 | 3 148 |
| Q_sol | 105 | 122 | 219 | 318 | 415 | 451 | 436 | 359 | 256 | 158 | 103 | 72 | 3 014 |
| γ | 0,39 | 0,39 | 0,59 | 1,05 | 1,99 | 4,62 | 7,71 | 7,35 | 1,69 | 0,68 | 0,44 | 0,35 |  |
| η_H,gn | 0,977 | 0,978 | 0,931 | 0,758 | 0,479 | 0,216 | 0,130 | 0,136 | 0,551 | 0,901 | 0,969 | 0,984 |  |
| Q_H,nd | 585 | 584 | 375 | 110 | 16 | 1 | 0 | 0 | 22 | 242 | 476 | 630 | 3 040 |
| Q_W,nd | 108 | 98 | 108 | 105 | 108 | 105 | 108 | 108 | 105 | 108 | 105 | 108 | 1 273 |
| Q_K,H | 152 | 152 | 98 | 29 | 4 | 0 | 0 | 0 | 6 | 63 | 124 | 164 | 791 |
| Q_K,W | 83 | 75 | 83 | 80 | 83 | 80 | 83 | 83 | 80 | 83 | 80 | 83 | 973 |
| E_pom | 48 | 43 | 48 | 46 | 48 | 28 | 29 | 29 | 46 | 48 | 46 | 48 | 505 |
| E_PV | 102 | 125 | 241 | 316 | 402 | 408 | 391 | 334 | 246 | 145 | 96 | 59 | 2 864 |
| a_n | 0,55 | 0,55 | 0,39 | 0,30 | 0,23 | 0,23 | 0,24 | 0,27 | 0,32 | 0,47 | 0,58 | 0,67 |  |
| E_PV,sys | 56 | 68 | 93 | 96 | 94 | 95 | 95 | 90 | 80 | 69 | 56 | 40 | 931 |

![Bilans miesięczny](bilans_energii.png)

### Sprawności i energia pomocnicza

| System | η_g | η_s | η_d | η_e | η_tot | Źródło |
|:---|---:|---:|---:|---:|---:|:---|
| ogrzewanie | 4,500 | 1,00 | 0,96 | 0,89 | 3,845 | SCOP = 4,50 (PN-EN 14825, dane przykładowe z karty katalogowej typowej pompy ciepła powietrze–woda R290 klasy A+++ (35 °C) 7–8 kW (lub równoważna)); η_H,e = 0,89 (tab. 3 lp. 6b), η_H,d = 0,96 (tab. 6 lp. 3a), η_H,s = 1,00 (tab. 8 lp. 3) |
| c.w.u. | 3,200 | 0,793 | 0,60 | — | 1,522 | COP_cwu = 3,20 (PN-EN 16147); η_W,s = 0,793 (zasobnik 150 dm³, strata postojowa 38 W); η_W,d = 0,60 (bez cyrkulacji w EP — `energia.cwu.cyrkulacja` modelu; wartość zachowawcza) |

| Urządzenie pomocnicze | P [W] | t [h/rok] | E [kWh/rok] | System |
|:---|---:|---:|---:|:---|
| pompa obiegowa ogrzewania podłogowego (EC) | 25,0 | 6 552 | 164 | H |
| sterownik/grzałka tacy PC (poza SCOP) | 15,0 | 8 760 | 131 | H |
| wentylatory centrali (P = SFP·q) | 24,0 | 8 760 | 210 | H |

### Wskaźniki

| Wskaźnik | Wartość | Jedn. |
|:---|---:|:---|
| Q_H,nd (ogrzewanie i wentylacja) | 3 040 | kWh/rok |
| Q_W,nd (c.w.u., wzór (61)) | 1 273 | kWh/rok |
| EU = (Q_H,nd + Q_W,nd)/A_f | 81,6 | kWh/(m²·rok) |
| Q_K = Q_K,H + Q_K,W + E_el,pom | 2 269 | kWh/rok |
| EK = Q_K/A_f | 42,9 | kWh/(m²·rok) |
| Produkcja PV / zużyta przez systemy (w = 0) | 2 864 / 931 | kWh/rok |
| EP_H (ogrzewanie + pomocnicze H) | 40,5 | kWh/(m²·rok) |
| EP_W (c.w.u. + pomocnicze W) | 22,8 | kWh/(m²·rok) |
| **EP = Q_p/A_f** | **63,3** | kWh/(m²·rok) |
| EP_max (WT § 329) | 70,0 | kWh/(m²·rok) |
| Wynik | ✔ spełnia |  |
| E_CO2 | 0,0140 | t CO2/(m²·rok) |
| U_oze (wzór (100)) [INT] | 75,7 | % |
| Koszt energii (eksploatacja) [ZAŁ] | 1 944 | zł/rok |

Autokonsumpcja PV (symulacja godzinowa TMY): produkcja 2 803 kWh/rok, zużyta przez systemy techniczne 910 kWh/rok (a = 0,32), przez urządzenia domowe 696 kWh/rok; reszta oddana do sieci (nie obniża EP).

**Założenia i dane wejściowe:**

* PC: SCOP = 4,50, COP_cwu = 3,20, udział grzałki w ogrzewaniu 0,00 % (TMY) [DANE PRZYKŁADOWE – FIKCYJNE] — źródło: dane przykładowe z karty katalogowej typowej pompy ciepła powietrze–woda R290 klasy A+++ (35 °C) 7–8 kW (lub równoważna)
* Dezynfekcja termiczna c.w.u. grzałką: 136 kWh/rok (1×/tydz., 150 dm³, 55→70 °C) [ZAŁ] — źródło: WT § 120 ust. 2a; rejestr W-133
* Dane klimatyczne: typowy rok meteorologiczny ISO (PN-EN ISO 15927-4:2007), stacja Poznań (Ławica) (WMO 12330), okres 1971–2000; Ministerstwo Inwestycji i Rozwoju (archiwum) — „Dane do obliczeń energetycznych budynków”, pliki wmo123300iso.zip (godzinowy) i wmo123300iso_stat.txt (statystyki miesięczne); https://www.gov.pl/web/archiwum-inwestycje-rozwoj/dane-do-obliczen-energetycznych-budynkow (pobrano 2026-09-25)
* θ_int,H = 20,17 °C (średnia ważona kubaturą temperatur pomieszczeń wg WT § 134 ust. 2) — źródło: metodologia pkt 5.2.3.1.1, przypis *
* Pojemność cieplna: klasa „srednia” — C_m = 165 kJ/(m²·K)·A_f [NZW] — źródło: PN-EN ISO 13790:2008 tab. 12
* Infiltracja przy pracy wentylatorów: V_x = V·n50·e/(1 + (f/e)·(ΔV/(V·n50))²), n50 = 1,5 h⁻¹ (cel — do potwierdzenia próbą; bez próby metodologia każe przyjąć 4 h⁻¹), e = 0,07, f = 15 [NZW] — źródło: metodologia tab. 21 i przypis do V_x,su; PN-EN ISO 13789
* Zyski słoneczne: C_i = A_g/A_w z obliczeń U_w, g_gl = 0,9·g_n, F_sh,gl = 1 (osłony ruchome podniesione w sezonie grzewczym), F_sh — zacienienie stałe z TMY [NZW] — źródło: metodologia wzór (59); PN-EN ISO 13790 p. 11.4
* Wskaźniki emisji CO2: energia elektryczna 553 kg/MWh; gaz ziemny 56,16 kg/GJ — źródło: KOBiZE, „Wskaźniki emisyjności CO2 … dla energii elektrycznej … za 2024 rok”, grudzień 2025, tab. 2 (odbiorcy końcowi); KOBiZE, „Wartości opałowe (WO) i wskaźniki emisji CO2 (WE) w roku 2023 …”, grudzień 2025, tab. 15
* Ceny energii (koszty eksploatacji, poza EP): 1,05 zł/kWh el., 0,36 zł/kWh gazu + opłaty stałe [ZAŁ] — źródło: założenie projektowe na IX 2026 (rząd wielkości taryf G11/W-3.6 dla Poznania); aktualizacja: bip.ure.gov.pl — taryfy energii elektrycznej i paliw gazowych
* PV 3,44 kWp (8 × 430 Wp), azymut 159°, nachylenie 40°, PR = 0,80; autokonsumpcja przez systemy techniczne — miesięczny współczynnik a_n z symulacji godzinowej TMY (urządzenia domowe 2500 kWh/rok konkurują o energię PV, sterowanie ładowania c.w.u. w godz. 11–15: tak) [INT] — źródło: metodologia tab. 1 lp. 6 (w = 0); R6-15 (brak wytycznych — założenie zachowawcze)

### Wrażliwość

| Wariant | EP [kWh/(m²·rok)] | EP ≤ EP_max |
|:---|:---|:---|
| A (n50 = 4 h⁻¹ — brak próby szczelności) | 76,6 | ✘ NIE spełnia |
| A (Ψ „dobra praktyka” zamiast domyślnych PN-EN ISO 14683: H_TB = 8,9 zamiast 8,9 W/K) | 63,3 | ✔ spełnia |

---
*Wygenerowano: 2026-12-27 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
