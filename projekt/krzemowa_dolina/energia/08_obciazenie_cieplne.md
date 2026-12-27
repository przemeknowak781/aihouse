# Obciążenie cieplne

## Projektowe obciążenie cieplne (PN-EN 12831-1:2017, kontrolnie PN-EN 12831:2006)

**Podstawa:** WT § 134 ust. 1–2 (θ_int), zał. 1 lp. 16; PN-EN 12831-1:2017-08 p. 6 (metoda podstawowa); PN-EN ISO 13370 (grunt), PN-EN ISO 13789 (przestrzenie nieogrzewane)

> Φ_HL,i = Φ_T,i + Φ_V,i + Φ_RH,i; Φ_V,i = 0,34·[q_inf·(θ_i − θ_e) + q_su·(θ_i − θ_su) + q_tr·(θ_i − θ_tr)].

| Pom. | Nazwa | θ_int [°C] | A [m²] | Φ_T [W] | q_inf [m³/h] | q_su [m³/h] | q_tr [m³/h] | Φ_V [W] | Φ_RH [W] | Φ_HL [W] | [W/m²] |
|:---|:---|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.01 | Pokój dzienny z holem | 20 | 19,1 | 636 | 8,0 | 37 | 0 | 145 | 0 | 781 | 40,9 |
| 0.02 | Kuchnia | 20 | 7,6 | 297 | 3,1 | 0 | 30 | 40 | 0 | 337 | 44,3 |
| 0.03 | Łazienka | 24 | 3,8 | 180 | 0,6 | 0 | 50 | 75 | 0 | 256 | 67,4 |
| 0.04 | Pokój 1 | 20 | 11,2 | 369 | 3,1 | 22 | 0 | 65 | 0 | 433 | 38,9 |
| 0.05 | Pokój 2 | 20 | 11,2 | 448 | 3,1 | 22 | 0 | 65 | 0 | 513 | 45,8 |
|  | **Budynek** |  | 52,8 | 1 930 |  |  |  | 276 | 0 | **2 206** | 41,7 |

θ_e = −18 °C; nawiew po odzysku θ_su = 16,4 °C (η = 0,85); n50 = 1,5 h⁻¹. Budynek: infiltracja z wsp. jednoczesności 0,5.

### Dobór źródła ciepła — pompa ciepła powietrze–woda

| Wielkość | Wartość |
|:---|:---|
| Projektowe obciążenie cieplne budynku Φ_HL | 2,21 kW |
| Wyrób (dane przykładowe) | Pompa ciepła powietrze–woda typu monoblok, czynnik R290, sterowanie inwerterowe — dane przykładowe z karty katalogowej typowej pompy ciepła powietrze–woda R290 klasy A+++ (35 °C) 7–8 kW (lub równoważna) |
| Moc PC przy A−7/W35 (deklaracja) | 8,0 kW |
| Moc PC przy θ_e = −18 °C (ekstrapolacja) | 5,80 kW |
| Punkt biwalentny (P_PC = Φ(θ)) | brak — P_PC(θ_e) ≥ Φ_HL (praca monowalentna) |
| Udział grzałki w cieple sezonowym (TMY Poznań, θ < 15 °C) | 0,00 % |
| Wymagana moc grzałki przy θ_e | 0,00 kW (zainstalowana 6,0 kW) |

Charakterystyka mocy PC — interpolacja liniowa punktów A−15/A−7/A2 (W35) z karty; zapotrzebowanie liniowe względem θ_e (θ_int = 20 °C). Przygotowanie c.w.u. — priorytet z blokadą ogrzewania; zasobnik wyrównuje obciążenie (sprawdzenie czasu ładowania w PT).

### Składniki strat przez przenikanie (pomieszczenia)

**0.01 Pokój dzienny z holem** (θ = 20 °C): Φ_T = 636 W

| Element | Opis | A [m²] | U [W/(m²K)] | ΔT [K] | Φ [W] |
|:---|:---|---:|---:|---:|---:|
| O0-01 | okno OK1 | 1,53 | 0,744 | 38,0 | 43 |
| O0-02 | okno DZ1 | 4,20 | 0,721 | 38,0 | 115 |
| W001 | sciana_zewn SZ1 | 14,03 | 0,156 | 38,0 | 83 |
| W003 | sciana_wewn → 0.03 (24 °C) | 9,66 | 0,862 | −4,0 | −33 |
| O0-07 | okno DZ2 | 2,31 | 0,721 | 38,0 | 63 |
| W004 | sciana_zewn SZ1 | 13,63 | 0,156 | 38,0 | 81 |
| F005 | grunt POD-0 (f_g1·f_g2·G_w = 0,462) | 19,11 | 0,118 | 38,0 | 40 |
| R006 | dach DSP1 | 4,88 | 0,142 | 38,0 | 26 |
| R007 | dach DSP1 | 20,07 | 0,142 | 38,0 | 108 |
| TB | mostki (H_TB rozdzielone proporcjonalnie do pola obudowy) | 79,76 | — | 38,0 | 110 |

**0.02 Kuchnia** (θ = 20 °C): Φ_T = 297 W

