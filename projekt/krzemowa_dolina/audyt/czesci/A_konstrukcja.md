# A — Audyt układu konstrukcyjnego (konstrukcje drewniane) — Dom w Krzemowej Dolinie, model v0.2

> **Nota redakcyjna (2026-12-08).** Część szczegółowa audytu przed zgłoszeniem. Raport zbiorczy z werdyktem, planem działań i rozstrzygnięciem rozbieżności między częściami: [`../audyt_zgloszenie.md`](../audyt_zgloszenie.md). Ścieżki `robocze/…` wskazują skrypty obliczeniowe audytora, których nie archiwizowano w repozytorium.

Zakres: niezależny przegląd ustroju z `model/krzemowa_dolina/budynek.yaml` (v0.2, 2026-12-07), koncepcji Inwestora (`scan11.pdf`)
i raportu `projekt/krzemowa_dolina/konstrukcja/weryfikacja_spojnosci_konstrukcyjnej.md` (dalej: „raport”). Pozycji, które raport
sprawdził poprawnie, nie powtarzam: zginanie i ugięcia krokwi, płatwi i nadproży, słupki, stolce na nadprożach, wieszaki płatwi werandy
i krokwie koszowe. Skrypt raportu uruchomiono do katalogu tymczasowego (`audyt/wer_kopia/`). Wynik jest taki sam jak w repozytorium:
0/4/4, 38 pozycji spełnionych. Obliczenia własne: `audyt/calc/obl.py`, `obl2.py`, `obl3.py`. [ZAŁ] oznacza założenie audytu.

## Werdykt

Układ jest wykonalny i nie wymaga zmiany koncepcji. Płyta z żebrami, ściany ze słupkami 14×14, więźba płatwiowa (płatew kalenicowa,
dwie pośrednie, jętki) i weranda na słupach dają w modelu zamkniętą ścieżkę obciążeń pionowych. Raport liczy ją poprawnie, a słupki
stoją wyłącznie na żebrach.

Niedomknięte są natomiast siły poziome i odrywające:
- ściana C (SW1) jest liczona jako tarcza, choć ma tylko boazerię;
- dach nie ma stężeń ani tarczy;
- weranda w kierunku wzdłuż belki czołowej jest mechanizmem (blok–słup–B1–stolec, same przeguby);
- ssanie dachu werandy jest niedoszacowane (c_p,net ≈ −1,55 średnio i −2,06 przy czole zamiast −0,9), więc wszystkie połączenia
  od krokwi do bloku muszą przenosić rozciąganie.

Koncepcja i model mają różne systemy ścian. W koncepcji to słupki z wpuszczanymi krawędziakami, w modelu szkielet z wełną i DWD
ze słupkami co 1,08 m. Pomost werandy w warstwach z modelu (kontrlegary 5 cm na płask, razem 18 cm) nie przenosi obciążenia
użytkowego, a drewno przy gruncie (podwalina 14–19 cm nad terenem, podstawy słupów wewnątrz pomostu) jest źle chronione.

Zgłoszenie formalnie blokuje brak opinii geotechnicznej (element PAB). Dane o podłożu są przy tym sprzeczne: mapa 1:300 000 pokazuje
torfy i grunty bagienne, mapa SMGP 1:50 000 piaski i żwiry moren. Dom stoi w najniższej części działki.

**Odpowiedź wprost:**
- Jako założenia dla konstruktora z uprawnieniami układ jest wystarczający.
- Jako podstawa projektu do zgłoszenia w obecnym stanie — nie.

Absolutnie konieczne:
1. **Opinia geotechniczna** z kategorią geotechniczną (warunek PAB). Na jej podstawie: posadowienie, bloki werandy, wysadzina, woda
   gruntowa (K-A1, K-B10).
2. **Decyzja o systemie ścian i ich usztywnieniu** (K-B1, K-B2): szkielet z poszyciem usztywniającym na słupkach ≤ 0,625 m albo słupy
   z krawędziakami i zastrzałami. Ściana C musi być tarczą albo dach musi mieć tarczę na 8,74 m.
3. **Stężenia połaci** (wiatrownice), jętki 6×14 i ciągły oczep (K-B3). To droga wiatru ze szczytów, ze ściany S0-01 i z werandy
   do tarcz.
4. **Stężenie werandy i łańcuch kotwień na odrywanie** (K-B4…K-B6): zastrzały w płaszczyźnie B1 i murłat, łączniki krokwiowe, kotwy
   słupów w blokach, kotwy podwalin i kątowniki na końcach odcinków ścian.
5. **Detale przy gruncie i pomost** (K-B8, K-B9): podwalina na cokole, słupy na podstawach dystansowych, kontrlegary na sztorc lub
   dodatkowy rząd bloków.

## Ustalenia

