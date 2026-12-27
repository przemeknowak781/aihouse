#!/usr/bin/env python3
"""Model parametryczny „Dom w Krzemowej Dolinie” (dz. 412/189, obr. Mostki, gm. Lubrza) → model/krzemowa_dolina/*.yaml.

Źródło: koncepcja z folderu „Krzemowa dolina” (Google Drive): skan „Adobe Scan 11 lis 2026.pdf” (rzut parteru, fundamenty,
więźba, przekrój, elewacje S/W/E), szkic perspektywiczny, zdjęcie referencyjne, mapa do celów projektowych (DXF), wypis MPZP;
od wersji 0.6 — uwagi Inwestora z 20.12.2026 naniesione na rysunki v0.5 (odczyt: projekt/krzemowa_dolina/audyt/uwagi_2012.md).
Parterowy dom w konstrukcji szkieletowej, dach dwuspadowy 40° z blachy na rąbek stojący (więźba płatwiowo-kleszczowa: płatwie na słupkach
w szczytach i w nośnej ścianie C). Od południa taras zadaszony na całą szerokość elewacji, głębokość 4,0 m — obiekt odrębny
od budynku (art. 29 ust. 1 pkt 22 lit. b PB: taras > 35 m², dach ≤ 50 m² — zgłoszenie), na własnych słupach 14×14
z zastrzałami i stopach, z dachem jednospadowym 6° wsuniętym pod okap domu, bez połączeń z domem.

Historia: 0.3 — korekty po audycie przed zgłoszeniem (ściana z WF 160, OSB/3 od wewnątrz, WF 80 nadkrokwiowo, płyta ocieplona,
±0,00 = 81,80). 0.4 — taras zadaszony na całą szerokość zamiast werandy z koszami. 0.5 — korekty po audycie WT 2026.
0.6 — uwagi Inwestora: dom dłuższy o 1,0 m (pokoje), dach 30° i wyższe ściany, taras 4,0 m, okna i drzwi wg szkicu (pokój 2:
okno S i dwa okna połaciowe zamiast okna E), koza z kominem w środku domu, nowe położenie na działce (równolegle do granicy N).
0.7 — uwagi z pełnego pliku PDF Inwestora (adnotacje 19–20.12): dach 40° i blacha antracytowa na rąbek na obu dachach, wyższe
ściany pod dach tarasu 6°, stolarka PVC, okno kuchni stałe wys. 60 cm między blatem a szafkami wiszącymi.

Układ pomocniczy (u, v) = linia odniesienia: zewnętrzne lico konstrukcji v0.2 (0,129 m przed osią ściany); Lico
elewacji (v0.3) leży DW = 0,144 m przed linią odniesienia: u ∈ [−0,144; 10,144].
Układ modelu (SCHEMAT §1): początek = oś A (ściana zach.) × oś 2 (ściana płd.) — osie w środku warstwy konstrukcyjnej.
Oś 1 = rząd przednich słupów tarasu (y < 0, numeracja osi jak w koncepcji).

    python3 tools/krzemowa_dolina/buduj_model.py          # zapisuje budynek.yaml, dzialka.yaml, arkusze.yaml, wyposazenie.yaml
"""
from __future__ import annotations

import math
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "model" / "krzemowa_dolina"

# ------------------------------------------------------------------------------------------------ parametry (koncepcja)
DATA = "2026-12-27"            # data wydania v0.7
LX, LY = 10.00, 6.25           # linia odniesienia (lica konstrukcji v0.2; v0.6: + 1,0 m długości na pokoje) [m]
OS = 0.129                     # linia odniesienia → oś warstwy konstrukcyjnej (szkielet 14 cm)
DW = 0.144                     # v0.3 (G1): WF 160 zamiast DWD 16 — lico elewacji 0,144 m przed linią odniesienia
LXE, LYE = LX + 2 * DW, LY + 2 * DW     # obrys po licach elewacji 10,288 × 6,538 m (67,26 m² ≤ 70)
T_IN = round(OS + 0.070 + 0.015 + 0.025 + 0.020, 3)   # linia odniesienia → lico wewn. (OSB 15, ruszt 25, boazeria 20)
T_SD = 0.06                    # ścianka działowa
KAT = 40.0                     # nachylenie połaci [°] (Inwestor: „40 stopni”; MPZP § 10 pkt 9: do 45°)
OKAP = 0.46                    # wysięg okapów i szczytów od lica elewacji (więźba: 4 + 46 cm)
OKE = OKAP + DW                # wysięg od linii odniesienia (krokwie i płatwie wydłużone o 0,144)
Z_KR0 = 3.520                  # spód krokwi w linii odniesienia — ściany na tyle wysokie, by dach tarasu wszedł pod okap domu
# taras zadaszony — obiekt odrębny od budynku (art. 29 ust. 1 pkt 22 lit. b PB: zgłoszenie): pomost i zadaszenie na
# własnych słupach i stopach, bez połączenia z budynkiem; dach jednospadowy wsunięty pod okap domu
TAR_U0, TAR_U1 = -DW, LX + DW  # pomost na szerokość elewacji płd. (10,288)
TAR_V = -DW - 4.00             # przód pomostu (4,00 od lica elewacji — wymiar Inwestora)
TAR_SL_V = TAR_V + 0.07        # oś słupów przednich (lico słupa 14×14 = krawędź pomostu)
TAR_SLT_V = -DW - 0.17         # oś słupów tylnych — przy ścianie, 10 cm przerwy od deskowania
TAR_SL_U = (-DW + 0.07, 2.75, 6.20, LX + DW - 0.07)   # między otworami elewacji S (okno, drzwi 2-skrzydłowe, okno)
TAR_KAT = 6.0                  # spadek dachu tarasu [°] (szkice Inwestora: 5,5–6,1°; każdy stopień więcej = ściany domu wyższe o ok. 7 cm)
TAR_DACH_V0 = -DW - 0.03       # tylna krawędź dachu tarasu: 3 cm od lica elewacji (szczelina pod obróbką okapu)
TAR_DACH_V1 = TAR_DACH_V0 - 4.29   # przednia krawędź (okap); dach 11,21 × 4,29 m (połać 48,3 m² ≤ 50)
TAR_Z_B1 = 2.15                # spód belki czołowej 14×20 (prześwit nad pomostem 2,17)
U_B, U_C = 3.28, 5.72          # osie ścianek działowych B (kuchnia | łazienka), C (hol | pokoje)
V_POK, V_LAZ = 3.13, 4.32      # ścianka pokój 1 | pokój 2, ścianka łazienki
H_KR = 0.20                    # krokwie 8×20 C24 (więźba koncepcji)
D_PL = 1.19                    # płatwie pośrednie ±1,19 m od kalenicy (więźba: 191 / 119 / 119 / 191)
B_PP, H_PP = 0.20, 0.24        # płatwie pośrednie GL28h 20×24 (K-C1: ugięcie B6 niosącej sufit)
T_CW, T_CE = 0.097, 0.082      # ściana nośna C od osi: zach. boazeria 12 + OSB 15 + ½ słupka | wsch. ½ słupka + boazeria 12
Z_SUF_LAZ = 2.70               # sufit łazienki (strop drewniany) — nad nim półka techniczna (rekuperator, kanały)
PV_N = 8                       # moduły PV 430 Wp na połaci S (EP 63 zamiast 69 przy 6 modułach)
ZERO_ABS = 81.80               # ±0,00 [m n.p.m.] — v0.3: +0,25 (płyta ocieplona na nasypie; teren projektowany −0,45 = 81,35)
Z_TER = -0.45                  # teren projektowany przy ścianach (opaska żwirowa, spadek od budynku)
# otwory elewacji (u lub v krawędzi w linii odniesienia — wg szkiców Inwestora)
OK_S1, DZ_S, OK_S2 = (0.95, 1.30), (3.26, 2.00), (7.12, 1.30)      # S: okno pokoju dziennego | drzwi 2-skrz. | okno pokoju 2
OK_N1, OK_N2 = (0.45, 2.10), (4.38, 0.65)                          # N: okno kuchni stałe nad blatem | okno łazienki
OK_N1_Z = (0.92, 0.60)         # parapet nad blatem (blat +0,90) i wysokość okna kuchni 60 cm; szafki wiszące od +1,52
DZ_W, OK_W = (1.15, 1.10), (4.10, 1.30)                            # W: drzwi na zewnątrz | okno kuchni
OK_E = (3.78, 1.60)                                                # E: okno pokoju 1
OKP = dict(szer=0.78, dl=1.40, v=1.06, u=(7.326, 8.216))           # okna połaciowe pokoju 2 (sąsiednie pola krokwi co 0,89)
T1 = math.tan(math.radians(KAT))


def M(u, v):
    """(u, v) lica → układ modelu (oś A × oś 2)."""
    return [round(u - OS, 4), round(v - OS, 4)]


def R(pts):
    return [M(u, v) for u, v in pts]


