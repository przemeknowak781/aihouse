# Analiza alternatyw

## Analiza alternatywnych systemów zaopatrzenia w energię (RPB § 20 ust. 1 pkt 10)

**Podstawa:** RPB § 20 ust. 1 pkt 10 lit. a–e; metodologia Dz.U. 2015 poz. 376 ze zm.; WT § 329

> Nakłady inwestycyjne i ceny energii — założenia orientacyjne [ZAŁ] (dane/wyroby_przykladowe.yaml: ceny, capex_zl) — do aktualizacji ofertami i taryfami URE.
> (a) szacunek rocznej energii użytkowej: EU; (b) nośniki dostępne na działce: energia elektryczna (sieć nN), gaz ziemny (sieć w drodze), energia słoneczna (PV); sieć ciepłownicza — brak; (c) system konwencjonalny (B) i alternatywny/hybrydowy (A); (d) obliczenia porównawcze; (e) wynik i wybór.

| System | EU | EK | EP | EP ≤ 70 | E_CO2 [t/rok] | U_oze [%] | Koszt [zł/rok] [ZAŁ] | Nakłady [zł] [ZAŁ] |
|:---|---:|---:|---:|:---|---:|---:|---:|---:|
| A: PC R290 + PV + rekuperacja | 64,5 | 39,9 | 61,0 | ✔ spełnia | 0,64 | 72 | 1 750 | 70 000 |
| A0: PC R290 + rekuperacja, bez PV | 64,5 | 39,9 | 99,8 | ✘ NIE spełnia | 1,04 | 53 | 2 518 | 45 000 |
| B: kocioł gazowy kondensacyjny + rekuperacja | 64,5 | 101,8 | 125,7 | ✘ NIE spełnia | 1,13 | 0 | 3 248 | 30 000 |
| C: PC — wartości domyślne metodologii, bez PV | 64,5 | 41,7 | 104,3 | ✘ NIE spełnia | 1,09 | 52 | 2 607 | — |

Jednostki: EU, EK, EP — kWh/(m²·rok). Koszt — energia systemów technicznych (ogrzewanie, c.w.u., urządzenia pomocnicze) z sieci wg cen założonych + opłaty stałe; bez urządzeń gospodarstwa domowego i bez wartości energii PV oddanej do sieci lub zużytej przez urządzenia domowe (zachowawczo dla wariantów z PV). Nakłady — tylko elementy różniące warianty.

**Wybór:** A: PC R290 + PV + rekuperacja — najniższe EP (61,0 kWh/(m²·rok)) spośród wariantów spełniających EP_max; roczny koszt energii niższy o 1 498 zł względem systemu konwencjonalnego (B), prosty okres zwrotu nakładów dodatkowych ≈ 26,7 lat.

---
*Wygenerowano: 2026-12-18 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