| ID | Waga | Temat | Stan w modelu / koncepcji | Wymaganie (przepis, norma, §) | Zalecenie |
|---|---|---|---|---|---|
| K-A1 | **A** | Opinia geotechniczna i warunki posadowienia | **Brak badań.** Raport (§4, ustalenie 8) przyjmuje piasek średni φ' = 33° [ZAŁ] i daje wagę C. ONGEO: mapa geologiczno-inżynierska 1:300 000 (1958): „warunki budowlane złe lub bardzo złe — obszar torfów i gruntów bagiennych” (100%). SMGP 1:50 000: „piaski, żwiry i głazy moren czołowych”. W promieniu 200 m jest 0,93 ha wód stojących, 169 m dalej OChK „Rynna Paklicy i Ołoboku”. Dom stoi na płaskiej, najniższej części działki (teren ok. 81,2, min. działki 80,8 m n.p.m.). | Pb art. 34 ust. 3 pkt 2: PAB zawiera opinię geotechniczną i informację o sposobie posadowienia (litera — do potwierdzenia w t.j.). Rozp. MTBiGM z 25.04.2012 (Dz.U. 2012 poz. 463): opinia geotechniczna dla każdej kategorii; przy gruntach organicznych lub wysokiej wodzie co najmniej kat. II (dokumentacja badań podłoża i projekt geotechniczny). | Przed PAB: 2–3 otwory lub sondowania w obrysie i pod werandą do głębokości ≥ 3 m poniżej spodu żeber (−1,16), z pomiarem zwierciadła wody. Opinia z kategorią geotechniczną. Przy gruntach organicznych: wymiana gruntu lub zmiana posadowienia (płyta na zagęszczonej podsypce), ponowne sprawdzenie bloków werandy i izolacji płyty (woda). |
| K-B1 | B | System ścian zewnętrznych — koncepcja ≠ model | **Koncepcja** (str. 1, opisy): „słupki drewniane 14×14 cm z połączeniami ciesielskimi dla montażu (wpuszczenia) krawędziaków ścian”, „krawędziak systemowy … sosna/świerk” (odnośnik do obu lic ściany), ścianki wewnętrzne „bale/krawędziaki drewniane 6×12 cm”. Ściany są więc słupowo-ryglowe z wypełnieniem z krawędziaków. **Model** SZ1: szkielet, wełna 14, DWD 16. Rozstaw słupków 1,08 m wynika z udziału drewna 0,13 (`ROZ_SLUPKOW` w skrypcie). Raport liczy tarcze z DWD. | PN-EN 1995-1-1 §9.2.4: tarcze z płyt drewnopochodnych mocowanych na obwodzie do słupków; krawędzie płyt muszą trafiać na słupki (moduł płyt 0,625/1,25 m). Funkcja usztywniająca płyty DWD wymaga deklaracji właściwości wg ETA/KOT (do potwierdzenia u producenta). Ściany z krawędziakami wpuszczanymi w słupy nie mają metody normowej dla nośności tarczowej, a poziome krawędziaki kurczą się w poprzek włókien (osiadanie wypełnienia względem słupków). | Rozstrzygnąć **przed PAB**, bo zmienia warstwy przegród. Wariant (a): szkielet z poszyciem usztywniającym (OSB/3 ≥ 12–15 mm lub płyta z ETA/KOT) na słupkach co ≤ 0,625 m. Wariant (b): słupy z krawędziakami plus zastrzały lub krzyże stalowe w narożach każdej ściany i szczeliny osiadania nad wypełnieniem (pod oczepem i nad nadprożami). Model i raport dostosować do wybranego wariantu. |
| K-B2 | B | Tarcze w kierunku N–S (wiatr na ściany podłużne) | Raport §5.6: Σ L = 12,28 m (S0-02 + S0-04 + S0-05), czyli 2,0 kN/m. **Ściana C (SW1) to słupki z boazerią 12 mm z obu stron — nie jest tarczą.** Pełne odcinki ścian: S0-04: 1,05 + 3,64; S0-02: 0,89 + 1,61 + 0,89; S0-05: 1,95 + 0,29 + 1,95. Σ b_i·c_i (b₀ = h/2 = 1,26 m): **11,30 m z C, 7,40 m bez C**. Przy podatnej tarczy dachu ściana C zbiera ok. 50% siły (12,2 kN obl., 3,1 kN/m). Bez C szczyty przenoszą 3,3 kN/m, a dach musi być tarczą na 8,74 m: sam oczep 14×14 jako belka pozioma ma wtedy η ≈ 135%. Kierunek E–W nie jest krytyczny. Teza o „dużych przeszkleniach” S0-01 się nie potwierdza: otwory to 2,32 m z 8,74 m (27%), Σ b_i·c_i = 12,86 m, ok. 1,3 kN/m. | PN-EN 1995-1-1 §9.2.4.2 (metoda A: c_i = b_i/b₀ dla b_i < b₀, odcinki < h/4 pomijane, końce paneli kotwione na unoszenie); PN-EN 1991-1-4 §7.2.2 | Ścianę C zaprojektować jako tarczę: OSB/3 z jednej strony (≈ 3,1 kN/m obl.), kotwy podwaliny do żebra F5. Alternatywa: stężenie połaci zdolne przenieść całą siłę na szczyty (K-B3). W PT rozdzielić siły według sztywności tarczy dachu, nie średnio na Σ L. |
| K-B3 | B | Stężenie połaci, tarcza dachu, jętki | Ani więźba (str. 3), ani model nie mają wiatrownic ani stężeń. Połać to łaty, kontrłaty i membrana, od wewnątrz ruszt i boazeria — nie tworzy tarczy. Sufit ST1 (boazeria 15 mm) też nie. Koncepcja (str. 4, opis) ma „jętkę 6×14 cm”, a model i raport „kleszcze — warstwę zastępczą”. Reakcje górne słupków szczytów (do 3,22 m, ok. 1 kN na słupek przy wietrze na szczyt), szczytu S0-01 pod dachem werandy oraz siły z werandy (B7/B8/B9 do B4/B5, osiowo) nie mają drogi do ścian-tarcz. Pod obciążeniem pionowym **rozporu nie ma**: krokwie leżą na podporach pionowych (murłata, płatwie, płatew kalenicowa), więc siodła muszą być poziome. | PN-EN 1995-1-1 §9.2.3 (tarcze), §9.2.5 (stężenia); PN-EN 1990 §2.1 | W PT: wiatrownice w każdej połaci, od naroża do kalenicy (deski ≥ 32×100 lub taśmy stalowe z napinaczem), połączone z oczepami i płatwiami. Jętki 6×14 przy każdej parze krokwi, na śruby. Oczep ciągły, z połączeniami na rozciąganie na długości i w narożach. Węzeł szczyt–połać. |
| K-B4 | B | Weranda — stateczność w kierunku x (wzdłuż B1) | Słupy SL1–SL5 są przegubowe na blokach (przekładka z papy), B1 leży na słupach, stolce SL7–SL9 są przegubowe na obu końcach — razem mechanizm. Zastrzały są tylko w wizualizacji. Koncepcja ma zastrzały wyłącznie w płaszczyznach bocznych (murłata–słup czołowy i murłata–ściana domu, elewacje W/E, str. 5–6). Od frontu (elewacja S, str. 5) słupy są ciągłe do płatwi, szczyt otwarty, bez zastrzałów. Raport liczy słupy jako nieprzesuwne (L_cr = 2,26 m, η ≤ 13%) [ZAŁ „zastrzały + połączenie z budynkiem”]. Audyt: H_k ≈ 2,7 kN, H_d ≈ 4,1 kN. Przy 4 zastrzałach 45° (a = 0,6 m): M w słupie 1,7 kNm, N zastrzału ≈ 5,5 kN; słup przesuwny: L_cr ≈ 4,5 m, λ = 112, k_c = 0,25, **η ≈ 33%**. Przeniesienie siły przez B7/B8 jako wsporniki poziome nie działa (stolce przegubowe), a nawet przy sztywnym stolcu przemieszczenie wynosi ok. 18 mm. | PN-EN 1995-1-1 §5.4.4 (imperfekcje układów przesuwnych), §6.3.2, §9.2.5 | Zastrzały w płaszczyźnie B1 (co najmniej przy SL1, SL5 i jednej parze środkowej) oraz w płaszczyznach B2/B3, jak w koncepcji. Stolce na B1 stężyć w płaszczyźnie szczytu (miecze albo rama szczytu z poszyciem). Zamiast tego można stężyć połać werandy do domu, ale wtedy siłę przejmuje K-B3. Słupy liczyć jako przesuwne. |
| K-B5 | B | Odrywanie dachu werandy i kotwienie słupów | Raport: c_f = −0,9 (wiata), 0,9G − 1,5W na blokach z ciężarem bloku daje docisk 1,9–2,7 kN. Weranda działa jednak jak okap przy ścianie S0-01: od spodu ciśnienie strefy D ściany (+0,74), od góry dla połaci werandy (θ = 90°, α = 17,6°) strefa F/G (−1,27/−1,32) i H (−0,63). Stąd **c_p,net = −2,06** w pasie 0,71 m od czoła, −1,37 w strefie H, **średnio −1,55** [ZAŁ]. Skutki: dach 0,9g − 1,5w = −0,12 kN/m² średnio, −0,53 kN/m² w pasie czołowym. Podstawy słupów są rozciągane: SL2/SL4 −0,80 kN, SL1/SL5 −0,44 kN, SL3 −0,34 kN. Z ciężarem bloku (1,38 kN) zostaje +0,44…+0,90 kN docisku; zapas znika, gdy woda gruntowa sięga powyżej spodu bloku (wypór ok. 0,57 kN). Koncepcja przewiduje „połączenia ciesielskie”, które nie przenoszą rozciągania. | PN-EN 1991-1-4 tabl. 7.1, 7.4a/7.4b; §7.2: ciśnienie pod okapem jak w strefie ściany przyległej (nr ustępu — do potwierdzenia; zastosowanie do werandy przy ścianie [ZAŁ]); PN-EN 1990 tabl. A1.2(A) (EQU: 0,9G) | Łańcuch połączeń na rozciąganie: krokiew–murłata/płatew (łączniki krokwiowe), płatew–stolec, stolec–B1, B1–słup, słup–blok. Podstawa słupa stalowa z trzpieniem zakotwionym w bloku na wyrwanie ≥ 2 kN obl. Połączenia B2/B3/B7/B8/B9 z domem osiowo ±1–2 kN. Bloki sprawdzić z wyporem po opinii geotechnicznej, w razie potrzeby poszerzyć. |
| K-B6 | B | Odrywanie okapów i wysięgów dachu głównego, kotwienie podwalin | Raport tego nie sprawdza. Strefa F (θ = 90°, 16°), połać z c_pi = +0,2: 0,9g − 1,5w = −0,14 kN/m². Okap i wysięg szczytowy (spód +0,8): **−0,67 kN/m²**. Siły poziome w podstawach ścian (rozdział jak przy podatnej tarczy dachu, F_d = 24,4 kN wg raportu): szczyt W 7,8 kN, ściana C 12,2 kN, szczyt E 4,4 kN. Unoszenie końców odcinków szczytów (b = 0,89–1,05 m): T ≈ 4,3 kN obl. przed odjęciem ciężaru. Globalnie budynek nie odrywa się (ciężki dach). | PN-EN 1991-1-4 tabl. 7.4b, §7.2; PN-EN 1995-1-1 §9.2.4.2 (kotwienie paneli) | Łącznik krokwiowy przy każdej krokwi (murłata, płatwie). Kotwienie płatwi (wsporniki 0,55 m) do słupków i stolców. Kotwy podwalin co ≤ ok. 1,5 m i ≤ 0,3 m od końców, kątowniki kotwiące (hold-down) na końcach odcinków-tarcz. W PT podać siły i łączniki z DoP/ETA. |
| K-B7 | B | Komin SL6 — kolizja z krokwią, wymian | Komin Ø200 w osi x = 0,471, y = 4,571. Raport sprawdza tylko odstęp od B6 (18,5 cm). Według łańcucha wymiarów więźby (str. 3: 4 \| 8 \| 81 \| 8 \| 81 …) druga krokiew od szczytu W ma lica x ≈ 0,30–0,38, a komin zajmuje 0,37–0,57. **Komin koliduje z krokwią** (zakładka ok. 1 cm, bez odstępu) [ZAŁ: odczyt ze skanu]. Spód krokwi w miejscu przejścia: +2,76. | DTR komina; oznaczenie wg PN-EN 1856-1 (G xx = odstęp od materiałów palnych w mm); przepisy WT o przewodach dymowych — numeracja zależna od reżimu WT (K-C8), do potwierdzenia | Albo wymian z podwójnymi krokwiami i systemowym przejściem przez połać (izolowanym, wentylowanym), albo przesunięcie komina na środek pola między krokwiami (x ≈ 0,79, ok. 0,3 m do lic krokwi). Wrysować w więźbie PT, mocowanie ponad dachem wg DTR. |
| K-B8 | B | Trwałość — drewno przy gruncie | Podwalina leży na płycie −0,16, teren przy F1–F4 ma −0,30…−0,35, więc **14–19 cm**. W koncepcji (elewacje, str. 5–6) kamienny cokół sięga do −0,03, czyli zakrywa podwalinę od zewnątrz — pułapka wilgoci. Słupy werandy stoją na blokach −0,20 **wewnątrz konstrukcji pomostu** (pomost −0,02…−0,20). Wierzch bloków jest 6–15 cm nad terenem (−0,26…−0,35), legary pomostu tuż nad gruntem, bez wentylacji. Modrzew ma klasę trwałości naturalnej ok. 3–4 wg PN-EN 350 (do potwierdzenia). Raport przyjmuje kl. użytkowania 2 dla całości (zachowawczo we wnętrzu), ale nie sprawdza elementów w kl. 3. | PN-EN 1995-1-1 §2.3.1.3 (kl. użytkowania), §4.1 (odesłanie do PN-EN 335/350/460): przy gruncie klasa użytkowania drewna UC3.2/UC4. Dobra praktyka, np. DIN 68800-2: drewno ≥ 30 cm nad terenem lub ≥ 15 cm przy opasce żwirowej [do potwierdzenia]. | Podwalina na cokole żelbetowym wyprowadzonym 15–30 cm nad teren, z izolacją pod podwaliną. Okładzina kamienna z wentylowaną szczeliną i obróbką. Słupy werandy na stalowych podstawach dystansowych, z dolnym końcem drewna ≥ 15 cm nad pomostem (nie w pomoście). Legary i kontrlegary UC3.2/UC4 (impregnacja ciśnieniowa) i wentylowany prześwit. |
| K-B9 | B | Pomost werandy — nośność (poza raportem) | Model T1: deski 2,5 + kontrlegary 5×10 + legary 10×10 + papa = 18 cm. Kontrlegary leżą więc **na płask** (h = 5 cm), między rzędami bloków a i b (1,77 m, co ok. 0,48 m): **η = 123%** przy q_k = 2,5 i 190% przy 4,0 kN/m², ugięcie L/132. W koncepcji (str. 2) kontrlegary mają 5 cm szerokości, czyli stoją na sztorc; bloki 24×24×80, spód −1,10. Na sztorc: 70% / 109%. Legar 10×10 w rzędzie b (1,82 m, pas 1,29 m): 99% / 154% (zachowawczo jako belka swobodnie podparta). Na blokach FB1a–FB5a stoją słupy 14×14: obok słupa zostaje 5 cm, legar 10 cm się nie mieści. | PN-EN 1991-1-1 tabl. 6.2, kat. A — balkony 2,5–4,0 kN/m² (wartość z NA do potwierdzenia); PN-EN 1995-1-1 §6.1.6, §7.2, kl. użytkowania 3 (k_mod 0,65) | Kontrlegary na sztorc. Pomost ma wtedy ok. 23 cm, co koliduje z wierzchem bloków −0,20 i z K-B8; alternatywa to środkowy rząd bloków. Legary nie na blokach słupów: osobne bloki albo wsporniki przy słupach. Zwymiarować w PT. |
| K-B10 | B | Bloki werandy — wysadzina (siły styczne) | Bloki 24×24×100 przenoszą obciążenie stałe 1,9–4,6 kN plus ciężar bloku 1,4 kN. Raport sprawdza tylko głębokość posadowienia (0,85–0,94 m ≥ 0,80 m). Na pobocznicy (0,96 m obwodu × 0,8 m w strefie przemarzania) siły styczne od wysadziny mogą w gruncie wysadzinowym wielokrotnie przekroczyć ten ciężar. | PN-EN 1997-1 (oddziaływanie mrozu — ustęp do potwierdzenia); PN-81/B-03020 (h_z = 0,8 m) | W zależności od opinii geotechnicznej: zasypka niewysadzinowa wokół bloków, gładka powłoka lub rękaw poślizgowy na górnych 0,8 m, poszerzona stopa bloku. |
| K-B11 | B | Zakres projektu konstrukcji przy zgłoszeniu | Brak części konstrukcyjnej. Raport jest weryfikacją koncepcji, nie projektem (sam to stwierdza). | Pb art. 29 ust. 1 pkt 1a: dom ≤ 70 m² na zgłoszenie, bez kierownika budowy i dziennika budowy. Do zgłoszenia dołącza się PZT i PAB (art. 33 ust. 2 pkt 1–4), PAB z opinią geotechniczną i informacją o posadowieniu (K-A1). PT (art. 34 ust. 3 pkt 3 lit. a: rozwiązania konstrukcyjne z wynikami obliczeń statyczno-wytrzymałościowych) nie jest dołączany do zgłoszenia. **Czy przy art. 29 ust. 1 pkt 1a PT jest obowiązkowy przed robotami, gdy nie ma kierownika budowy — do potwierdzenia** (art. 42 Pb, rozp. MRPiT z 11.09.2020, Dz.U. 2020 poz. 1609 ze zm.). | Niezależnie od tej wątpliwości opracować część konstrukcyjną w zakresie PT (lista w sekcji „Obliczenia”, pkt 12): projektant konstrukcji podpisuje rozwiązania, a PAB musi opisywać system konstrukcyjny i posadowienie zgodne z PT. |
| K-C1 | C | Ugięcie płatwi B6 niosącej sufit | Raport: w_fin = 25,0 mm wobec l/200 = 28 mm (90%), k_def = 0,8 (kl. 2). B6 niesie sufit ST1 (koncepcja: „dolną krawędź wykorzystać do montażu podbitki/sufitu”), a pod nią stoją ścianki S0-07 i S0-08. Przy kryterium l/250 [ZAŁ] = 22,4 mm: 112% przy k_def 0,8, ok. 101% przy k_def 0,6 (kl. 1, płatew we wnętrzu ogrzewanym; szacunek proporcjonalny). B4: 95%. | PN-EN 1995-1-1 §7.2, tabl. 7.2 i NA (wartości graniczne — do potwierdzenia) | W PT: GL28h 20×20 albo 20×24 (sufit +2,66), albo jawnie przyjąć l/200 i zdylatować sufit. Uzasadnić klasę użytkowania 1. |
| K-C2 | C | Jętki 6×14 pod płatwią kalenicową | Luz między wierzchem B4/B6 (+2,915) a spodem B5 (+3,056) wynosi 14,1 cm, jętka ma 14 cm — zero tolerancji. Słupki SL14/SL17/SL20 stoją w płaszczyźnie jętek. | — | Jętki 6×12 albo kleszcze parami obejmujące słupki. Rozrysować węzeł. |
| K-C3 | C | Sufit ST1 — brak nośnika | ST1 to boazeria 15 mm na 2,18 m w świetle między płatwiami, bez legarów i rusztu. Raport przyjmuje 0,12 kN/m². | PN-EN 1995-1-1 §6, §7 | Legary sufitowe (np. 5×10 co 0,6 m) na listwach oporowych przy płatwiach albo podwieszone do jętek. |
| K-C4 | C | Ściana C — drzwi i słupki pod płatwiami | Słupki SL16/SL17/SL18 nie stoją nad drzwiami (O0-08: y 1,951–2,851; O0-09: 3,141–4,041) ✓. Między licami słupków jest 1,05 m na otwór 0,90; drzwi „90/200” z koncepcji wymagają ok. 1,0 m w stanie surowym, więc brak miejsca na słupki ościeżnicowe. F5 pod słupkami ✓: N_d ≤ 25,4 kN, docisk podwaliny pod SL18 47%. | — | Nadproża zawieszone między słupkami pod płatwiami (wieszaki) albo drzwi 80. |
| K-C5 | C | Front werandy — model ≠ koncepcja | Koncepcja (elewacja S, str. 5): słupy ciągłe do płatwi (+2,70/+3,04), szczyt otwarty, boczne balustrady +0,88. Model: belka B1 i stolce, szczyt SZ-WER deskowany, bez balustrad. | — | Wybrać jedną wersję. Słupy ciągłe pod płatwiami zmniejszają liczbę przegubów (pomaga przy K-B4). |
| K-C6 | C | Elementy więźby przechodzące przez przegrody | B4/B5/B6 przechodzą przez szczyty (wsporniki 0,55 m), B7/B8/B9 przez S0-01. Końce GL24h są pod okapem w kl. użytkowania 2/3. | PN-EN 1995-1-1 §2.3.1.3, §4 | Ochrona czół, szczelne przejścia (taśmy), środek ochrony drewna. |
| K-C7 | C | Obciążenia klimatyczne — potwierdzone | ONGEO: 82 m n.p.m., strefa śniegowa I, wiatrowa I, przemarzania I, czyli jak w raporcie (s_k = 0,70; v_b,0 = 22 m/s; h_z = 0,8 m). ±0,00 = 95,55 z koncepcji nie ma znaczenia dla s_k (A < 300 m). Teren w promieniu 200 m: 77% łąki, 17% las, 6% woda, więc kat. II jest zachowawcza (kat. III daje q_p = 0,48 zamiast 0,544). Kalenice mają równą wysokość, więc nie ma worka przy wyższej części dachu (§5.3.6). Kosze: μ₂ = 1,25 ✓ (§5.3.4). | PN-EN 1991-1-3 + NA; PN-EN 1991-1-4 + NA | Bez zmian. W PT dodać obciążenie płotków śniegowych (§6.4), jeśli będą. |
| K-C8 | C | Ochrona ppoż. konstrukcji; reżim WT | Budynek ZL IV, jedna kondygnacja. Wg WT 2002 § 213 pkt 1 lit. a nie ma wymagań klasy odporności pożarowej ani klas odporności ogniowej elementów (z zastrzeżeniem § 217 ust. 2 i § 271 ust. 8a). **WT 2002 utraciły moc 20.09.2026. Nowe WT (Dz.U. 2026 poz. 1579) obowiązują od 01.12.2026; stare przepisy można stosować na oświadczenie inwestora (art. 102a–102c Pb) do 20.03.2028** — do potwierdzenia w ISAP. Las: § 271 ust. 8 nakazuje liczyć odległość od lasu jak od budynku ZL z dachem rozprzestrzeniającym ogień: 8 m + 50% = 12 m, a przy drewnianej ścianie rozprzestrzeniającej ogień (+100%) 16 m [ZAŁ]. ONGEO (str. 12): wokół działki brak wydzieleń leśnych; 2,62 ha lasu w promieniu 200 m, nie w bezpośrednim sąsiedztwie. | WT 2002 § 213, § 271 ust. 1–2, 8, 8a; odpowiedniki w nowych WT — numeracja do potwierdzenia | Wskazać w PAB reżim WT. Potwierdzić kontur Ls na mapie do celów projektowych (≥ 16 m). Elewację drewnianą traktować jako rozprzestrzeniającą ogień przy odległościach do sąsiednich budynków (PZT). |
| K-C9 | C | Kompletność modelu dla rysunków PT | Model nie zawiera jako elementów: podwalin, oczepów i murłat (korona 2,354, spód krokwi 2,361), jętek, wiatrownic, zastrzałów, krokwi koszowych, legarów sufitu ani kotew. SL6 (komin) jest zapisany jako słup. Klasy drewna pomostu w koncepcji to „K27/K33” (str. 2) — dawne oznaczenia krajowe. | — | Uzupełnić w rysunkach PT. Klasy podać wg PN-EN 338 (C24) i PN-EN 14080 (GL). |
| K-C10 | C | Pokrycie a obciążenia | Karpiówka w koronkę przy spadku 16°: producenci zwykle podają większy spadek minimalny (do potwierdzenia w karcie producenta; temat dla audytu architektury). Lżejsze pokrycie zmniejszy G i pogorszy bilans odrywania (K-B5, K-B6). | — | Przy zmianie pokrycia przeliczyć odrywanie i kotwienie. |

