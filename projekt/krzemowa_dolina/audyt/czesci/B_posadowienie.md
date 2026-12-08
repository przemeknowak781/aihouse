# B — Audyt posadowienia (geotechnika, fundamenty) — Dom w Krzemowej Dolinie

> **Nota redakcyjna (2026-12-08).** Część szczegółowa audytu przed zgłoszeniem. Raport zbiorczy z werdyktem, planem działań i rozstrzygnięciem rozbieżności między częściami: [`../audyt_zgloszenie.md`](../audyt_zgloszenie.md). Ścieżki `robocze/…` wskazują skrypty obliczeniowe audytora, których nie archiwizowano w repozytorium.

Zakres: model `budynek.yaml` / `dzialka.yaml` v0.2 (2026-12-07), raport weryfikacji konstrukcyjnej §4–§5.7, koncepcja Inwestora `scan11.pdf`, raport ONGEO (`ongeo.pdf`), mapa do celów projektowych (DXF + klauzula). Strony ONGEO podaję jako „s. PDF / s. druk.” (numer drukowany w stopce = PDF − 3). [ZAŁ] — założenie audytora. Obliczenia mają charakter orientacyjny. Nie zastępują projektu konstrukcji ani opinii geotechnicznej.

> **Uwaga dla koordynatora (dotyczy wszystkich części audytu):** 1 grudnia 2026 r. weszło w życie nowe rozporządzenie w sprawie warunków technicznych: Dz.U. 2026 poz. 1579, rozporządzenie MFiG z 20.11.2026 („WT 2026”). Stare WT z 2002 r. (Dz.U. 2022 poz. 1225) utraciło moc 21.09.2026. Zgodnie z § 394 WT 2026 stare WT stosuje się tylko do zamierzeń, dla których przed 01.12.2026 dokonano zgłoszenia lub złożono wniosek. Zgłoszenie tego domu będzie składane później, więc obowiązuje WT 2026, a numeracja paragrafów się zmieniła. Odwołania do „WT 2021, § …” w innych częściach audytu trzeba przenumerować. Wartości U(max) w zał. 7 WT 2026 pozostały takie same: ściana 0,20, dach 0,15, podłoga na gruncie 0,30.

## Werdykt

Posadowienie z koncepcji to płyta ŻB 20 cm z żebrami 25×80 do −1,16 oraz bloki werandy 24×24×100 do −1,20. Jest konstrukcyjnie spójne, a dla lekkiego budynku szkieletowego na piasku ze zwierciadłem wody poniżej fundamentów ma bardzo duże zapasy (naciski pod żebrami 53–74 kPa, η ≈ 15–25 %). **W obecnym stanie nie da się go przenieść do projektu na zgłoszenie.** Od reformy z 2020 r. opinia geotechniczna oraz informacja o sposobie posadowienia są obowiązkową częścią PAB dołączanego do zgłoszenia (art. 34 ust. 3 pkt 2 lit. d i art. 30 ust. 4b PB). Opinii nie ma i nie ma żadnych badań. Raport ONGEO daje przy tym mocne przesłanki warunków **złożonych**:
- pierwszy poziom wodonośny ≤ 1 m p.p.t.,
- 75 % działki, w tym miejsce budynku, w strefie stagnacji wody,
- mapa geologiczno-inżynierska: „warunki złe — torfy i grunty bagienne”,
- kontakt z osadami doliny, złoże/wyrobisko piasków i żwirów w odległości 45 m, torfy w odległości 79 m.

Spód żeber (80,39 m n.p.m.) może więc leżeć w strefie wahań zwierciadła wody gruntowej. Oznaczałoby to II kategorię geotechniczną (dokumentacja badań podłoża + projekt geotechniczny, a przy warunkach złożonych także dokumentacja geologiczno-inżynierska) i zmianę rzędnej ±0,00. Dalej:
- Rzędna ±0,00 = 95,55 z koncepcji jest błędna. Wartość 81,55 z mapy jest roboczo poprawna, ale wymaga pomiaru i decyzji po opinii.
- Zapas 1 cm ponad h_z = 0,80 m przy żebrach F1–F3 jest pozorny, bo rzędne mapy mają dokładność około ±0,1 m. Żebro F1 stoi pod zadaszoną werandą, gdzie nie zalega śnieg.
- Bloki werandy 24×24 były liczone bez obciążenia pomostu. Są wrażliwe na mimośród (słup 14 + legar 10 = 24 cm), na wysadziny styczne i na słabszy grunt. Trzeba je powiększyć.

**Odpowiedź wprost:**
1. **Czy przenieść do projektu na zgłoszenie?** Nie jako „sposób posadowienia” do PAB. Można przenieść jedynie geometrię jako założenie: obrys płyty, osie żeber F1–F5, układ 2×5 podpór werandy.
2. **Czego brakuje (konkretnie):**
   - (a) Badania podłoża: min. 4 otwory do 5–6 m p.p.t. lub do spągu gruntów organicznych/nasypów (narożniki NW i SE budynku, oś C, weranda), sondowania DPL/DPSH, pomiar zwierciadła nawierconego i ustalonego oraz ocena stanu maksymalnego i wysadzinowości. Na tej podstawie **opinia geotechniczna z kategorią** (§ 4 ust. 1 i 4, § 8 rozp. 2012). Przy II kategorii przed projektem technicznym potrzebne są także dokumentacja badań podłoża i projekt geotechniczny (§ 7 ust. 2–3).
   - (b) Niwelacja obrysu budynku i pasa 5 m wokół. Ustalenie ±0,00 w PL-EVRF2007-NH oraz rzędnych terenu istniejącego i projektowanego w PZT (§ 15 ust. 2 pkt 3 i 8 rozp. o zakresie PB).
   - (c) Spód żeber z zapasem: ≥ 0,90 m pod terenem projektowanym, nie wyżej niż 80,30 m n.p.m. Alternatywnie ochrona termiczna wg PN-EN ISO 13793.
   - (d) Pod werandą stopy ≥ 40×40–50×50 z trzonem i spodem około −1,30, z ochroną przed wysadzinami stycznymi.
   - (e) W PAB, w opisie posadowienia: izolacja pozioma i pionowa, warstwa odcinająca kapilarnie, odwodnienie powierzchniowe. W PZT: spadki terenu oraz miejsce rozsączania i retencji wód opadowych.
   - (f) W projekcie technicznym: zbrojenie żeber (min. 3Ø12 lub 2Ø14 dołem zamiast 2Ø12), otuliny, uziom fundamentowy, detal cokołu i styku pomostu ze ścianą.
