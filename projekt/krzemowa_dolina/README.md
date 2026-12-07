# Dom w Krzemowej Dolinie — model 3D i rysunki z modelu

Działka nr **412/189**, obręb Mostki, gm. Lubrza (MPZP: MN1). Budynek mieszkalny jednorodzinny, parterowy, szkieletowy.

## Źródła (folder Google Drive „Krzemowa dolina”)
* `Adobe Scan 11 lis 2026.pdf` — rysunki podobnego rozwiązania (wskazane przez Inwestora jako wzór konstrukcji i wnętrza):
  rzut parteru, fundamenty, więźba, przekrój, elewacje S/W/E, instalacje. Ten sam plik pod linkiem Adobe z 06.12.2026.
* `20261113_180156.jpg` — szkic perspektywiczny; `IMG-20261113-WA0032(1).jpg` — zdjęcie referencyjne (dom z werandą).
* `Adobe Scan 13 lis 2026.pdf` — wypis i wyrys z MPZP; `Mostki 412-189 dxf.rar` — mapa do celów projektowych (DXF):
  obrys działki, rzędne terenu, napowietrzna linia SN 15 kV.

## Model (jedno źródło prawdy)
* `tools/krzemowa_dolina/buduj_model.py` — model parametryczny (wszystkie wymiary w nagłówku skryptu) →
  `model/krzemowa_dolina/{budynek,dzialka,arkusze,wyposazenie}.yaml` (schemat: `docs/SCHEMAT_MODELU.md`, dach: §11).

| parametr | wartość |
|---|---|
| wymiary po licach | 9,00 × 6,25 m, weranda 6,22 × 2,24 m (13,93 m²) |
| ściany | szkielet: słupki 14×14 C24 + wełna 14, DWD 16, deska elewacyjna; wewn. boazeria — gr. 22 cm |
| dach | dwuspadowy 16°, dachówka ceramiczna; okap +2,51, kalenica +3,54; nad werandą dach poprzeczny z koszami (17,6°) |
| sufit | skosy do +2,70, płaski na jętkach +2,70 |
| posadowienie | płyta fundamentowa ŻB 20 cm, żebra obwodowe 25 cm do −1,16; weranda na blokach betonowych 24×24×80 |
| ±0,00 | 81,55 m n.p.m. (teren przy budynku 81,20–81,30 wg mapy DXF) |
| pomieszczenia | pokój dzienny z holem 22,55 · kuchnia 4,98 · łazienka 4,00 · pokój 1 8,70 · pokój 2 8,73 m² (PU 48,96 m²) |
| zabudowa / kubatura | 56,25 m² / 189,6 m³; wysokość wg § 6 WT 3,89 m |

## Wyniki
* `rysunki/` — 8 arkuszy (DXF + PDF + PNG) i `tom_widoki.pdf`: rzut parteru, rzut dachu, przekroje A-A i B-B, 4 elewacje (1:50).
* `model_3D/krzemowa_dolina.glb` (podgląd 3D), `obj/`, `krzemowa_dolina.ifc` (IFC4 do ArchiCAD/Revit/BlenderBIM,
  georeferencja PL-2000/5), `rendery/` (szybkie rendery robocze).
* `wizualizacja/` — wizualizacje fotorealistyczne (poniżej).
* `konstrukcja/weryfikacja_spojnosci_konstrukcyjnej.{md,pdf,json}` — weryfikacja spójności konstrukcyjnej (poniżej).

## Weryfikacja spójności konstrukcyjnej (`konstrukcja/`)
Skrypt `tools/krzemowa_dolina/weryfikacja_konstrukcji.py` sprawdza model i koncepcję na trzech poziomach:
1. **Spójność geometryczną modelu:** oparcia słupów, belek i ścian, korony ścian pod krokwiami, żebra płyty pod ścianami
   nośnymi, punkty podparcia płatwi nad otworami, głębokość posadowienia w strefie przemarzania I (h_z = 0,8 m).