# ------------------------------------------------------------------------------------------------ materiały i przegrody
MAT = {
    "DESKA_WEW": {"nazwa": "Boazeria świerkowa lakierowana (okładzina ścian i sufitów)", "lambda": 0.13, "rho": 450,
                  "cp": 1600, "mu": 50, "kreskowanie": "DREWNO_WZDL", "kolor": "#e2c79a"},
    "RUSZT_SC": {"nazwa": "Ruszt instalacyjny 25 mm (łaty 25×50 co 0,6 m) — pustka niewentylowana na instalacje",
                 "lambda": 0.18, "rho": 40, "cp": 1600, "mu": 1, "kreskowanie": "POSPOLKA", "kolor": "#cfa979"},
    "OSB15": {"nazwa": "OSB/3 15 mm, styki na pióro-wpust klejone taśmą — poszycie usztywniające (tarcze ścian), "
                       "warstwa szczelna powietrznie i paroizolacyjna (sd ≈ 3 m)",
              "lambda": 0.13, "rho": 600, "cp": 1700, "mu": 200, "kreskowanie": "PLYTA_DREWNOPOCHODNA", "kolor": "#c9a66b"},
    "PAROIZ": {"nazwa": "Folia paroizolacyjna PE 0,2 mm (sd ≥ 50 m), sklejana na zakładach i z OSB ścian", "lambda": 0.33,
               "rho": 950, "cp": 1800, "sd": 50.0, "mu": 250000, "kreskowanie": "PAROIZOLACJA", "kolor": "#2e7d32",
               "funkcja": "paroizolacja"},
    "SZKIELET14": {"nazwa": "Szkielet ścian — słupki 6×14 C24 co ≤ 0,625 m (w szczytach słupki dłuższe niż 5,0 m podwójne "
                            "2×6×14; słupy 14×14 pod płatwiami), podwalina i oczep, "
                            "wełna mineralna 14 cm λ 0,035",
                   "lambda": 0.056, "rho": 130, "cp": 1150, "mu": 2, "kreskowanie": "IZOL_MIEKKA", "kolor": "#d9b77e",
                   "ciezar": 1.5, "frakcje": {"drewno_C24": 0.22, "welna_035": 0.78}},
    "WELNA_035": {"nazwa": "Wełna mineralna λ 0,035 (frakcja warstw niejednorodnych)", "lambda": 0.035, "rho": 35,
                  "cp": 1030, "mu": 1, "kreskowanie": "IZOL_MIEKKA", "kolor": "#e8d08a"},
    "WELNA_033": {"nazwa": "Wełna mineralna λ ≤ 0,033 między krokwiami (v0.5 — zapas U dachu na łączniki WF 80, ΔU_f)",
                  "lambda": 0.033, "rho": 35, "cp": 1030, "mu": 1, "kreskowanie": "IZOL_MIEKKA", "kolor": "#e8d08a"},
    "SZKIELET5": {"nazwa": "Ścianka działowa: stelaż drewniany 36 mm + wełna akustyczna", "lambda": 0.05, "rho": 100,
                  "cp": 1100, "mu": 2, "kreskowanie": "IZOL_MIEKKA", "kolor": "#e3c99a"},
    "WF160": {"nazwa": "Płyta drzewnowłóknista elewacyjna WF 160 mm (λ 0,045, hydrofobizowana) — izolacja i wiatroizolacja, "
                       "mocowana do słupków",
              "lambda": 0.045, "rho": 160, "cp": 2100, "mu": 5, "kreskowanie": "IZOL_MIEKKA", "kolor": "#a7835a",
              "funkcja": "izolacja"},
    "PUSTKA_WENT": {"nazwa": "Pustka wentylowana 25 mm (łaty 25×50, siatki na wlocie i wylocie)", "lambda": 0.25,
                    "rho": 1.2, "cp": 1000, "mu": 1, "kreskowanie": "POSPOLKA", "kolor": "#ffffff"},
    "DESKA_ELEW": {"nazwa": "Deska elewacyjna modrzewiowa 18 mm, układ poziomy (szalówka), olejowana", "lambda": 0.13,
                   "rho": 600, "cp": 1600, "mu": 50, "kreskowanie": "DREWNO_POPRZ", "kolor": "#c69c6d",
                   "pbr": {"kolor": "#c69c6d", "szorstkosc": 0.8, "tekstura": "drewno"},
                   "deski": {"szer": 0.13, "kierunek": "poziomo"}},       # podział na elewacjach (krycie deski 13 cm)
    "DESKA_CZOLOWA": {"nazwa": "Deska czołowa pomostu modrzewiowa 25 mm (osłona legarów i kontrlegarów), olejowana",
                      "lambda": 0.13, "rho": 600, "cp": 1600, "mu": 50, "kreskowanie": "DREWNO_POPRZ", "kolor": "#a8784c"},
    "KONTRLATY": {"nazwa": "Kontrłaty 40×60 (pustka wentylowana 40 mm pod deskowaniem)", "lambda": 0.25, "rho": 40,
                  "cp": 1600, "mu": 1, "kreskowanie": "POSPOLKA", "kolor": "#a67c52"},
    "DESKOWANIE_P": {"nazwa": "Deskowanie pełne 25 mm pod blachę (na kontrłatach)", "lambda": 0.13, "rho": 500, "cp": 1600,
                     "mu": 50, "kreskowanie": "DREWNO_WZDL", "kolor": "#c9a36b"},
    "MEMBRANA": {"nazwa": "Membrana dachowa wysokoparoprzepuszczalna (sd ≈ 0,02 m), klejona — szczelne pokrycie wstępne",
                 "lambda": 0.17, "rho": 600, "cp": 1000, "sd": 0.02, "mu": 40, "kreskowanie": "MEMBRANA_PAROPRZEP",
                 "kolor": "#2a4c7a", "funkcja": "hydroizolacja"},
    "WF80": {"nazwa": "Płyta drzewnowłóknista nadkrokwiowa WF 80 mm (pióro-wpust, hydrofobizowana, λ 0,045)",
             "lambda": 0.045, "rho": 230, "cp": 2100, "mu": 5, "kreskowanie": "IZOL_MIEKKA", "kolor": "#a7835a",
             "funkcja": "izolacja"},
    "WYROWNANIE": {"nazwa": "Kontrłata podwyższająca 55 mm na deskowaniu okapów (wyrównanie do WF 80)",
                   "lambda": 0.25, "rho": 50, "cp": 1600, "mu": 1, "kreskowanie": "POSPOLKA", "kolor": "#b38b5d"},
    "KROKWIE": {"nazwa": "Krokwie 8×20 cm C24 co 0,89 m + wełna mineralna 20 cm λ 0,033 między krokwiami", "lambda": 0.042,
                "rho": 110, "cp": 1100, "mu": 2, "kreskowanie": "IZOL_MIEKKA", "kolor": "#d9b77e",
                "frakcje": {"drewno_C24": 0.09, "welna_033": 0.91}},
    "RUSZT": {"nazwa": "Ruszt 25×50 (pustka instalacyjna)", "lambda": 0.18, "rho": 40, "cp": 1600, "mu": 1,
              "kreskowanie": "POSPOLKA", "kolor": "#cfa979"},
    "DESKOWANIE": {"nazwa": "Deskowanie pełne 25 mm (okapy domu, zadaszenie tarasu) — widoczne od spodu, olejowane",
                   "lambda": 0.13,
                   "rho": 500, "cp": 1600, "mu": 50, "kreskowanie": "DREWNO_WZDL", "kolor": "#c9a36b"},
    "KROKWIE_ODK": {"nazwa": "Krokwie 8×20 cm C24 odkryte (okapy) — przestrzeń między krokwiami otwarta",
                    "lambda": 0.25, "rho": 60, "cp": 1600, "mu": 1, "kreskowanie": "DREWNO_POPRZ", "kolor": "#b88a55"},
    "KROKWIE_TAR": {"nazwa": "Krokwie 8×16 C24 co ok. 0,64 m — zadaszenie tarasu, odkryte", "lambda": 0.25, "rho": 60, "cp": 1600, "mu": 1,
                    "kreskowanie": "DREWNO_POPRZ", "kolor": "#b88a55"},
    "BLACHA_RAB": {"nazwa": "Blacha stalowa powlekana 0,6 mm na rąbek stojący, antracyt (odcień szarości — MPZP § 6)", "lambda": 50.0, "rho": 7850, "cp": 450,
                   "mu": 1000000, "kreskowanie": "STAL", "kolor": "#3b4045", "funkcja": "pokrycie", "ciezar": 78.5,
                   "pbr": {"kolor": "#3b4045", "szorstkosc": 0.45}},
    "MATA_STR": {"nazwa": "Mata strukturalna 8 mm z membraną (odprowadzenie skroplin)",
                 "lambda": 0.20, "rho": 100, "cp": 1400, "mu": 1, "kreskowanie": "MEMBRANA_PAROPRZEP", "kolor": "#3a3d40"},
    "DREWNO_C24": {"nazwa": "Drewno konstrukcyjne C24 strugane — słupki, płatew kalenicowa; taras: słupy, belki, zastrzały",
                   "lambda": 0.13, "rho": 450, "cp": 1600, "mu": 50, "kreskowanie": "DREWNO_POPRZ", "kolor": "#b88a55",
                   "ciezar": 4.2},
    "DREWNO_GL28H": {"nazwa": "Drewno klejone warstwowo GL28h, strugane (płatwie pośrednie 20×24 — bez słupa w osi B)",
                     "lambda": 0.13, "rho": 450, "cp": 1600, "mu": 50, "kreskowanie": "DREWNO_POPRZ",
                     "kolor": "#c39560", "ciezar": 4.6},
    "STAL_KOMIN": {"nazwa": "Komin systemowy stalowy dwuścienny Ø200 (koza — źródło uzupełniające), przejście przez dach "
                            "izolowane, powietrze do spalania z zewnątrz", "lambda": 50.0,
                   "rho": 7850, "cp": 450, "mu": 1000000, "kreskowanie": "STAL", "kolor": "#3a3d40"},
    "STAL_OCYNK": {"nazwa": "Stal S235 ocynkowana — podstawy słupów tarasu RK 100×100×5, blacha 200×200×12, kotwy",
                   "lambda": 50.0, "rho": 7850, "cp": 450, "mu": 1000000, "kreskowanie": "STAL", "kolor": "#8d9296"},
    "ZB_C25": {"nazwa": "Żelbet C25/30, B500SP — płyta fundamentowa ocieplona 20 cm, siatki Ø10 co 15 cm górą i dołem, "
                        "pod ścianami i słupkami dozbrojenie wg PT",
               "lambda": 2.3, "rho": 2400, "cp": 1000, "mu": 130, "kreskowanie": "ZELBET", "kolor": "#b9b6ae", "ciezar": 25.0},
    "BET_C25": {"nazwa": "Beton C25/30 — stopy tarasu 125×125×30, 135×135×30, 160×60×30 i 220×60×50 (zbrojone) oraz 40×40×20 z trzonami, spód −1,40", "lambda": 2.0, "rho": 2400, "cp": 1000,
                "mu": 130, "kreskowanie": "BETON", "kolor": "#bdbab2"},
    "KAMIEN_PLYTY": {"nazwa": "Stopnie i podest — bloki i płyty kamienne (piaskowiec) na podbudowie betonowej",
                     "lambda": 2.3, "rho": 2300, "cp": 1000, "mu": 50, "kreskowanie": "KAMIEN", "kolor": "#9a9283"},
    "XPS300": {"nazwa": "Polistyren ekstrudowany XPS 300 kPa (λ 0,034) — pod płytą 2×10 cm, krawędź płyty 10 cm, "
                        "opaska przeciwmrozowa 10 cm; cokół nad terenem — tynk mozaikowy grafitowy na siatce", "lambda": 0.034,
               "rho": 33, "cp": 1450, "mu": 100, "kreskowanie": "IZOL_XPS", "kolor": "#6f706c", "funkcja": "izolacja"},
    "FOLIA_PE": {"nazwa": "Folia PE 0,3 mm na zakład 20 cm (izolacja przeciwwilgociowa i warstwa poślizgowa pod płytą)",
                 "lambda": 0.33, "rho": 950, "cp": 1800, "sd": 100.0, "mu": 300000, "kreskowanie": "IZOL_PRZECIWWILGOCIOWA",
                 "kolor": "#2f3032", "funkcja": "przeciwwilgociowa"},
    "POSPOLKA": {"nazwa": "Pospółka / żwir 0–31,5 zagęszczony warstwami (I_s ≥ 0,97) na geowłókninie — warstwa odcinająca "
                          "kapilarnie, nasyp niewysadzinowy", "lambda": 2.0, "rho": 2000, "cp": 1000, "mu": 50,
                 "kreskowanie": "ZWIR", "kolor": "#cbbd9c", "funkcja": "grunt"},
    "EPS100": {"nazwa": "Styropian podłogowy EPS 100-036, 3 cm (podkład ogrzewania podłogowego)", "lambda": 0.036, "rho": 18,
               "cp": 1450, "mu": 40, "kreskowanie": "IZOL_TWARDA", "kolor": "#ececec", "funkcja": "izolacja"},
    "JASTRYCH": {"nazwa": "Jastrych cementowy CT-C20-F4 5 cm z ogrzewaniem podłogowym (pompa ciepła)", "lambda": 1.2,
                 "rho": 2000, "cp": 1000, "mu": 50, "kreskowanie": "JASTRYCH", "kolor": "#c9c5bb", "ciezar": 22.0},
    "DESKA_POD": {"nazwa": "Deska podłogowa sosnowa / dębowa 15 mm (łazienka: płytki gres)", "lambda": 0.15, "rho": 600,
                  "cp": 1600, "mu": 50, "kreskowanie": "DREWNO_WZDL", "kolor": "#c49a64"},
    "GRES": {"nazwa": "Płytki gresowe (łazienka)", "lambda": 1.3, "rho": 2300, "cp": 840, "mu": 200,
             "kreskowanie": "PLYTKI", "kolor": "#cfc9bf"},
    "PLYTKI_SC": {"nazwa": "Płytki ceramiczne na ścianach łazienki do wys. ≥ 2,0 m (w strefie natrysku do sufitu) na "
                           "hydroizolacji podpłytkowej i płycie cementowej; powyżej boazeria lakierowana (WT 2026 § 72)",
                  "lambda": 1.0, "rho": 2000, "cp": 840, "mu": 200, "kreskowanie": "PLYTKI", "kolor": "#e3e0da"},
    "RAMA_ALU": {"nazwa": "Stolarka okienna i drzwiowa z PVC (profile wielokomorowe ze wzmocnieniem), okleina antracyt",
                 "lambda": 0.17, "rho": 1400, "cp": 900, "mu": 50000, "kreskowanie": "TWORZYWO", "kolor": "#2b2f33"},
    "STROP_LAZ": {"nazwa": "Strop nad łazienką: płyta OSB/3 18, belki 6×10 C24 co 0,50 m z wełną akustyczną, paroizolacja, "
                          "boazeria lakierowana — półka techniczna (rekuperator, kanały)", "lambda": 0.10, "rho": 180,
                  "cp": 1600, "mu": 20, "kreskowanie": "DREWNO_POPRZ", "kolor": "#e2c79a"},
    "SZKLO": {"nazwa": "Szyba zespolona 4/16/4/16/4 (stolarka PVC)", "lambda": 1.0, "rho": 2500, "cp": 750,
              "mu": 1000000, "kreskowanie": "SZKLO", "kolor": "#bcd9e6"},
}


def frakcje(f_drewna, welna="WELNA_035"):
    return [{"mat": welna, "udzial": round(1 - f_drewna, 3)}, {"mat": "DREWNO_C24", "udzial": f_drewna}]


PRZ = {
    "SZ1": {"nazwa": "Ściana zewnętrzna szkieletowa 40,3 cm: boazeria, ruszt instalacyjny 25, OSB/3 15, słupki 6×14 "
                     "+ wełna 14, WF 160, pustka wentylowana 25, deska elewacyjna",
            "typ": "sciana_zewn", "warstwy": [
                {"mat": "DESKA_WEW", "d": 0.020}, {"mat": "RUSZT_SC", "d": 0.025, "pustka": "nw"},
                {"mat": "OSB15", "d": 0.015, "funkcja": "paroizolacja"},
                {"mat": "SZKIELET14", "d": 0.140, "konstrukcyjna": True, "frakcje": frakcje(0.22), "grupa": "szkielet"},
                {"mat": "WF160", "d": 0.160}, {"mat": "PUSTKA_WENT", "d": 0.025, "pustka": "dw"},
                {"mat": "DESKA_ELEW", "d": 0.018}]},
    "SD1": {"nazwa": "Ścianka działowa szkieletowa 6 cm: boazeria 12 mm obustronnie, stelaż 36 mm + wełna",
            "typ": "scianka_dzialowa", "warstwy": [
                {"mat": "DESKA_WEW", "d": 0.012}, {"mat": "SZKIELET5", "d": 0.036, "konstrukcyjna": True},
                {"mat": "DESKA_WEW", "d": 0.012}]},
    "POD-0": {"nazwa": "Podłoga na płycie fundamentowej ocieplonej: deska 1,5, jastrych z ogrzewaniem 5, EPS 3, płyta ŻB 20, "
                       "folia PE, XPS 2×10, pospółka 30 na geowłókninie", "typ": "podloga_na_gruncie", "warstwy": [
                {"mat": "DESKA_POD", "d": 0.015}, {"mat": "JASTRYCH", "d": 0.050}, {"mat": "EPS100", "d": 0.030},
                {"mat": "ZB_C25", "d": 0.200, "konstrukcyjna": True}, {"mat": "FOLIA_PE", "d": 0.001},
                {"mat": "XPS300", "d": 0.200}, {"mat": "POSPOLKA", "d": 0.300}]},
    "DSP1": {"nazwa": f"Dach nad częścią mieszkalną {KAT:.0f}°: blacha na rąbek, mata strukturalna, deskowanie 25, kontrłaty 40, "
                      "membrana, WF 80, krokwie 8×20 + wełna 20, folia PE, ruszt, boazeria", "typ": "dach_spadzisty", "warstwy": [
                {"mat": "BLACHA_RAB", "d": 0.001}, {"mat": "MATA_STR", "d": 0.008}, {"mat": "DESKOWANIE_P", "d": 0.025},
                {"mat": "KONTRLATY", "d": 0.040, "pustka": "dw"},
                {"mat": "MEMBRANA", "d": 0.001}, {"mat": "WF80", "d": 0.080},
                {"mat": "KROKWIE", "d": H_KR, "konstrukcyjna": True, "frakcje": frakcje(0.09, "WELNA_033"),
                 "grupa": "krokwie"},
                {"mat": "PAROIZ", "d": 0.001}, {"mat": "RUSZT", "d": 0.025, "pustka": "nw"},
                {"mat": "DESKA_WEW", "d": 0.015}]},
    "DSP2": {"nazwa": "Okapy dachu: blacha na rąbek, mata strukturalna, deskowanie 25, kontrłaty 40, membrana, kontrłata "
                      "podwyższająca 55, deskowanie 25 mm na krokwiach 8×20 (krokwie odkryte)", "typ": "dach_spadzisty", "warstwy": [
                {"mat": "BLACHA_RAB", "d": 0.001}, {"mat": "MATA_STR", "d": 0.008}, {"mat": "DESKOWANIE_P", "d": 0.025},
                {"mat": "KONTRLATY", "d": 0.040, "pustka": "dw"},
                {"mat": "MEMBRANA", "d": 0.001}, {"mat": "WYROWNANIE", "d": 0.055},
                {"mat": "DESKOWANIE", "d": 0.025}, {"mat": "KROKWIE_ODK", "d": H_KR, "konstrukcyjna": True}]},
    "DSP3": {"nazwa": f"Zadaszenie tarasu {TAR_KAT:.0f}° (dach zimny, otwarty od spodu): blacha na rąbek stojący, mata strukturalna 8 mm, "
                      "deskowanie 25 mm na krokwiach 8×16 (krokwie odkryte)", "typ": "dach_spadzisty", "warstwy": [
                {"mat": "BLACHA_RAB", "d": 0.001}, {"mat": "MATA_STR", "d": 0.008},
                {"mat": "DESKOWANIE", "d": 0.025}, {"mat": "KROKWIE_TAR", "d": 0.16, "konstrukcyjna": True}]},
    "SW1": {"nazwa": "Ściana wewnętrzna nośna szkieletowa 17,9 cm (oś C — podpora płatwi, tarcza): boazeria 12 mm, "
                     "OSB/3 15, słupki 14×14 / 6×14 C24 + wełna 14 cm, boazeria 12 mm", "typ": "sciana_wewn_nosna",
            "warstwy": [
                {"mat": "DESKA_WEW", "d": 0.012}, {"mat": "OSB15", "d": 0.015},
                {"mat": "SZKIELET14", "d": 0.140, "konstrukcyjna": True}, {"mat": "DESKA_WEW", "d": 0.012}]},
}
T_SZ = round(sum(w["d"] for w in PRZ["SZ1"]["warstwy"]), 3)     # 0,403
D_DSP1 = sum(w["d"] for w in PRZ["DSP1"]["warstwy"]) / math.cos(math.radians(KAT))   # grubość pionowa dachu ciepłego