3. **Czy płyta z żebrami bez izolacji pod płytą jest racjonalna?** Nośnościowo tak, ale jako rozwiązanie dla tego budynku i tej działki jest **nieoptymalna**.
   - Fundament waży ok. 456 kN, czyli ok. 57 % całego obciążenia charakterystycznego budynku. To 18,3 m³ betonu na 48 m² powierzchni użytkowej.
   - Płyta leży po zimnej stronie izolacji, a jej krawędź nie jest ocieplona. Podwalina stoi na zimnym betonie, a ogrzewanie podłogowe ma pod sobą tylko EPS 9 cm.
   - Żebra sięgają 0,8 m w głąb strefy, w której możliwe jest zwierciadło wody ≤ 1 m p.p.t.

   Racjonalniejsza dla tego miejsca jest **ocieplona płyta fundamentowa** (EPS/XPS ok. 20 cm pod płytą, ocieplona krawędź, płytkie posadowienie chronione termicznie wg PN-EN ISO 13793), wyniesiona nasypem z gruntu niewysadzinowego. Utrzymuje ona posadowienie nad wodą gruntową i może pozwolić zostać przy warunkach „prostych”. Usuwa mostek na krawędzi płyty i zużywa ok. 30 % mniej betonu [ZAŁ]. Wariant z żebrami można zostawić tylko wtedy, gdy opinia potwierdzi piaski przynajmniej średnio zagęszczone i zwierciadło wody ≥ ok. 2 m p.p.t. Wymaga wtedy poprawek B-04, B-09, B-11 i B-12.

## Ustalenia

