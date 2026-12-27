# Charakterystyka energetyczna

## Charakterystyka energetyczna — A: PC R290 + PV + rekuperacja

**Podstawa:** rozp. MIiR z 27.02.2015 (Dz.U. 2015 poz. 376 ze zm., ost. Dz.U. 2023 poz. 697) — metoda obliczeniowa miesięczna; WT § 328–329 (EP_max); RPB § 23 pkt 11 lit. a–d

> System: pompa ciepła powietrze–woda (R290) + ogrzewanie podłogowe 35/28 °C z regulacją pokojową + c.w.u. z PC (zasobnik) + wentylacja z odzyskiem + PV.

### Współczynniki strat ciepła

| Składnik | H [W/K] |
|:---|---:|
| ściany zewnętrzne | 14,30 |
| okna i drzwi balkonowe | 13,29 |
| drzwi zewnętrzne | 0,00 |
| dachy/stropodachy | 8,34 |
| stropy nad powietrzem zewn. | 0,00 |
| grunt (f_g1·f_g2·G_w·A·U) | 2,91 |
| przestrzenie nieogrzewane (b_u) | 0,00 |
| mostki cieplne H_TB | 8,73 |
| **H_tr razem** | **47,57** |
| H_ve = 0,34·[(1 − η_oc)·V_su + V_x] (V_su = 80 m³/h, η_oc = 0,85, V_x = 21,0 m³/h) | 10,99 |

A_f = 52,85 m²; V = 199,8 m³; θ_int,H = 20,21 °C; C_m = 8,7 MJ/K; τ = 41,4 h; a_H = 3,76.

### Bilans miesięczny [kWh]

| Wielkość | I | II | III | IV | V | VI | VII | VIII | IX | X | XI | XII | Rok |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| θ_e [°C] | 0,2 | −1,8 | 2,7 | 8,3 | 13,0 | 16,8 | 18,2 | 18,4 | 13,5 | 7,0 | 2,2 | −0,1 |  |
| Q_tr | 709 | 702 | 618 | 409 | 256 | 116 | 69 | 65 | 229 | 467 | 618 | 720 | 4 979 |
| Q_ve | 164 | 162 | 143 | 95 | 59 | 27 | 16 | 15 | 53 | 108 | 143 | 166 | 1 151 |
| Q_int | 267 | 241 | 267 | 259 | 267 | 259 | 267 | 267 | 259 | 267 | 259 | 267 | 3 148 |
| Q_sol | 104 | 121 | 217 | 316 | 414 | 450 | 435 | 357 | 255 | 156 | 102 | 72 | 2 999 |
| γ | 0,43 | 0,42 | 0,64 | 1,14 | 2,16 | 4,98 | 8,24 | 7,85 | 1,82 | 0,74 | 0,47 | 0,38 |  |
| η_H,gn | 0,976 | 0,977 | 0,925 | 0,735 | 0,449 | 0,200 | 0,121 | 0,127 | 0,521 | 0,891 | 0,967 | 0,983 |  |
| Q_H,nd | 510 | 510 | 314 | 81 | 10 | 0 | 0 | 0 | 14 | 197 | 412 | 553 | 2 602 |
| Q_W,nd | 108 | 98 | 108 | 105 | 108 | 105 | 108 | 108 | 105 | 108 | 105 | 108 | 1 273 |
| Q_K,H | 133 | 133 | 82 | 21 | 3 | 0 | 0 | 0 | 4 | 51 | 107 | 144 | 677 |
| Q_K,W | 83 | 75 | 83 | 80 | 83 | 80 | 83 | 83 | 80 | 83 | 80 | 83 | 973 |
| E_pom | 48 | 43 | 48 | 46 | 29 | 28 | 29 | 29 | 46 | 48 | 46 | 48 | 487 |
| E_PV | 72 | 90 | 177 | 236 | 306 | 311 | 297 | 252 | 184 | 107 | 69 | 43 | 2 143 |
| a_n | 0,61 | 0,58 | 0,42 | 0,34 | 0,28 | 0,28 | 0,29 | 0,31 | 0,36 | 0,50 | 0,61 | 0,69 |  |
| E_PV,sys | 44 | 52 | 75 | 80 | 86 | 88 | 86 | 78 | 66 | 53 | 42 | 30 | 780 |