def t_krokwi(prz):
    """grubość od wierzchu pokrycia do spodu krokwi (prostopadle do połaci)."""
    t = 0.0
    for w in PRZ[prz]["warstwy"]:
        t += w["d"]
        if w["mat"] in ("KROKWIE", "KROKWIE_ODK", "KROKWIE_TAR"):
            return t
    raise ValueError(prz)


# geometria dachu: spód krokwi jak w v0.2 (Z_KR0 w linii odniesienia), pokrycie wyżej o WF 80 i kontrłaty 40
Z_OKAP = Z_KR0 - OKE * T1 + t_krokwi("DSP1") / math.cos(math.radians(KAT))   # wierzch pokrycia na krawędzi okapu
Z_KAL = Z_OKAP + (LY / 2 + OKE) * T1            # wierzch pokrycia w kalenicy
# dach tarasu: krokwie 8×16 na belce czołowej (spód TAR_Z_B1) i tylnej; wierzch pokrycia na krawędzi okapu
T1T = math.tan(math.radians(TAR_KAT))
Z_TAR_OKAP = TAR_Z_B1 + 0.20 - (TAR_SL_V - TAR_DACH_V1) * T1T + t_krokwi("DSP3") / math.cos(math.radians(TAR_KAT))


def top_main(v):
    """Wierzch pokrycia dachu głównego (v — linia odniesienia)."""
    return Z_OKAP + (min(v + OKE, LY + OKE - v)) * T1


def spod_main(v):
    return top_main(v) - D_DSP1


def v_spod(z, side="S"):
    """v, w którym spód dachu ciepłego osiąga rzędną z (połać płd. / płn.)."""
    d = (z + D_DSP1 - Z_OKAP) / T1
    return d - OKE if side == "S" else LY + OKE - d


def r3(x):
    return round(float(x), 3)


# ------------------------------------------------------------------------------------------------ więźba (koncepcja)
# Dach płatwiowo-kleszczowy: płatew kalenicowa + dwie pośrednie (±1,19 m), słupki w szczytach A, D i w ścianie C.
# Wierzch płatwi = spód krokwi.
Y_K = r3(LY / 2 - OS)                  # kalenica główna (y modelu)
Z_PLYTA = -0.095                       # wierzch płyty fundamentowej — podwalina ścian, stopa słupków (podłoga 9,5 cm)
Z_SPOD_PL = -0.295                     # spód płyty ŻB 20 cm (pod nią XPS 2×10 i pospółka 30)
Z_NADPR = 0.20                         # nadproże 14×20 nad otworem — stolec od wierzchu nadproża do płatwi
Z_POMOST = -0.02                       # wierzch pomostu tarasu (próg drzwi 2 cm)
H_POMOST = 0.245                       # deska 2,5 + kontrlegary 5×10 na sztorc + legary 2×5×12 (K-B9)
Z_SL_TAR = 0.13                        # dół drewna słupów tarasu — 15 cm nad pomostem (K-B8, B-08)
Z_TRZON = -0.30                        # wierzch trzonów stóp tarasu (≥ 15 cm nad terenem pod pomostem −0,45)
Z_STOPA = -1.40                        # spód stóp tarasu (h_z = 0,8 m od terenu −0,50 przed tarasem + zapas 10 cm)
CZ_UV, WK_UV = (9.75, 5.20), (3.42, 5.10)   # czerpnia dachowa, wywiewka kanalizacyjna (przedścianka w łazience)
KOZA_UV = (3.80, 3.70)                 # koza i komin (u, v): środek domu, pas B5–B6, 0,34 m od ścianki łazienki (okładzina niepalna)
ST_N, ST_H, ST_GL = 3, 0.12, 0.35      # stopnie przy wejściu: 3 stopnie + pomost = 4 × 0,12 m (−0,50 → −0,02), głęb. 0,35
ST_U0, ST_U1 = DZ_S[0], DZ_S[0] + DZ_S[1]   # szerokość stopni = drzwi dwuskrzydłowe (2,00)
V_DOJ = TAR_V - ST_N * ST_GL - 0.65      # oś dojścia przed stopniami tarasu
PW_U0, PW_V0, PW_V1 = -DW - 1.35, DZ_W[0] - 0.20, DZ_W[0] + DZ_W[1] + 0.20   # podest przy drzwiach W (1,33 × 1,50)
PW_H = round((Z_POMOST - Z_TER) / 3, 4)     # 3 × 0,143 m (−0,45 → −0,02)


def spod_kr_main(y):
    """spód krokwi dachu głównego (dach ciepły DSP1) w punkcie y modelu."""
    return top_main(y + OS) - t_krokwi("DSP1") / math.cos(math.radians(KAT))


def spod_kr_tar(v):
    """spód krokwi dachu tarasu (dach zimny DSP3) w punkcie v linii odniesienia."""
    return Z_TAR_OKAP + (v - TAR_DACH_V1) * T1T - t_krokwi("DSP3") / math.cos(math.radians(TAR_KAT))


Z_SUFIT = r3(spod_kr_main(Y_K - D_PL) - H_PP - 0.015)    # sufit płaski: boazeria pod płatwiami pośrednimi (+4,02)
Z_B7 = math.floor((spod_kr_tar(TAR_SLT_V) - 0.20) * 100 + 1e-6) / 100   # spód belki tylnej tarasu 14×20


