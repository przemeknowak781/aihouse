# Wilgotność: f_Rsi i kondensacja międzywarstwowa

## Ryzyko rozwoju pleśni — czynnik temperaturowy f_Rsi (PN-EN ISO 13788:2013 rozdz. 5)

**Podstawa:** PN-EN ISO 13788:2013-05 rozdz. 5; WT § 321, zał. 2 pkt 2.2.1–2.2.3 (f_Rsi ≥ f_Rsi,kryt; dopuszczalnie 0,72); dane klimatyczne TMY Poznań (MIiR)

> Warunki wewnętrzne: φ_i = 50 % przy θ_i = 20 °C (WT zał. 2 pkt 2.2.2); kryterium φ_si ≤ 80 %.

| Mies. | θ_e [°C] | φ_e [%] | p_e [Pa] | p_i [Pa] | p_sat,min [Pa] | θ_si,min [°C] | f_Rsi,min |
|:---|:---|:---|:---|:---|:---|:---|:---|
| I | 0,2 | 86 | 534 | 1 168 | 1 461 | 12,6 | 0,628 |
| II | −1,8 | 86 | 456 | 1 168 | 1 461 | 12,6 | 0,661 |
| III | 2,7 | 79 | 585 | 1 168 | 1 461 | 12,6 | 0,573 |
| IV | 8,3 | 68 | 748 | 1 168 | 1 461 | 12,6 | 0,372 |
| V | 13,0 | 62 | 927 | 1 168 | 1 461 | 12,6 | −0,048 |
| VI | 16,8 | 70 | 1 336 | 1 168 | 1 461 | 12,6 | −1,327 |
| VII | 18,2 | 72 | 1 501 | 1 168 | 1 461 | 12,6 | −3,215 |
| VIII | 18,4 | 72 | 1 530 | 1 168 | 1 461 | 12,6 | −3,553 |
| IX | 13,5 | 81 | 1 254 | 1 168 | 1 461 | 12,6 | −0,138 |
| X | 7,0 | 88 | 882 | 1 168 | 1 461 | 12,6 | 0,432 |
| XI | 2,2 | 91 | 648 | 1 168 | 1 461 | 12,6 | 0,586 |
| XII | −0,1 | 93 | 561 | 1 168 | 1 461 | 12,6 | 0,634 |

Miesiąc krytyczny: **II**, f_Rsi,max = **0,661**; wartość dopuszczona przez WT: 0,72. Do sprawdzeń przyjęto zachowawczo f_Rsi,wym = max(f_Rsi,max; 0,72) = **0,720**.

| Element | Opis | f_Rsi | Źródło | f_Rsi ≥ 0,720 |
|:---|:---|---:|:---|:---|
| POD-0 | przegroda (podloga_grunt), U = 0,12 | 0,971 | 1 − U·0,25 (PN-EN ISO 13788 p. 4.3) | ✔ spełnia |
| SZ1 | przegroda (sciana_zewn), U = 0,16 | 0,961 | 1 − U·0,25 (PN-EN ISO 13788 p. 4.3) | ✔ spełnia |
| DSP1 | przegroda (dach), U = 0,14 | 0,965 | 1 − U·0,25 (PN-EN ISO 13788 p. 4.3) | ✔ spełnia |
| AUTO-01 | ościeża, nadproża i progi/parapety otworów (obwód otworu) (oscieze) | — | do wyznaczenia — symulacja PN-EN ISO 10211 (mostki2d) | — |
| AUTO-02 | narożnik zewnętrzny (wypukły) ścian zewnętrznych (naroznik_wypukly) | — | do wyznaczenia — symulacja PN-EN ISO 10211 (mostki2d) | — |
| AUTO-03 | połączenie ściana zewnętrzna – podłoga na gruncie / płyta fundamentowa (cokół) (sciana_grunt) | — | do wyznaczenia — symulacja PN-EN ISO 10211 (mostki2d) | — |
| AUTO-04 | połączenie dachu spadzistego ze ścianą zewnętrzną (okap) (dach_spadzisty_okap) | — | do wyznaczenia — symulacja PN-EN ISO 10211 (mostki2d) | — |
| AUTO-05 | połączenie dachu spadzistego ze ścianą szczytową (krawędź boczna) (dach_spadzisty_szczyt) | — | do wyznaczenia — symulacja PN-EN ISO 10211 (mostki2d) | — |
| AUTO-06 | osadzenie okna połaciowego w dachu (obwód ościeżnicy) (okno_polaciowe) | — | do wyznaczenia — symulacja PN-EN ISO 10211 (mostki2d) | — |

Dla porównania — klasa wilgotności 3 (PN-EN ISO 13788 zał. A): miesiąc krytyczny 12, f_Rsi,max = 0,800 (informacyjnie; wymaganie WT — φ_i = 50 %).

## Kondensacja międzywarstwowa — metoda Glasera (PN-EN ISO 13788:2013 rozdz. 6)

**Podstawa:** PN-EN ISO 13788:2013-05 rozdz. 6; WT § 321 ust. 2, zał. 2 pkt 2.2.4–2.2.5; dane klimatyczne TMY Poznań (MIiR, WMO 12330)