![Bilans miesięczny](bilans_energii.png)

### Sprawności i energia pomocnicza

| System | η_g | η_s | η_d | η_e | η_tot | Źródło |
|:---|---:|---:|---:|---:|---:|:---|
| ogrzewanie | 4,500 | 1,00 | 0,96 | 0,89 | 3,845 | SCOP = 4,50 (PN-EN 14825, dane przykładowe z karty katalogowej typowej pompy ciepła powietrze–woda R290 klasy A+++ (35 °C) 7–8 kW (lub równoważna)); η_H,e = 0,89 (tab. 3 lp. 6b), η_H,d = 0,96 (tab. 6 lp. 3a), η_H,s = 1,00 (tab. 8 lp. 3) |
| c.w.u. | 3,200 | 0,793 | 0,60 | — | 1,522 | COP_cwu = 3,20 (PN-EN 16147); η_W,s = 0,793 (zasobnik 150 dm³, strata postojowa 38 W); η_W,d = 0,60 (bez cyrkulacji w EP — `energia.cwu.cyrkulacja` modelu; wartość zachowawcza) |

| Urządzenie pomocnicze | P [W] | t [h/rok] | E [kWh/rok] | System |
|:---|---:|---:|---:|:---|
| pompa obiegowa ogrzewania podłogowego (EC) | 25,0 | 5 808 | 145 | H |
| sterownik/grzałka tacy PC (poza SCOP) | 15,0 | 8 760 | 131 | H |
| wentylatory centrali (P = SFP·q) | 24,0 | 8 760 | 210 | H |

### Wskaźniki

| Wskaźnik | Wartość | Jedn. |
|:---|---:|:---|
| Q_H,nd (ogrzewanie i wentylacja) | 2 602 | kWh/rok |
| Q_W,nd (c.w.u., wzór (61)) | 1 273 | kWh/rok |
| EU = (Q_H,nd + Q_W,nd)/A_f | 73,3 | kWh/(m²·rok) |
| Q_K = Q_K,H + Q_K,W + E_el,pom | 2 136 | kWh/rok |
| EK = Q_K/A_f | 40,4 | kWh/(m²·rok) |
| Produkcja PV / zużyta przez systemy (w = 0) | 2 143 / 780 | kWh/rok |
| EP_H (ogrzewanie + pomocnicze H) | 38,9 | kWh/(m²·rok) |
| EP_W (c.w.u. + pomocnicze W) | 25,2 | kWh/(m²·rok) |
| **EP = Q_p/A_f** | **64,2** | kWh/(m²·rok) |
| EP_max (WT § 329) | 70,0 | kWh/(m²·rok) |
| Wynik | ✔ spełnia |  |
| E_CO2 | 0,0142 | t CO2/(m²·rok) |
| U_oze (wzór (100)) [INT] | 73,1 | % |
| Koszt energii (eksploatacja) [ZAŁ] | 1 964 | zł/rok |

Autokonsumpcja PV (symulacja godzinowa TMY): produkcja 2 143 kWh/rok, zużyta przez systemy techniczne 780 kWh/rok (a = 0,36), przez urządzenia domowe 630 kWh/rok; reszta oddana do sieci (nie obniża EP).

**Założenia i dane wejściowe:**