## Obliczenia / sprawdzenia

Skrypty: `robocze/audyt/calc/obl.py`, `obl2.py`, `obl3.py`. Parametry: q_p = 0,544 kN/m² (kat. II,
z = 3,6 m), drewno C24 (f_m,k 24, E_0,mean 11 000, E_0,05 7 400 MPa), γ_M = 1,3, k_mod 0,9 (wiatr) / 0,65 (pomost, kl. 3).

1. **Pełne odcinki ścian** (oś konstrukcyjna, wysokość panelu h = 2,51 m, b₀ = 1,26 m):

   | Ściana | Odcinki [m] | Σ [m] | Σ b_i·c_i (b ≥ h/4) [m] |
   |---|---|---|---|
   | S0-01 (S) | 1,471 / 1,10 / 3,851 | 6,42 | 6,29 |
   | S0-03 (N) | 3,841 / 1,98 / 0,971 | 6,79 | 6,57 |
   | S0-02 (E) | 0,891 / 1,61 / 0,891 | 3,39 | 2,88 |
   | S0-04 (W) | 3,641 / 1,051 | 4,69 | 4,52 |
   | S0-05 (C, SW1 — bez poszycia) | 1,951 / 0,29 / 1,951 | 4,19 | 3,90 |

   Kierunek y: raport 12,28 m; efektywnie 11,30 m z C, **7,40 m bez C**. Kierunek x: 12,86 m.

