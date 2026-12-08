# Obciążenie cieplne

## Projektowe obciążenie cieplne (PN-EN 12831-1:2017, kontrolnie PN-EN 12831:2006)

**Podstawa:** WT § 134 ust. 1–2 (θ_int), zał. 1 lp. 16; PN-EN 12831-1:2017-08 p. 6 (metoda podstawowa); PN-EN ISO 13370 (grunt), PN-EN ISO 13789 (przestrzenie nieogrzewane)

> Φ_HL,i = Φ_T,i + Φ_V,i + Φ_RH,i; Φ_V,i = 0,34·[q_inf·(θ_i − θ_e) + q_su·(θ_i − θ_su) + q_tr·(θ_i − θ_tr)].

| Pom. | Nazwa | θ_int [°C] | A [m²] | Φ_T [W] | q_inf [m³/h] | q_su [m³/h] | q_tr [m³/h] | Φ_V [W] | Φ_RH [W] | Φ_HL [W] | [W/m²] |
|:---|:---|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.01 | Pokój dzienny z holem | 20 | 21,7 | 598 | 5,2 | 40 | 0 | 113 | 0 | 711 | 32,7 |
| 0.02 | Kuchnia | 20 | 5,0 | 168 | 0,8 | 0 | 30 | 10 | 0 | 178 | 35,8 |
| 0.03 | Łazienka | 24 | 3,8 | 158 | 0,6 | 0 | 50 | 75 | 0 | 233 | 61,3 |
| 0.04 | Pokój 1 | 20 | 8,3 | 236 | 1,3 | 20 | 0 | 41 | 0 | 277 | 33,2 |
| 0.05 | Pokój 2 | 20 | 8,3 | 244 | 1,3 | 20 | 0 | 41 | 0 | 285 | 34,1 |
|  | **Budynek** |  | 47,2 | 1 404 |  |  |  | 221 | 0 | **1 624** | 34,4 |

θ_e = −18 °C; nawiew po odzysku θ_su = 16,4 °C (η = 0,85); n50 = 1,5 h⁻¹. Budynek: infiltracja z wsp. jednoczesności 0,5.

### Dobór źródła ciepła — pompa ciepła powietrze–woda

| Wielkość | Wartość |
|:---|:---|
| Projektowe obciążenie cieplne budynku Φ_HL | 1,62 kW |
| Wyrób (dane przykładowe) | Pompa ciepła powietrze–woda typu monoblok, czynnik R290, sterowanie inwerterowe — dane przykładowe z karty katalogowej typowej pompy ciepła powietrze–woda R290 klasy A+++ (35 °C) 7–8 kW (lub równoważna) |
| Moc PC przy A−7/W35 (deklaracja) | 8,0 kW |
| Moc PC przy θ_e = −18 °C (ekstrapolacja) | 5,80 kW |
| Punkt biwalentny (P_PC = Φ(θ)) | brak — P_PC(θ_e) ≥ Φ_HL (praca monowalentna) |
| Udział grzałki w cieple sezonowym (TMY Poznań, θ < 15 °C) | 0,00 % |
| Wymagana moc grzałki przy θ_e | 0,00 kW (zainstalowana 6,0 kW) |

Charakterystyka mocy PC — interpolacja liniowa punktów A−15/A−7/A2 (W35) z karty; zapotrzebowanie liniowe względem θ_e (θ_int = 20 °C). Przygotowanie c.w.u. — priorytet z blokadą ogrzewania; zasobnik wyrównuje obciążenie (sprawdzenie czasu ładowania w PT).

### Składniki strat przez przenikanie (pomieszczenia)

**0.01 Pokój dzienny z holem** (θ = 20 °C): Φ_T = 598 W

| Element | Opis | A [m²] | U [W/(m²K)] | ΔT [K] | Φ [W] |
|:---|:---|---:|---:|---:|---:|
| O0-01 | okno OD1 | 2,73 | 0,682 | 38,0 | 71 |
| O0-02 | drzwi DZ1 | 2,14 | 1,000 | 38,0 | 81 |
| W001 | sciana_zewn SZ1 | 9,40 | 0,156 | 38,0 | 56 |
| W003 | sciana_wewn → 0.03 (24 °C) | 4,41 | 0,862 | −4,0 | −15 |
| O0-07 | okno OD1 | 2,73 | 0,682 | 38,0 | 71 |
| W004 | sciana_zewn SZ1 | 8,09 | 0,156 | 38,0 | 48 |
| F005 | grunt POD-0 (f_g1·f_g2·G_w = 0,462) | 21,73 | 0,118 | 38,0 | 45 |
| R006 | dach DSP1 | 6,61 | 0,146 | 38,0 | 37 |
| R007 | dach DSP1 | 8,92 | 0,146 | 38,0 | 50 |
| R008 | dach DSP1 | 0,75 | 0,146 | 38,0 | 4 |
| R009 | dach DSP1 | 3,77 | 0,146 | 38,0 | 21 |
| R010 | dach DSP1 | 2,63 | 0,146 | 38,0 | 15 |
| TB | mostki (H_TB rozdzielone proporcjonalnie do pola obudowy) | 69,50 | — | 38,0 | 116 |