| ID | Waga | Temat | Stan w modelu / koncepcji | Wymaganie (przepis, norma, §) | Zalecenie |
|---|---|---|---|---|---|
| B-01 | **A** | Brak opinii geotechnicznej i badań | Brak badań gruntu. Nośność bloków w raporcie (§4) liczona dla przykładowego piasku średniego φ' = 33° [ZAŁ]. Ustalenie nr 8 raportu ma wagę C, co jest za nisko. | PB (t.j. Dz.U. 2026 poz. 524): art. 34 ust. 3 pkt 2 lit. d — PAB zawiera „opinię geotechniczną oraz informację o sposobie posadowienia”. Art. 30 ust. 4b — do zgłoszenia z art. 29 ust. 1 pkt 1–4 dołącza się PZT i PAB. Rozp. o zakresie PB (Dz.U. 2022 poz. 1679 ze zm.) § 20 ust. 1 pkt 5. Rozp. MTBiGM 25.04.2012 (Dz.U. 2012 poz. 463): § 7 ust. 1 (opinia dla każdej kategorii), § 4 ust. 1 i § 8 (opinia wskazuje kategorię), § 4 ust. 4 (kategorię określa projektant na podstawie badań), § 6 ust. 2 (I kat.: wiercenia, sondowania, makroskopowe określenie gruntu). | Zlecić badania przed PAB: ≥ 4 otwory do 5–6 m p.p.t. (NW i SE budynku, oś C, weranda), a przy gruntach organicznych lub nasypach do ich spągu. Sondowania DPL/DPSH, pomiar zwierciadła nawierconego i ustalonego, ocena wahań i stanu maksymalnego, wysadzinowości, przydatności podłoża pod płytę oraz przepuszczalności (rozsączanie). Opinia ze wskazaniem kategorii geotechnicznej. |
| B-02 | **A** | Przesłanki warunków złożonych (woda, grunty organiczne, możliwe nasypy) | ONGEO:<br>• Mapa pierwszego poziomu wodonośnego (PIG): działka w strefie „do 1 m”, granica ze strefą 5–20 m w odległości kilkudziesięciu metrów (s. 47/44).<br>• Stagnacja wody: 894,5 m² = 75 % działki, obejmuje płaską część wschodnią z budynkiem (s. 40/37).<br>• Mapa geol.-inż. 1:300 000: „warunki złe lub bardzo złe — obszar torfów i gruntów bagiennych”, 100 % (s. 46/43).<br>• SMGP 1:50 000: „piaski, żwiry i głazy moren czołowych”, ale punkt leży na kontakcie z osadami doliny i przy symbolu wyrobiska PZ (s. 45/42).<br>• MIDAS: złoże „Mostki I” (piaski i żwiry) 45 m; torf prognostyczny 79 m (s. 50–51/47–48).<br>• Woda stojąca 0,93 ha w promieniu 200 m (s. 27/24).<br>• Mapa glebowa: 7Bw ps.pl — piaski słabogliniaste na piaskach luźnych (s. 36/33).<br>Szkic topograficzny 1:50 000 (DXF/topo png): tereny podmokłe z rowami i żwirownia w sąsiedztwie. Hipoteza [ZAŁ]: płaskie dno 81,2 ze skarpą od zachodu może być dawnym wyrobiskiem, z ryzykiem nasypów niekontrolowanych.<br>Spód żeber −1,16 = **80,39 m n.p.m.**, spód bloków 80,35; teren 81,20–81,38. | Rozp. 2012:<br>• § 4 ust. 2 pkt 2 — warunki złożone to m.in. grunty organiczne, nasypy niekontrolowane, „zwierciadło wód gruntowych w poziomie projektowanego posadawiania i powyżej”.<br>• § 4 ust. 3 pkt 2 lit. a — II kat. obejmuje fundamenty bezpośrednie w warunkach złożonych.<br>• § 7 ust. 2 — przy II kat. dokumentacja badań podłoża i projekt geotechniczny.<br>• § 7 ust. 3 — „w złożonych warunkach gruntowych drugiej kategorii” dodatkowo dokumentacja geologiczno-inżynierska wg Prawa geologicznego i górniczego (procedura do potwierdzenia z geologiem).<br>• § 4 ust. 2 pkt 3 — „obszary dolin i delt rzek” to warunki skomplikowane; do oceny w opinii.<br>PN-EN 1997-1 §6.4(1)P — przy wyborze głębokości uwzględnić poziom wody i problemy wykopu poniżej zwierciadła.<br>PB art. 34 ust. 3 pkt 3 lit. d, rozp. o zakresie PB § 23 pkt 2–3 — dokumentacje te wchodzą do projektu technicznego. | Kategorię, ±0,00 i sposób posadowienia ustalić **po** badaniach. Jeśli zwierciadło wody może sięgać ≥ 80,4 m n.p.m., rozważyć podniesienie ±0,00 o 0,2–0,4 m z nasypem niewysadzinowym wokół budynku i płytkie posadowienie ocieplonej płyty (patrz werdykt, pkt 3), aby utrzymać posadowienie nad wodą. Sprawdzić archiwalne ortofotomapy i mapy (dawne wyrobisko?) oraz SOPO PIG (osuwiska — brak tej analizy w ONGEO). |
| B-03 | **A** | Rzędna ±0,00 i rzędne terenu | Koncepcja: ±0,00 = 95,55 (scan11 s. 1, 4, 5, 6). Mapa (DXF, PL-EVRF2007-NH): teren przy budynku 81,20–81,38. Model: 81,55 (teren −0,35 ≈ jak −0,32 w koncepcji). Mapa do celów projektowych z 24.11.2026 (1:500) „sporządzona na podstawie istniejącej mapy zasadniczej”: w obrysie są tylko 2–3 pikiety z dokładnością 0,1 m (81,2 pod werandą, 81,3 4 m na zachód). NMT w ONGEO podaje 81,5 przy podnóżu skarpy (s. 28/25), co jest zgodne z interpolacją. | Rozp. o zakresie PB § 15 ust. 2 pkt 3 (charakterystyczne rzędne, w tym terenu istniejącego i projektowanego) i pkt 8 (ukształtowanie terenu ze zmianami). PB art. 34 ust. 3 pkt 1 (PZT na aktualnej mapie do celów projektowych). | Nie przenosić 95,55 (różnica 14 m to błąd szablonu z „podobnego rozwiązania”). Geodeta: niwelacja obrysu i pasa 5 m (siatka ok. 2–5 m). ±0,00 ustalić po opinii (relacja do maksymalnego zwierciadła wody). W PZT/PAB podawać rzędne bezwzględne: ±0,00, teren projektowany przy ścianach, **spód żeber w m n.p.m.** (np. ≤ 80,30). |
| B-04 | **B** | Głębokość posadowienia żeber (przemarzanie) | Strefa I, h_z = 0,80 m (PN-81/B-03020 rys. 1). Potwierdza to ONGEO s. 35/32: „strefa przemarzania gruntu I — do 0,8 m”. Teren przy licach wg interpolacji TIN (46 pikiet, transformacja z `dzialka.yaml`): S −0,17…−0,35, E −0,35, N −0,30…−0,35, W −0,17…−0,30. **D: F1 0,81–0,99; F2 0,81; F3 0,81–0,86; F4 0,86–0,99.** Stały spód −1,16 jest poprawny, bo teren od zachodu jest wyższy, a nie niższy. Zapas 1 cm na F1–F3 przy dokładności rzędnych ±0,1 m to brak zapasu. F1 leży pod zadaszoną werandą (brak okrywy śnieżnej, cień), F3 od północy. Izolacja termiczna jest nad płytą, więc żebra nie korzystają z ciepła budynku jak fundament ocieplony. F5 (wewnątrz) — bez wymagań. | PN-81/B-03020 (norma wycofana, stosowana pomocniczo; mapa stref, punkty o głębokości posadowienia — numery do potwierdzenia). PN-EN 1997-1 §6.4(1)P — głębokość poniżej strefy szkód mrozowych. Alternatywa: PN-EN ISO 13793 (projektowanie cieplne fundamentów chroniących przed wysadzinami). | Spód żeber ≥ 0,90 m poniżej terenu **projektowanego** (spód −1,25 = 80,30 m n.p.m. przy obecnym ±0,00). W PAB zastrzec zakaz obniżania terenu przy budynku. Zasypka przy żebrach z gruntu niewysadzinowego na pełną głębokość (koncepcja s. 2: „zasypka wodoprzepuszczalna”). Alternatywnie płaskie ocieplenie obwodowe (opaska przeciwmrozowa) wg PN-EN ISO 13793. W czasie budowy nie zostawiać płyty bez ogrzewania na zimę na gruncie wysadzinowym. |
| B-05 | **B** | Nośność bloków werandy 24×24 | Raport §4: V_d = 9,25 kN (SL2/SL4), R_d = 28,2 kN, η = 33 %, tylko dla φ' 33° i gruntu suchego. **Pominięto pomost** (legary na tych samych blokach): A ≈ 1,45 m², q_k = 2,5 kN/m² [ZAŁ] → V_d ≈ **14,1 kN**. η: 50 % (φ33, sucho), 73 % (φ30), 97 % (φ28 albo φ33 z wodą w poziomie terenu), **102 % przy mimośrodzie 5 cm**, 194 % (φ28 + woda). Koncepcja s. 2: blok 24 = słup 14 + legar 10 obok siebie, czyli słup mimośrodowo o ok. 5 cm, a kotwa podstawy przy krawędzi bloku. Koncepcja miała 24×24×80, B25 (≈ C20/25), spód −1,10, D = 0,78 < 0,8; model to skorygował. | PN-EN 1997-1 §6.5.2, zał. D (DA2*, γ_R;v = 1,4); §6.5.4 (mimośród, B' = B − 2e). PN-EN 1990 (6.10a/b). PN-EN 1991-1-1 (obciążenie użytkowe pomostu — wartość wg NA do potwierdzenia). | Zastąpić bloki **stopami ≥ 40×40 (lepiej 50×50) × 20–25 cm** z trzonem ≥ 30×30 (miejsce na podstawę słupa i oparcie legara) albo ławą ŻB wzdłuż osi 1. Przeliczyć po opinii z rzeczywistymi φ', γ i zwierciadłem wody. Dla 50×50 przy φ28 i wodzie η ≈ 47 %. Rozdzielić podparcie legara i słupa lub legar podwiesić na wsporniku słupa. |
| B-06 | **B** | Bloki: wysadziny styczne, przemarzanie pod zadaszeniem | D = 0,85–0,94 m przy h_z = 0,80. Weranda jest zadaszona, a grunt pod pomostem pozbawiony śniegu i zacieniony, więc przemarzanie może być głębsze niż wartość mapowa [ZAŁ]. Siła styczna mrozu na pobocznicy 0,96 × 0,8 m² przy τ = 50–100 kPa [ZAŁ, grunt wysadzinowy] daje **38–77 kN**, wobec G_k ≈ 6,4 kN na bloku. Lekki słup można więc wyciągnąć mimo spodu poniżej h_z. | PN-EN 1997-1 §6.4(1)P. Wysadzinowość do ustalenia w opinii (zawartość frakcji pyłowej, poziom wody). | Spód ≥ −1,30 (D ≥ 0,95 m). Gładka pobocznica (rura szalunkowa lub 2× folia PE i powłoka bitumiczna), zasypka wokół trzonu z pospółki lub żwiru, poszerzona stopa jako kotwa. Przy gruncie niewysadzinowym potwierdzonym w opinii — wystarczy spód −1,20. |
| B-07 | **B** | Różnica osiadań i przemieszczeń płyta ↔ podpory werandy | Dach werandy jest związany z budynkiem: murłaty B2/B3 na wieszakach przy S0-01, płatwie B7/B8 na stolcach SL10/SL12 w ścianie S0-01, końce B7/B8/B9 na wieszakach przy płatwiach B4/B5 (raport §1, §5.7). Druga strona stoi na słupach SL1–SL5 na blokach. Naciski obliczeniowe: żebra 53–74 kPa, bloki ≈ 245 kPa (z pomostem), czyli 3–4× więcej. W piasku osiadania sprężyste są małe (≈ 1–2 mm, E = 30 MPa [ZAŁ]). Przy gruncie organicznym lub nasypie bloki osiądą wielokrotnie bardziej. Do tego dochodzi możliwe wypiętrzenie mrozowe bloków (B-06). | PN-EN 1997-1 §2.4.8, §6.6, zał. H (orientacyjnie względny obrót ≤ 1/500). PN-EN 1995-1-1 — węzły podatne lub przegubowe. | Wyrównać naciski: stopy wg B-05 dają ok. 60–95 kPa. Węzły wieszaków i stolców projektować jako przegubowe, zdolne do obrotu. Graniczna różnica przemieszczeń Δs ≤ 10 mm [ZAŁ] (≈ 1/230 na 2,3 m). Rozważyć oparcie wewnętrznego rzędu legarów (FB1b–FB5b, 0,28 m od lica żebra F1, w strefie zasypki wykopu) na wsporniku lub kątowniku z płyty/żebra F1 zamiast 5 osobnych bloków. |
| B-08 | **B** | Styk słup–blok, prześwit pod pomostem (drewno przy gruncie) | `slupy` SL1–SL5: z_od = −0,20 = wierzch bloków. Teren przy blokach −0,26…−0,35, więc wierzch bloku jest **6–15 cm nad** terenem istniejącym (nie pod nim). Legary 10×10 leżą bezpośrednio na blokach (spód −0,20). Prześwit wentylacyjny pod pomostem to tylko 6–15 cm, a stopa słupa znajduje się poniżej poziomu pomostu (−0,02), w wilgotnej, słabo wentylowanej przestrzeni. Po niwelacji lub żwirowaniu pod pomostem drewno i stal znajdą się w gruncie. Przekrój KD-AR-03 rysuje pomost jako „podbudowa nawierzchni (kruszywo)” bez prześwitu — niezgodność rysunku. Raport §4 wymaga kotew stalowych (przekładka z papy nie przenosi sił poziomych). | WT 2026 § 350 ust. 2 (materiały odporne lub uodpornione na korozję biologiczną). Dobra praktyka ochrony drewna (np. DIN 68800-2: strefa rozbryzgu 30 cm) [ZAŁ]. PN-EN 1995-1-1 §2.3.1.3 (klasy użytkowania: 3). | Wierzch podpór ≥ 15 cm nad **projektowanym** terenem. Grunt pod pomostem obniżyć do ≤ −0,40 i przykryć geowłókniną + żwirem, z prześwitem ≥ 15–20 cm i wentylacją boczną. Podstawy słupów ocynkowane, z dystansem ≥ 3 cm od betonu, kotwione na ≥ 15 cm w trzonie ≥ 30×30 (odległości od krawędzi). Słup najlepiej zaczynać nad poziomem pomostu. Poprawić rysunek A-A. |
| B-09 | **B** | Izolacje przeciwwilgociowe i przeciwwodne fundamentu | Model (POD-0): wyłącznie papa SBS 4 mm na płycie, pod EPS. Brak izolacji pionowej żeber i krawędzi płyty, przekładki pod podwaliną i warstwy odcinającej kapilarnie (pod płytą „piasek 15 cm”, spód podsypki −0,51 — tylko 16 cm pod terenem). Koncepcja s. 2: „izolacja pionowa — 2× Abizol R+P lub 2× lepik na gorąco”, „zasypka wodoprzepuszczalna”, „okładzina kamienna / tynk mozaika” (cokół −0,32…−0,03, scan11 s. 5–6). | WT 2026: § 344 ust. 1 (zabezpieczenie przed infiltracją i zawilgoceniem, gdy wody gruntowe mogą przenikać), § 345 ust. 1 (element stykający się z gruntem — izolacja przeciwwilgociowa lub przeciwwodna), § 345 ust. 2 (część ściany nad terenem i tarasem). | Papę na płycie wywinąć i zgrzać z przekładką (papa/EPDM) pod podwaliną. Izolacja pionowa żeber i krawędzi płyty (masa bitumiczna grubowarstwowa lub 2× powłoka) od spodu żebra do poziomu podwaliny, za okładziną cokołu. Pod płytą warstwa odcinająca z pospółki lub żwiru 15–20 cm + folia PE ≥ 0,3 mm lub chudy beton. Humus usunąć w całości. Przy zwierciadle wody na poziomie posadowienia (opinia) zastosować izolację przeciwwodną albo podnieść budynek (B-02). |
| B-10 | **B** | Odwodnienie powierzchniowe, spadki terenu, wody opadowe | Budynek stoi w strefie stagnacji wody (ONGEO s. 40/37), u podnóża skarpy od zachodu. W DXF warstwa `OT_Skarpa`: podnóże **3,34 m** od narożnika NW, wysokość ok. 2 m (81,4 → 83,3–83,5, dalej do 85,8), nachylenie do 20° (ONGEO s. 28/25: 29 % działki 10–20°). Teren przy budynku jest płaski (81,2–81,3), spadek ok. 0,7 m ku SE (80,5–80,6 poza działką). Model: „rury spustowe Ø90 do rozsączania” bez lokalizacji i odległości. W modelu brak opaski; README (wizualizacja) wspomina „opaskę żwirową 50 cm”. | WT 2026: § 344 ust. 2 (ukształtowanie terenu ma zapewniać spływ wody od budynku), § 22 ust. 4 i § 125 ust. 1 (wody opadowe na własny teren, retencja w zieleni lub rozsączanie, bezpieczne zagospodarowanie przy opadzie ponadnormatywnym), § 24 (zakaz kierowania spływu na sąsiada). Rozp. o zakresie PB § 15 ust. 2 pkt 8 i 11. | W PZT: teren projektowany ze spadkiem od budynku ≥ 2 % na ≥ 2–3 m [ZAŁ] i opaska żwirowa 50 cm na geowłókninie. Rów lub niecka przechwytująca u podnóża skarpy, prowadząca wodę wokół budynku ku SE (w granicach działki). Rozsączanie lub retencję lokalizować ≥ 3 m od fundamentu [ZAŁ], niżej niż budynek (SE), poza drogą spływu ze skarpy, z przelewem awaryjnym. Przy zwierciadle ≤ 1 m skrzynki rozsączające mogą nie działać — preferować retencję w zieleni lub zbiornik. Przydatność do rozsączania (k, zwierciadło) ocenić w opinii. |
| B-11 | **B** | Beton, zbrojenie i otuliny żeber i płyty | Koncepcja s. 2:<br>• płyta: „gr. 20 cm, siatka Ø10 co 15 cm krzyżowo, dwurzędowo, otulina 5 cm, beton C20/C25, stal AIIIN”,<br>• żebra: „zbrojenie obwodowe płyty 4Ø12, strzemiona Ø8 co 20 cm — dla wszystkich ścian nośnych”,<br>• bloki: B25.<br>Model: C25/30 (poprawnie dla XC2). Żebro 24–25 × 100 cm (łącznie z płytą) z 2Ø12 dołem = 2,26 cm². Krawędź płyty w cokole jest narażona na rozbryzg i mróz. | PN-EN 1992-1-1:<br>• tabl. E.1N — XC2 ≥ C25/30, XC4 ≥ C30/37, a dla XF1 wg PN-EN 206 + NA (do potwierdzenia);<br>• §4.4.1.3(4) — c_nom ≥ 40 mm na przygotowanym podłożu z betonem podkładowym, ≥ 75 mm przy betonowaniu bezpośrednio na gruncie;<br>• §9.2.1.1 — A_s,min = 0,26·f_ctm/f_yk·b_t·d ≈ **3,0 cm²** na żebro.<br>WT 2026 § 188 ust. 1 — zbrojenie fundamentu wykorzystuje się jako uziom fundamentowy. | W projekcie technicznym: żebra dołem min. 3Ø12 lub 2Ø14 (≥ 3,0 cm²) i górą (siatka płyty w szerokości współpracującej). Żebra szalować albo przyjąć c_nom 75 mm (przy szerokości 25 cm zostaje tylko 10 cm na zbrojenie). Pod płytą beton podkładowy lub folia i c_nom ≥ 40–50 mm. Beton krawędzi płyty w strefie cokołu C30/37 (XC4/XF1) albo zabezpieczony okładziną i izolacją. Uziom fundamentowy (otok w żebrach) z wyprowadzeniami. |
| B-12 | **B** | Krawędź płyty: mostek cieplny, podwalina na zimnym betonie | Płyta i żebra leżą poza izolacją (EPS 9 cm nad płytą, ogrzewanie podłogowe w jastrychu). Krawędź płyty i lico żebra nie są ocieplone. Podwalina stoi na zimnej płycie, a ciepło z jastrychu ucieka krawędzią płyty („żebro chłodzące”). U podłogi wg PN-EN ISO 13370 ≈ **0,26 W/m²K** (≤ 0,30 — spełnione). | WT 2026 zał. 7:<br>• pkt 1.1 tabl. poz. 6a — U ≤ 0,30;<br>• pkt 1.4 — izolacja obwodowa podłogi na gruncie R ≥ 2,0 m²K/W (EPS 9 cm: R = 2,5 w warstwach podłogi; pod podwaliną brak);<br>• pkt 2.2.2 i § 349 — f_Rsi ≥ 0,72 w węzłach.<br>PN-EN ISO 10211 (obliczenie węzła). | Obliczyć węzeł ściana–płyta (f_Rsi, ψ). Minimum: XPS 8–10 cm na licu zewnętrznym żebra do głębokości ≥ 0,5–0,8 m (pod okładziną cokołu) oraz przekładka termiczna pod podwaliną. Docelowo rozważyć wariant płyty ocieplonej od spodu (werdykt, pkt 3). Przekazać do części „energia/fizyka budowli”. |
| B-13 | **C** | Nośność żeber i płyty, siły skupione ze ściany C | SL16–SL18 (G_k 12,2 / 7,5 / 14,8 kN; S_k 5,0 / 2,8 / 5,7 kN, raport §5.7) stoją w ścianie C **nad żebrem F5** 24×80 (łącznie z płytą 1,0 m). Żebro rozkłada je na całą długość (l_e ≈ 3,3 m). σ_d pod F5 ≈ 74 kPa, pod F1 ≈ 62 kPa, pod F4 ≈ 53 kPa. R_d pasma: 333–369 kPa (φ33, sucho) oraz 88–125 kPa (φ28 + woda w poziomie terenu), η ≤ 0,22 / ≤ 0,70. Gdyby siła SL18 działała na samą płytę: przebicie v_Ed = 0,10 MPa wobec v_Rd,c,min = 0,50 MPa; zginanie (Westergaard) m = 7,7 wobec M_Rd = 28,7 kNm/m (η 27 %). | PN-EN 1997-1 zał. D. PN-EN 1992-1-1 §6.4.4 (6.3N), §6.1. | Płyta 20 cm z siatkami Ø10/15 jest wystarczająca. Nośność żeber potwierdzić po opinii. Warunek jednorodnego podparcia płyty: usunięcie humusu, zagęszczenie I_s ≥ 0,97 (model), kontrola obciążeniem płytą VSS (E_v2, E_v2/E_v1) [ZAŁ] — inaczej płyta zarysuje się przy żebrach. |
| B-14 | **C** | Masa i ekonomika fundamentu | Beton: płyta 11,25 m³ + żebra 7,0 m³ = 18,3 m³ (≈ 456 kN). Całe obciążenie charakterystyczne ≈ 800 kN, z czego fundament to ≈ 57 %. Średni nacisk 14 kPa. | — | Optymalizacja po opinii (werdykt, pkt 3). Przy gruncie niewysadzinowym i głębokiej wodzie żebra można spłycić (PN-81/B-03020 dopuszcza płytsze posadowienie w gruntach niewysadzinowych — do potwierdzenia brzmienia) albo zastąpić płytą ocieploną z opaską przeciwmrozową. |
| B-15 | **C** | Skarpa od zachodu — stateczność, roboty | Skarpa ok. 2 m (do 20°), podnóże 3,34 m od NW; dalej teren wznosi się do 85,8. Budynek leży poniżej skarpy, więc nie dociąża jej korony. | Rozp. 2012 § 3 ust. 1 pkt 7 (ocena stateczności zboczy i skarp w ramach warunków geotechnicznych). | Krótka ocena stateczności w opinii. Nie podcinać podnóża przy wyrównywaniu terenu ani przy wykopach. Ochrona przed spływem (B-10). |
| B-16 | **C** | Wykopy pod żebra i bloki, odwodnienie budowlane | Wykopy 0,8–0,9 m (≤ 1,2 m). Przy zwierciadle ≤ 1 m w piaskach drobnych możliwe obsypywanie lub zjawiska kurzawkowe. | Rozp. 2012 § 4 ust. 3 pkt 1 lit. c (wykopy do 1,2 m — I kat.), § 3 ust. 1 pkt 2 (projekt odwodnień budowlanych). | Jeśli opinia wykaże wodę w strefie wykopu: odwodnienie (igłofiltry lub pompowanie), betonowanie bez wody, termin robót w niskich stanach wody. |
| B-17 | **C** | Styk pomostu ze ścianą S0-01 (cokół) | Pomost −0,02 przylega do ściany, której podwalina leży na −0,16. Strefa rozbryzgu i zalegania wody przy podwalinie; próg drzwi O0-02 ma tylko 2 cm. | WT 2026 § 345 ust. 2. | Szczelina ≥ 2 cm między deską a ścianą. Izolacja cokołu wywinięta ≥ 15 cm ponad pomost, obróbka progu. Detal w PAB i projekcie technicznym. |
| B-18 | **C** | Radon | W ONGEO brak danych o radonie. | WT 2026 § 341 ust. 2–3 (obszary wyznaczone na podstawie art. 23c ust. 7 Prawa atomowego). | Sprawdzić, czy gm. Lubrza jest w wykazie (do potwierdzenia). Papa SBS na płycie i szczelne przejścia instalacyjne przez płytę ograniczają ryzyko. |