def budynek() -> dict:
    v_s, v_n = v_spod(Z_SUFIT, "S"), v_spod(Z_SUFIT, "N")
    # korona ścian okapowych: spód dachu w osi ściany, nie wyżej niż spód krokwi nad zewnętrznym licem szkieletu
    zA = math.floor(min(spod_main(OS), spod_kr_main(-0.07)) * 1000) / 1000
    zmin = r3(spod_main(-DW))
    # płatwie: wierzch = spód krokwi 8×20 w osi płatwi
    y_pS, y_pN = r3(Y_K - D_PL), r3(Y_K + D_PL)
    B_PK, H_PK = 0.12, 0.20              # płatew kalenicowa C24 12×20 (koncepcja)
    z_pS = r3(spod_kr_main(y_pS) - H_PP)
    z_pK = r3(spod_kr_main(Y_K) - H_PK)
    x_pE = r3(U_C - OS)
    y_s0, y_s1 = r3(y_pS - B_PP / 2), r3(y_pN + B_PP / 2)      # sufit płaski: między zewn. krawędziami płatwi pośrednich

    def prof_wewn(y0, y1):
        """korona ściany wewnętrznej wzdłuż y (s od y0): skos | sufit płaski między płatwiami | skos."""
        pts = []
        for y in sorted({y0, y1, y_s0 - 0.001, y_s0, y_s1, y_s1 + 0.001}):
            if not (y0 - 1e-9 <= y <= y1 + 1e-9):
                continue
            z = Z_SUFIT if y_s0 <= y <= y_s1 else spod_main(y + OS)
            pts.append([r3(y - y0), r3(z)])
        return pts

    prof_C = prof_wewn(0.0, r3(LY - 2 * OS))
    prof_B = prof_wewn(r3(V_LAZ - OS), r3(LY - 2 * OS))
    # profil korony ścian szczytowych (oś wzdłuż y): s mierzone od p1
    def prof_y(v_from, sign, cap=None):
        pts = []
        for v in [-DW, 0.0, OS, v_s, LY / 2, v_n, LY - OS, LY, LY + DW]:
            z = spod_main(v)
            if cap is not None:
                z = min(z, cap)
            pts.append([r3((v - v_from) * sign), r3(z)])
        return sorted(pts)

    sciany = [
        {"id": "S0-01", "kond": "P0", "przegroda": "SZ1", "os": [M(OS, OS), M(LX - OS, OS)], "wnetrze": "lewa",
         "z_od": None, "z_do": zA},
        {"id": "S0-02", "kond": "P0", "przegroda": "SZ1", "os": [M(LX - OS, OS), M(LX - OS, LY - OS)], "wnetrze": "lewa",
         "z_od": None, "z_do": zmin, "profil_gorny": prof_y(OS, 1)},
        {"id": "S0-03", "kond": "P0", "przegroda": "SZ1", "os": [M(LX - OS, LY - OS), M(OS, LY - OS)], "wnetrze": "lewa",
         "z_od": None, "z_do": zA},
        {"id": "S0-04", "kond": "P0", "przegroda": "SZ1", "os": [M(OS, LY - OS), M(OS, OS)], "wnetrze": "lewa",
         "z_od": None, "z_do": zmin, "profil_gorny": prof_y(LY - OS, -1)},
        # C — hol | pokoje (oś wzdłuż y, od płd.): ściana nośna — słupki pod płatwiami
        {"id": "S0-05", "kond": "P0", "przegroda": "SW1", "os": [M(U_C, OS), M(U_C, LY - OS)], "wnetrze": "srodek",
         "z_od": None, "z_do": min(z for _s, z in prof_C), "profil_gorny": prof_C},
        # pokój 1 | pokój 2
        {"id": "S0-06", "kond": "P0", "przegroda": "SD1", "os": [M(U_C, V_POK), M(LX - OS, V_POK)], "wnetrze": "srodek",
         "z_od": None, "z_do": Z_SUFIT},
        # łazienka | hol
        {"id": "S0-07", "kond": "P0", "przegroda": "SD1", "os": [M(U_B, V_LAZ), M(U_C, V_LAZ)], "wnetrze": "srodek",
         "z_od": None, "z_do": Z_SUFIT},
        # B — kuchnia | łazienka (od ścianki łazienki do ściany płn.)
        {"id": "S0-08", "kond": "P0", "przegroda": "SD1", "os": [M(U_B, V_LAZ), M(U_B, LY - OS)], "wnetrze": "srodek",
         "z_od": None, "z_do": min(z for _s, z in prof_B), "profil_gorny": prof_B},
    ]

    def otw(i, sc, sym, typ, odl, szer, wys, par, otw_=None, osl="okiennice drewniane (opcja)", kw=None):
        d = {"id": f"O0-{i:02d}", "sciana": sc, "symbol": sym, "typ": typ, "odl": r3(odl), "szer": szer, "wys": wys,
             "parapet": par}
        if otw_:
            d["otwieranie"] = otw_
        if kw:
            d["kwatery"] = kw                                # okno stałe — jedna tafla
        if typ != "drzwi":
            d["oslona"] = "brak"
        return d
    RU = {"strona": "lewa", "kierunek": "do_wewn", "rodzaj": "RU"}
    otwory = [
        # S (pod zadaszeniem tarasu): okno pokoju dziennego 130/118, drzwi przeszklone dwuskrzydłowe 200/210 (skrzydło ≥ 0,90 m
        # w świetle — WT 2026 § 58 ust. 1), okno pokoju 2 130/118
        otw(1, "S0-01", "OK1", "okno", OK_S1[0] - OS, OK_S1[1], 1.18, 0.92, RU),
        otw(2, "S0-01", "DZ1", "drzwi_zewn", DZ_S[0] - OS, DZ_S[1], 2.10, 0.00,
            {"strona": "prawa", "kierunek": "do_wewn", "rodzaj": "R", "skrzydla": 2}),
        otw(3, "S0-01", "OK1", "okno", OK_S2[0] - OS, OK_S2[1], 1.18, 0.92, RU),
        # E — pokój 1: okno 160/118 (1:8 podłogi — § 53; szkic: 130)
        otw(4, "S0-02", "OK3", "okno", OK_E[0] - OS, OK_E[1], 1.18, 0.92, RU),
        # N — łazienka 65/118, kuchnia: okno stałe 210/60 między blatem a szafkami wiszącymi (oś ściany od wsch.)
        otw(5, "S0-03", "OK2", "okno", (LX - OS) - OK_N2[0] - OK_N2[1], OK_N2[1], 1.18, 0.92,
            {"strona": "prawa", "kierunek": "do_wewn", "rodzaj": "RU"}),
        otw(6, "S0-03", "OK4", "okno", (LX - OS) - OK_N1[0] - OK_N1[1], OK_N1[1], OK_N1_Z[1], OK_N1_Z[0],
            {"rodzaj": "F"}, kw=1),
        # W — kuchnia 130/118 i drzwi przeszklone jednoskrzydłowe 110/210 otwierane na zewnątrz (oś ściany od płn.)
        otw(7, "S0-04", "DZ2", "drzwi_zewn", (LY - OS) - DZ_W[0] - DZ_W[1], DZ_W[1], 2.10, 0.00,
            {"strona": "lewa", "kierunek": "na_zewn", "rodzaj": "R", "skrzydla": 1}),
        otw(8, "S0-04", "OK1", "okno", (LY - OS) - OK_W[0] - OK_W[1], OK_W[1], 1.18, 0.92, RU),
        # drzwi wewnętrzne 90/205
        otw(9, "S0-05", "DW1", "drzwi", 2.08 - OS, 0.90, 2.05, 0.00, {"strona": "prawa", "kierunek": "do_wewn", "rodzaj": "R"}),
        otw(10, "S0-05", "DW1", "drzwi", 3.27 - OS, 0.90, 2.05, 0.00, {"strona": "lewa", "kierunek": "do_wewn", "rodzaj": "R"}),
        # łazienka: drzwi otwierane na zewnątrz pomieszczenia (WT 2026 § 74 ust. 1), z otworami wentylacyjnymi w dolnej
        # części skrzydła (dopływ powietrza do wywiewu); przesunięte ku wsch. — skrzydło ≥ 0,55 m od kozy
        otw(11, "S0-07", "DW2", "drzwi", 4.64 - U_B, 0.90, 2.05, 0.00, {"strona": "lewa", "kierunek": "na_zewn", "rodzaj": "R"}),
    ]
    for o in otwory:
        if o["typ"] == "drzwi_zewn":
            o["przeszklone"] = True

    ui0, ui1, vi0, vi1 = T_IN, LX - T_IN, T_IN, LY - T_IN
    v_kuch = 3.45                                                # strefa kuchni (blat W z lodówką) — aneks otwarty
    pom = [
        {"id": "0.01", "kond": "P0", "nazwa": "Pokój dzienny z holem", "punkt": M(2.0, 2.0),
         "wielobok": R([(ui0, vi0), (U_C - T_CW, vi0), (U_C - T_CW, V_LAZ - T_SD / 2),
                        (U_B - T_SD / 2, V_LAZ - T_SD / 2), (U_B - T_SD / 2, v_kuch), (ui0, v_kuch)]),
         "kategoria": "podstawowa", "pobyt_ludzi": True, "posadzka": "DESKA_POD", "sciany_wyk": "DESKA_WEW",
         "sufit": "DESKA_WEW", "wys": round(Z_SUFIT, 3), "temp": 20, "went": {"wyw": 0, "naw": 60}},
        {"id": "0.02", "kond": "P0", "nazwa": "Kuchnia", "punkt": M(1.7, 5.0),
         "wielobok": R([(ui0, v_kuch), (U_B - T_SD / 2, v_kuch), (U_B - T_SD / 2, vi1), (ui0, vi1)]),
         "kategoria": "podstawowa", "pobyt_ludzi": False, "posadzka": "DESKA_POD", "sciany_wyk": "DESKA_WEW",
         "sufit": "DESKA_WEW", "temp": 20, "went": {"wyw": 50, "naw": 0}},
        {"id": "0.03", "kond": "P0", "nazwa": "Łazienka", "punkt": M(4.5, 5.2), "kategoria": "pomocnicza",
         "pobyt_ludzi": False, "posadzka": "GRES", "sciany_wyk": "PLYTKI_SC", "sufit": "DESKA_WEW", "wys": Z_SUF_LAZ, "temp": 24,
         "went": {"wyw": 50, "naw": 0}},
        {"id": "0.04", "kond": "P0", "nazwa": "Pokój 1", "punkt": M(7.8, 4.6), "kategoria": "podstawowa",
         "pobyt_ludzi": True, "posadzka": "DESKA_POD", "sciany_wyk": "DESKA_WEW", "sufit": "DESKA_WEW", "temp": 20,
         "went": {"wyw": 0, "naw": 30}},
        {"id": "0.05", "kond": "P0", "nazwa": "Pokój 2", "punkt": M(7.8, 1.6), "kategoria": "podstawowa",
         "pobyt_ludzi": True, "posadzka": "DESKA_POD", "sciany_wyk": "DESKA_WEW", "sufit": "DESKA_WEW", "temp": 20,
         "went": {"wyw": 0, "naw": 30}},
    ]
    # sufit płaski: boazeria na dolnej krawędzi płatwi pośrednich i kleszczach; łazienka — strop z półką techniczną
    laz = [(U_B + T_SD / 2, V_LAZ + T_SD / 2), (U_C - T_CW, V_LAZ + T_SD / 2), (U_C - T_CW, vi1), (U_B + T_SD / 2, vi1)]
    stropy = [{"id": "ST1", "nad": "P0", "wierzch": z_pS, "grubosc": r3(z_pS - Z_SUFIT),
               "obrys": R([(ui0, y_s0 + OS), (ui1, y_s0 + OS), (ui1, y_s1 + OS), (ui0, y_s1 + OS)]), "mat": "DESKA_WEW"},
              {"id": "ST2", "nad": "P0", "wierzch": r3(Z_SUF_LAZ + 0.14), "grubosc": 0.14, "obrys": R(laz),
               "mat": "STROP_LAZ"}]

    pol = [
        {"id": "N", "obrys": R([(-OKE, LY / 2), (LX + OKE, LY / 2), (LX + OKE, LY + OKE), (-OKE, LY + OKE)]),
         "okap": R([(LX + OKE, LY + OKE), (-OKE, LY + OKE)]), "z_okap": Z_OKAP, "kat": KAT},
        {"id": "S", "obrys": R([(-OKE, -OKE), (LX + OKE, -OKE), (LX + OKE, LY / 2), (-OKE, LY / 2)]),
         "okap": R([(-OKE, -OKE), (LX + OKE, -OKE)]), "z_okap": Z_OKAP, "kat": KAT,
         # okna połaciowe pokoju 2 — oświetlenie dzienne (okno S leży pod zadaszeniem tarasu, § 12 i § 53 WT 2026)
         "okna": [{"id": f"OP-{i + 1}", "symbol": "OP1", "srodek": M(u, OKP["v"]), "szer": OKP["szer"], "dl": OKP["dl"],
                   "otwieranie": {"rodzaj": "obrotowe, sterowane elektrycznie"}, "oslona": "markiza_polaciowa"}
                  for i, u in enumerate(OKP["u"])]},
    ]
    dach = {"id": "DS1", "nazwa": f"Dach dwuspadowy {KAT:.0f}°, blacha na rąbek stojący",
            "przegroda": "DSP1", "przegroda_okapu": "DSP2",
            "obrys_cieply": R([(-DW, -DW), (LX + DW, -DW), (LX + DW, LY + DW), (-DW, LY + DW)]),
            "polacie": pol, "pokrycie": "blacha stalowa powlekana na rąbek stojący, antracyt; płotki przeciwśniegowe na okapach (zaciski na rąbkach)",
            "rynny": [{"opis": "rynny półokrągłe stalowe Ø125 na okapach N i S; rury spustowe Ø90 w narożnikach do "
                                "studzienki SD1 i niecki chłonnej NC-SE (PZT)"}]}
    # zadaszenie tarasu — obiekt odrębny: dach jednospadowy (spadek od budynku), tylna krawędź pod okapem domu
    dach_t = {"id": "DS2", "nazwa": f"Zadaszenie tarasu {TAR_KAT:.0f}°, blacha na rąbek stojący",
              "przegroda": "DSP3",
              "polacie": [{"id": "T", "obrys": R([(-OKE, TAR_DACH_V1), (LX + OKE, TAR_DACH_V1), (LX + OKE, TAR_DACH_V0),
                                                    (-OKE, TAR_DACH_V0)]),
                           "okap": R([(-OKE, TAR_DACH_V1), (LX + OKE, TAR_DACH_V1)]), "z_okap": r3(Z_TAR_OKAP),
                           "kat": TAR_KAT}],
              "pokrycie": "blacha stalowa powlekana na rąbek stojący, antracyt — rąbek podwójny uszczelniony",
              "rynny": [{"opis": "rynna Ø125 na okapie płd. zadaszenia; rury spustowe Ø90 przy słupach narożnych do "
                                  "kolektora deszczowego przed tarasem (PZT)"}],
              "uwagi": "obiekt odrębny od budynku (art. 29 ust. 1 pkt 22 lit. b PB — zgłoszenie) — bez połączeń z budynkiem"}

    slupy = []
    sc_os = {w["id"]: w["os"] for w in sciany}

    def z_stopy(sid, xy):
        """stopa słupka w ścianie: płyta fundamentowa albo (nad otworem) wierzch nadproża — stolec."""
        (ax, ay), (bx, by) = sc_os[sid]
        s_ = ((xy[0] - ax) * (bx - ax) + (xy[1] - ay) * (by - ay)) / math.hypot(bx - ax, by - ay)
        for o in otwory:
            if o["sciana"] == sid and o["odl"] - 0.07 <= s_ <= o["odl"] + o["szer"] + 0.07:
                return r3(o["parapet"] + o["wys"] + Z_NADPR)
        return Z_PLYTA

    def slup(xy, z_od, z_do, przekroj="140x140", mat="DREWNO_C24"):
        sid = f"SL{len(slupy) + 1}"
        slupy.append({"id": sid, "xy": [r3(xy[0]), r3(xy[1])], "przekroj": przekroj, "mat": mat,
                      "z_od": r3(z_od), "z_do": r3(z_do)})
        return sid

    x_A, x_D = 0.0, r3(LX - 2 * OS)
    # SL1–SL9: słupki pod płatwiami głównymi: szczyt A (S0-04), ściana C (S0-05), szczyt D (S0-02); nad oknami — stolce
    pod_pl = {}
    for x, sid in ((x_A, "S0-04"), (x_pE, "S0-05"), (x_D, "S0-02")):
        for y, zp in ((y_pS, z_pS), (Y_K, z_pK), (y_pN, z_pS)):
            pod_pl[(x, y)] = slup((x, y), z_stopy(sid, (x, y)), zp)
    # SL10: komin kozy — w pasie między płatwią kalenicową B5 a płatwią B6: lico komina (Ø zewn. ≤ 0,30) ≥ 0,30 m
    # od płatwi (WT 2026 § 277 ust. 4), przejście przez krokwie w obramowaniu z wymianów; ≥ 8 m od czerpni (§ 151);
    # izolowany od wylotu kozy (+1,20), wylot 0,45 m nad kalenicą
    slup(M(KOZA_UV[0], KOZA_UV[1]), 1.20, round(Z_KAL + 0.45, 2), "fi 200", "STAL_KOMIN")
    # SL11–SL18: słupy tarasu 14×14 (przednie W→E, tylne W→E) od +0,13 na podstawach stalowych SL19–SL26
    y_f, y_t = r3(TAR_SL_V - OS), r3(TAR_SLT_V - OS)
    xs_t = [M(u, 0)[0] for u in TAR_SL_U]
    z_b1, z_b7 = TAR_Z_B1, Z_B7
    sl_f = [slup((x, y_f), Z_SL_TAR, z_b1) for x in xs_t]
    sl_t = [slup((x, y_t), Z_SL_TAR, z_b7) for x in xs_t]
    for x, y in [(x, y_f) for x in xs_t] + [(x, y_t) for x in xs_t]:
        slup((x, y), Z_TRZON, Z_SL_TAR, "RK 100x100x5", "STAL_OCYNK")
    x0, x1 = r3(-OKE - OS + 0.10), r3(LX + OKE - OS - 0.10)      # płatwie i belki tarasu: czoła 10 cm za krawędzią (C-08)

    def pod(*q):
        return [{"typ": t, "id": i, "s": r3(s_)} for t, i, s_ in q]

    def b(id_, p0, p1, bb, hh, spod, mat, podpory):
        return {"id": id_, "os": [[r3(p0[0]), r3(p0[1])], [r3(p1[0]), r3(p1[1])]], "b": bb, "h": hh, "spod": spod,
                "mat": mat, "podpory": podpory}

    # B1 — belka czołowa tarasu, B2/B3 (ramy skrajne) i B8/B9 (ramy pośrednie) — belki poprzeczne ram z zastrzałami:
    # 14×18 (wierzch 1 cm pod belką tylną), od tylnego lica słupa tylnego (połączenie boczne — kleszcze/wrąb, słup biegnie
    # do B7) do lica B1 (wieszak);
    # B7 — belka tylna
    y_b0, y_b1 = r3(y_t + 0.07), r3(y_f + 0.07)

    def b_pop(id_, i):
        return b(id_, (xs_t[i], y_b0), (xs_t[i], y_b1), 0.14, 0.18, z_b1, "DREWNO_C24",
                 pod(("slup", sl_t[i], y_b0 - y_t), ("belka", "B1", y_b0 - y_b1)))
    belki = [
        b("B1", (x0, y_f), (x1, y_f), 0.14, 0.20, z_b1, "DREWNO_C24",
          pod(*(("slup", sid, x - x0) for sid, x in zip(sl_f, xs_t)))),
        b_pop("B2", 0), b_pop("B3", len(xs_t) - 1),
    ]
    for id_, y, bb, hh, z, mat in (("B4", y_pS, B_PP, H_PP, z_pS, "DREWNO_GL28H"), ("B5", Y_K, B_PK, H_PK, z_pK, "DREWNO_C24"),
                                   ("B6", y_pN, B_PP, H_PP, z_pS, "DREWNO_GL28H")):
        belki.append(b(id_, (x0, y), (x1, y), bb, hh, z, mat,
                       pod(*(("slup", pod_pl[(x, y)], x - x0) for x in (x_A, x_pE, x_D)))))
    belki.append(b("B7", (x0, y_t), (x1, y_t), 0.14, 0.20, z_b7, "DREWNO_C24",
                   pod(*(("slup", sid, x - x0) for sid, x in zip(sl_t, xs_t)))))
    belki += [b_pop(f"B{8 + k}", i) for k, i in enumerate(range(1, len(xs_t) - 1))]

    # fundamenty (v0.3, audyt B — werdykt pkt 3): płyta ŻB 20 cm ocieplona od spodu (XPS 2×10 i pospółka 30 — warstwy POD-0
    # pod całym obrysem płyty), krawędź XPS 10 pod płytą WF ściany, opaska przeciwmrozowa XPS 10 × 0,70 m (PN-EN ISO 13793)
    z_posp = r3(Z_SPOD_PL - 0.20 - 0.30)          # spód pospółki −0,795 (≈ 0,35 m pod terenem projektowanym)
    fund = [{"id": "PF1", "obrys": R([(0, 0), (LX, 0), (LX, LY), (0, LY)]), "h": r3(Z_PLYTA - Z_SPOD_PL),
             "spod": Z_SPOD_PL, "mat": "ZB_C25", "warstwy_pod": "obrys"}]

    def obwod(prefix, off, b_, spod, h):
        """pas wokół płyty: osie w odległości `off` przed linią odniesienia; boki x pełne, boki y między nimi."""
        c = off
        for i, (p0, p1) in enumerate((((-c, -c), (LX + c, -c)), ((LX + c, b_ / 2 - c), (LX + c, LY + c - b_ / 2)),
                                      ((LX + c, LY + c), (-c, LY + c)), ((-c, LY + c - b_ / 2), (-c, b_ / 2 - c)))):
            fund.append({"id": f"{prefix}{i + 1}", "os": [M(*p0), M(*p1)], "b": b_, "h": h, "spod": spod, "mat": "XPS300"})
    obwod("FX", 0.05, 0.10, z_posp, r3(Z_PLYTA - z_posp))          # XPS krawędzi płyty: od spodu pospółki do wierzchu płyty
    obwod("FO", 0.35, 0.70, r3(z_posp - 0.10), 0.10)                # opaska przeciwmrozowa pod krawędzią
    # taras: stopy słupów przednich FS 125×125×30 (środkowe 135×135×30) i tylnych 160×60×30 / 220×60×50 (ŻB, wydłużone wzdłuż ściany — mieszczą się między
    # krawędzią płyty domu a osią słupów; ciężar na ssanie wiatru zadaszenia) z trzonem 30×30; stopy legarów FP 40×40×20
    # z trzonem 25×25 — legary w trzech rzędach (tylny w osi słupów tylnych, środkowy, przedni w osi słupów przednich),
    # podpory co ≤ 1,5 m; legary tylny i przedni przy słupach na wspornikach podstaw. Spód Z_STOPA = −1,40 (≥ 0,90 m p.p.t.)
    z_leg = r3(Z_POMOST - H_POMOST)                # spód pomostu −0,265
    v_mid = (TAR_SLT_V + TAR_SL_V) / 2
    u_mid = [a_ + (b_ - a_) * k / n for a_, b_ in zip(TAR_SL_U, TAR_SL_U[1:]) for n in [math.ceil((b_ - a_) / 1.5)]
             for k in range(1, n)]

    # rząd tylny: stopy FP poza stopami FS6/FS7 (220×60) — odsunięcie ≥ 3 cm
    fs_sr = [(u - 1.13 - 0.20, u + 1.13 + 0.20) for u in TAR_SL_U[1:-1]]
    u_tyl = [next((a_ if u - a_ < b_ - u else b_ for a_, b_ in fs_sr if a_ < u < b_), u) for u in u_mid]

    def stopa(fid, u, v, b_st, h_st, b_tr, z_tr, du=0.001):
        fund.append({"id": fid, "os": [M(u - du, v), M(u + du, v)], "b": b_st, "h": h_st, "spod": Z_STOPA,
                     "mat": "BET_C25"})
        fund.append({"id": fid + "T", "os": [M(u - 0.001, v), M(u + 0.001, v)], "b": b_tr, "h": r3(z_tr - Z_STOPA - h_st),
                     "spod": r3(Z_STOPA + h_st), "mat": "BET_C25"})
    for i, u in enumerate(TAR_SL_U):
        stopa(f"FS{i + 1}", u, TAR_SL_V, 1.35 if 0 < i < len(TAR_SL_U) - 1 else 1.25, 0.30, 0.30, Z_TRZON)
    for i, u in enumerate(TAR_SL_U):
        sr = 0 < i < len(TAR_SL_U) - 1             # środkowe — większe ssanie (przęsła 3,45 i 3,87 m)
        stopa(f"FS{i + 1 + len(TAR_SL_U)}", u, TAR_SLT_V, 0.60, 0.50 if sr else 0.30, 0.30, Z_TRZON, du=0.80 if sr else 0.50)
    fp_uv = [(u, TAR_SL_V) for u in u_mid] + [(u, v_mid) for u in sorted(TAR_SL_U + tuple(u_mid))] + \
            [(u, TAR_SLT_V) for u in u_tyl]
    for i, (u, v) in enumerate(fp_uv):
        stopa(f"FP{i + 1}", u, v, 0.40, 0.20, 0.25, z_leg)
    deski = {"szer": 0.12, "szczelina": 0.006, "kierunek": "x"}
    tarasy = [
        {"id": "T1", "obrys": R([(TAR_U0, TAR_V), (TAR_U1, TAR_V), (TAR_U1, -DW - 0.02), (TAR_U0, -DW - 0.02)]),
         "rzedna": Z_POMOST, "grubosc": H_POMOST,
         "nawierzchnia": "taras: deski modrzewiowe 2,5×12 na kontrlegarach 5×10 na sztorc co 0,48 m i legarach 2×5×12 "
                         "(Σ 24,5 cm, drewno UC3.2/UC4) w trzech rzędach na stopach 40×40 i wspornikach podstaw słupów; "
                         "szczelina 2 cm przy ścianie (bez połączenia z budynkiem), prześwit wentylowany ≥ 18 cm nad "
                         "żwirem na geowłókninie",
         "deski": deski, "mat_podbudowy": "DESKA_CZOLOWA", "pomost": True},
        # stopnie przy drzwiach dwuskrzydłowych (schody zewnętrzne do budynku): 4 × 0,12 m, głębokość 0,35, szer. 2,00
        # (WT 2026 § 63 ust. 3, § 64 ust. 3 — h ≤ 0,15, s ≥ 0,32, szer. ≥ 1,2)
        *[{"id": f"T{k + 2}", "obrys": R([(ST_U0, TAR_V - ST_GL * (k + 1)), (ST_U1, TAR_V - ST_GL * (k + 1)),
                                         (ST_U1, TAR_V - ST_GL * k), (ST_U0, TAR_V - ST_GL * k)]),
           "rzedna": r3(Z_POMOST - ST_H * (k + 1)), "grubosc": ST_H,
           "nawierzchnia": f"stopień {k + 1} — blok kamienny (piaskowiec) 200×35×12 na podbudowie z betonu "
                           f"(wys. {ST_H:.2f})" + ("; teren −0,50" if k == ST_N - 1 else ""),
           "mat_podbudowy": "KAMIEN_PLYTY"} for k in range(ST_N)],
        # podest przy drzwiach W (otwieranych na zewnątrz) i dwa stopnie ku płd.: 3 × 0,143 m, głęb. 0,35, szer. 1,33
        {"id": "T5", "obrys": R([(PW_U0, PW_V0), (-DW - 0.02, PW_V0), (-DW - 0.02, PW_V1), (PW_U0, PW_V1)]),
         "rzedna": Z_POMOST, "grubosc": r3(Z_POMOST - Z_TER), "nawierzchnia": "podest przy drzwiach W — płyty kamienne "
         "(piaskowiec) na podbudowie betonowej, szczelina 2 cm przy ścianie", "mat_podbudowy": "KAMIEN_PLYTY"},
        *[{"id": f"T{6 + k}", "obrys": R([(PW_U0, PW_V0 - ST_GL * (k + 1)), (-DW - 0.02, PW_V0 - ST_GL * (k + 1)),
                                         (-DW - 0.02, PW_V0 - ST_GL * k), (PW_U0, PW_V0 - ST_GL * k)]),
           "rzedna": r3(Z_POMOST - PW_H * (k + 1)), "grubosc": r3(Z_POMOST - PW_H * (k + 1) - Z_TER),
           "nawierzchnia": f"stopień {k + 1} podestu W — blok kamienny (piaskowiec), wys. " + f"{PW_H * 100:.1f} cm".replace(".", ","),
           "mat_podbudowy": "KAMIEN_PLYTY"} for k in range(2)],
    ]
    balustrady = []      # różnica poziomów pomost–teren 0,48 m < 0,50 m — balustrada niewymagana (teren ≥ −0,50 przy tarasie)
    okno = {"wyrob": "okno_PVC_3sz", "opis": "Okno PVC 3-szybowe (profil ok. 82 mm, ciepła ramka), klasa "
                                             "szczelności 4", "U_g": 0.5, "U_f": 0.95, "psi_g": 0.035,
            "b_f": 0.115, "b_s": 0.165, "g_n": 0.50}
    stolarka = {s_: dict(okno) for s_ in ("OK1", "OK2", "OK3", "OK4")}
    stolarka["OK4"].update(opis="Okno PVC stałe (nieotwierane) 210×60 między blatem a szafkami wiszącymi, 3-szybowe, szyba od "
                                "wewnątrz hartowana", b_f=0.075)
    stolarka["DZ1"] = dict(okno, opis="Drzwi tarasowe PVC przeszklone dwuskrzydłowe z zamkiem wielopunktowym na klucz, szyba "
                                      "3-szybowa bezpieczna, próg ≤ 2 cm z uszczelką EPDM", b_f=0.12)
    stolarka["DZ2"] = dict(okno, opis="Drzwi zewnętrzne PVC przeszklone jednoskrzydłowe z zamkiem, otwierane na zewnątrz, "
                                      "szyba 3-szybowa bezpieczna, próg ≤ 2 cm", b_f=0.12)
    stolarka["OP1"] = {"wyrob": "okno_polaciowe_3sz", "opis": "Okno połaciowe z profili PVC 78×140, 3-szybowe, sterowane "
                       "elektrycznie, z kołnierzem termoizolacyjnym i markizą zewnętrzną", "U_g": 0.60, "U_f": 1.30,
                       "psi_g": 0.040, "b_f": 0.095, "g_n": 0.50}
    energia = {
        "n50": 1.5, "n50_uwagi": "próba szczelności PN-EN ISO 9972 przed odbiorem (rekuperacja) — C-13",
        "osoby": 3, "pojemnosc": "srednia",
        "psi_wariant": "dobra_praktyka",
        "psi_uwagi": "izolacja ciągła: WF 160 na ścianach, WF 80 nad krokwiami, XPS pod płytą i na jej krawędzi, ciepły "
                     "montaż okien — Ψ wg „dobrej praktyki”; do potwierdzenia obliczeniem ISO 10211 detali (C-07)",
        "grunt": {"typ": "piasek", "lambda": 2.0,
                  "izolacja_obwodowa": {"typ": "pozioma", "D": 0.70, "d_n": 0.10, "lam_n": 0.034}},
        # WT 2026 § 151–152: przy kominie w środku domu żadna ściana nie leży ≥ 8 m od komina i wywiewki — czerpnia na dachu
        # (połać N przy szczycie E): dół ≥ 0,4 m nad połacią, ≥ 6 m od wywiewki kanalizacyjnej; wyrzutnia na ścianie N
        # ≥ 3 m od okna kuchni, poza strefą R290
        "wentylacja": {"centrala": {"V_nom_m3h": 200, "V_max_m3h": 250, "eta_t": 0.85, "SFP_Wh_m3": 0.30,
                                    "SEC_kWh_m2a": -38},
                       "czerpnia": [r3(CZ_UV[0] - OS), r3(CZ_UV[1] - OS), r3(top_main(CZ_UV[1]) + 0.45)],
                       "typ_czerpni": "dachowa",
                       "wyrzutnia": [r3(5.65 - OS), r3(LY + DW - OS), 2.60], "wyrzut": "poziomy", "typ_wyrzutni": "scienna",
                       "wywiewki_kanalizacyjne": [[r3(WK_UV[0] - OS), r3(WK_UV[1] - OS), r3(top_main(WK_UV[1]) + 0.50)]],
                       "uwagi": "rekuperator ok. 200 m³/h na półce technicznej nad łazienką (dostęp przez klapę rewizyjną); "
                                "czerpnia dachowa na połaci N przy szczycie E, wyrzutnia na ścianie N (≥ 3 m od okna "
                                "kuchni), wywiewka kanalizacyjna przez połać N nad łazienką; kanały nad sufitem ST2, nad "
                                "sufitem płaskim ST1 i w ruszcie instalacyjnym (PT)"},
        "ogrzewanie": {"zrodlo": "PC_R290_monoblok", "temp_zasilania": 35,
                       "uwagi": "PC powietrze–woda monoblok (dobór ok. 3–4 kW wg Φ_HL; w bibliotece dane przykładowe 7 kW), "
                                "jednostka zewn. przy ścianie N ≥ 3 m od granicy; koza — źródło uzupełniające (C-11)"},
        "cwu": {"zasobnik": "Z150A", "cyrkulacja": False,
                "uwagi": "zasobnik 150 dm³ klasy ErP A z wężownicą PC (3 osoby), krótkie przewody bez cyrkulacji"},
        "pv": {"moduly": PV_N, "P_modul_Wp": 430, "azymut": round(180 - A_DZ, 1), "nachylenie": KAT, "PR": 0.80,
               "uwagi": f"{PV_N} × 430 Wp = {PV_N * 0.43:.2f} kWp: 2 rzędy po {PV_N // 2} moduły pionowo w zachodniej części "
                        "połaci S, ≥ 0,5 m od okapu, ≥ 0,3 m od krawędzi, kalenicy i okien połaciowych; zaciski na rąbek "
                        "stojący (bez przebijania pokrycia); mikroinstalacja ≤ 6,5 kWp"},
    }
    for o in otwory:                    # C-12: okna E i W — osłony zewnętrzne (g ≤ 0,35); otwory S w cieniu zadaszenia tarasu
        if o["sciana"] in ("S0-02", "S0-04") and o["typ"] != "drzwi":
            o["oslona"] = "okiennice_zewn"
    return {
        "meta": {"nazwa": "Dom w Krzemowej Dolinie", "wersja": "0.7", "data": DATA,
                 "stadium": "model koncepcyjny 3D przed zgłoszeniem (art. 29 ust. 1 pkt 1 PB) — do PAB",
                 "lokalizacja": "dz. nr 412/189, obręb Mostki, gm. Lubrza, pow. świebodziński, woj. lubuskie (MPZP: MN1)",
                 "zrodlo": "tools/krzemowa_dolina/buduj_model.py (model parametryczny — NIE EDYTOWAĆ RĘCZNIE)",
                 "uwagi": [f"±0,00 = {ZERO_ABS:.2f} m n.p.m.: teren istniejący przy budynku 81,2–81,6, projektowany "
                           f"{ZERO_ABS + Z_TER:.2f} (−0,45) — nasyp niewysadzinowy, przy narożniku SW wykop do 0,3 m; do "
                           "potwierdzenia niwelacją i opinią geotechniczną.",
                           f"Obrys po licach elewacji {LXE:.2f} × {LYE:.2f} m = {LXE * LYE:.2f} m² ≤ 70 m² (art. 29 ust. 1 "
                           "pkt 1a PB); powierzchnia kondygnacji ≥ 60,0 m² (intensywność ≥ 0,05, MPZP § 10 pkt 3). Dom "
                           "wydłużony o 1,0 m — pokoje 1 i 2 (uwagi Inwestora z 20.12.2026).",
                           "Ściana SZ1: WF 160 od zewnątrz, OSB/3 15 od wewnątrz (tarcza, szczelność, sd ≈ 3 m — bez folii "
                           "PE), ruszt instalacyjny 25; linia odniesienia = lico konstrukcji v0.2. Ściana C (SW1) z OSB/3 "
                           "— tarcza.",
                           f"Dach DSP1 {KAT:.0f}°: blacha na rąbek na deskowaniu, WF 80 nadkrokwiowo + membrana, kontrłaty 40; okapy 0,46 "
                           f"od lica elewacji; kalenica +{Z_KAL:.2f}, okap +{Z_OKAP:.2f}. Kąt i pokrycie wg uwag Inwestora "
                           "(„40 stopni”, „blacha na rąbek antracyt”); wysokość ścian wynika z dachu tarasu wsuniętego pod okap.",
                           "Więźba płatwiowo-kleszczowa: płatew kalenicowa B5 12×20 C24, płatwie pośrednie B4/B6 GL28h "
                           f"20×24 — sufit płaski +{Z_SUFIT:.2f}; słupki 14×14 w szczytach A, D i ścianie C, nad otworami "
                           "stolce; czoła płatwi 10 cm za krawędzią połaci. Jętki 6×14, wiatrownice, oczep ciągły, łączniki "
                           "krokwiowe i kotwy podwalin — w PT, nie modelowane.",
                           "Posadowienie: płyta ŻB 20 cm na XPS 2×10 i pospółce 30 cm, krawędź XPS 10, opaska "
                           "przeciwmrozowa XPS 10 × 0,70 m (PN-EN ISO 13793 — wymiarowanie w PT), docięta wokół trzonów stóp "
                           "tylnych tarasu. Wariant do potwierdzenia opinią geotechniczną.",
                           "Taras zadaszony — obiekt odrębny od budynku (art. 29 ust. 1 pkt 22 lit. b PB: zgłoszenie): pomost "
                           f"{TAR_U1 - TAR_U0:.2f} × {-DW - 0.02 - TAR_V:.2f} m = {(TAR_U1 - TAR_U0) * (-DW - 0.02 - TAR_V):.1f} m² "
                           f"+ stopnie, dach DS2 {2 * OKE + LX:.2f} × {TAR_DACH_V0 - TAR_DACH_V1:.2f} m ({TAR_KAT:.0f}°, połać "
                           f"{(2 * OKE + LX) * (TAR_DACH_V0 - TAR_DACH_V1) / math.cos(math.radians(TAR_KAT)):.1f} m² ≤ 50 m²); "
                           "bez połączeń z budynkiem (pomost 2 cm, dach 3 cm od deskowania — szczelina pod okapem domu, "
                           f"osłonięta obróbką mocowaną tylko do ściany). Słupy SL11–SL18 14×14 od +{Z_SL_TAR:.2f} na podstawach "
                           f"SL19–SL26 z trzonów stóp FS (przednie 125×125×30 i 135×135×30, tylne skrajne 160×60×30, tylne środkowe 220×60×50 ŻB, spód −1,40); belka czołowa "
                           f"B1 (spód +{TAR_Z_B1:.2f}), tylna B7 (spód +{Z_B7:.2f}); belki poprzeczne 14×18 w każdej ramie (B2, "
                           "B3, B8, B9); zastrzały 10×10 — w wizualizacji i obliczeniach; tarcza deskowania dachu; kotwienie na "
                           "ssanie. Stopy tylne leżą w strefie 1:1 krawędzi płyty domu — wykonać je przed nasypem i płytą. "
                           "Na połaci płd. domu płotki przeciwśniegowe (śnieg zsuwający się na zadaszenie).",
                           "Pokój 2: okno E usunięte na życzenie Inwestora, okno S leży pod zadaszeniem tarasu (nie spełnia "
                           "§ 12 WT 2026) — oświetlenie dzienne 1:8 zapewniają dwa okna połaciowe OP1 78×140 w połaci płd.",
                           "Koza i komin w środku domu (uwagi Inwestora), w pasie między płatwiami B5 i B6 — lico komina "
                           "≥ 0,30 m od drewna (WT 2026 § 277 ust. 4); ścianka łazienki za kozą z okładziną niepalną (≥ 25 mm "
                           "tynku lub równoważna, § 277 ust. 3) na szer. ≥ 1,2 m; koza z zamkniętą komorą spalania i powietrzem "
                           "z zewnątrz, na cokole niepalnym, pas A1fl 0,5 m przed drzwiczkami; ogrzewanie podstawowe: pompa "
                           "ciepła + rekuperacja + PV.",
                           "Sufity: skosy od ścian do płatwi pośrednich, między płatwiami płaski (boazeria na dolnej krawędzi "
                           "płatwi); łazienka — strop ST2 na +2,70 z półką techniczną nad nim (możliwa antresola / schowek — "
                           "do decyzji Inwestora); ścianki S0-07 i S0-08 pod płatwią B6 — szczelina ≥ 25 mm, mocowanie "
                           "przesuwne."]},
        "uklad": {"zero_abs": ZERO_ABS, "azymut_osi_y": round(-A_DZ, 2)},
        "osie": {"x": {"A": 0.0, "B": r3(U_B - OS), "C": r3(U_C - OS), "D": r3(LX - 2 * OS)},
                 "y": {"1": r3(TAR_SL_V - OS), "2": 0.0, "4": r3(V_POK - OS), "6": r3(V_LAZ - OS), "7": r3(LY - 2 * OS)}},
        "kondygnacje": [{"id": "P0", "nazwa": "Parter", "rzedna": 0.0, "wys_kondygnacji": r3(Z_SUFIT + 0.015),
                         "wys_w_swietle": Z_SUFIT, "podloga": "POD-0"}],
        "materialy": MAT, "przegrody": PRZ, "sciany": sciany, "otwory": otwory, "pomieszczenia": pom,
        "stropy": stropy, "dachy_spadziste": [dach, dach_t], "slupy": slupy, "belki": belki,
        "fundamenty": {"typ": "plyta", "elementy": fund}, "tarasy": tarasy, "balustrady": balustrady,
        "stolarka": stolarka, "energia": energia,
    }


