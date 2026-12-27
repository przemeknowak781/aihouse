# Obciążenie cieplne

## Projektowe obciążenie cieplne (PN-EN 12831-1:2017, kontrolnie PN-EN 12831:2006)

**Podstawa:** WT § 134 ust. 1–2 (θ_int), zał. 1 lp. 16; PN-EN 12831-1:2017-08 p. 6 (metoda podstawowa); PN-EN ISO 13370 (grunt), PN-EN ISO 13789 (przestrzenie nieogrzewane)

> Φ_HL,i = Φ_T,i + Φ_V,i + Φ_RH,i; Φ_V,i = 0,34·[q_inf·(θ_i − θ_e) + q_su·(θ_i − θ_su) + q_tr·(θ_i − θ_tr)].

| Pom. | Nazwa | θ_int [°C] | A [m²] | Φ_T [W] | q_inf [m³/h] | q_su [m³/h] | q_tr [m³/h] | Φ_V [W] | Φ_RH [W] | Φ_HL [W] | [W/m²] |
|:---|:---|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.01 | Pokój dzienny z holem | 20 | 19,1 | 592 | 6,7 | 37 | 0 | 129 | 0 | 720 | 37,7 |
| 0.02 | Kuchnia | 20 | 7,6 | 284 | 2,6 | 0 | 30 | 33 | 0 | 317 | 41,7 |
| 0.03 | Łazienka | 24 | 3,8 | 170 | 0,6 | 0 | 50 | 75 | 0 | 245 | 64,5 |
| 0.04 | Pokój 1 | 20 | 11,2 | 337 | 2,6 | 22 | 0 | 58 | 0 | 395 | 35,4 |
| 0.05 | Pokój 2 | 20 | 11,2 | 413 | 2,6 | 22 | 0 | 58 | 0 | 471 | 42,1 |
|  | **Budynek** |  | 52,8 | 1 795 |  |  |  | 258 | 0 | **2 053** | 38,8 |

θ_e = −18 °C; nawiew po odzysku θ_su = 16,4 °C (η = 0,85); n50 = 1,5 h⁻¹. Budynek: infiltracja z wsp. jednoczesności 0,5.

### Dobór źródła ciepła — pompa ciepła powietrze–woda

| Wielkość | Wartość |
|:---|:---|
| Projektowe obciążenie cieplne budynku Φ_HL | 2,05 kW |
| Wyrób (dane przykładowe) | Pompa ciepła powietrze–woda typu monoblok, czynnik R290, sterowanie inwerterowe — dane przykładowe z karty katalogowej typowej pompy ciepła powietrze–woda R290 klasy A+++ (35 °C) 7–8 kW (lub równoważna) |
| Moc PC przy A−7/W35 (deklaracja) | 8,0 kW |
| Moc PC przy θ_e = −18 °C (ekstrapolacja) | 5,80 kW |
| Punkt biwalentny (P_PC = Φ(θ)) | brak — P_PC(θ_e) ≥ Φ_HL (praca monowalentna) |
| Udział grzałki w cieple sezonowym (TMY Poznań, θ < 15 °C) | 0,00 % |
| Wymagana moc grzałki przy θ_e | 0,00 kW (zainstalowana 6,0 kW) |

Charakterystyka mocy PC — interpolacja liniowa punktów A−15/A−7/A2 (W35) z karty; zapotrzebowanie liniowe względem θ_e (θ_int = 20 °C). Przygotowanie c.w.u. — priorytet z blokadą ogrzewania; zasobnik wyrównuje obciążenie (sprawdzenie czasu ładowania w PT).

### Składniki strat przez przenikanie (pomieszczenia)

**0.01 Pokój dzienny z holem** (θ = 20 °C): Φ_T = 592 W

| Element | Opis | A [m²] | U [W/(m²K)] | ΔT [K] | Φ [W] |
|:---|:---|---:|---:|---:|---:|
| O0-01 | okno OK1 | 1,53 | 0,727 | 38,0 | 42 |
| O0-02 | okno DZ1 | 4,20 | 0,706 | 38,0 | 113 |
| W001 | sciana_zewn SZ1 | 11,76 | 0,156 | 38,0 | 70 |
| W003 | sciana_wewn → 0.03 (24 °C) | 7,62 | 0,862 | −4,0 | −26 |
| O0-07 | okno DZ2 | 2,31 | 0,705 | 38,0 | 62 |
| W004 | sciana_zewn SZ1 | 10,98 | 0,156 | 38,0 | 65 |
| F005 | grunt POD-0 (f_g1·f_g2·G_w = 0,462) | 19,11 | 0,118 | 38,0 | 40 |
| R006 | dach DSP1 | 4,31 | 0,142 | 38,0 | 23 |
| R007 | dach DSP1 | 17,75 | 0,142 | 38,0 | 96 |
| TB | mostki (H_TB rozdzielone proporcjonalnie do pola obudowy) | 71,96 | — | 38,0 | 108 |

**0.02 Kuchnia** (θ = 20 °C): Φ_T = 284 W