2. **Wiatr N/S (szacunek własny):**
   - Współczynniki: D = +0,74, E = −0,38, współczynnik korelacji 0,85, więc c = 0,96.
   - Siły charakterystyczne: górne połowy ścian 6,6 kN, dach (składowa pozioma) 3,3 kN, weranda (szczyt, B1, słupy) 3,7 kN.
     Razem F_k = 13,6 kN, F_d = 20,4 kN (raport: 24,4 kN — zachowawczo).
   - Rozdział przy podatnej tarczy dachu (F_d = 24,4 kN wg raportu): szczyt W 32% (1,73 kN/m), ściana C 50% (3,13 kN/m),
     szczyt E 18% (1,53 kN/m). Bez ściany C, ze sztywną tarczą dachu: 3,30 kN/m na szczytach.
3. **Oczep 14×14 jako belka pozioma** (brak tarczy dachu), q_d = 1,07 kN/m:
   - rozpiętość 5,59 m: σ = 9,1 MPa, η = 55%, ugięcie 26 mm (L/217);
   - rozpiętość 8,74 m (ściana C nie jest tarczą): M = 10,2 kNm, σ = 22,4 MPa, **η = 135%**.
4. **Dach werandy — odrywanie** (q_p = 0,544 kN/m²; g = 1,271 kN/m² rzutu; pas krawędziowy e/10 = 0,71 m):
   - c_p,net = −2,06 (pas czołowy) / −1,37 (strefa H) / −1,55 (średnio); raport: −0,90.
   - 0,9g − 1,5w [kN/m²]: raport +0,41; audyt średnio −0,12, pas czołowy −0,53.

   | Słup | A [m²] | Podstawa słupa, raport [kN] | Podstawa słupa, audyt [kN] | Z ciężarem bloku, audyt [kN] |
   |---|---|---|---|---|
   | SL1/SL5 | 1,95 | +0,80 | **−0,44** | +0,81 |
   | SL2/SL4 | 3,58 | +1,47 | **−0,80** | +0,44 |
   | SL3 | 1,51 | +0,62 | **−0,34** | +0,90 |

