# Obliczenia U przegród

## Współczynniki przenikania ciepła U przegród (PN-EN ISO 6946:2017)

**Podstawa:** PN-EN ISO 6946:2017-10 (p. 6.7–6.9, zał. C, zał. F); WT zał. 2 pkt 1.1 (U_C(max)); cele projektu wg rejestru W-245

> U_c = 1/R_T + ΔU_g + ΔU_f + ΔU_r; R_T = R_si + Σ d_j/λ_j + R_se (przegrody niejednorodne: R_T = (R'_T + R''_T)/2).
> Wynik U podano z dokładnością do 2 cyfr znaczących; opory — do 0,01 m²·K/W.

| Kod | Przegroda | Rola | R_T [m²K/W] | ΣΔU | U_c [W/(m²K)] | U_C(max) WT | WT | U cel | cel |
|:---|:---|:---|---:|---:|---:|---:|:---|---:|:---|
| POD-0 | Podłoga na płycie fundamentowej ocieplonej: deska 1,5, jastrych z ogrzewaniem 5, EPS 3, płyta ŻB 20, folia PE, XPS 2×10, pospółka 30 na geowłókninie | podłoga na gruncie | R_f = 6,95 | 0,000 | 0,12 | 0,30 | ✔ spełnia | 0,20 | ✔ spełnia |
| SZ1 | Ściana zewnętrzna szkieletowa 40,3 cm: boazeria, ruszt instalacyjny 25, OSB/3 15, słupki 6×14 + wełna 14, WF 160, pustka wentylowana 25, deska elewacyjna (U ≈ 0,14 W/m²K) | ściana zewnętrzna | 7,07 | 0,015 | 0,16 | 0,20 | ✔ spełnia | 0,15 | ✘ NIE spełnia |
| DSP1 | Dach nad częścią mieszkalną 16°: dachówka, łaty i kontrłaty 40, membrana, WF 80, krokwie 8×20 + wełna 20, folia PE, ruszt, boazeria (U ≈ 0,14 W/m²K) | stropodach/dach | 7,05 | 0,004 | 0,15 | 0,15 | ✔ spełnia | 0,12 | ✘ NIE spełnia |

### POD-0 — Podłoga na płycie fundamentowej ocieplonej: deska 1,5, jastrych z ogrzewaniem 5, EPS 3, płyta ŻB 20, folia PE, XPS 2×10, pospółka 30 na geowłókninie (podłoga na gruncie)

Kierunek strumienia: dol; R_si = 0,17 m²K/W, R_se = 0,00 m²K/W.

| Lp. | Warstwa (od ciepłej strony) | Funkcja | d [cm] | λ [W/(m·K)] | R [m²K/W] | Uwagi |
|---:|:---|:---|:---|---:|---:|:---|
| 1 | Deska podłogowa sosnowa / dębowa 15 mm (łazienka: płytki gres) | wykonczenie | 1,5 | 0,150 | 0,100 | jednorodna |
| 2 | Jastrych cementowy CT-C20-F4 5 cm z ogrzewaniem podłogowym (pompa ciepła) | wykonczenie | 5,0 | 1,200 | 0,042 | jednorodna |
| 3 | Styropian podłogowy EPS 100-036, 3 cm (podkład ogrzewania podłogowego) | izolacja | 3,0 | 0,036 | 0,833 | jednorodna |
| 4 | Żelbet C25/30, B500SP — płyta fundamentowa ocieplona 20 cm, siatki Ø10 co 15 cm górą i dołem, pod ścianami i słupkami dozbrojenie wg PT | konstrukcja | 20,0 | 2,300 | 0,087 | jednorodna |
| 5 | Folia PE 0,3 mm na zakład 20 cm (izolacja przeciwwilgociowa i warstwa poślizgowa pod płytą) | przeciwwilgociowa | 0,1 | 0,330 | 0,003 | jednorodna |
| 6 | Polistyren ekstrudowany XPS 300 kPa (λ 0,034) — pod płytą 2×10 cm, krawędź płyty 10 cm, opaska przeciwmrozowa 10 cm; cokół nad terenem — tynk mozaikowy grafitowy na siatce | izolacja | 20,0 | 0,034 | 5,882 | jednorodna |
| 7 | Pospółka / żwir 0–31,5 zagęszczony warstwami (I_s ≥ 0,97) na geowłókninie — warstwa odcinająca kapilarnie, nasyp niewysadzinowy | grunt | 30,0 | 2,000 | 0,000 | grunt — podsypka/grunt — uwzględniona w metodzie PN-EN ISO 13370 (λ gruntu) |

Opór warstw podłogi R_f = Σ R_j = 6,947 m²K/W (bez R_si, R_se i gruntu) — U podłogi na gruncie (U_equiv) wg PN-EN ISO 13370 — patrz 02_grunt.md.

**U_equiv = 0,12 W/(m²K)**; wymaganie WT: U ≤ 0,30 (✔ spełnia); cel: 0,20 (✔ spełnia).
* U_equiv wg PN-EN ISO 13370: A = 47,18 m², P = 27,95 m, B' = 3,38 m, d_t = 14,72 m

### SZ1 — Ściana zewnętrzna szkieletowa 40,3 cm: boazeria, ruszt instalacyjny 25, OSB/3 15, słupki 6×14 + wełna 14, WF 160, pustka wentylowana 25, deska elewacyjna (U ≈ 0,14 W/m²K) (ściana zewnętrzna)

Kierunek strumienia: poziomo; R_si = 0,13 m²K/W, R_se = 0,13 m²K/W.

| Lp. | Warstwa (od ciepłej strony) | Funkcja | d [cm] | λ [W/(m·K)] | R [m²K/W] | Uwagi |
|---:|:---|:---|:---|---:|---:|:---|
| 1 | Boazeria świerkowa 20 mm, lakierowana (okładzina ścian i sufitów) | konstrukcja | 2,0 | 0,130 | 0,154 | jednorodna |
| 2 | Ruszt instalacyjny 25 mm (łaty 25×50 co 0,6 m) — pustka niewentylowana na instalacje | pustka | 2,5 | — | 0,180 | pustka_nw — tab. 8 [NZW] |
| 3 | OSB/3 15 mm, styki na pióro-wpust klejone taśmą — poszycie usztywniające (tarcze ścian), warstwa szczelna powietrznie i paroizolacyjna (sd ≈ 3 m) | paroizolacja | 1,5 | 0,130 | 0,115 | jednorodna |
| 4 | Szkielet ścian — słupki 6×14 C24 co ≤ 0,625 m (słupy 14×14 pod płatwiami), podwalina i oczep, wełna mineralna 14 cm λ 0,035 | izolacja | 14,0 | WELNA_035: 0,035×78 % / DREWNO_C24: 0,130×22 % | 2,504 | niejednorodna — λ'' = Σ f_q·λ_q (kres dolny) |
| 5 | Płyta drzewnowłóknista elewacyjna WF 160 mm (λ 0,045, hydrofobizowana) — izolacja i wiatroizolacja, mocowana do słupków | izolacja | 16,0 | 0,045 | 3,556 | jednorodna |
| 6 | Pustka wentylowana 25 mm (łaty 25×50, siatki na wlocie i wylocie) | pustka | 2,5 | — | 0,000 | pustka_dw — dobrze wentylowana — R_se := R_si, warstwy zewnętrzne pominięte (p. 6.9.4) |
| 7 | Deska elewacyjna modrzewiowa 18 mm, układ poziomy (szalówka), olejowana | konstrukcja | 1,8 | 0,130 | — | pominieta — poza dobrze wentylowaną warstwą powietrza — pominięta (p. 6.9.4) |

Metoda kresów (p. 6.7.2): R'_T = 7,377, R''_T = 6,769, R_T = (R'_T + R''_T)/2 = 7,073 m²K/W, e = 4,3 %.

Poprawki (zał. F): ΔU_g = 0,0025, ΔU_f = 0,0120, ΔU_r = 0,0000 W/(m²K); U_c = 0,1559 W/(m²K).

**U = 0,16 W/(m²K)**; wymaganie WT: U ≤ 0,20 (✔ spełnia); cel: 0,15 (✘ NIE spełnia). Źródło wymagania: WT zał. 2 pkt 1.1 lp. 1 (t_i ≥ 16 °C) (W-243); cel: R6 3.2 (sprzeczność S-3: R3 0,17) [ZAŁ].

### DSP1 — Dach nad częścią mieszkalną 16°: dachówka, łaty i kontrłaty 40, membrana, WF 80, krokwie 8×20 + wełna 20, folia PE, ruszt, boazeria (U ≈ 0,14 W/m²K) (stropodach/dach)

Kierunek strumienia: gora; R_si = 0,10 m²K/W, R_se = 0,10 m²K/W.

| Lp. | Warstwa (od ciepłej strony) | Funkcja | d [cm] | λ [W/(m·K)] | R [m²K/W] | Uwagi |
|---:|:---|:---|:---|---:|---:|:---|
| 8 | Boazeria świerkowa 20 mm, lakierowana (okładzina ścian i sufitów) | konstrukcja | 1,5 | 0,130 | 0,115 | jednorodna |
| 7 | Ruszt 25×50 (pustka instalacyjna) | pustka | 2,5 | — | 0,160 | pustka_nw — tab. 8 [NZW] |
| 6 | Folia paroizolacyjna PE 0,2 mm (sd ≥ 50 m), sklejana na zakładach i z OSB ścian | paroizolacja | 0,1 | 0,330 | 0,003 | jednorodna |
| 5 | Krokwie 8×20 cm C24 co 0,89 m + wełna mineralna 20 cm λ 0,035 między krokwiami | izolacja | 20,0 | WELNA_035: 0,035×91 % / DREWNO_C24: 0,130×9 % | 4,592 | niejednorodna — λ'' = Σ f_q·λ_q (kres dolny) |
| 4 | Płyta drzewnowłóknista nadkrokwiowa WF 80 mm (pióro-wpust, hydrofobizowana, λ 0,045) | izolacja | 8,0 | 0,045 | 1,778 | jednorodna |
| 3 | Membrana dachowa wysokoparoprzepuszczalna (sd ≈ 0,02 m), klejona — szczelne pokrycie wstępne | hydroizolacja | 0,1 | 0,170 | — | pominieta — membrana — opór cieplny pominięty (grubość rysunkowa) |
| 2 | Łaty 30×50 i kontrłaty 40×60 (pustka wentylowana 40 mm pod pokryciem) | pustka | 7,0 | — | 0,000 | pustka_dw — dobrze wentylowana — R_se := R_si, warstwy zewnętrzne pominięte (p. 6.9.4) |
| 1 | Dachówka ceramiczna płaska zakładkowa, czerwona (MPZP § 6), o spadku minimalnym wg producenta ≤ 16° na szczelnym pokryciu wstępnym (WF 80 + membrana), ok. 0,50 kN/m² połaci | pokrycie | 3,0 | 1,000 | — | pominieta — poza dobrze wentylowaną warstwą powietrza — pominięta (p. 6.9.4) |

Metoda kresów (p. 6.7.2): R'_T = 7,252, R''_T = 6,849, R_T = (R'_T + R''_T)/2 = 7,050 m²K/W, e = 2,9 %.

