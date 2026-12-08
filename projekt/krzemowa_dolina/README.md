# Dom w Krzemowej Dolinie — model 3D i rysunki z modelu

Działka nr **412/189**, obręb Mostki, gm. Lubrza (MPZP: MN1). Budynek mieszkalny jednorodzinny, parterowy, szkieletowy.

**Stan opracowania: wersja 0.2 (2026-12-07).** Model, rysunki (rewizja 2), IFC, wizualizacje i weryfikacja konstrukcyjna
są po korektach z weryfikacji z 2026-12-06. Opracowanie to model koncepcyjny i nie zastępuje projektu budowlanego ani
projektu konstrukcji.

**Audyt przed zgłoszeniem (2026-12-08):** w obecnym stanie domu **nie da się zgłosić**, choć tryb zgłoszenia jest dla
niego właściwy (zalecany art. 29 ust. 1 pkt 1 PB). Blokady: brak projektu budowlanego, brak opinii geotechnicznej,
intensywność zabudowy 0,047 < 0,05 (MPZP § 10 pkt 3), U ściany i dachu powyżej WT, EP z kozą i elektryczną c.w.u.
powyżej 70. Szczegóły, warianty geometrii i plan działań — sekcja „Audyt przed zgłoszeniem” i folder `audyt/`.

## Źródła (folder Google Drive „Krzemowa dolina”)
* `Adobe Scan 11 lis 2026.pdf` — rysunki podobnego rozwiązania (wskazane przez Inwestora jako wzór konstrukcji i wnętrza):
  rzut parteru, fundamenty, więźba, przekrój, elewacje S/W/E, instalacje. Ten sam plik pod linkiem Adobe z 06.12.2026.
* `20261113_180156.jpg` — szkic perspektywiczny; `IMG-20261113-WA0032(1).jpg` — zdjęcie referencyjne (dom z werandą).
* `Adobe Scan 13 lis 2026.pdf` — wypis i wyrys z MPZP; `Mostki 412-189 dxf.rar` — mapa do celów projektowych (DXF):
  obrys działki, rzędne terenu, kabel elektroenergetyczny nN i złącze w narożniku SE (linii SN na mapie nie ma).

## Model (jedno źródło prawdy)
* `tools/krzemowa_dolina/buduj_model.py` — model parametryczny (wszystkie wymiary w nagłówku skryptu) →
  `model/krzemowa_dolina/{budynek,dzialka,arkusze,wyposazenie}.yaml` (schemat: `docs/SCHEMAT_MODELU.md`, dach: §11).

| parametr | wartość |
|---|---|
| wymiary po licach | 9,00 × 6,25 m, weranda 6,22 × 2,24 m (13,93 m²) |
| ściany zewn. | szkielet: słupki 14×14 C24 + wełna 14, DWD 16, deska elewacyjna; wewn. boazeria — gr. 22 cm |
| ściana C (oś C) | nośna, szkielet 14×14 obustronnie deskowany — gr. 16,4 cm (podpiera płatwie) |
| dach | dwuspadowy 16°, dachówka karpiówka w koronkę (0,95 kN/m²); okap +2,51, kalenica +3,54; nad werandą dach poprzeczny z koszami (17,6°) |
| więźba | płatwiowo-kleszczowa: płatew kalenicowa 12×20 C24, płatwie pośrednie 20×20 GL24h (±1,19 m od kalenicy), krokwie 8×20 C24 co 0,89 m; słupki 14×14 w szczytach A, D i w ścianie C, nad oknami szczytów stolce na nadprożach |
| weranda | słupy 14×14 na blokach; belka czołowa i murłaty 14×20 (spód +2,06); płatwie werandy 12×20 na stolcach |
| sufit | skosy od ścian do płatwi pośrednich, między płatwiami płaski +2,70 |
| posadowienie | płyta fundamentowa ŻB 20 cm, żebra 25 cm (obwód) i 24 cm (oś C) do −1,16; weranda na blokach 24×24×100, spód −1,20 |
| ±0,00 | 81,55 m n.p.m. (teren przy budynku 81,20–81,30 wg mapy DXF) |
| pomieszczenia | pokój dzienny z holem 22,34 · kuchnia 4,98 · łazienka 3,91 · pokój 1 8,55 · pokój 2 8,58 m² (PU 48,36 m²) |
| zabudowa / kubatura | 56,25 m² / 177,7 m³; wysokość wg § 6 WT 3,89 m |