# ------------------------------------------------------------------------------------------------ działka
GEO0 = (5526665.31, 5791308.94)      # narożnik SW działki 412/189 (PL-2000 strefa 5) = (0, 0) układu działki
DZ_OBRYS = [(5526665.31, 5791308.94), (5526707.92, 5791315.13), (5526706.39, 5791326.34), (5526699.84, 5791343.06),
            (5526693.36, 5791345.89), (5526662.84, 5791333.94)]
# kabel elektroenergetyczny nN (mapa DXF: warstwa GULEPR, opis „eN”; złącze „e” w narożniku SE) — linii SN brak
LINIA_NN = [[(5526633.75, 5791323.28), (5526640.05, 5791326.17), (5526661.89, 5791334.67), (5526679.85, 5791341.99),
             (5526692.74, 5791346.54), (5526696.79, 5791344.66), (5526700.72, 5791342.85), (5526702.24, 5791338.59),
             (5526706.17, 5791328.42), (5526707.88, 5791319.71), (5526708.71, 5791315.15), (5526709.07, 5791306.41),
             (5526708.51, 5791300.81), (5526707.7, 5791287.79)]]
RZEDNE = [(5526720.23, 5791365.22, 82.8), (5526705.23, 5791365.23, 82.2), (5526690.21, 5791365.24, 81.3),
          (5526675.24, 5791365.23, 81.7), (5526660.12, 5791363.76, 84.3), (5526645.25, 5791350.22, 84.2),
          (5526660.24, 5791350.23, 84.7), (5526675.24, 5791350.23, 81.8), (5526690.21, 5791350.24, 81.4),
          (5526705.22, 5791350.22, 81.9), (5526705.26, 5791335.23, 81.2), (5526690.23, 5791335.22, 81.2),
          (5526675.23, 5791335.23, 81.3), (5526660.23, 5791335.24, 85.2), (5526645.22, 5791335.25, 84.5),
          (5526645.21, 5791320.23, 84.7), (5526660.23, 5791320.2, 85.7), (5526674.99, 5791319.82, 83.5),
          (5526690.2, 5791320.22, 81.2), (5526705.22, 5791320.22, 81.2), (5526720.17, 5791320.22, 81.3),
          (5526735.23, 5791320.23, 81.8), (5526735.21, 5791305.23, 80.8), (5526720.23, 5791305.22, 80.6),
          (5526705.22, 5791305.25, 80.5), (5526690.21, 5791305.24, 81.2), (5526675.22, 5791305.23, 83.5),
          (5526660.23, 5791305.22, 85.8), (5526645.2, 5791305.25, 84.8), (5526645.24, 5791290.23, 85.0),
          (5526659.53, 5791291.37, 85.8), (5526676.85, 5791291.28, 83.2), (5526689.29, 5791290.43, 81.2),
          (5526704.64, 5791291.06, 80.5), (5526719.29, 5791290.36, 80.6), (5526734.44, 5791290.42, 80.7),
          (5526682.73, 5791324.76, 81.3), (5526678.84, 5791321.47, 82.0), (5526673.37, 5791321.87, 83.3),
          (5526669.49, 5791328.09, 83.4), (5526668.39, 5791334.25, 83.6), (5526684.82, 5791339.15, 81.2),
          (5526672.88, 5791334.24, 81.3), (5526674.66, 5791328.84, 81.4), (5526675.39, 5791325.45, 81.5),
          (5526681.85, 5791333.04, 81.2)]