5. **Weranda, kierunek x:**
   - Siły: H_k = 2,67 kN (połać 0,98, słupy 1,29, tarcie 0,40), H_d = 4,0 kN, imperfekcja 0,12 kN.
   - Zastrzał na słupie: H_i = 1,03 kN, M = 1,72 kNm (σ = 3,8 MPa), N_zastrzału ≈ 5,5 kN.
   - Słup przesuwny: L_cr = 4,52 m, λ = 112, λ_rel = 1,90, k_c = 0,25, η ≈ 33%.
6. **Okapy dachu głównego** (θ = 90°, strefa F): połać −0,14 kN/m², okap i wysięg −0,67 kN/m² (0,9g − 1,5w).
7. **Kotwienie końców odcinków szczytów** (b = 0,89–1,05 m): F_i = 1,5–1,8 kN, T ≈ 4,3 kN obl. (przed odjęciem ciężaru).
8. **Pomost:**

   | Element | q_k = 2,5 kN/m² | q_k = 4,0 kN/m² |
   |---|---|---|
   | Kontrlegar 10×5 na płask (model), L = 1,77 m, co 0,48 m | η = 123%, w_inst,Q = 13,4 mm (L/132) | η = 190% |
   | Kontrlegar 5×10 na sztorc (koncepcja) | η = 70%, L/529 | η = 109% |
   | Legar 10×10, rząd b (L = 1,82 m) | η = 99% | η = 154% |