* PC: SCOP = 4,50, COP_cwu = 3,20, udział grzałki w ogrzewaniu 0,00 % (TMY) [DANE PRZYKŁADOWE – FIKCYJNE] — źródło: dane przykładowe z karty katalogowej typowej pompy ciepła powietrze–woda R290 klasy A+++ (35 °C) 7–8 kW (lub równoważna)
* Dezynfekcja termiczna c.w.u. grzałką: 136 kWh/rok (1×/tydz., 150 dm³, 55→70 °C) [ZAŁ] — źródło: WT § 120 ust. 2a; rejestr W-133
* Dane klimatyczne: typowy rok meteorologiczny ISO (PN-EN ISO 15927-4:2007), stacja Poznań (Ławica) (WMO 12330), okres 1971–2000; Ministerstwo Inwestycji i Rozwoju (archiwum) — „Dane do obliczeń energetycznych budynków”, pliki wmo123300iso.zip (godzinowy) i wmo123300iso_stat.txt (statystyki miesięczne); https://www.gov.pl/web/archiwum-inwestycje-rozwoj/dane-do-obliczen-energetycznych-budynkow (pobrano 2026-09-25)
* θ_int,H = 20,21 °C (średnia ważona kubaturą temperatur pomieszczeń wg WT § 134 ust. 2) — źródło: metodologia pkt 5.2.3.1.1, przypis *
* Pojemność cieplna: klasa „srednia” — C_m = 165 kJ/(m²·K)·A_f [NZW] — źródło: PN-EN ISO 13790:2008 tab. 12
* Infiltracja przy pracy wentylatorów: V_x = V·n50·e/(1 + (f/e)·(ΔV/(V·n50))²), n50 = 1,5 h⁻¹ (cel — do potwierdzenia próbą; bez próby metodologia każe przyjąć 4 h⁻¹), e = 0,07, f = 15 [NZW] — źródło: metodologia tab. 21 i przypis do V_x,su; PN-EN ISO 13789
* Zyski słoneczne: C_i = A_g/A_w z obliczeń U_w, g_gl = 0,9·g_n, F_sh,gl = 1 (osłony ruchome podniesione w sezonie grzewczym), F_sh — zacienienie stałe z TMY [NZW] — źródło: metodologia wzór (59); PN-EN ISO 13790 p. 11.4
* Wskaźniki emisji CO2: energia elektryczna 553 kg/MWh; gaz ziemny 56,16 kg/GJ — źródło: KOBiZE, „Wskaźniki emisyjności CO2 … dla energii elektrycznej … za 2024 rok”, grudzień 2025, tab. 2 (odbiorcy końcowi); KOBiZE, „Wartości opałowe (WO) i wskaźniki emisji CO2 (WE) w roku 2023 …”, grudzień 2025, tab. 15
* Ceny energii (koszty eksploatacji, poza EP): 1,05 zł/kWh el., 0,36 zł/kWh gazu + opłaty stałe [ZAŁ] — źródło: założenie projektowe na IX 2026 (rząd wielkości taryf G11/W-3.6 dla Poznania); aktualizacja: bip.ure.gov.pl — taryfy energii elektrycznej i paliw gazowych
* PV 2,58 kWp (6 × 430 Wp), azymut 159°, nachylenie 30°, PR = 0,80; autokonsumpcja przez systemy techniczne — miesięczny współczynnik a_n z symulacji godzinowej TMY (urządzenia domowe 2500 kWh/rok konkurują o energię PV, sterowanie ładowania c.w.u. w godz. 11–15: tak) [INT] — źródło: metodologia tab. 1 lp. 6 (w = 0); R6-15 (brak wytycznych — założenie zachowawcze)

### Wrażliwość

| Wariant | EP [kWh/(m²·rok)] | EP ≤ EP_max |
|:---|:---|:---|
| A (n50 = 4 h⁻¹ — brak próby szczelności) | 76,4 | ✘ NIE spełnia |
| A (Ψ „dobra praktyka” zamiast domyślnych PN-EN ISO 14683: H_TB = 8,7 zamiast 8,7 W/K) | 64,2 | ✔ spełnia |

---
*Wygenerowano: 2026-12-27 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
