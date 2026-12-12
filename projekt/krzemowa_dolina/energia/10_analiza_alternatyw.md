# Analiza alternatyw

## Analiza alternatywnych systemów zaopatrzenia w energię (RPB § 20 ust. 1 pkt 10)

**Podstawa:** RPB § 20 ust. 1 pkt 10 lit. a–e; metodologia Dz.U. 2015 poz. 376 ze zm.; WT § 329

> Nakłady inwestycyjne i ceny energii — założenia orientacyjne [ZAŁ] (dane/wyroby_przykladowe.yaml: ceny, capex_zl) — do aktualizacji ofertami i taryfami URE.
> (a) szacunek rocznej energii użytkowej: EU; (b) nośniki dostępne na działce: energia elektryczna (sieć nN), gaz ziemny (sieć w drodze), energia słoneczna (PV); sieć ciepłownicza — brak; (c) system konwencjonalny (B) i alternatywny/hybrydowy (A); (d) obliczenia porównawcze; (e) wynik i wybór.

| System | EU | EK | EP | EP ≤ 70 | E_CO2 [t/rok] | U_oze [%] | Koszt [zł/rok] [ZAŁ] | Nakłady [zł] [ZAŁ] |
|:---|---:|---:|---:|:---|---:|---:|---:|---:|
| A: PC R290 + PV + rekuperacja | 62,0 | 38,9 | 58,7 | ✔ spełnia | 0,61 | 73 | 1 703 | 70 000 |
| A0: PC R290 + rekuperacja, bez PV | 62,0 | 38,9 | 97,3 | ✘ NIE spełnia | 1,01 | 53 | 2 467 | 45 000 |
| B: kocioł gazowy kondensacyjny + rekuperacja | 62,0 | 98,7 | 122,3 | ✘ NIE spełnia | 1,10 | 0 | 3 195 | 30 000 |
| C: PC — wartości domyślne metodologii, bez PV | 62,0 | 40,8 | 101,9 | ✘ NIE spełnia | 1,06 | 52 | 2 559 | — |

Jednostki: EU, EK, EP — kWh/(m²·rok). Koszt — energia systemów technicznych (ogrzewanie, c.w.u., urządzenia pomocnicze) z sieci wg cen założonych + opłaty stałe; bez urządzeń gospodarstwa domowego i bez wartości energii PV oddanej do sieci lub zużytej przez urządzenia domowe (zachowawczo dla wariantów z PV). Nakłady — tylko elementy różniące warianty.

**Wybór:** A: PC R290 + PV + rekuperacja — najniższe EP (58,7 kWh/(m²·rok)) spośród wariantów spełniających EP_max; roczny koszt energii niższy o 1 493 zł względem systemu konwencjonalnego (B), prosty okres zwrotu nakładów dodatkowych ≈ 26,8 lat.

---
*Wygenerowano: 2026-12-12 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