# położenie domu (uwagi Inwestora z 20.12.2026 na KD-PZT-01): przy granicy z drogą 412/15, ściany równolegle do tej granicy;
# lico ściany N 4,05 m od granicy (linia zabudowy 4,0 m), lico ściany W ≥ 12 m od granicy zachodniej, poza stopą skarpy
A_DZ = math.degrees(math.atan2(5791345.89 - 5791333.94, 5526693.36 - 5526662.84))   # obrót domu: 21,38°
DOM_SW = (12.121, 19.497)   # linia odniesienia SW domu w układzie działki
# układ pomocniczy zagospodarowania (zjazd, postój, odpady, zbiornik) — równoległy do granicy płd., bez zmian od v0.3
A_ZAG = math.degrees(math.atan2(5791315.13 - 5791308.94, 5526707.92 - 5526665.31))
ZAG_SW = (21.9, 12.4)
SD_UV = (LX + DW + 0.40, TAR_V - 0.60)      # studzienka deszczowa SD1 przy narożniku SE tarasu
NIECKA = (9.5, -12.6, 15.5, -9.5)           # niecka chłonna NC-SE (u, v) 6,0 × 3,1 m
ROW_W = [(-2.65, 8.4), (-2.65, -5.6), (0.6, -8.3), (9.5, -10.9)]   # niecka przechwytująca NC-W: wzdłuż skarpy do NC-SE

def loc(p):
    return [round(p[0] - GEO0[0], 2), round(p[1] - GEO0[1], 2)]


# drogi wewnętrzne (mapa DXF, warstwa GESDZI): 412/7 od E (zjazd), 412/15 od N (10 m) — linie zabudowy 4 m (MPZP § 10 pkt 2)
DR_412_7 = [(5526708.85, 5791284.95), (5526707.14, 5791287.6), (5526706.63, 5791291.13), (5526707.25, 5791295.15),
            (5526708.25, 5791306.74), (5526707.92, 5791315.13), (5526706.39, 5791326.34), (5526699.84, 5791343.06),
            (5526693.36, 5791345.89), (5526687.19, 5791354.21), (5526705.82, 5791361.51), (5526719.91, 5791367.03),
            (5526725.94, 5791358.66), (5526711.99, 5791353.19), (5526709.2, 5791346.6), (5526716.14, 5791328.87),
            (5526717.15, 5791321.46), (5526717.89, 5791316.01), (5526718.26, 5791306.51), (5526717.18, 5791293.96),
            (5526716.75, 5791291.15), (5526718.31, 5791288.74), (5526719.92, 5791286.56)]
DR_412_15 = [(5526632.8, 5791332.92), (5526649.95, 5791339.62), (5526668.57, 5791346.92), (5526687.19, 5791354.21),
             (5526693.36, 5791345.89), (5526662.84, 5791333.94), (5526636.44, 5791323.61)]   # część zach. — orientacyjnie
MPZP_MN1 = {"symbol": "MN1", "uchwala": "XXXV/286/22 Rady Gminy Lubrza z 27.06.2022",
            "linia_zabudowy": 4.0, "max_udzial_zabudowy": 0.60, "min_udzial_pbc": 0.30, "intensywnosc": [0.05, 0.60],
            "max_wysokosc": 12.0, "max_kondygnacji": 2, "dach_kat": [[0.0, 45.0]],
            "dach": "kąt połaci ≤ 45° (§ 10 pkt 9; nie dotyczy połaci nad tarasami i wejściami — § 6 ust. 2), "
                    "pokrycie: czerwień, brąz, szarość, czerń (§ 6 ust. 1 pkt 1 lit. b)",
            "min_miejsc_postojowych": 1}


def _uklad(sw, kat):
    ca, sa = math.cos(math.radians(kat)), math.sin(math.radians(kat))
    return lambda u, v: [round(sw[0] + ca * u - sa * v, 2), round(sw[1] + sa * u + ca * v, 2)]


P = _uklad(DOM_SW, A_DZ)            # (u, v) linii odniesienia budynku → układ działki
PZ = _uklad(ZAG_SW, A_ZAG)          # (u, v) zagospodarowania (zjazd, postój, odpady, zbiornik) → układ działki


def PR(pts):
    return [P(u, v) for u, v in pts]


def PZR(pts):
    return [PZ(u, v) for u, v in pts]


def prost(u0, v0, u1, v1, uklad=PR):
    return uklad([(u0, v0), (u1, v0), (u1, v1), (u0, v1)])


def pas(pts, szer):
    """Pas (dojście) o szerokości `szer` wzdłuż łamanej w układzie działki — obrys."""
    from shapely.geometry import LineString
    from shapely.geometry.polygon import orient
    g = orient(LineString(pts).buffer(szer / 2, cap_style=2, join_style=2), 1.0)
    return [[round(x, 2), round(y, 2)] for x, y in list(g.exterior.coords)[:-1]]


def u_gr_E(v):
    """u granicy z drogą 412/7 (odcinek od narożnika E do narożnika NE działki) w układzie zagospodarowania."""
    return 19.70 - (v - 2.19) * (4.08 / 17.49)


def teren_projektowany():
    """Rzędne terenu projektowanego (H m n.p.m.): opaska −0,45 (spadek ≥ 2 % od budynku), stopnie −0,50, niecki."""
    import numpy as np
    from scipy.interpolate import LinearNDInterpolator
    ist = np.array([loc(p) + [p[2]] for p in RZEDNE], float)
    F = LinearNDInterpolator(ist[:, :2], ist[:, 2])
    H = lambda z: round(ZERO_ABS + z, 2)                      # noqa: E731
    pts = []
    e0, e1 = -DW - 0.50, LX + DW + 0.50                        # krawędź opaski żwirowej 0,5 m
    f0, f1 = -DW - 0.50, LY + DW + 0.50
    for u in (e0, 2.5, 5.0, 7.5, e1):
        pts += [(u, f1, H(Z_TER)), (u, f0, H(Z_TER))]
    for v in (1.5, 3.2, 5.0):
        pts += [(e0, v, H(Z_TER)), (e1, v, H(Z_TER))]
    pts += [(PW_U0 - 0.1, v, H(Z_TER)) for v in (PW_V0 - 0.8, PW_V0, PW_V1)]
    for u in (-0.6, 1.5, 3.0, 4.5, 6.0, 8.0, LX + 0.6):        # pod pomostem i przed tarasem (stopnie do −0,50)
        pts += [(u, -1.6, H(Z_TER)), (u, -3.2, H(Z_TER)), (u, TAR_V - 0.70, H(-0.50))]
    g1, h0, h1 = LX + 3.0, TAR_V - 2.10, LY + 3.0              # pierścień: −0,52 / przed tarasem −0,54 (spadek ≥ 2 %)
    for u in (0.5, 3.5, 6.0, 8.5, g1):
        pts += [(u, h1, H(-0.52))]
    for u in (2.5, 4.5, 7.0, g1):
        pts += [(u, h0, H(-0.54))]
    for v in (-3.0, 0.0, 3.2, 6.0):
        pts += [(g1, v, H(-0.52))]
    # niecka przechwytująca u podnóża skarpy: dno −0,78 → −0,92, krawędź od strony domu −0,52, styk ze skarpą — teren istn.
    dl = [0.0]
    for (a0, b0), (a1, b1) in zip(ROW_W, ROW_W[1:]):
        dl.append(dl[-1] + math.hypot(a1 - a0, b1 - b0))
    for i, ((a0, b0), (a1, b1)) in enumerate(zip(ROW_W, ROW_W[1:])):
        L = dl[i + 1] - dl[i]
        n = max(2, math.ceil(L / 2.5))
        tu, tv = (a1 - a0) / L, (b1 - b0) / L
        for k in range(n + (i == len(ROW_W) - 2)):
            t = k / n * L
            u, v = a0 + tu * t, b0 + tv * t
            pts.append((u, v, H(-0.78 - 0.14 * (dl[i] + t) / dl[-1])))
            pts.append((u - tv * 0.75, v + tu * 0.75, H(-0.52)))          # lewa strona kierunku A→D = strona domu
            if (i, k) != (0, 0):
                q = P(u + tv * 1.5, v - tu * 1.5)
                pts.append((u + tv * 1.5, v - tu * 1.5, round(max(float(F(*q)), H(-0.55)), 2)))
    n0, m0, n1, m1 = NIECKA
    pts += [(n1, m0, H(-0.60)), (n1, m1, H(-0.58)), (n0 + 1.5, m1, H(-0.56)), (n0, m0, H(-0.58)),
            ((n0 + n1) / 2, (m0 + m1) / 2, H(-0.92))]          # niecka chłonna
    zag = [(u, v, H(-0.52 if u < 15 else z1)) for u in (10.0, 12.5, 15.0, u_gr_E(8.4) - 0.2)
           for v, z1 in ((8.4, -0.56), (10.9, -0.58))]         # miejsce postojowe i zjazd (spadek do drogi)
    return [P(u, v) + [h] for u, v, h in pts] + [PZ(u, v) + [h] for u, v, h in zag]