## Obliczenia / sprawdzenia

Skrypty pomocnicze: `robocze/b_skrypty/teren.py`, `.../obl.py`, `.../dxf_skarpa.py`. Repozytorium tylko odczytywano.

1. **Teren wokół obrysu.** Interpolacja liniowa TIN z 46 pikiet `dzialka.yaml`, transformacja jak w `lamela` (przesunięcie [22,009; 12,546], obrót 8,266°). Wyniki odtwarzają wartości z raportu §4.
   - Teren 0,6 m od lica: S −0,17…−0,35; E −0,35; N −0,30…−0,35; W −0,17…−0,30; narożniki SW −0,11, NW −0,29, NE/SE −0,35.
   - Głębokość D przy spodzie −1,16: F1 0,81–0,99; F2 0,81; F3 0,81–0,86; F4 0,86–0,99.
   - Profil W–E w osi y = 3: x = −5 → −0,07; x = −10 → +0,39; x = −15 → +1,94 (83,49).
   - Skarpa (`OT_Skarpa`, wielobok 75 m²) jest 3,34 m od narożnika NW i 6,6 m od SW.
   - Pikiety bezpośrednio przy budynku: 81,2 (2,67; −1,66) pod werandą, 81,3 (−4,07; 3,90), 81,2 (4,86; 13,17). Dokładność ±0,1 m.