> s_d = μ·d; g_c = δ₀·[(p_{c−1} − p_c)/Δs' − (p_c − p_{c+1})/Δs''], δ₀ = 2·10⁻¹⁰ kg/(m·s·Pa).
> Wymagane s_d paroizolacji — najmniejsze s_d warstwy po ciepłej stronie izolacji: (1) przy którym nie występuje kondensacja w żadnym miesiącu; (2) przy którym kondensat wysycha w cyklu rocznym i M_a,max ≤ kryterium (WT zał. 2 pkt 2.2.5) — bisekcja do 1500 m.

| Przegroda | Nazwa | Rola | Kondensacja | M_a,max [g/m²] | Wysycha | s_d paroizol. istn. [m] | s_d wym. — brak kondensacji [m] | s_d wym. — kondensacja dopuszczalna [m] | Ocena |
|:---|:---|:---|---:|---:|---:|---:|---:|---:|:---|
| SZ1 | Ściana zewnętrzna szkieletowa 40,3 cm: boazeria, r | sciana_zewn | nie | 0 | tak | 3,0 | 0 (nie wymaga) | 0 (nie wymaga) | ✔ spełnia |
| DSP1 | Dach nad częścią mieszkalną 40°: blacha na rąbek,  | dach | nie | 0 | tak | 50,0 | 0 (nie wymaga) | 0 (nie wymaga) | ✔ spełnia |

### SZ1 — Ściana zewnętrzna szkieletowa 40,3 cm: boazeria, ruszt instalacyjny 25, OSB/3 15, słupki 6×14 + wełna 14, WF 160, pustka wentylowana 25, deska elewacyjna

| Lp. | Warstwa (od wnętrza) | Funkcja | d [cm] | R [m²K/W] | μ | s_d [m] |
|---:|:---|:---|---:|---:|---:|---:|
| 1 | Boazeria świerkowa lakierowana (okładzin | konstrukcja | 2,0 | 0,154 | 50 | 1,00 |
| 2 | Ruszt instalacyjny 25 mm (łaty 25×50 co  | pustka | 2,5 | 0,180 | 1 | 0,03 |
| 3 | OSB/3 15 mm, styki na pióro-wpust klejon | paroizolacja | 1,5 | 0,115 | 200 | 3,00 |
| 4 | Szkielet ścian — słupki 6×14 C24 co ≤ 0, | izolacja | 14,0 | 2,504 | 2 | 0,28 |
| 5 | Płyta drzewnowłóknista elewacyjna WF 160 | izolacja | 16,0 | 3,556 | 5 | 0,80 |

**Ocena:** brak kondensacji międzywarstwowej. Warunki wewnętrzne: klasa wilgotności 3 (PN-EN ISO 13788 zał. A: budynki o nieznanym zagęszczeniu), p_i = p_e + 1,10·Δp.

Wymagane s_d paroizolacji (po ciepłej stronie izolacji): brak kondensacji — 0 (nie wymaga) m; kondensacja dopuszczalna (wysycha, M_a ≤ 500 g/m²) — 0 (nie wymaga) m; istniejąca warstwa: OSB15, s_d = 3,0 m (✔ spełnia).

![Glaser SZ1](glaser_SZ1.png)

### DSP1 — Dach nad częścią mieszkalną 40°: blacha na rąbek, mata strukturalna, deskowanie 25, kontrłaty 40, membrana, WF 80, krokwie 8×20 + wełna 20, folia PE, ruszt, boazeria

| Lp. | Warstwa (od wnętrza) | Funkcja | d [cm] | R [m²K/W] | μ | s_d [m] |
|---:|:---|:---|---:|---:|---:|---:|
| 1 | Boazeria świerkowa lakierowana (okładzin | konstrukcja | 1,5 | 0,115 | 50 | 0,75 |
| 2 | Ruszt 25×50 (pustka instalacyjna) | pustka | 2,5 | 0,160 | 1 | 0,03 |
| 3 | Folia paroizolacyjna PE 0,2 mm (sd ≥ 50  | paroizolacja | 0,1 | 0,003 | 250 000 | 50,00 |
| 4 | Krokwie 8×20 cm C24 co 0,89 m + wełna mi | izolacja | 20,0 | 4,793 | 2 | 0,40 |
| 5 | Płyta drzewnowłóknista nadkrokwiowa WF 8 | izolacja | 8,0 | 1,778 | 5 | 0,40 |
| 6 | Membrana dachowa wysokoparoprzepuszczaln | hydroizolacja | 0,1 | 0,006 | 40 | 0,02 |

**Ocena:** brak kondensacji międzywarstwowej. Warunki wewnętrzne: klasa wilgotności 3 (PN-EN ISO 13788 zał. A: budynki o nieznanym zagęszczeniu), p_i = p_e + 1,10·Δp.

Wymagane s_d paroizolacji (po ciepłej stronie izolacji): brak kondensacji — 0 (nie wymaga) m; kondensacja dopuszczalna (wysycha, M_a ≤ 500 g/m²) — 0 (nie wymaga) m; istniejąca warstwa: PAROIZ, s_d = 50,0 m (✔ spełnia).

![Glaser DSP1](glaser_DSP1.png)

**Założenia i dane wejściowe:**

* Glaser: warunki wewnętrzne — klasa wilgotności 3 (budynki o nieznanym zagęszczeniu), θ_i = 20 °C, p_i = p_e + 1,10·Δp [ZAŁ] — źródło: PN-EN ISO 13788:2013 zał. A (zachowawczo: nieznane zagęszczenie)
* Kryterium akumulacji kondensatu 0,5 kg/m² (DIN 4108-3 — kryterium literaturowe) [ZAŁ]
* Dane klimatyczne: typowy rok meteorologiczny ISO (PN-EN ISO 15927-4:2007), stacja Poznań (Ławica) (WMO 12330), okres 1971–2000; Ministerstwo Inwestycji i Rozwoju (archiwum) — „Dane do obliczeń energetycznych budynków”, pliki wmo123300iso.zip (godzinowy) i wmo123300iso_stat.txt (statystyki miesięczne); https://www.gov.pl/web/archiwum-inwestycje-rozwoj/dane-do-obliczen-energetycznych-budynkow (pobrano 2026-09-25)

---
*Wygenerowano: 2026-12-27 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