9. **Słupki na żebrach:** wszystkie słupki pod płatwiami stoją na żebrach F1/F2/F4/F5; żaden nie stoi na polu płyty.
   - Maksimum: SL18, N_d = 25,4 kN.
   - Docisk w poprzek włókien podwaliny: σ = 0,91 MPa wobec k_c,90·f_c,90,d = 1,92 MPa, czyli 47% — OK.
   - Rozporu krokwi brak: wszystkie podpory są pionowe. Siły poziome od wiatru przejmują jętki i stężenia połaci (K-B3).
10. **Geometria:**
    - Luz na jętkę pod B5: 14,1 cm.
    - Komin: 18,5 cm od lica B6, 28 cm od lica wewnętrznego szczytu W; spód krokwi w miejscu przejścia +2,76.
    - Kolizja z 2. krokwią: x 0,30–0,38 wobec komina 0,37–0,57 (odczyt łańcucha wymiarów więźby).
11. **Źródła danych o podłożu (ONGEO):**
    - str. 42 (mapa geologiczno-inżynierska 1:300 000): „warunki budowlane złe lub bardzo złe — torfy i grunty bagienne”;
    - str. 45–46 (SMGP 1:50 000): „piaski, żwiry i głazy moren czołowych”;
    - str. 31: strefy I/I/I;
    - str. 24: teren 80,8–85,5 m n.p.m., w promieniu 200 m 6% wód.