2. **Rzędne bezwzględne (±0,00 = 81,55).**
   - Wierzch płyty 81,39; spód płyty 81,19; spód podsypki 81,04.
   - **Spód żeber 80,39; spód bloków 80,35.**
   - Pierwszy poziom wodonośny ≤ 1 m p.p.t. oznacza możliwe zwierciadło 80,2–81,2, czyli w części tego zakresu powyżej spodu fundamentów.
3. **Żebra.** Obciążenia char. z §5.7 raportu; ściana SZ1 0,55 kN/m² × 2,55 m [ZAŁ]; kombinacje 6.10a/b.
   - F5: ΣG słupków 34,5 kN, ΣS 13,5 kN, ściana 8,1 kN, żebro 28,8 kN → V_d = 106,5 kN → 17,8 kN/m → **σ_d ≈ 74 kPa**.
   - F1: V_d = 139,6 kN → 15,5 kN/m → **62 kPa**. F4: 13,2 kN/m → **53 kPa**.
   - R_d pasma b = 0,25 (zał. D, DA2*, γ_R = 1,4): φ33 sucho, D = 0,81 → 333 kPa; φ28 z wodą w poziomie terenu → 88 kPa. F5 (q z płyty i 0,65 m gruntu): 369 / 125 kPa.
   - Długość charakterystyczna żebra F5 (EI zarysowane ≈ 1/3, k = 30 MN/m³ [ZAŁ]): l_e ≈ 3,3 m.
