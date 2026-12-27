# Analiza alternatyw

## Analiza alternatywnych systemów zaopatrzenia w energię (RPB § 20 ust. 1 pkt 10)

**Podstawa:** RPB § 20 ust. 1 pkt 10 lit. a–e; metodologia Dz.U. 2015 poz. 376 ze zm.; WT § 329

> Nakłady inwestycyjne i ceny energii — założenia orientacyjne [ZAŁ] (dane/wyroby_przykladowe.yaml: ceny, capex_zl) — do aktualizacji ofertami i taryfami URE.
> (a) szacunek rocznej energii użytkowej: EU; (b) nośniki dostępne na działce: energia elektryczna (sieć nN), gaz ziemny (sieć w drodze), energia słoneczna (PV); sieć ciepłownicza — brak; (c) system konwencjonalny (B) i alternatywny/hybrydowy (A); (d) obliczenia porównawcze; (e) wynik i wybór.

| System | EU | EK | EP | EP ≤ 70 | E_CO2 [t/rok] | U_oze [%] | Koszt [zł/rok] [ZAŁ] | Nakłady [zł] [ZAŁ] |
|:---|---:|---:|---:|:---|---:|---:|---:|---:|
| A: PC R290 + PV + rekuperacja | 81,6 | 42,9 | 63,3 | ✔ spełnia | 0,74 | 76 | 1 944 | 70 000 |
| A0: PC R290 + rekuperacja, bez PV | 81,6 | 42,9 | 107,3 | ✘ NIE spełnia | 1,25 | 57 | 2 922 | 45 000 |
| B: kocioł gazowy kondensacyjny + rekuperacja | 81,6 | 122,6 | 147,9 | ✘ NIE spełnia | 1,48 | 0 | 3 872 | 30 000 |
| C: PC — wartości domyślne metodologii, bez PV | 81,6 | 48,4 | 121,0 | ✘ NIE spełnia | 1,41 | 54 | 3 226 | — |

Jednostki: EU, EK, EP — kWh/(m²·rok). Koszt — energia systemów technicznych (ogrzewanie, c.w.u., urządzenia pomocnicze) z sieci wg cen założonych + opłaty stałe; bez urządzeń gospodarstwa domowego i bez wartości energii PV oddanej do sieci lub zużytej przez urządzenia domowe (zachowawczo dla wariantów z PV). Nakłady — tylko elementy różniące warianty.

**Wybór:** A: PC R290 + PV + rekuperacja — najniższe EP (63,3 kWh/(m²·rok)) spośród wariantów spełniających EP_max; roczny koszt energii niższy o 1 927 zł względem systemu konwencjonalnego (B), prosty okres zwrotu nakładów dodatkowych ≈ 20,8 lat.

---
*Wygenerowano: 2026-12-27 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