def linia_zabudowy():
    """Nieprzekraczalne linie zabudowy 4,0 m od dróg wewnętrznych 412/7 i 412/15 (wewnątrz działki)."""
    from shapely.geometry import LineString, Polygon
    pl = Polygon([loc(p) for p in DZ_OBRYS])
    gr = LineString([loc(p) for p in DZ_OBRYS[1:]])            # od narożnika SE przez E i N do narożnika NW
    out = []
    for side in ("left", "right"):
        off = gr.parallel_offset(4.0, side, join_style=2)
        if off.is_empty:
            continue
        g = off.intersection(pl)
        geoms = getattr(g, "geoms", [g])
        cand = max(geoms, key=lambda x: x.length)
        if cand.length > 20 and pl.contains(cand.interpolate(0.5, normalized=True)):
            c = list(cand.coords)
            for i0, i1 in ((0, 1), (-1, -2)):                  # przedłużenie końców do granic działki
                (x0, y0), (x1, y1) = c[i0], c[i1]
                d = math.hypot(x0 - x1, y0 - y1)
                ext = LineString([(x0, y0), (x0 + (x0 - x1) / d * 15, y0 + (y0 - y1) / d * 15)])
                hit = ext.intersection(pl.exterior)
                if not hit.is_empty:
                    pt = min(getattr(hit, "geoms", [hit]), key=lambda g: g.distance(ext.interpolate(0)))
                    c[i0] = (pt.x, pt.y)
            out = [[round(x, 2), round(y, 2)] for x, y in c]
    return out


def dzialka() -> dict:
    from shapely.geometry import Polygon
    from shapely.geometry.polygon import orient
    a = A_DZ
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    t = [round(DOM_SW[0] + ca * OS - sa * OS, 3), round(DOM_SW[1] + sa * OS + ca * OS, 3)]
    e0, e1, f0, f1 = -DW, LX + DW, -DW, LY + DW
    uE = u_gr_E
    utw = [
        # podjazd 3,0 m (WT 2026 § 13 ust. 4 — dojazd do urządzeń wymagających dojazdu ≥ 3 m)
        {"id": "U1", "obrys": PZR([(9.5, 8.4), (uE(8.4), 8.4), (uE(11.4), 11.4), (9.5, 11.4)]), "spadek": 0.02, "etykieta": "",
         "nawierzchnia": "zjazd z drogi wewnętrznej 412/7 (szer. 3,0 m) i miejsce postojowe — kostka betonowa 8 cm na "
                         "podbudowie, spadek w stronę drogi i trawnika"},
        {"id": "U2", "obrys": pas([P(ST_U0, V_DOJ), P(12.2, V_DOJ), PZ(9.5, 9.9)], 1.20), "spadek": 0.02, "etykieta": "dojście",
         "nawierzchnia": "dojście z miejsca postojowego do stopni tarasu — płyty betonowe 50×50 na podsypce, szer. 1,2 m"},
        {"id": "U4", "obrys": prost(11.6, 11.4, 12.6, 15.1, PZR), "spadek": 0.02, "etykieta": "",
         "nawierzchnia": "dojście do miejsca na odpady — płyty betonowe pełne, bez progów (WT 2026 § 19 ust. 4)"},
        {"id": "U5", "obrys": prost(11.5, 15.1, 13.0, 16.4, PZR), "spadek": 0.01,
         "nawierzchnia": "stanowisko pojemników na odpady — płyty betonowe, osłona zadaszona"},
        {"id": "U6", "obrys": prost(7.4, f1 + 0.50, 8.4, f1 + 0.95), "spadek": 0.0,
         "nawierzchnia": "fundament jednostki zewn. pompy ciepła na wibroizolacji"},
        {"id": "U7", "obrys": prost(TAR_U0, TAR_V, TAR_U1, f0 - 0.02), "spadek": 0.02, "etykieta": "",
         "nawierzchnia": "żwir pod pomostem tarasu"},
    ]
    # dojście kończy się na krawędzi podjazdu i miejsca postojowego (bez zachodzenia na nie)
    u1, u2 = (next(u for u in utw if u["id"] == i) for i in ("U1", "U2"))
    czesci = Polygon(u2["obrys"]).difference(Polygon(u1["obrys"]))
    u2["obrys"] = [[round(x, 2), round(y, 2)]
                   for x, y in orient(max(getattr(czesci, "geoms", [czesci]), key=lambda g: g.area)).exterior.coords[:-1]]
    kd = {"dn": 110, "material": "PVC-U", "spadek": 0.01}
    return {
        "uklad": {"przesuniecie": t, "obrot": round(a, 3),
                  "uwagi": f"układ działki: PL-2000/5 minus ({GEO0[0]}, {GEO0[1]}); rzędne PL-EVRF2007-NH — mapa do celów "
                           "projektowych GK.V.6640.1655.2026 z 24.11.2026 (DXF, ark. 5.174.24.17.4.1)"},
        "mapa": {"tytul": "MAPA DO CELÓW PROJEKTOWYCH GK.V.6640.1655.2026",
                 "opis": "Podkład: mapa do celów projektowych z 24.11.2026, nr ewid. GK.V.6640.1655.2026 (PODGiK "
                         "Świebodzin), arkusz 5.174.24.17.4.1, skala 1:500, układ PL-2000/5, wysokości PL-EVRF2007-NH; "
                         "służebności: brak, uzgodnienia ZUDP: brak. Treść mapy w zakresie: granice, drogi 412/7 "
                         "i 412/15, rzędne, kabel nN."},
        "dzialka": {"nr": "412/189", "obreb": "Mostki (gm. Lubrza)", "pow": 1200,
                    "obrys": [loc(p) for p in DZ_OBRYS], "mpzp": MPZP_MN1},
        "opisy_legendy": {"rozgraniczajaca": "granica działki drogi wewnętrznej (PN-B-01027 poz. 2.5)",
                          "zjazd": "zjazd z drogi wewnętrznej na działce nr 412/7",
                          "taras": "taras naziemny — deski modrzewiowe na legarach",
                          "niecka_chlonna": "niecka chłonna — ogród deszczowy"},
        "droga": {"symbol": "412/7", "nazwa": "droga wewnętrzna dz. 412/7 (KDW)", "nawierzchnia": "do ustalenia (mapa: brak)",
                  "linie_rozgraniczajace": [loc(p) for p in DR_412_7]},
        "zjazd": {"obrys": PZR([(uE(8.4), 8.4), (uE(8.4) + 3.0, 7.4), (uE(11.4) + 3.0, 12.4), (uE(11.4), 11.4)]),
                  "szer": 3.0, "nawierzchnia": "kostka betonowa 8 cm, skosy 1,0 m — do krawędzi jezdni (orientacyjnie)",
                  "decyzja": "droga wewnętrzna — zgoda właściciela / współwłaścicieli dz. 412/7 (nie u.d.p. art. 29); D-06",
                  "opis": "zjazd indywidualny z drogi wewnętrznej 412/7"},
        "sasiedzi": [{"nr": "412/15", "obrys": [loc(p) for p in DR_412_15],
                      "opis": "droga wewnętrzna 412/15 (KDW, szer. 10 m) — „Osiedle Krzemowa Dolina”"}],
        "linia_zabudowy": linia_zabudowy(),
        "teren": {"punkty": [loc(p) + [p[2]] for p in RZEDNE], "warstwice_co": 0.5,
                  "punkty_projektowane": teren_projektowany(), "w_widokach": "projektowany",
                  "uwagi": "teren projektowany: nasyp niewysadzinowy wokół budynku do −0,45 (81,35), spadek ≥ 2 % od "
                           "budynku; pierwszy poziom wodonośny ≤ 1 m p.p.t. (ONGEO) — ZWG do ustalenia w opinii"},
        "utwardzenia": utw,
        "zielen": [{"id": "Z1", "obrys": [loc(p) for p in DZ_OBRYS], "typ": "trawnik"}],
        "miejsca_postojowe": [{"id": "MP1", "obrys": prost(9.5, 8.4, 14.5, 10.9, PZR), "typ": "zewn"}],     # ≥ 3 m od 412/7 (§ 16)
        "odpady": {"obrys": prost(11.5, 15.1, 13.0, 16.4, PZR),
                   "opis": "osłona zadaszona na 3 pojemniki 120–240 l (segregacja), ściany ażurowe z drewna "
                           "zabezpieczonego ogniochronnie do klasy B-s1,d0 (WT 2026 § 19 ust. 2 pkt 1); ≥ 10 m od okien "
                           "i drzwi, ≥ 3 m od granicy; dojście z płyt pełnych z podjazdu"},
        "uzbrojenie": {
            "istniejace": [{"branza": "en", "linia": [loc(p) for p in LINIA_NN[0]],
                            "opis": "kabel elektroenergetyczny nN (GESUT „eN”), przebieg wzdłuż granicy N/E poza działką; "
                                    "złącze „e” w narożniku SE — pas 15 m z MPZP § 17 nie dotyczy (brak linii SN)"}],
            "projektowane": [
                {"branza": "en", "linia": [PZ(19.1, -8.7), PZ(18.4, -2.6)] + PR([(17.5, -7.6), (11.6, -7.6), (11.6, 0.8), (e1, 0.8)]),
                 "opis": "kabel nN od złącza „e” (narożnik SE) do rozdzielnicy RB — wg warunków przyłączenia Enea"},
                {"branza": "woda", "linia": PR([(26.1, 5.0), (13.5, 9.6), (3.7, 9.6), (3.7, f1)]),
                 "opis": "przyłącze wodociągowe PE 40 z sieci w dz. 412/7 (decyzja 220/2025 — sieć do naniesienia na "
                         "mapę), wodomierz w budynku — wg warunków gminy/ZGK"},
                {"branza": "kan_sanit", "linia": PR([(5.3, f1), (5.3, 7.9), (12.3, 7.9)]) + [PZ(8.9, 8.0), PZ(15.75, 3.5)],
                 "dn": 160, "material": "PVC-U", "spadek": 0.015,
                 "opis": "kanalizacja sanitarna PVC 160 do szczelnego zbiornika SZ (MPZP § 19 — wyłącznie zbiorniki "
                         "bezodpływowe), studzienki SR1 i SR2 na załamaniach"},
                {"branza": "kan_deszcz", "linia": PR([(SD_UV[0], f1), SD_UV, (11.2, NIECKA[3])]), **kd,
                 "opis": "kanalizacja deszczowa: rury spustowe domu NE i SE oraz zadaszenia tarasu → studzienka SD1 → "
                         "niecka chłonna NC-SE (rynny ze spadkiem ku wsch.)"},
            ],
            "obiekty": [
                {"id": "SZ", "xy": PZ(15.75, 2.5), "wym": [2.5, 2.0],
                 "opis": "szczelny zbiornik bezodpływowy na ścieki 8–10 m³ (D-09): ≥ 5 m od okien i drzwi, ≥ 2 m od "
                         "granicy; zabezpieczony przed wyporem (dociążenie/kotwienie wg opinii geotechnicznej), "
                         "odpowietrzenie ≥ 0,5 m nad terenem przy wschodniej krawędzi zbiornika, ≥ 8 m od czerpni (WT 2026 § 28, § 151); opróżnianie z drogi 412/7 (≈ 2,6 m od "
                         "granicy, wąż ≤ 10 m)"},
                {"id": "SR1", "xy": P(12.3, 7.9), "opis": "studzienka rewizyjna kanalizacji sanitarnej Ø425"},
                {"id": "SR2", "xy": PZ(8.9, 8.0), "opis": "studzienka rewizyjna kanalizacji sanitarnej Ø425"},
                {"id": "SD1", "xy": P(*SD_UV), "opis": "studzienka deszczowa Ø315 z osadnikiem (włączenie rur spustowych)"},
                {"id": "PC-JZ", "xy": P(7.9, f1 + 0.72), "wym": [1.0, 0.45], "strefa_r": 1.0,
                 "opis": "jednostka zewn. pompy ciepła powietrze–woda (monoblok R290) przy ścianie N, ≥ 3 m od granicy; "
                         "strefa R290 1,0 m bez otworów i studzienek"},
                {"id": "ZK", "xy": PZ(19.1, -8.7), "opis": "złącze kablowe „e” (istn., mapa DXF) — punkt przyłączenia nN"},
            ]},
        "retencja": {"rozsaczanie": {"typ": "niecka", "obrys": prost(*NIECKA), "glebokosc": 0.30, "V": 5.6,
                                     "opis": "niecka chłonna NC-SE (ogród deszczowy) 18,6 m², głęb. 0,30 m — wody z dachów "
                                             "≈ 134 m² (dom 86, taras 48); ≥ 3 m od fundamentów, ≥ 2 m od granic; dno ≥ 1 m nad "
                                             "ZWG do potwierdzenia w opinii geotechnicznej, w razie wysokiej wody — zbiornik "
                                             "z przelewem"}},
        "odwodnienia": [
            {"id": "OP", "typ": "opaska_zwirowa", "szer": 0.50,
             "linia": PR([(e0, f0), (e0, f1), (e1, f1), (e1, f0)]),
             "opis": "opaska żwirowa 0,5 m na geowłókninie wokół budynku (od płd. — żwir pod pomostem tarasu), spadek "
                     "terenu ≥ 2 % od budynku"},
            {"id": "NC-W", "typ": "niecka", "linia": PR(ROW_W), "szer": 1.2, "spadek": 0.005,
             "odbiornik": "niecka chłonna NC-SE",
             "opis": "niecka trawiasta przechwytująca spływ ze skarpy zachodniej i południowo-zachodniej, głęb. ≈ 0,3 m, ≈ 1,9 m "
                     "od ściany W, dno ze spadkiem 0,5 % do niecki NC-SE; skarpa ponad niecką ≤ 1:1,5, obsiana"},
        ],
        "obszar_oddzialywania": {"opis": "Obszar oddziaływania obiektu mieści się w granicach działki 412/189 (art. 3 pkt 20 PB): "
                                         "ściany 4,05 m od granicy z drogą wewnętrzną 412/15 i ≥ 11,8 m od pozostałych granic "
                                         "(WT: 4 m z oknami; od działek budowlanych ≥ 12 m), zbiornik bezodpływowy ≥ 2 m od "
                                         "granicy, wody opadowe zagospodarowane na działce."},
    }