### Zmiany w wersji 0.2 (po weryfikacji konstrukcyjnej)
1. **Więźba jak w koncepcji:** zamiast krokwi z jętkami jest ustrój płatwiowo-kleszczowy z płatwią kalenicową i dwiema
   płatwiami pośrednimi.
2. **Płatwie pośrednie z drewna klejonego GL24h 20×20.** Płatew 12×20 C24 z koncepcji nie przenosi przęsła A–C (5,59 m).
   Słupek w osi B stałby w pokoju dziennym (i w holu), więc go nie ma. Płatew GL24h mieści się nad sufitem +2,70.
3. **Ściana C jest nośna** (16,4 cm zamiast 6 cm). Ma słupki pod płatwiami, zgodnie z żebrem 24 cm w fundamentach
   koncepcji. Powierzchnie pomieszczeń przeliczono.
4. **Weranda:** płatwie werandy (osie B i C) i płatew kalenicowa werandy stoją na stolcach. Belkę czołową i murłaty
   obniżono do +2,06, żeby nie kolidowały z krokwiami 8×20. Murłaty i płatwie werandy sięgają pod okap szczytu.
5. **Ściana S0-01 pod dachem poprzecznym** jest szczytem do spodu połaci werandy. Wcześniej trójkąt nad koroną był
   otwarty między wnętrzem a werandą.
6. **Bloki werandy** 24×24×100 ze spodem −1,20, poniżej strefy przemarzania (h_z = 0,8 m). Pomost ma 18 cm.
7. **Pokrycie:** karpiówka w koronkę ok. 0,95 kN/m². Krokwie 8×20 w warstwach dachu.

## Wyniki
* `rysunki/` — 9 arkuszy (DXF + PDF + PNG, rewizja 2) i `tom_widoki.pdf` ze spisem rysunków:
  * KD-AR-01…08: rzut parteru, rzut dachu, przekroje A-A i B-B, 4 elewacje (1:50);
  * KD-AR-09: wizualizacje — 3 widoki fotorealistyczne i aksonometria rozwarstwiona.

  Na elewacjach jest rozrysowany podział deski elewacyjnej (szalówka pozioma, krycie 13 cm), także w szczycie
  werandy. Na rzucie są deski pomostu werandy i stopnia (12 cm + szczelina 6 mm, równolegle do elewacji), a czoło
  pomostu jest opisane jako deska czołowa. Belki i płatwie nad cięciem mają opis „belka … nad”.
* `model_3D/krzemowa_dolina.glb` (podgląd 3D), `obj/`, `krzemowa_dolina.ifc` (IFC4 do ArchiCAD/Revit/BlenderBIM,
  georeferencja PL-2000/5), `rendery/` (szybkie rendery robocze).
* `wizualizacja/` — wizualizacje fotorealistyczne (poniżej).
* `konstrukcja/weryfikacja_spojnosci_konstrukcyjnej.{md,pdf,json}` — weryfikacja spójności konstrukcyjnej (poniżej).

## Weryfikacja spójności konstrukcyjnej (`konstrukcja/`)
Skrypt `tools/krzemowa_dolina/weryfikacja_konstrukcji.py` sprawdza model i koncepcję na trzech poziomach:
1. **Spójność geometryczną modelu:** oparcia słupów, belek i ścian, korony ścian pod krokwiami, żebra płyty pod ścianami
   nośnymi, punkty podparcia płatwi nad otworami, głębokość posadowienia w strefie przemarzania I (h_z = 0,8 m).
2. **Zgodność modelu z koncepcją:** ustrój dachu odczytany z więźby i przekroju, przekroje, rzędne, podparcia.
3. **Orientacyjną nośność** ustroju odczytanego z modelu (przekroje, klasy drewna i podpory z `budynek.yaml`) wg
   PN-EN 1995-1-1: belki ciągłe MES, łańcuch reakcji krokwie → płatwie → słupki → nadproża / fundamenty,
   warianty płatwi pośrednich.