Poprawki (zał. F): ΔU_g = 0,0042, ΔU_f = 0,0000, ΔU_r = 0,0000 W/(m²K); U_c = 0,1461 W/(m²K).

**U = 0,15 W/(m²K)**; wymaganie WT: U ≤ 0,15 (✔ spełnia); cel: 0,12 (✘ NIE spełnia). Źródło wymagania: WT zał. 2 pkt 1.1 lp. 5 (W-243); cel: R6 3.2; R3 3.6 [ZAŁ].
* ΣΔU < 3 % U — poprawki mogłyby zostać pominięte (zał. F); przyjęto je zachowawczo

**Założenia i dane wejściowe:**

* Grunt: piasek — λ = 2,0 W/(m·K), ρc = 2,0 MJ/(m³·K) (PN-EN ISO 13370 tab. kategorii gruntu; opinia geotechniczna przykładowa: piaski średnie) [NZW]
* f_g1 = 1,45, G_w = 1,00 (ZWG ≈ 3,8 m p.p.t. > 1 m), θ_m,e = 7,9 °C [NZW] — źródło: PN-EN 12831:2006 p. 7.1.3 i NA; rejestr W-150
* Stolarka: U_g, U_f, Ψ_g, szerokości ram, g_n — dane przykładowe typowych wyrobów (dane/wyroby_przykladowe.yaml); do zastąpienia deklaracjami wybranego producenta [DANE PRZYKŁADOWE – FIKCYJNE]
* Łączniki izolacji mocowanej mechanicznie (ETICS, elewacja wentylowana, docieplenie spodu stropu): n_f = 6,0 szt./m², χ_p = 0,002 W/K (ΔU_f = n_f·χ_p, PN-EN ISO 6946:2017 zał. F.3) [DANE PRZYKŁADOWE – FIKCYJNE] — źródło: dane przykładowe z ETA typowego łącznika ETICS z trzpieniem stalowym, χ_p = 0,002 W/K (lub równoważny)
* Nieszczelności w warstwie izolacji: poziom 1 (ΔU'' = 0,01 W/(m²·K)), chyba że wykazano poziom 0 [NZW] — źródło: PN-EN ISO 6946:2017 zał. F.2; rejestr W-250
* Ψ węzłów bez wyników symulacji — wartości domyślne (fallback) „dobra praktyka” w systemie wymiarów wewnętrznych całkowitych (Ψ_oi); do zastąpienia wynikami ISO 10211 [NZW]
* Katalog węzłów wygenerowany automatycznie z geometrii modelu (brak sekcji `wezly`) — długości sumaryczne wg typów [ZAŁ]
* Zacienienie stałe (okapy — płyty wysunięte, lamele) — F_sh z danych godzinowych TMY Poznań i położenia Słońca; model izotropowy nieba, ρ_g = 0,2 [ZAŁ] — źródło: PN-EN ISO 52016-1 p. 6.5.13 (idea); lamela.sun

---
*Wygenerowano: 2026-12-08 — biblioteka `lamela.obliczenia` (PRZYKŁAD – NIE DO ZŁOŻENIA; dane wyrobów: [DANE PRZYKŁADOWE – FIKCYJNE]).*
