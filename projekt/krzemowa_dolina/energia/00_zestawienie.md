# Zestawienie obliczeń fizyki budowli i charakterystyki energetycznej

Model: `model/krzemowa_dolina/budynek.yaml` + `model/krzemowa_dolina/dzialka.yaml`

**Status: PRZYKŁAD – NIE DO ZŁOŻENIA.** Dane wyrobów — przykładowe (typowe wyroby danej klasy, lub równoważne); wartości oznaczone [NZW] do weryfikacji na egzemplarzach norm; [ZAŁ] — założenia projektowe.

| Wielkość | Wartość | Uwagi |
|:---|:---|:---|
| A_f (pow. o regulowanej temperaturze) | 47,18 m² |  |
| Kubatura netto strefy ogrzewanej | 125,3 m³ |  |
| H_tr / H_ve | 37,1 / 8,4 W/K |  |
| H_TB (mostki) | 7,3 W/K | Ψ: domyślna |
| Obciążenie cieplne Φ_HL (θ_e = −18 °C) | 1,64 kW | 34,8 W/m² |
| Wentylacja — strumień projektowy | 80 m³/h | ✘ NIE spełnia |
| EU / EK / EP | 64,5 / 39,9 / **61,0** kWh/(m²·rok) | EP_max = 70 — ✔ spełnia |
| U_oze / E_CO2 | 72,4 % / 0,64 t/rok |  |

## Zgodność z wymaganiami (WT zał. 2, cele projektu)

| Sprawdzenie | Wartość | Wymaganie | Wynik | Uwagi |
|:---|:---|:---|:---|:---|
| U POD-0 (grunt, PN-EN ISO 13370) | 0,12 | ≤ 0,30 | ✔ spełnia | ≤ 0,20: ✔ spełnia |
| U SZ1 (sciana_zewn) | 0,16 | ≤ 0,20 | ✔ spełnia | ≤ 0,15: ✘ NIE spełnia |
| U DSP1 (dach) | 0,14 | ≤ 0,15 | ✔ spełnia | ≤ 0,12: ✘ NIE spełnia |
| U_w OD1 (okno) | 0,68 | ≤ 0,90 | ✔ spełnia | ≤ 0,80: ✔ spełnia |
| U_w DZ1 (drzwi_zewn) | 1,0 | ≤ 1,30 | ✔ spełnia | ≤ 1,10: ✔ spełnia |
| U_w OD2 (drzwi_przesuwne_HS) | 0,72 | ≤ 0,90 | ✔ spełnia | ≤ 0,80: ✔ spełnia |
| U_w OK1 (okno) | 0,73 | ≤ 0,90 | ✔ spełnia | ≤ 0,80: ✔ spełnia |
| U_w OK2 (okno) | 0,82 | ≤ 0,90 | ✔ spełnia | ≤ 0,80: ✘ NIE spełnia |
| g ≤ 0,35 (okna E/S/W) | 6/6 spełnia | WT zał. 2 pkt 2.1 | ✔ spełnia | — |
| f_Rsi ≥ f_Rsi,wym | f_wym = 0,720 | WT zał. 2 pkt 2.2 | ✔ spełnia | —; bez danych: 5 węzłów (symulacja) |
| Kondensacja międzywarstwowa | 2/2 dopuszczalna | WT zał. 2 pkt 2.2.5 | ✔ spełnia | — |
| Ciągłość warstw (4 linie) | 3/3 przegród | brief § 9 | ✔ spełnia | — |
| Izolacja obwodowa R ≥ 2,0 | 2,94 | WT zał. 2 pkt 1.4 | ✔ spełnia |  |
| EP ≤ EP_max | 61,0 | ≤ 70 (WT § 329) | ✔ spełnia | A: PC R290 + PV + rekuperacja |

## Ostrzeżenia geometrii (model)

* dach spadzisty DS2: bez `obrys_cieply` — zadaszenie poza strefą ogrzewaną, poza bilansem przegród (uwzględniony jako element zacieniający okna)
* 0.01: krawędź 0.02 m bez ściany i bez sąsiedniego pomieszczenia (x=3.13, y=4.16) — pominięta
* 0.01: krawędź 0.02 m bez ściany i bez sąsiedniego pomieszczenia (x=3.12, y=4.17) — pominięta
* 0.01: odcinek 0.02 m ściany wewn. S0-08 bez pomieszczenia po drugiej stronie (wnętrze obrysu) — przyjęto przegrodę adiabatyczną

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
*Wygenerowano: 2026-12-18 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