Wynik dla wersji 0.2:
* **Kontrole geometrii:** 102 OK, 4 uwagi, 0 błędów. **Pozycje statyczne:** 38, wszystkie spełnione.
* **Ustalenia:** 0 krytycznych (A), 4 istotne (B), 4 drobne (C).
* **Wykorzystanie:** płatwie pośrednie GL24h 20×20 η = 76% (S) i 90% (N), w obu decyduje ugięcie. Płatew kalenicowa
  12×20 C24 η = 77%. Krokwie 11–13%, słupki ≤ 34%, nadproża pod stolcami ≤ 32%.
* **Bloki werandy:** posadowione na głębokości 0,85–0,94 m, czyli poniżej strefy przemarzania.

Do rozstrzygnięcia w projekcie konstrukcji (ustalenia B i C raportu):
* **Węzły:**
  * wieszaki płatwi werandy przy płatwiach głównych;
  * stolce na nadprożach (podwójne słupki przy ościeżach);
  * kotwy słupów werandy i podwalin.
* **Krokwie koszowe:** wymiarowanie (przyjęto 2×8×20, η = 7%).
* **Tarcze ścian:** nośność tarczowa poszycia DWD 16 mm wg ETA albo dodatkowe poszycie OSB lub zastrzały.
* **Ścianki S0-07 i S0-08 pod płatwią N:** szczelina ≥ 25 mm i mocowanie przesuwne, bo ugięcie płatwi wynosi do 24 mm.
* **Murłaty werandy przy ścianie S0-01:** wieszaki stalowe.
* **Opinia geotechniczna:** nośność bloków policzono dla przykładowego gruntu.

Ogólny silnik `lamela.obliczenia.konstrukcja` dotyczy budynków murowano-żelbetowych i do tego domu się nie stosuje
(uzasadnienie w §6 raportu). Raport nie zastępuje projektu konstrukcji.

## Audyt przed zgłoszeniem (`audyt/`)
Cztery niezależne części i raport zbiorczy z werdyktem:
* `audyt_zgloszenie.md` / `.pdf` — raport zbiorczy: werdykt, porównanie ścieżek (art. 29 ust. 1 pkt 1 i 1a), warianty
  geometrii G1–G4 (intensywność ≥ 0,05 i limit 70 m²), ustalenia według wag, rozstrzygnięcie rozbieżności, plan działań.
* `czesci/A_konstrukcja.md` (układ konstrukcyjny), `B_posadowienie.md` (geotechnika, fundamenty), `C_izolacje.md`
  (U, ciągłość izolacji, EP, wentylacja), `D_zgloszenie.md` (procedura, MPZP, odległości, dokumenty);
  razem w `audyt_czesci_A-D.pdf`.

Najważniejsze wnioski:
* **Intensywność zabudowy.** Dom ma 56,25 m² powierzchni kondygnacji przy wymaganych ≥ 60,0 m². Weranda się nie liczy.
  Zalecany wariant G1: płyta WF 160 mm od zewnątrz zamiast DWD daje obrys 9,29 × 6,54 = 60,7 m² i U ściany ≈ 0,15.
* **Limit 70 m².** Dom z werandą ma 70,18 m² powierzchni zabudowy, więc wariant pkt 1a wymaga płytszej werandy
  (≤ 2,05 m) i budynku gospodarczego (G4).
* **Nowe WT.** Od 1.12.2026 obowiązują nowe WT (Dz.U. 2026 poz. 1579). Dawne można stosować przez oświadczenie inwestora
  z art. 102a PB. Wymagania U i EP są w obu aktach takie same.
* **Linia SN.** Na mapie DXF jest tylko kabel nN (warstwa GULEPR, opis „eN”). Opis „linia SN 15 kV” poprawiono.

## Wizualizacja fotorealistyczna (`wizualizacja/`)
Blender 5 (moduł `bpy`, `pip install bpy`), Cycles CPU, niebo fizyczne ze Słońcem w położeniu astronomicznym dla daty i
godziny widoku (z uwzględnieniem obrotu budynku na działce), teren z mapy DXF.
* `wiz_01_ogrod_SW_wieczor.jpg` — od ogrodu (SW), wrzesień, ok. 16:45, światła we wnętrzu;
* `wiz_02_weranda.jpg` — weranda od południa, sierpień, 10:00;
* `wiz_03_dron_SE.jpg` — z lotu ptaka od SE, czerwiec, 11:30.

