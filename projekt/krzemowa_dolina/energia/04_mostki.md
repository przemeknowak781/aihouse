# Mostki cieplne

## Mostki cieplne — Ψ, χ, H_TB, f_Rsi węzłów

**Podstawa:** PN-EN ISO 14683:2017-09 (zał. C — wartości domyślne, wyłącznie rozwiązanie awaryjne); PN-EN ISO 10211:2017-09 (symulacje — moduł mostki2d); PN-EN ISO 13788:2013 rozdz. 5; WT zał. 2 pkt 2.2.1–2.2.3

> H_TB = Σ l_k·Ψ_k + Σ χ_j; system wymiarów: wewnętrzne całkowite (Ψ_oi).
> Kolumna „Źródło Ψ” wskazuje: symulację ISO 10211, deklarację producenta (dane przykładowe) albo wartość domyślną [NZW].

| Węzeł | Opis | Typ | l [m] / n | Ψ [W/(mK)] | H [W/K] | Źródło Ψ | f_Rsi | f_Rsi ≥ 0,72 |
|:---|:---|:---|---:|---:|---:|:---|---:|:---|
| AUTO-01 | ościeża, nadproża i progi/parapety otworów (obwód otworu) | oscieze | 44,10 | 0,040 | 1,76 | typowa wartość dla ciągłej izolacji zewnętrznej (literatura) [NZW] | — | — |
| AUTO-02 | narożnik zewnętrzny (wypukły) ścian zewnętrznych | naroznik_wypukly | 19,56 | 0,060 | 1,17 | typowa wartość dla ciągłej izolacji zewnętrznej (literatura) [NZW] | — | — |
| AUTO-03 | połączenie ściana zewnętrzna – podłoga na gruncie / płyta fu | sciana_grunt | 29,95 | 0,150 | 4,49 | typowa wartość dla ciągłej izolacji zewnętrznej (literatura) [NZW] | — | — |
| AUTO-04 | połączenie dachu spadzistego ze ścianą zewnętrzną (okap) | dach_spadzisty_okap | 18,55 | 0,040 | 0,74 | typowa wartość dla ciągłej izolacji zewnętrznej (literatura) [NZW] | — | — |
| AUTO-05 | połączenie dachu spadzistego ze ścianą szczytową (krawędź bo | dach_spadzisty_szczyt | 11,40 | 0,020 | 0,23 | typowa wartość dla ciągłej izolacji zewnętrznej (literatura) [NZW] | — | — |
| AUTO-06 | osadzenie okna połaciowego w dachu (obwód ościeżnicy) | okno_polaciowe | 8,72 | 0,060 | 0,52 | typowa wartość dla ciągłej izolacji zewnętrznej (literatura) [NZW] | — | — |

**H_TB = 8,92 W/K**; ΔU_TB = H_TB/A_obudowy = 0,036 W/(m²K) (A_obudowy = 245,8 m²).

Węzły bez f_Rsi (wymagana symulacja PN-EN ISO 10211 — moduł mostki2d): AUTO-01, AUTO-02, AUTO-03, AUTO-04, AUTO-05, AUTO-06.

---
*Wygenerowano: 2026-12-27 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