2. **Zgodność modelu z koncepcją:** ustrój dachu odczytany z więźby i przekroju, przekroje, rzędne, podparcia.
3. **Orientacyjną nośność** ustroju z koncepcji wg PN-EN 1995-1-1: belki ciągłe MES, łańcuch reakcji krokwie → płatwie →
   słupki → fundamenty, warianty naprawcze płatwi.

Najważniejsze ustalenia:
* **Ustrój dachu:** model ma krokwie z jętkami, a koncepcja przewiduje płatwie 12×20 na słupkach.
* **Płatew pośrednia S 12×20:** nie spełnia warunku ugięcia w przęśle 5,59 m. Rozwiązaniem jest słupek w osi B albo
  płatew GL24h 14×28.
* **Bloki werandy:** są powyżej strefy przemarzania.
* **Ściana C:** ma 6 cm, a powinna przenieść słupki 14×14.

Ogólny silnik `lamela.obliczenia.konstrukcja` dotyczy budynków murowano-żelbetowych i do tego domu się nie stosuje
(uzasadnienie w §6 raportu). Raport nie zastępuje projektu konstrukcji.

## Wizualizacja fotorealistyczna (`wizualizacja/`)
Blender 5 (moduł `bpy`, `pip install bpy`), Cycles CPU, niebo fizyczne ze Słońcem w położeniu astronomicznym dla daty i
godziny widoku (z uwzględnieniem obrotu budynku na działce), teren z mapy DXF.
* `wiz_01_ogrod_SW_wieczor.jpg` — od ogrodu (SW), wrzesień, ok. 16:45, światła we wnętrzu;
* `wiz_02_weranda.jpg` — weranda od południa, sierpień, 10:00;
* `wiz_03_dron_SE.jpg` — z lotu ptaka od SE, czerwiec, 11:30.

Skrypt: `tools/krzemowa_dolina/wizualizacja.py` (tekstury proceduralne: `tekstury.py`). Elementy dodane tylko w
wizualizacji (nie ma ich w modelu rysunkowym): zastrzały słup–belka werandy (wg szkicu), rynny i rury spustowe, meble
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
```bash
python3 tools/krzemowa_dolina/buduj_model.py
PYTHONPATH=src python3 tools/generuj_widoki.py --budynek model/krzemowa_dolina/budynek.yaml --out projekt/krzemowa_dolina/rysunki
PYTHONPATH=src python3 -m lamela.pipeline --budynek model/krzemowa_dolina/budynek.yaml --dzialka model/krzemowa_dolina/dzialka.yaml \
    --out projekt/krzemowa_dolina/model_3D --nazwa krzemowa_dolina
PYTHONPATH=src python3 tools/eksport_ifc.py --budynek model/krzemowa_dolina/budynek.yaml --dzialka model/krzemowa_dolina/dzialka.yaml \
    --out projekt/krzemowa_dolina/model_3D/krzemowa_dolina.ifc --geo0 5526665.31 5791308.94
PYTHONPATH=src python3 tools/krzemowa_dolina/weryfikacja_konstrukcji.py --pdf      # weryfikacja konstrukcyjna (~10 s)
```

## Założenia i sprawy do potwierdzenia
1. **Rzędna ±0,00** — koncepcja podaje 95,55 m n.p.m., a mapa DXF pokazuje teren 81–86 m n.p.m.; przyjęto 81,55.
2. **Dach werandy** — szkic: 16° i szerokość 6,50 m, a więźba pokazuje kosze dochodzące do kalenicy głównej. Przyjęto
   wspólną wysokość kalenic, więc połacie werandy mają 17,6°.
3. **Położenie domu na działce** — wstępne: wschodnia, płaska część (teren ~81,2), równolegle do granicy płd., poza pasem
   15 m linii SN 15 kV (MPZP § 17) i ≥ 4 m od granic. Plik „mój plan działki” (link Adobe) nie był dostępny.
4. Ściana zewnętrzna jak w rysunkach wzorcowych (wełna 14 cm) nie spełni WT 2021 (U ≤ 0,20) — do docieplenia w projekcie.
5. Nie modelowano: zastrzałów, łat, pojedynczych krokwi (warstwy zastępcze), instalacji, rynien.
