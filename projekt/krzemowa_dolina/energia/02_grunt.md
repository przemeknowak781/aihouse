# Podłoga na gruncie

## Przenikanie ciepła przez grunt — strefa ogrzewana (PN-EN ISO 13370:2017)

**Podstawa:** PN-EN ISO 13370:2017-09 p. 5.2 wzór (1), p. 7 (podłoga na gruncie), zał. B/C [NZW — wzory wg wyd. 2007]; PN-EN 12831:2006 p. 7.1.3 (H_T,ig); WT zał. 2 pkt 1.1 i 1.4

| Wielkość | Wartość | Jedn. |
|:---|---:|:---|
| A (pole podłogi, wymiary wewn.) | 52,85 | m² |
| P (obwód eksponowany) | 29,95 | m |
| B' = A/(0,5·P) | 3,529 | m |
| w (grubość ścian zewn.) | 0,403 | m |
| R_f (warstwy podłogi) | 6,947 | m²K/W |
| λ gruntu | 2,00 | W/(m·K) |
| d_t = w + λ(R_si + R_f + R_se) | 14,718 | m |
| wzór | d_t ≥ B': U = λ/(0,457·B' + d_t) |  |
| U₀ (bez izolacji krawędziowej) | 0,1225 | W/(m²K) |
| izolacja krawędziowa pozioma: D = 0,70 m, d_n = 10 cm, λ_n = 0,034 | R_n = 2,94 | m²K/W |
| d' = (R_n − d_n/λ)·λ | 5,782 | m |
| ΔΨ (zał. B) | −0,0082 | W/(m·K) |
| U = U₀ + 2ΔΨ/B' | 0,1178 | W/(m²K) |
| Ψ_wf (złącze ściana–podłoga) | 0,000 | W/(m·K) |
| H_g = A·U + P·Ψ_wf | 6,23 | W/K |
| δ (głębokość wnikania) | 3,17 | m |
| H_pi | 6,45 | W/K |
| H_pe | 4,09 | W/K |
| f_g2 = (θ_int − θ_m,e)/(θ_int − θ_e) | 0,322 | — |
| H_T,ig = f_g1·f_g2·A·U·G_w (do EP i obciążenia cieplnego) | 2,91 | W/K |

**U_equiv = 0,12 W/(m²K)** — wymaganie WT U ≤ 0,30 (✔ spełnia), cel ≤ 0,20 (✔ spełnia).
Izolacja obwodowa: R_n = 2,94 m²K/W ≥ 2,0 (✔ spełnia) — WT zał. 2 pkt 1.4 (W-246).

Miesięczny strumień ciepła przez grunt (PN-EN ISO 13370 zał. C, θ_i = const) [NZW]:

| Miesiąc | I | II | III | IV | V | VI | VII | VIII | IX | X | XI | XII |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| Φ_m [W] | 109 | 108 | 116 | 97 | 75 | 55 | 39 | 34 | 33 | 53 | 80 | 99 |
| Q [kWh] | 81 | 72 | 86 | 70 | 55 | 40 | 29 | 25 | 24 | 39 | 57 | 74 |

Porównanie rocznych strat przez grunt: PN-EN ISO 13370 (miesięcznie, z bezwładnością gruntu) ≈ 653 kWh/rok; metoda metodologii EP (H_T,ig wg PN-EN 12831 × (θ_int − θ_e,n)) ≈ 304 kWh/rok. Do EP stosuje się wartość wymaganą metodologią (pkt 5.2.3.1.1); różnica — informacyjnie (metodologia nie przewiduje miesięcznej metody ISO 13370).

---
*Wygenerowano: 2026-12-27 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