4. **Płyta pod siłą skupioną** (gdyby nie było żebra), SL18: P_d = 1,35·14,8 + 1,5·5,7 = 28,5 kN; d = 0,14 m.
   - Przebicie: u₁ = 2,32 m, v_Ed = 0,10 MPa wobec v_min = 0,035·k^1,5·f_ck^0,5 = 0,50 MPa.
   - Zginanie (Westergaard): l = 0,92 m, σ = 1,16 MPa (< f_ctm = 2,6), m = 7,7 kNm/m; M_Rd(Ø10/15) = 28,7 kNm/m → η = 27 % (krawędź ok. ×1,5–2).
5. **Bilans.** Dach ≈ 103 kN, ściany ≈ 61 kN, warstwy podłogi ≈ 60 kN, **fundament ≈ 456 kN**, obciążenie użytkowe ≈ 73 kN, śnieg ≈ 44 kN.
   - Razem ≈ 800 kN char., średnio 14 kPa. Fundament to 57 % obciążenia.
6. **Blok FB2a (SL2).**
   - Obciążenia: G_dach = 4,55 kN, S = 1,63 kN, blok 1,38 kN; pomost A = 1,45 m², G = 0,51 kN, Q = 3,63 kN [ZAŁ 0,35 i 2,5 kN/m²] → V_d = 14,1 kN (6.10b, Q wiodące). Raport bez pomostu: 9,25 kN.

   | Wariant | R_d | η |
   |---|---|---|
   | φ33, sucho, osiowo | 28,2 kN | 50 % |
   | φ33, e = 5 cm (B' = 0,14) | 13,8 kN | 102 % |
   | φ33, woda w poziomie terenu | 14,5 kN | 97 % |
   | φ30, sucho | 19,1 kN | 73 % |
   | φ28, sucho | 14,5 kN | 97 % |
   | φ28 + woda | 7,3 kN | 194 % |
   | stopa 40×40, φ28 + woda | 21,0 kN | 72 % |
   | stopa 50×50, φ28 + woda | 33,7 kN | 47 % |

   - Odrywanie przy c_p,net = −1,5 [ZAŁ, strefy lokalne zadaszeń]: 1,5·1,5·0,544·3,58 = 4,4 kN < 0,9·(4,55 + 1,38) = 5,3 kN — spełnione bez kotwienia bloku w gruncie. Kotwa słup–blok jest jednak wymagana (siły poziome, stan montażowy).
   - Wysadziny styczne: 0,96 m × 0,8 m × 50–100 kPa = 38–77 kN wobec G_k ≈ 6,4 kN.
   - Osiadania sprężyste (E = 30 MPa [ZAŁ]): blok ≈ 1,4 mm, żebro F5 ≈ 0,9 mm. W gruntach organicznych lub nasypach wartości są nieoszacowalne bez badań.
7. **Zbrojenie minimalne żebra** 24×100: A_s,min = 0,26·2,6/500·0,24·0,94 = **3,05 cm²** wobec 2Ø12 = 2,26 cm² (koncepcja). 3Ø12 = 3,39 cm².
8. **Podłoga na gruncie** (PN-EN ISO 13370): B' = 3,69 m, R_f = 2,75 m²K/W, d_t = 6,14 m → **U ≈ 0,26 W/m²K** (≤ 0,30).

## Źródła

**Przepisy**
- Ustawa Prawo budowlane, t.j. Dz.U. 2026 poz. 524 (ze zm.):
  - art. 29 ust. 1 pkt 1 i 1a,
  - art. 30 ust. 4b (zgłoszenie z dokumentami z art. 33 ust. 2 pkt 1–4, tj. PZT + PAB),
  - art. 34 ust. 3 pkt 1 (PZT), pkt 2 lit. d (PAB: opinia geotechniczna i sposób posadowienia), pkt 3 lit. d (projekt techniczny: dokumentacja geologiczno-inżynierska lub geotechniczne warunki),
  - art. 42 ust. 1 pkt 1 lit. b (projekt techniczny przed rozpoczęciem robót).
- Rozp. MTBiGM z 25.04.2012 w sprawie ustalania geotechnicznych warunków posadawiania obiektów budowlanych, Dz.U. 2012 poz. 463 (obowiązujące; tekst z api.sejm.gov.pl):
  - § 3 ust. 1 i 3 (zakres; formy: opinia, dokumentacja badań, projekt geotechniczny),
  - § 4 ust. 1–5 (kategoria ustalana w opinii; warunki proste, złożone, skomplikowane; kategorie I–III; projektant na podstawie badań),
  - § 6 ust. 2 (badania w I kat.),
  - § 7 ust. 1–3 (wymagane opracowania wg kategorii),
  - § 8 (treść opinii).
- Rozp. MR w sprawie szczegółowego zakresu i formy projektu budowlanego, t.j. Dz.U. 2022 poz. 1679, zm. Dz.U. 2023 poz. 2405, Dz.U. 2026 poz. 597:
  - § 15 ust. 2 pkt 3, 8, 11 (PZT: rzędne terenu istniejącego i projektowanego, ukształtowanie terenu, wody opadowe),
  - § 20 ust. 1 pkt 5 (PAB: opinia geotechniczna i sposób posadowienia),
  - § 23 pkt 2–3 (projekt techniczny: dokumentacja badań podłoża, projekt geotechniczny, dokumentacja geologiczno-inżynierska).
- Rozp. MFiG z 20.11.2026 w sprawie warunków technicznych, jakim powinny odpowiadać budynki i ich usytuowanie…, Dz.U. 2026 poz. 1579 (w mocy od 01.12.2026; przepisy przejściowe § 394):
  - § 22 ust. 4, § 24, § 125 ust. 1, § 188 ust. 1,
  - § 341 ust. 2–3, § 343–345, § 349, § 350 ust. 2,
  - zał. 7 pkt 1.1 (tabl. poz. 6), pkt 1.4, pkt 2.2.2.

**Normy**
- PN-81/B-03020 — strefy przemarzania, rys. 1; strefa I h_z = 0,8 m. Norma wycofana, stosowana pomocniczo; numery punktów do potwierdzenia.
- PN-EN 1997-1: §2.1 (kategorie geotechniczne), §2.4.8, §6.4(1)P, §6.5.2, §6.5.4, §6.6, zał. D, zał. H.
- PN-EN 1997-2, zał. B.3 (głębokość rozpoznania — do potwierdzenia dla tego przypadku).
- PN-EN 1992-1-1: §4.4.1.3(4), tabl. E.1N, §6.4.4, §9.2.1.1.
- PN-EN 206 + NA (XF1 — do potwierdzenia).
- PN-EN 1990 (6.10a/b), PN-EN 1991-1-1 (obciążenie pomostu — wartość wg NA do potwierdzenia), PN-EN 1991-1-4 (zadaszenia, c_p,net).
- PN-EN ISO 13370, PN-EN ISO 13793, PN-EN ISO 10211.

**Materiały Inwestora**
- `scan11.pdf`:
  - s. 1 — rzut, ±0,00 = 95,55;
  - **s. 2 — rzut fundamentów i opisy**: płyta 20 cm C20/C25 (2× siatka Ø10/15, otulina 5 cm), „zbrojenie obwodowe płyty 4Ø12, strzemiona Ø8 co 20 cm”, „izolacja pionowa 2× Abizol R+P lub 2× lepik”, „zasypka wodoprzepuszczalna”, „stopy/bloki fundamentowe 24×24×80 cm, B25/C25”, legar 10×10 „na postumentach betonowych z przekładką 2× papa… montaż ślizgowy na obejmie stalowej”;
  - **s. 4 — przekrój**: −0,32 teren, −0,16, −1,16 spód żeber, −1,10 spód bloków;
  - s. 5–6 — elewacje: cokół kamienny −0,32…−0,03.
- `ongeo.pdf` (s. PDF / druk.):
  - 27/24 — pokrycie terenu, woda stojąca;
  - 28/25 — spadki terenu i wysokości 80,8–85,5;
  - 29/26 — ekspozycja wschodnia 48 %;
  - 35/32 — strefa przemarzania I, 0,8 m;
  - 36/33 — gleby 7Bw ps.pl;
  - 37/34 — klasy RV, RVI;
  - 38–39/35–36 — brak zagrożenia powodziowego w promieniu 500 m;
  - 40/37 — stagnacja wody 75 %;
  - 45/42 — SMGP: moreny czołowe, kontakt z doliną, PZ;
  - 46/43 — warunki budowlane złe: torfy i grunty bagienne;
  - 47/44 — pierwszy poziom wodonośny ≤ 1 m;
  - 49/46 — GZWP „Dolina Kopalna Wielkopolska”, 15–90 m;
  - 50–51/47–48 — złoże „Mostki I” 45 m, torf 79 m;
  - radonu ani osuwisk (SOPO) raport nie obejmuje.
- Mapa do celów projektowych: `dxf/Mostki 412-189 dxf/Mostki 412-189.DXF` (warstwy `OT_Rzedna`, `OT_Skarpa`, `GESKKL`), klauzula (24.11.2026, 1:500, 2000/15, PL-EVRF2007-NH, „na podstawie istniejącej mapy zasadniczej”), szkic topograficzny `topo_2026-11-24_12-47-31.png`.

**Repozytorium**
- `model/krzemowa_dolina/budynek.yaml`: `fundamenty.elementy` F1–F5, FB1a–FB5b; `przegrody.POD-0`; `slupy` SL1–SL5 z_od −0,20; `tarasy.T1`; `rynny`; materiały ZB_C25, BET_C25, PIASEK, IZOL_PW, EPS100, KAMIEN.
- `model/krzemowa_dolina/dzialka.yaml`: `uklad`, `teren.punkty`.
- `projekt/krzemowa_dolina/konstrukcja/weryfikacja_spojnosci_konstrukcyjnej.md` (§1, §3 K11–K12, §4, §5.1, §5.7) i `.json` (`bloki`).
- `tools/krzemowa_dolina/weryfikacja_konstrukcji.py` (`teren()`, `kontrole_fundamentow()`, `bloki()`).
- `projekt/krzemowa_dolina/rysunki/KD-AR-03_przekroj_a_a.png`, `projekt/krzemowa_dolina/README.md`.