| Element | Opis | A [m²] | U [W/(m²K)] | ΔT [K] | Φ [W] |
|:---|:---|---:|---:|---:|---:|
| W008 | sciana_wewn → 0.03 (24 °C) | 8,22 | 0,862 | −4,0 | −28 |
| O0-06 | okno OK4 | 1,26 | 0,770 | 38,0 | 37 |
| W009 | sciana_zewn SZ1 | 9,76 | 0,156 | 38,0 | 58 |
| O0-08 | okno OK1 | 1,53 | 0,744 | 38,0 | 43 |
| W010 | sciana_zewn SZ1 | 10,54 | 0,156 | 38,0 | 62 |
| F011 | grunt POD-0 (f_g1·f_g2·G_w = 0,462) | 7,60 | 0,118 | 38,0 | 16 |
| R012 | dach DSP1 | 9,92 | 0,142 | 38,0 | 53 |
| TB | mostki (H_TB rozdzielone proporcjonalnie do pola obudowy) | 40,61 | — | 38,0 | 56 |

**0.03 Łazienka** (θ = 24 °C): Φ_T = 180 W

| Element | Opis | A [m²] | U [W/(m²K)] | ΔT [K] | Φ [W] |
|:---|:---|---:|---:|---:|---:|
| O0-05 | okno OK2 | 0,77 | 0,841 | 42,0 | 27 |
| W013 | sciana_zewn SZ1 | 7,75 | 0,156 | 42,0 | 51 |
| W014 | sciana_wewn → 0.02 (20 °C) | 4,43 | 0,862 | 4,0 | 15 |
| W015 | sciana_wewn → 0.01 (20 °C) | 4,40 | 0,862 | 4,0 | 15 |
| W016 | sciana_wewn → 0.04 (20 °C) | 4,43 | 0,328 | 4,0 | 6 |
| F017 | grunt POD-0 (f_g1·f_g2·G_w = 0,556) | 3,80 | 0,118 | 42,0 | 10 |
| R018 | dach DSP1 | 4,95 | 0,142 | 42,0 | 29 |
| TB | mostki (H_TB rozdzielone proporcjonalnie do pola obudowy) | 17,27 | — | 42,0 | 26 |

**0.04 Pokój 1** (θ = 20 °C): Φ_T = 369 W

| Element | Opis | A [m²] | U [W/(m²K)] | ΔT [K] | Φ [W] |
|:---|:---|---:|---:|---:|---:|
| O0-04 | okno OK3 | 1,89 | 0,726 | 38,0 | 52 |
| W019 | sciana_zewn SZ1 | 11,90 | 0,156 | 38,0 | 71 |
| W020 | sciana_zewn SZ1 | 14,51 | 0,156 | 38,0 | 86 |
| W021 | sciana_wewn → 0.03 (24 °C) | 12,00 | 0,328 | −4,0 | −16 |
| F023 | grunt POD-0 (f_g1·f_g2·G_w = 0,462) | 11,15 | 0,118 | 38,0 | 23 |
| R024 | dach DSP1 | 14,56 | 0,142 | 38,0 | 78 |
| TB | mostki (H_TB rozdzielone proporcjonalnie do pola obudowy) | 54,01 | — | 38,0 | 75 |

**0.05 Pokój 2** (θ = 20 °C): Φ_T = 448 W

| Element | Opis | A [m²] | U [W/(m²K)] | ΔT [K] | Φ [W] |
|:---|:---|---:|---:|---:|---:|
| O0-03 | okno OK1 | 1,53 | 0,744 | 38,0 | 43 |
| W027 | sciana_zewn SZ1 | 12,98 | 0,156 | 38,0 | 77 |
| W028 | sciana_zewn SZ1 | 13,85 | 0,156 | 38,0 | 82 |
| F029 | grunt POD-0 (f_g1·f_g2·G_w = 0,462) | 11,19 | 0,118 | 38,0 | 23 |
| OD030 | okno OP1 | 1,09 | 0,974 | 38,0 | 40 |
| OD031 | okno OP1 | 1,09 | 0,974 | 38,0 | 40 |
| R032 | dach DSP1 | 12,42 | 0,142 | 38,0 | 67 |
| TB | mostki (H_TB rozdzielone proporcjonalnie do pola obudowy) | 54,16 | — | 38,0 | 75 |

**Założenia i dane wejściowe:**

* θ_e = −18 °C (strefa II, Poznań), θ_m,e = 7,9 °C [NZW] — źródło: NA do PN-EN 12831:2006; rejestr W-150
* Szczelność: n50 = 1,5 h⁻¹ (cel projektu — do potwierdzenia próbą PN-EN ISO 9972); e_i = 0,02/0,03 (osłonięcie średnie), ε = 1,0 [NZW] — źródło: PN-EN 12831:2006 tab. D.6–D.7
* Nawiew po odzysku: θ_su = θ_e + η·(θ_ex − θ_e) = 16,4 °C (η = 0,85; bez nagrzewnicy wtórnej); powietrze transferowe do łazienek o θ = 20,0 °C [ZAŁ]

---
*Wygenerowano: 2026-12-27 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
