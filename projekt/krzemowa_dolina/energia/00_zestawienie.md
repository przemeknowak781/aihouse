# Zestawienie obliczeń fizyki budowli i charakterystyki energetycznej

Model: `model/krzemowa_dolina/budynek.yaml` + `model/krzemowa_dolina/dzialka.yaml`

**Status: PRZYKŁAD – NIE DO ZŁOŻENIA.** Dane wyrobów — przykładowe (typowe wyroby danej klasy, lub równoważne); wartości oznaczone [NZW] do weryfikacji na egzemplarzach norm; [ZAŁ] — założenia projektowe.

| Wielkość | Wartość | Uwagi |
|:---|:---|:---|
| A_f (pow. o regulowanej temperaturze) | 52,85 m² |  |
| Kubatura netto strefy ogrzewanej | 199,8 m³ |  |
| H_tr / H_ve | 47,6 / 11,0 W/K |  |
| H_TB (mostki) | 8,7 W/K | Ψ: domyślna |
| Obciążenie cieplne Φ_HL (θ_e = −18 °C) | 2,05 kW | 38,8 W/m² |
| Wentylacja — strumień projektowy | 80 m³/h | ✔ spełnia |
| EU / EK / EP | 73,3 / 40,4 / **64,2** kWh/(m²·rok) | EP_max = 70 — ✔ spełnia |
| U_oze / E_CO2 | 73,1 % / 0,75 t/rok |  |

## Zgodność z wymaganiami (WT zał. 2, cele projektu)

| Sprawdzenie | Wartość | Wymaganie | Wynik | Uwagi |
|:---|:---|:---|:---|:---|
| U POD-0 (grunt, PN-EN ISO 13370) | 0,12 | ≤ 0,30 | ✔ spełnia | ≤ 0,20: ✔ spełnia |
| U SZ1 (sciana_zewn) | 0,16 | ≤ 0,20 | ✔ spełnia | ≤ 0,15: ✘ NIE spełnia |
| U DSP1 (dach) | 0,14 | ≤ 0,15 | ✔ spełnia | ≤ 0,12: ✘ NIE spełnia |
| U_w OK1 (okno) | 0,73 | ≤ 0,90 | ✔ spełnia | ≤ 0,80: ✔ spełnia |
| U_w DZ1 (okno) | 0,71 | ≤ 0,90 | ✔ spełnia | ≤ 0,80: ✔ spełnia |
| U_w DZ2 (okno) | 0,71 | ≤ 0,90 | ✔ spełnia | ≤ 0,80: ✔ spełnia |
| U_w OK4 (okno) | 0,80 | ≤ 0,90 | ✔ spełnia | ≤ 0,80: ✔ spełnia |
| U_w OK2 (okno) | 0,82 | ≤ 0,90 | ✔ spełnia | ≤ 0,80: ✘ NIE spełnia |
| U_w OK3 (okno) | 0,71 | ≤ 0,90 | ✔ spełnia | ≤ 0,80: ✔ spełnia |
| U_w OP1 (okno_polaciowe) | 0,97 | ≤ 1,10 | ✔ spełnia | — |
| g ≤ 0,35 (okna E/S/W) | 10/10 spełnia | WT zał. 2 pkt 2.1 | ✔ spełnia | — |
| f_Rsi ≥ f_Rsi,wym | f_wym = 0,720 | WT zał. 2 pkt 2.2 | ✔ spełnia | —; bez danych: 6 węzłów (symulacja) |
| Kondensacja międzywarstwowa | 2/2 dopuszczalna | WT zał. 2 pkt 2.2.5 | ✔ spełnia | — |
| Ciągłość warstw (4 linie) | 3/3 przegród | brief § 9 | ✔ spełnia | — |
| Izolacja obwodowa R ≥ 2,0 | 2,94 | WT zał. 2 pkt 1.4 | ✔ spełnia |  |
| EP ≤ EP_max | 64,2 | ≤ 70 (WT § 329) | ✔ spełnia | A: PC R290 + PV + rekuperacja |

## Ostrzeżenia geometrii (model)

* dach spadzisty DS2: bez `obrys_cieply` — zadaszenie poza strefą ogrzewaną, poza bilansem przegród (uwzględniony jako element zacieniający okna)
* 0.01: krawędź 0.02 m bez ściany i bez sąsiedniego pomieszczenia (x=3.13, y=4.16) — pominięta
* 0.02: krawędź 0.02 m bez ściany i bez sąsiedniego pomieszczenia (x=3.12, y=4.17) — pominięta

## Pliki

* [01_przegrody_U.md](01_przegrody_U.md)
* [02_grunt.md](02_grunt.md)
* [03_stolarka_g.md](03_stolarka_g.md)
* [04_mostki.md](04_mostki.md)
* [glaser_SZ1.png](glaser_SZ1.png)
* [glaser_DSP1.png](glaser_DSP1.png)
* [05_wilgotnosc.md](05_wilgotnosc.md)
* [06_ciaglosc_warstw.md](06_ciaglosc_warstw.md)
* [07_wentylacja.md](07_wentylacja.md)
* [08_obciazenie_cieplne.md](08_obciazenie_cieplne.md)
* [bilans_energii.png](bilans_energii.png)
* [09_charakterystyka_energetyczna.md](09_charakterystyka_energetyczna.md)
* [10_analiza_alternatyw.md](10_analiza_alternatyw.md)

Dane klimatyczne: typowy rok meteorologiczny ISO (PN-EN ISO 15927-4:2007), stacja Poznań (Ławica) (WMO 12330), okres 1971–2000; Ministerstwo Inwestycji i Rozwoju (archiwum) — „Dane do obliczeń energetycznych budynków”, pliki wmo123300iso.zip (godzinowy) i wmo123300iso_stat.txt (statystyki miesięczne); https://www.gov.pl/web/archiwum-inwestycje-rozwoj/dane-do-obliczen-energetycznych-budynkow (pobrano 2026-09-25).
---
*Wygenerowano: 2026-12-27 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