Skrypt: `tools/krzemowa_dolina/wizualizacja.py` (tekstury proceduralne: `tekstury.py`). Elementy dodane tylko w
wizualizacji (nie ma ich w modelu rysunkowym): zastrzały słup–belka przy wolnostojących słupach werandy (wg szkicu), rynny i rury spustowe, meble
(wg `wyposazenie.yaml`) i fotele na werandzie, opaska żwirowa 50 cm, ścieżka z płyt, trawa i las sosnowy w tle
(aranżacja poglądowa — otoczenie działki wg mapy topograficznej: łąki i lasy).

```bash
python3 tools/krzemowa_dolina/wizualizacja.py --out projekt/krzemowa_dolina/wizualizacja --podglad      # podgląd ~2 min
python3 tools/krzemowa_dolina/wizualizacja.py --out projekt/krzemowa_dolina/wizualizacja --size 2400x1500 --samples 128
# tylko postprodukcja z zapisanych EXR (bez renderu, kilka sekund): jaśniej/ciemniej, siła i zasięg bloomu, kontrast
python3 tools/krzemowa_dolina/wizualizacja.py --out projekt/krzemowa_dolina/wizualizacja --tylko-post --cel 0.22 --bloom 0.6
```
Postprodukcja: ekspozycja automatyczna (średnia logarytmiczna luminancji), bloom (kompozytor Blendera, Glare/Bloom),
tone mapping AgX „High Contrast”. Pliki EXR (render liniowy) zostają lokalnie, w repozytorium tylko JPG.

## Odtworzenie
Arkusz KD-AR-09 wstawia gotowe obrazy, więc rysunki generuje się po modelu 3D (aksonometria) i wizualizacjach.
```bash
python3 tools/krzemowa_dolina/buduj_model.py
PYTHONPATH=src python3 -m lamela.pipeline --budynek model/krzemowa_dolina/budynek.yaml --dzialka model/krzemowa_dolina/dzialka.yaml \
    --out projekt/krzemowa_dolina/model_3D --nazwa krzemowa_dolina --views abcde --size 1800x1125
python3 tools/krzemowa_dolina/wizualizacja.py --out projekt/krzemowa_dolina/wizualizacja --size 2400x1500 --samples 128  # ~1,5 h
PYTHONPATH=src python3 tools/generuj_widoki.py --budynek model/krzemowa_dolina/budynek.yaml --out projekt/krzemowa_dolina/rysunki
PYTHONPATH=src python3 tools/eksport_ifc.py --budynek model/krzemowa_dolina/budynek.yaml --dzialka model/krzemowa_dolina/dzialka.yaml \
    --out projekt/krzemowa_dolina/model_3D/krzemowa_dolina.ifc --geo0 5526665.31 5791308.94
PYTHONPATH=src python3 tools/krzemowa_dolina/weryfikacja_konstrukcji.py --pdf      # weryfikacja konstrukcyjna (~10 s)
```

## Założenia i sprawy do potwierdzenia
1. **Rzędna ±0,00** — koncepcja podaje 95,55 m n.p.m., a mapa DXF pokazuje teren 81–86 m n.p.m.; przyjęto 81,55.
2. **Dach werandy** — szkic: 16° i szerokość 6,50 m, a więźba pokazuje kosze dochodzące do kalenicy głównej. Przyjęto
   wspólną wysokość kalenic, więc połacie werandy mają 17,6°.
3. **Położenie domu na działce** — wstępne: wschodnia, płaska część (teren ~81,2), równolegle do granicy płd., ≥ 4 m od granic
   (pas 15 m z MPZP § 17 nie dotyczy — na mapie jest tylko kabel nN, linii SN brak). Plik „mój plan działki” (link Adobe) nie był dostępny.
4. Ściana zewnętrzna jak w rysunkach wzorcowych (wełna 14 cm) nie spełni WT (U ≤ 0,20; to samo w WT z 2002 r. i w nowych
   WT 2026), dach DSP1 też nie (U ≤ 0,15) — warianty docieplenia w audycie (C-01, C-02, §3).
5. Nie modelowano: pojedynczych krokwi, krokwi koszowych, kleszczy, łat i kontrłat (to warstwy zastępcze połaci), a także
   zastrzałów, instalacji i rynien.
6. **Słupek w osi B** — odrzucony na rzecz płatwi GL24h (decyzja z §5.4 raportu). Gdyby wrócić do płatwi 12×20 C24,
   słupek musiałby stanąć w pokoju dziennym i w holu przy łazience.