WIZ = "projekt/krzemowa_dolina/wizualizacja"     # wizualizacje fotorealistyczne (tools/krzemowa_dolina/wizualizacja.py)


# historia robocza (git): 0 model z koncepcji 06.12 · 1 więźba płatwiowa 07.12 · 2 deski, wizualizacje 07.12 ·
# 3 korekty po audycie 08.12 — na arkuszach do przekazania jedno wydanie
REWIZJE = [["0", "Koncepcja — wydanie", "2026-12-08"],
           ["1", "Taras zadaszony na całą szerokość elewacji płd. (obiekt odrębny)", "2026-12-12"],
           ["2", "Korekty wg WT: drzwi łazienki, okno W, drzwi wejściowe, stopnie", "2026-12-18"],
           ["3", "Zmiana wymiarów budynku, taras 4,0 m, okna i drzwi", "2026-12-27"],
           ["4", "Dach 40° i blacha antracytowa, wyższe ściany, okno kuchni", DATA]]
UWAGI_AR = ["±0,00 = 81,80 m n.p.m. (PL-EVRF2007-NH) = poziom posadzki parteru; teren projektowany przy budynku "
            "−0,45 (81,35).",
            "Siatka osi A–D / 1–7: osie ścian szkieletowych (osie słupków 6×14); lico elewacji 0,273 m na zewnątrz osi.",
            "Izolacyjność cieplna przegród i charakterystyka energetyczna — wg części opisowej.",
            "Opracowanie koncepcyjne — nie stanowi projektu budowlanego ani wykonawczego."]


# podmiana uwag domyślnych generatora PZT (teksty projektu referencyjnego) — lamela.views.site._zastap_uwagi
UWAGI_PZT = {
    "Układ współrzędnych:": f"Układ współrzędnych: lokalny układ działki (x → wschód, y → północ, początek w narożniku A "
                            f"= SW); PL-2000/5: Y = x + {GEO0[0]:.2f}, X = y + {GEO0[1]:.2f}.",
    "Obrys budynku —": "Obrys budynku — lico zewnętrzne deskowania elewacji parteru (1,0 m nad terenem); okapy dachu "
                       "— przewieszenia (PN-B-01027 poz. 1.6). Taras zadaszony — obiekt odrębny od budynku (art. 29 "
                       "ust. 1 pkt 22 lit. b PB), poza powierzchnią zabudowy budynku.",
    "Wody opadowe zagospodarowane": "Wody opadowe zagospodarowane w granicach działki: rury spustowe → studzienka SD1 "
                                    "→ kolektor kd → niecka chłonna NC-SE; spływ ze skarpy W przechwytuje niecka NC-W; "
                                    "brak spływu na drogi 412/7 i 412/15 (WT § 28–29).",
    "Wymiary i rzędne szczegółowe": "Wymiary i rzędne szczegółowe — rys. KD-PZT-02; uzbrojenie i koordynacja sieci — "
                                    "rys. KD-PZT-03.",
    "Rzędne terenu istniejącego": "Rzędne terenu istniejącego — z mapy do celów projektowych; projektowanego — "
                                  "opaska przy budynku −0,45 (81,35), spadek "
                                  "≥ 2 % od budynku; kierunki spływu na trawnikach — wg interpolacji terenu projektowanego.",
    "Wody opadowe z nawierzchni i dachów": "Wody opadowe z nawierzchni i dachów — na teren własny, do niecek NC-SE "
                                           "i NC-W (WT § 28 ust. 2); bez zmiany spływu na działki sąsiednie (WT § 29) "
                                           "i drogi wewnętrzne.",
    "Przyłącza w granicach działki": "Przyłącza w granicach działki nie podlegają naradzie koordynacyjnej ZUD "
                                     "(PGiK art. 28b); odcinki w drodze wewnętrznej 412/7 — za zgodą jej właściciela, "
                                     "trasy wg warunków przyłączenia (Enea, ZGK).",
    "Wody opadowe: rury spustowe": "Wody opadowe: rury spustowe → studzienka SD1 (osadnik) → kolektor kd "
                                   "→ niecka chłonna NC-SE (rozsączanie); ścieki bytowe → ks → zbiornik bezodpływowy "
                                   "SZ (MPZP § 19).",
}


def arkusze_pzt() -> dict:
    return {
        "wspolne": {"pracownia": "", "pracownia_adres": "", "inwestor": "", "wydanie": True,
                    "obiekt": "Dom w Krzemowej Dolinie — budynek mieszkalny jednorodzinny z zagospodarowaniem działki",
                    "lokalizacja": None, "kategoria": "I", "stadium": "KONCEPCJA",
                    "branza": "ZAGOSPODAROWANIE TERENU", "prefiks_nr": "KD-PZT", "data": DATA, "rewizja": "4",
                    "rewizje": [["0", "Koncepcja zagospodarowania — wydanie", "2026-12-08"],
                                ["1", "Taras zadaszony przed elewacją płd.; kolektor deszczowy i dojście", "2026-12-12"],
                                ["2", "Korekty wg WT: stopnie, podjazd 3,0 m, czerpnia, miejsce postojowe", "2026-12-18"],
                                ["3", "Nowe usytuowanie budynku, taras 4,0 m, dojścia i odwodnienie", "2026-12-27"],
                                ["4", "Dach 40°, wysokość budynku", DATA]],
                    "skala": 500, "format": "auto", "pismo_min": 2.5,
                    "plik_tomu": "tom_PZT.pdf", "tytul_tomu": "Dom w Krzemowej Dolinie — zagospodarowanie działki",
                    "uwagi": ["MPZP: uchwała XXXV/286/22 Rady Gminy Lubrza, teren MN1 — parametry wg wypisu i wyrysu.",
                              "Przebiegi przyłączy orientacyjne — do ustalenia wg warunków przyłączenia (Enea, ZGK)."]},
        "arkusze": [
            {"nr": "KD-PZT-01", "tytul": "PLAN ZAGOSPODAROWANIA DZIAŁKI", "typ": "pzt_plan", "skala": 500,
             "opcje": {"podklad": True, "warstwice": True, "pikiety_co": 6.0, "linia_plyt": "PUNKTOWA",
                       "uwagi_zastap": UWAGI_PZT}},
            {"nr": "KD-PZT-02", "tytul": "PLAN SZCZEGÓŁOWY — WYMIARY I RZĘDNE", "typ": "pzt_szczegoly", "skala": 200,
             "opcje": {"warstwice": True, "warstwice_projektowane": False, "uwagi_zastap": UWAGI_PZT}},
            {"nr": "KD-PZT-03", "tytul": "RYSUNEK KOORDYNACYJNY UZBROJENIA TERENU", "typ": "pzt_uzbrojenie", "skala": 200,
             "opcje": {"tabele": "kolumna", "uwagi_zastap": UWAGI_PZT,
                       "odleglosci_min": {"w-ks": [1.50, "praktyka projektowa"], "w-kd": [1.50, "praktyka projektowa"],
                                          "w-e": [0.50, "N SEP-E-004:2014"], "ks-kd": [1.00, "praktyka projektowa"],
                                          "drzewo": [2.00, "od pnia — praktyka projektowa"]},
                       "retencja_min": {"budynek": 3.0, "granica": 2.0, "drzewo": 1.0}}},
        ],
    }


def arkusze() -> dict:
    return {
        "wspolne": {"obiekt": "Dom w Krzemowej Dolinie — budynek mieszkalny jednorodzinny parterowy",
                    "adres": "dz. nr 412/189, obręb Mostki, gm. Lubrza", "pracownia": "", "pracownia_adres": "",
                    "inwestor": "", "wydanie": True,
                    "kategoria": "I", "stadium": "KONCEPCJA", "branza": "ARCHITEKTURA (AR)", "prefiks_nr": "KD-AR",
                    "data": DATA, "rewizja": "4",
                    "rewizje": REWIZJE,
                    "skala": 50, "format": "auto", "numeracja_pomieszczen": "iso", "wysokosc_ciecia": 1.10,
                    "kara_skladania": {"słabe": 0.40},      # bez wąskich pasków przy składaniu (np. 420×300)
                    "uwagi": UWAGI_AR},
        "przekroje": [{"id": "A", "x": r3(1.75 - OS), "patrz": "W"}, {"id": "B", "y": r3(1.40 - OS), "patrz": "N"}],
        "arkusze": [
            {"nr": "KD-AR-01", "tytul": "RZUT PARTERU", "typ": "rzut", "kond": "P0"},
            {"nr": "KD-AR-02", "tytul": "RZUT DACHU", "typ": "dach"},
            {"nr": "KD-AR-03", "tytul": "PRZEKRÓJ A-A", "typ": "przekroj", "przekroj": "A",
             "opcje": {"osie_bez_opisow": True, "wysokosc_pod_skosem": True}},
            {"nr": "KD-AR-04", "tytul": "PRZEKRÓJ B-B", "typ": "przekroj", "przekroj": "B",
             "opcje": {"osie_bez_opisow": True, "osie_do": r3(Z_KAL), "wysokosc_pod_skosem": True}},
            {"nr": "KD-AR-05", "tytul": "ELEWACJA POŁUDNIOWA", "typ": "elewacja", "strona": "S"},
            {"nr": "KD-AR-06", "tytul": "ELEWACJA PÓŁNOCNA", "typ": "elewacja", "strona": "N"},
            {"nr": "KD-AR-07", "tytul": "ELEWACJA WSCHODNIA", "typ": "elewacja", "strona": "E"},
            {"nr": "KD-AR-08", "tytul": "ELEWACJA ZACHODNIA", "typ": "elewacja", "strona": "W"},
            {"nr": "KD-AR-09", "tytul": "WIZUALIZACJE", "dpi": 100, "widoki": [
                {"typ": "obraz", "plik": f"{WIZ}/wiz_01_ogrod_SW_wieczor.jpg", "szer": 270,
                 "tytul_widoku": "WIDOK OD OGRODU (SW)", "opis": "wrzesień, ok. 16:45 — światła we wnętrzu"},
                {"typ": "obraz", "plik": f"{WIZ}/wiz_02_taras.jpg", "szer": 270,
                 "tytul_widoku": "TARAS ZADASZONY (SE)", "opis": "sierpień, 10:00"},
                {"typ": "obraz", "plik": f"{WIZ}/wiz_03_dron_SE.jpg", "szer": 270,
                 "tytul_widoku": "WIDOK Z LOTU PTAKA (SE)", "opis": "czerwiec, 11:30"},
                {"typ": "obraz", "plik": "projekt/krzemowa_dolina/model_3D/rendery/e_aksonometria_rozwarstwiona.png",
                 "szer": 270, "tytul_widoku": "AKSONOMETRIA ROZWARSTWIONA",
                 "opis": "dach zdjęty — więźba, płatwie, słupki; konstrukcja tarasu"},
            ]},
        ],
    }


def wyposazenie() -> dict:
    vi1, ui0 = LY - T_IN, T_IN
    uk = U_B - T_SD / 2
    w = [
        # kuchnia: blat N ze zlewem pod oknem stałym, nad oknem szafki wiszące, płyta przy ściance łazienki (okap), blat W pod oknem, lodówka
        {"kond": "P0", "typ": "blat", "linia": [M(uk, vi1), M(ui0, vi1)], "gl": 0.6, "strona": 1, "gorne": True},
        {"kond": "P0", "typ": "blat", "linia": [M(ui0, vi1 - 0.6), M(ui0, 4.12)], "gl": 0.6, "strona": 1, "gorne": False},
        {"kond": "P0", "typ": "zlew", "xy": M(1.45, vi1), "obrot": -90, "wym": [0.8, 0.5]},
        {"kond": "P0", "typ": "plyta", "xy": M(2.88, vi1), "obrot": -90, "wym": [0.6, 0.52]},
        {"kond": "P0", "typ": "lodowka", "xy": M(ui0, 3.80), "obrot": 0, "wym": [0.6, 0.65]},
        {"kond": "P0", "typ": "stol", "xy": M(2.05, 2.95), "obrot": 90, "wym": [1.4, 0.8], "krzesla": 4},
        {"kond": "P0", "typ": "sofa", "xy": M(1.50, T_IN), "obrot": 90, "wym": [2.0, 0.9]},
        {"kond": "P0", "typ": "urzadzenie", "xy": M(KOZA_UV[0] - 0.225, KOZA_UV[1]), "obrot": 0, "wym": [0.45, 0.45],
         "opis": "koza na cokole niepalnym"},
        {"kond": "P0", "typ": "prysznic", "xy": M(3.85, vi1), "obrot": -90, "wym": [0.9, 0.9]},
        {"kond": "P0", "typ": "umywalka", "xy": M(4.71, vi1), "obrot": -90, "wym": [0.6, 0.45]},
        {"kond": "P0", "typ": "wc", "xy": M(U_B + T_SD / 2 + 0.12, 4.80), "obrot": 0, "wym": [0.38, 0.6]},
        {"kond": "P0", "typ": "pralka", "xy": M(U_C - T_CW, 5.55), "obrot": 180, "wym": [0.6, 0.6]},
        {"kond": "P0", "typ": "lozko", "xy": M(7.90, vi1), "obrot": -90, "wym": [1.6, 2.0]},
        {"kond": "P0", "typ": "szafa", "xy": M(U_C + T_CE, 5.05), "obrot": 0, "wym": [1.6, 0.6]},
        {"kond": "P0", "typ": "lozko", "xy": M(LX - T_IN, 1.70), "obrot": 180, "wym": [1.6, 2.0]},
        {"kond": "P0", "typ": "szafa", "xy": M(U_C + T_CE, 1.15), "obrot": 0, "wym": [1.6, 0.6]},
    ]
    return {"wyposazenie": w}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    hdr = ("# Dom w Krzemowej Dolinie — PLIK GENEROWANY: tools/krzemowa_dolina/buduj_model.py (NIE EDYTOWAĆ RĘCZNIE).\n"
           "# Schemat: docs/SCHEMAT_MODELU.md (dachy spadziste: §11). Układ: x→E, y→N, z↑; (0,0) = oś A × oś 2; m.\n")
    for name, data in (("budynek.yaml", budynek()), ("dzialka.yaml", dzialka()), ("arkusze.yaml", arkusze()),
                       ("wyposazenie.yaml", wyposazenie()), ("arkusze_pzt.yaml", arkusze_pzt())):
        txt = yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=140, default_flow_style=None)
        (OUT / name).write_text(hdr + txt, encoding="utf-8")
        print("zapisano", OUT / name)
    print(f"kalenica +{Z_KAL:.3f}, okap +{Z_OKAP:.3f}, dach tarasu: okap +{Z_TAR_OKAP:.3f}, belka tylna spód +{Z_B7:.2f}, "
          f"grubość pionowa dachu ciepłego {D_DSP1:.3f} m")


if __name__ == "__main__":
    main()