**0.02 Kuchnia** (θ = 20 °C): Φ_T = 168 W

| Element | Opis | A [m²] | U [W/(m²K)] | ΔT [K] | Φ [W] |
|:---|:---|---:|---:|---:|---:|
| W011 | sciana_wewn → 0.03 (24 °C) | 4,43 | 0,862 | −4,0 | −15 |
| O0-06 | okno OK1 | 1,53 | 0,727 | 38,0 | 42 |
| W012 | sciana_zewn SZ1 | 6,42 | 0,156 | 38,0 | 38 |
| W013 | sciana_zewn SZ1 | 4,43 | 0,156 | 38,0 | 26 |
| F014 | grunt POD-0 (f_g1·f_g2·G_w = 0,462) | 4,98 | 0,118 | 38,0 | 10 |
| R015 | dach DSP1 | 5,18 | 0,146 | 38,0 | 29 |
| TB | mostki (H_TB rozdzielone proporcjonalnie do pola obudowy) | 22,55 | — | 38,0 | 38 |

**0.03 Łazienka** (θ = 24 °C): Φ_T = 158 W

| Element | Opis | A [m²] | U [W/(m²K)] | ΔT [K] | Φ [W] |
|:---|:---|---:|---:|---:|---:|
| O0-05 | okno OK2 | 0,77 | 0,817 | 42,0 | 26 |
| W016 | sciana_zewn SZ1 | 5,39 | 0,156 | 42,0 | 35 |
| W017 | sciana_wewn → 0.02 (20 °C) | 4,37 | 0,862 | 4,0 | 15 |
| W018 | sciana_wewn → 0.01 (20 °C) | 4,31 | 0,862 | 4,0 | 15 |
| W019 | sciana_wewn → 0.04 (20 °C) | 4,37 | 0,328 | 4,0 | 6 |
| F020 | grunt POD-0 (f_g1·f_g2·G_w = 0,556) | 3,80 | 0,118 | 42,0 | 10 |
| R021 | dach DSP1 | 3,95 | 0,146 | 42,0 | 24 |
| TB | mostki (H_TB rozdzielone proporcjonalnie do pola obudowy) | 13,90 | — | 42,0 | 26 |

**0.04 Pokój 1** (θ = 20 °C): Φ_T = 236 W

| Element | Opis | A [m²] | U [W/(m²K)] | ΔT [K] | Φ [W] |
|:---|:---|---:|---:|---:|---:|
| W022 | sciana_zewn SZ1 | 7,82 | 0,156 | 38,0 | 46 |
| W023 | sciana_wewn → 0.03 (24 °C) | 5,69 | 0,328 | −4,0 | −7 |
| O0-04 | okno OK1 | 1,53 | 0,727 | 38,0 | 42 |
| W025 | sciana_zewn SZ1 | 6,00 | 0,156 | 38,0 | 36 |
| F026 | grunt POD-0 (f_g1·f_g2·G_w = 0,462) | 8,32 | 0,118 | 38,0 | 17 |
| R027 | dach DSP1 | 8,66 | 0,146 | 38,0 | 48 |
| TB | mostki (H_TB rozdzielone proporcjonalnie do pola obudowy) | 32,32 | — | 38,0 | 54 |

**0.05 Pokój 2** (θ = 20 °C): Φ_T = 244 W

| Element | Opis | A [m²] | U [W/(m²K)] | ΔT [K] | Φ [W] |
|:---|:---|---:|---:|---:|---:|
| W029 | sciana_zewn SZ1 | 7,82 | 0,156 | 38,0 | 46 |
| O0-03 | okno OK1 | 1,53 | 0,727 | 38,0 | 42 |
| W030 | sciana_zewn SZ1 | 6,02 | 0,156 | 38,0 | 36 |
| F032 | grunt POD-0 (f_g1·f_g2·G_w = 0,462) | 8,35 | 0,118 | 38,0 | 17 |
| R033 | dach DSP1 | 7,83 | 0,146 | 38,0 | 43 |
| R034 | dach DSP1 | 0,86 | 0,146 | 38,0 | 5 |
| TB | mostki (H_TB rozdzielone proporcjonalnie do pola obudowy) | 32,42 | — | 38,0 | 54 |

**Założenia i dane wejściowe:**

* θ_e = −18 °C (strefa II, Poznań), θ_m,e = 7,9 °C [NZW] — źródło: NA do PN-EN 12831:2006; rejestr W-150
* Szczelność: n50 = 1,5 h⁻¹ (cel projektu — do potwierdzenia próbą PN-EN ISO 9972); e_i = 0,02/0,03 (osłonięcie średnie), ε = 1,0 [NZW] — źródło: PN-EN 12831:2006 tab. D.6–D.7
* Nawiew po odzysku: θ_su = θ_e + η·(θ_ex − θ_e) = 16,4 °C (η = 0,85; bez nagrzewnicy wtórnej); powietrze transferowe do łazienek o θ = 20,0 °C [ZAŁ]

---
*Wygenerowano: 2026-12-08 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