12. **Minimalna treść części konstrukcyjnej PT** (art. 34 ust. 3 pkt 3 lit. a Pb; szczegóły w rozp. MRPiT z 11.09.2020 — numeracja
    paragrafów do potwierdzenia):
    - **Opis i założenia:** schemat statyczny i opis ustroju, w tym sztywność przestrzenna (tarcze, stężenia); obciążenia
      i kombinacje (PN-EN 1990/1991, strefy I/I/I); materiały i klasy (C24/GL24h, beton, stal, łączniki z DoP/ETA); klasy
      użytkowania i ochrona drewna.
    - **Wyniki obliczeń:** krokwie, płatwie, jętki, słupki, nadproża, tarcze ścian i dachu, kotwienie na odrywanie i ścinanie,
      weranda (stateczność, odrywanie), pomost, płyta z żebrami i bloki (po opinii geotechnicznej).
    - **Rysunki:** rzut fundamentów ze zbrojeniem; rzuty ścian szkieletowych z rozstawem słupków, poszyciem i kotwami; więźba
      z wiatrownicami, jętkami, koszami i wymianem komina; weranda z zastrzałami; detale węzłów (podstawy słupów, wieszaki,
      łączniki krokwiowe, kotwy podwalin); zestawienie elementów i łączników.

## Źródła