| Element | Opis | A [m²] | U [W/(m²K)] | ΔT [K] | Φ [W] |
|:---|:---|---:|---:|---:|---:|
| W008 | sciana_wewn → 0.03 (24 °C) | 6,76 | 0,862 | −4,0 | −23 |
| O0-06 | okno OK4 | 1,58 | 0,797 | 38,0 | 48 |
| W009 | sciana_zewn SZ1 | 8,18 | 0,156 | 38,0 | 48 |
| O0-08 | okno OK1 | 1,53 | 0,727 | 38,0 | 42 |
| W010 | sciana_zewn SZ1 | 8,62 | 0,156 | 38,0 | 51 |
| F011 | grunt POD-0 (f_g1·f_g2·G_w = 0,462) | 7,60 | 0,118 | 38,0 | 16 |
| R012 | dach DSP1 | 8,78 | 0,142 | 38,0 | 47 |
| TB | mostki (H_TB rozdzielone proporcjonalnie do pola obudowy) | 36,29 | — | 38,0 | 54 |

**0.03 Łazienka** (θ = 24 °C): Φ_T = 170 W

| Element | Opis | A [m²] | U [W/(m²K)] | ΔT [K] | Φ [W] |
|:---|:---|---:|---:|---:|---:|
| O0-05 | okno OK2 | 0,77 | 0,817 | 42,0 | 26 |
| W013 | sciana_zewn SZ1 | 6,78 | 0,156 | 42,0 | 44 |
| W014 | sciana_wewn → 0.02 (20 °C) | 4,43 | 0,862 | 4,0 | 15 |
| W015 | sciana_wewn → 0.01 (20 °C) | 4,40 | 0,862 | 4,0 | 15 |
| W016 | sciana_wewn → 0.04 (20 °C) | 4,43 | 0,328 | 4,0 | 6 |
| F017 | grunt POD-0 (f_g1·f_g2·G_w = 0,556) | 3,80 | 0,118 | 42,0 | 10 |
| R018 | dach DSP1 | 4,38 | 0,142 | 42,0 | 26 |
| TB | mostki (H_TB rozdzielone proporcjonalnie do pola obudowy) | 15,72 | — | 42,0 | 26 |

**0.04 Pokój 1** (θ = 20 °C): Φ_T = 337 W

| Element | Opis | A [m²] | U [W/(m²K)] | ΔT [K] | Φ [W] |
|:---|:---|---:|---:|---:|---:|
| O0-04 | okno OK3 | 1,89 | 0,710 | 38,0 | 51 |
| W019 | sciana_zewn SZ1 | 9,66 | 0,156 | 38,0 | 57 |
| W020 | sciana_zewn SZ1 | 12,85 | 0,156 | 38,0 | 76 |
| W021 | sciana_wewn → 0.03 (24 °C) | 9,54 | 0,328 | −4,0 | −12 |
| F023 | grunt POD-0 (f_g1·f_g2·G_w = 0,462) | 11,15 | 0,118 | 38,0 | 23 |
| R024 | dach DSP1 | 12,88 | 0,142 | 38,0 | 69 |
| TB | mostki (H_TB rozdzielone proporcjonalnie do pola obudowy) | 48,43 | — | 38,0 | 73 |

**0.05 Pokój 2** (θ = 20 °C): Φ_T = 413 W

| Element | Opis | A [m²] | U [W/(m²K)] | ΔT [K] | Φ [W] |
|:---|:---|---:|---:|---:|---:|
| O0-03 | okno OK1 | 1,53 | 0,727 | 38,0 | 42 |
| W027 | sciana_zewn SZ1 | 11,32 | 0,156 | 38,0 | 67 |
| W028 | sciana_zewn SZ1 | 11,60 | 0,156 | 38,0 | 69 |
| F029 | grunt POD-0 (f_g1·f_g2·G_w = 0,462) | 11,19 | 0,118 | 38,0 | 23 |
| OD030 | okno OP1 | 1,09 | 0,974 | 38,0 | 40 |
| OD031 | okno OP1 | 1,09 | 0,974 | 38,0 | 40 |
| R032 | dach DSP1 | 10,74 | 0,142 | 38,0 | 58 |
| TB | mostki (H_TB rozdzielone proporcjonalnie do pola obudowy) | 48,56 | — | 38,0 | 73 |

**Założenia i dane wejściowe:**

* θ_e = −18 °C (strefa II, Poznań), θ_m,e = 7,9 °C [NZW] — źródło: NA do PN-EN 12831:2006; rejestr W-150
* Szczelność: n50 = 1,5 h⁻¹ (cel projektu — do potwierdzenia próbą PN-EN ISO 9972); e_i = 0,02/0,03 (osłonięcie średnie), ε = 1,0 [NZW] — źródło: PN-EN 12831:2006 tab. D.6–D.7
* Nawiew po odzysku: θ_su = θ_e + η·(θ_ex − θ_e) = 16,4 °C (η = 0,85; bez nagrzewnicy wtórnej); powietrze transferowe do łazienek o θ = 20,0 °C [ZAŁ]

---
*Wygenerowano: 2026-12-27 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
