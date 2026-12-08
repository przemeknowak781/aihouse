# Podłoga na gruncie

## Przenikanie ciepła przez grunt — strefa ogrzewana (PN-EN ISO 13370:2017)

**Podstawa:** PN-EN ISO 13370:2017-09 p. 5.2 wzór (1), p. 7 (podłoga na gruncie), zał. B/C [NZW — wzory wg wyd. 2007]; PN-EN 12831:2006 p. 7.1.3 (H_T,ig); WT zał. 2 pkt 1.1 i 1.4

| Wielkość | Wartość | Jedn. |
|:---|---:|:---|
| A (pole podłogi, wymiary wewn.) | 47,18 | m² |
| P (obwód eksponowany) | 27,95 | m |
| B' = A/(0,5·P) | 3,376 | m |
| w (grubość ścian zewn.) | 0,403 | m |
| R_f (warstwy podłogi) | 6,947 | m²K/W |
| λ gruntu | 2,00 | W/(m·K) |
| d_t = w + λ(R_si + R_f + R_se) | 14,718 | m |
| wzór | d_t ≥ B': U = λ/(0,457·B' + d_t) |  |
| U₀ (bez izolacji krawędziowej) | 0,1230 | W/(m²K) |
| izolacja krawędziowa pozioma: D = 0,70 m, d_n = 10 cm, λ_n = 0,034 | R_n = 2,94 | m²K/W |
| d' = (R_n − d_n/λ)·λ | 5,782 | m |
| ΔΨ (zał. B) | −0,0082 | W/(m·K) |
| U = U₀ + 2ΔΨ/B' | 0,1181 | W/(m²K) |
| Ψ_wf (złącze ściana–podłoga) | 0,000 | W/(m·K) |
| H_g = A·U + P·Ψ_wf | 5,57 | W/K |
| δ (głębokość wnikania) | 3,17 | m |
| H_pi | 5,76 | W/K |
| H_pe | 3,82 | W/K |
| f_g2 = (θ_int − θ_m,e)/(θ_int − θ_e) | 0,324 | — |
| H_T,ig = f_g1·f_g2·A·U·G_w (do EP i obciążenia cieplnego) | 2,62 | W/K |

**U_equiv = 0,12 W/(m²K)** — wymaganie WT U ≤ 0,30 (✔ spełnia), cel ≤ 0,20 (✔ spełnia).
Izolacja obwodowa: R_n = 2,94 m²K/W ≥ 2,0 (✔ spełnia) — WT zał. 2 pkt 1.4 (W-246).

Miesięczny strumień ciepła przez grunt (PN-EN ISO 13370 zał. C, θ_i = const) [NZW]:

| Miesiąc | I | II | III | IV | V | VI | VII | VIII | IX | X | XI | XII |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| Φ_m [W] | 99 | 98 | 106 | 88 | 67 | 49 | 35 | 29 | 29 | 47 | 72 | 91 |
| Q [kWh] | 74 | 66 | 79 | 64 | 50 | 36 | 26 | 22 | 21 | 35 | 52 | 67 |

Porównanie rocznych strat przez grunt: PN-EN ISO 13370 (miesięcznie, z bezwładnością gruntu) ≈ 590 kWh/rok; metoda metodologii EP (H_T,ig wg PN-EN 12831 × (θ_int − θ_e,n)) ≈ 277 kWh/rok. Do EP stosuje się wartość wymaganą metodologią (pkt 5.2.3.1.1); różnica — informacyjnie (metodologia nie przewiduje miesięcznej metody ISO 13370).

---
*Wygenerowano: 2026-12-08 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