**Przepisy:**
- Prawo budowlane: art. 29 ust. 1 pkt 1a, art. 33 ust. 2, art. 34 ust. 3 pkt 2 i pkt 3 lit. a, art. 42, art. 102a–102c.
- Rozp. MRPiT z 11.09.2020 w sprawie szczegółowego zakresu i formy projektu budowlanego (Dz.U. 2020 poz. 1609 ze zm.).
- Rozp. MTBiGM z 25.04.2012 w sprawie geotechnicznych warunków posadawiania (Dz.U. 2012 poz. 463).
- WT 2002 (rozp. MI z 12.04.2002), § 213, § 271 ust. 1–2, 8, 8a, 9 — akt archiwalny od 20.09.2026: [arslege § 213](https://arslege.pl/akt-archiwalny-rozporzadzenie-ministra-infrastruktury-z-dnia-12-kwietnia-2002-r-w-sprawie-warunkow-technicznych-jakim-powinny-odpowiadac-budynki-i-ich-usytuowanie/k218/a23362/), [arslege § 271](https://arslege.pl/akt-archiwalny-rozporzadzenie-ministra-infrastruktury-z-dnia-12-kwietnia-2002-r-w-sprawie-warunkow-technicznych-jakim-powinny-odpowiadac-budynki-i-ich-usytuowanie/k218/s3081/).
- Nowe WT (Dz.U. 2026 poz. 1579, w mocy od 01.12.2026, § 394–395) — według [muratordom.pl](https://muratordom.pl/prawo/finanse/nowe-warunki-techniczne-2026-juz-obowiazuja-to-nowa-rzeczywistosc-prawna-dla-budownictwa-co-kiedy-i-jak-musisz-zmienic-aa-Lwbu-XU62-fHQh.html); do potwierdzenia w ISAP.
- Dom do 70 m² na zgłoszenie: [muratordom.pl](https://muratordom.pl/prawo/formalnosci-budowlane/dom-70-m2-na-zgloszenie-dom-bez-formalnosci-jak-zbudowac-dom-70-m2-wg-nowych-przepisow-aa-p9Xx-g69U-C93c.html).

**Normy:**
- PN-EN 1990 (§2.1, tabl. A1.2(A)).
- PN-EN 1991-1-1 (tabl. 6.2).
- PN-EN 1991-1-3 + NA (§5.3.4, §5.3.6, §6.4).
- PN-EN 1991-1-4 + NA (§7.2, tabl. 7.1, 7.4a/b).
- PN-EN 1995-1-1 + NA (§2.3.1.3, §4.1, §5.4.4, §6.1.6, §6.3.2, §7.2, §9.2.3–9.2.5).
- PN-EN 1997-1.
- PN-EN 335, PN-EN 350, PN-EN 1856-1.
- PN-81/B-03020.
- DIN 68800-2 (dobra praktyka; wartości do potwierdzenia).

**Skany Inwestora** (`scan11.pdf`):
- str. 1: rzut z opisami ścian (słupki 14×14 z wpuszczanymi krawędziakami, krawędziak systemowy, ścianki z bali 6×12);
- str. 2: fundamenty i pomost (bloki 24×24×80, kontrlegary 5 cm szerokości, klasy K27/K33);
- str. 3: więźba (rozstaw krokwi 81 + 8, brak wiatrownic);
- str. 4: przekrój (jętka 6×14, płatwie 12×20, sufit na dolnej krawędzi płatwi);
- str. 5–6: elewacje (zastrzały w płaszczyznach bocznych werandy, słupy frontowe ciągłe, cokół z kamienia do −0,03, balustrady +0,88).

**ONGEO** (`ongeo.pdf`): str. 1 (82 m n.p.m.), str. 12 (sąsiedztwo lasów), str. 24 (pokrycie i wysokości terenu), str. 31 (strefy),
str. 42 (mapa geologiczno-inżynierska 1:300 000), str. 45–46 (SMGP 1:50 000).

**Pliki repozytorium:**
- `model/krzemowa_dolina/budynek.yaml` (sciany, otwory, slupy, belki, tarasy, przegrody SZ1/SW1/DSP1/DSP2);
- `tools/krzemowa_dolina/buduj_model.py` (Z_PLYTA = −0,16, SL6 = M(0,60; 4,70));
- `tools/krzemowa_dolina/weryfikacja_konstrukcji.py` (ROZ_SLUPKOW = 1,08; `sciany_wiatr()` — Σ L ścian z C; `bloki()` — c_f = −0,9 z ciężarem bloku);
- `projekt/krzemowa_dolina/konstrukcja/weryfikacja_spojnosci_konstrukcyjnej.md` (§4, §5.6, §5.5 B6, ustalenia 1–8);
- `projekt/krzemowa_dolina/README.md`.
