#!/usr/bin/env python3
"""Model parametryczny „Dom w Krzemowej Dolinie” (dz. 412/189, obr. Mostki, gm. Lubrza) → model/krzemowa_dolina/*.yaml.

Źródło: koncepcja z folderu „Krzemowa dolina” (Google Drive): skan „Adobe Scan 11 lis 2026.pdf” (rzut parteru, fundamenty,
więźba, przekrój, elewacje S/W/E), szkic perspektywiczny, zdjęcie referencyjne, mapa do celów projektowych (DXF), wypis MPZP.
Parterowy dom w konstrukcji szkieletowej (słupki 14×14), 9,00 × 6,25 m po licach, dach dwuspadowy 16° w dachówce, weranda
od południa pod dachem poprzecznym z koszami, na słupach 14×14 z zastrzałami.

Układ pomocniczy (u, v) = lica zewnętrzne ścian: u ∈ [0; 9,00] (W→E), v ∈ [0; 6,25] (S→N). Układ modelu (SCHEMAT §1):
początek = oś A (ściana zach.) × oś 2 (ściana płd.) — osie w środku warstwy konstrukcyjnej (0,129 m od lica zewn.).
Oś 1 = rząd słupów werandy (y < 0, numeracja osi jak w koncepcji).

    python3 tools/krzemowa_dolina/buduj_model.py          # zapisuje budynek.yaml, dzialka.yaml, arkusze.yaml, wyposazenie.yaml
"""
from __future__ import annotations

import math
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "model" / "krzemowa_dolina"

# ------------------------------------------------------------------------------------------------ parametry (koncepcja)
LX, LY = 9.00, 6.25            # wymiary po licach zewnętrznych [m]
T_SZ = 0.22                    # grubość ściany zewnętrznej
T_SD = 0.06                    # ścianka działowa
OS = 0.129                     # lico zewn. → oś warstwy konstrukcyjnej (0,018 + 0,025 + 0,016 + 0,070)
KAT = 16.0                     # nachylenie połaci [°] (przekrój, elewacje)
Z_OKAP = 2.51                  # wierzch pokrycia na krawędzi okapu
OKAP = 0.46                    # wysięg okapów i szczytów (więźba: 4 + 46 cm → 0,46 od lica)
WER_U0, WER_U1 = 1.39, 7.61    # weranda — krawędzie pomostu (139 cm od naroży)
WER_V = -2.24                  # przód pomostu (pow. 6,22 × 2,24 = 13,93 m² jak w koncepcji)
WER_SL_V = -2.17               # oś słupów werandy (słup 14×14 licowany z krawędzią pomostu)
WER_DACH_U0, WER_DACH_U1 = 1.25, 7.75   # okapy dachu werandy (szer. 6,50 — więźba: 4+46+168+107+107+168+46+4)
WER_DACH_V = -2.70             # krawędź szczytu dachu werandy (wysięg 0,46 przed pomost)
U_B, U_C = 3.28, 5.72          # osie ścianek działowych B (kuchnia | łazienka), C (hol | pokoje)
V_POK, V_LAZ = 3.13, 4.32      # ścianka pokój 1 | pokój 2, ścianka łazienki
Z_SUFIT = 2.70                 # sufit płaski na jętkach (przekrój: +2,70)
ZERO_ABS = 81.55               # ±0,00 [m n.p.m.] — teren przy budynku 81,20–81,30 (mapa DXF), cokół ok. 0,30 m
T1 = math.tan(math.radians(KAT))
Z_KAL = Z_OKAP + (LY / 2 + OKAP) * T1            # wierzch pokrycia w kalenicy (≈ +3,54; koncepcja +3,53)
KAT_W = math.degrees(math.atan((Z_KAL - Z_OKAP) / ((WER_DACH_U1 - WER_DACH_U0) / 2)))   # połacie werandy — kalenica tej samej wysokości


def M(u, v):
    """(u, v) lica → układ modelu (oś A × oś 2)."""
    return [round(u - OS, 4), round(v - OS, 4)]


def R(pts):
    return [M(u, v) for u, v in pts]


# ------------------------------------------------------------------------------------------------ materiały i przegrody
MAT = {
    "DESKA_WEW": {"nazwa": "Boazeria świerkowa 20 mm, lakierowana (okładzina ścian i sufitów)", "lambda": 0.13, "rho": 450,
                  "cp": 1600, "mu": 50, "kreskowanie": "DREWNO_WZDL", "kolor": "#e2c79a"},
    "PAROIZ": {"nazwa": "Folia paroizolacyjna PE 0,2 mm (sd ≥ 50 m), sklejana na zakładach", "lambda": 0.33, "rho": 950,
               "cp": 1800, "sd": 50.0, "mu": 250000, "kreskowanie": "PAROIZOLACJA", "kolor": "#2e7d32", "funkcja": "paroizolacja"},
    "SZKIELET14": {"nazwa": "Szkielet drewniany — słupki 14×14 cm C24 (połączenia ciesielskie) + wełna mineralna 14 cm",
                   "lambda": 0.048, "rho": 120, "cp": 1100, "mu": 2, "kreskowanie": "IZOL_MIEKKA", "kolor": "#d9b77e",
                   "ciezar": 1.5, "frakcje": {"drewno_C24": 0.13, "welna_035": 0.87}},
    "SZKIELET5": {"nazwa": "Ścianka działowa: stelaż drewniany 36 mm + wełna akustyczna", "lambda": 0.05, "rho": 100,
                  "cp": 1100, "mu": 2, "kreskowanie": "IZOL_MIEKKA", "kolor": "#e3c99a"},
    "DWD16": {"nazwa": "Płyta drewnopochodna wiatroizolacyjna DWD 16 mm", "lambda": 0.10, "rho": 550, "cp": 1700, "mu": 11,
              "kreskowanie": "PLYTA_DREWNOPOCHODNA", "kolor": "#b7925c"},
    "PUSTKA_WENT": {"nazwa": "Pustka wentylowana 25 mm (łaty 25×50)", "lambda": 0.25, "rho": 1.2, "cp": 1000, "mu": 1,
                    "kreskowanie": "POSPOLKA", "kolor": "#ffffff"},
    "DESKA_ELEW": {"nazwa": "Deska elewacyjna modrzewiowa 18 mm, układ poziomy (szalówka), olejowana", "lambda": 0.13,
                   "rho": 600, "cp": 1600, "mu": 50, "kreskowanie": "DREWNO_POPRZ", "kolor": "#c69c6d",
                   "pbr": {"kolor": "#c69c6d", "szorstkosc": 0.8, "tekstura": "drewno"}},
    "DACHOWKA": {"nazwa": "Dachówka ceramiczna karpiówka, czerwona (MPZP § 6: dachówka w odcieniach czerwieni)",
                 "lambda": 1.0, "rho": 1900, "cp": 880, "mu": 40, "kreskowanie": "PLYTKI", "kolor": "#8e3b2c",
                 "funkcja": "pokrycie", "ciezar": 19.0,
                 "pbr": {"kolor": "#8e3b2c", "szorstkosc": 0.72}},
    "LATY": {"nazwa": "Łaty 40×50 i kontrłaty 25×50 (pustka wentylowana pod pokryciem)", "lambda": 0.25, "rho": 60,
             "cp": 1600, "mu": 1, "kreskowanie": "POSPOLKA", "kolor": "#a67c52"},
    "MEMBRANA": {"nazwa": "Membrana dachowa wysokoparoprzepuszczalna (sd ≈ 0,02 m)", "lambda": 0.17, "rho": 600,
                 "cp": 1000, "sd": 0.02, "mu": 40, "kreskowanie": "MEMBRANA_PAROPRZEP", "kolor": "#2a4c7a",
                 "funkcja": "wiatroizolacja"},
    "KROKWIE": {"nazwa": "Krokwie 8×18 cm C24 co 0,89 m + wełna mineralna 18 cm między krokwiami", "lambda": 0.046,
                "rho": 110, "cp": 1100, "mu": 2, "kreskowanie": "IZOL_MIEKKA", "kolor": "#d9b77e",
                "frakcje": {"drewno_C24": 0.09, "welna_035": 0.91}},
    "RUSZT": {"nazwa": "Ruszt 25×50 (pustka instalacyjna)", "lambda": 0.18, "rho": 40, "cp": 1600, "mu": 1,
              "kreskowanie": "POSPOLKA", "kolor": "#cfa979"},
    "DESKOWANIE": {"nazwa": "Deskowanie pełne 25 mm (okapy, dach werandy) — widoczne od spodu, olejowane", "lambda": 0.13,
                   "rho": 500, "cp": 1600, "mu": 50, "kreskowanie": "DREWNO_WZDL", "kolor": "#c9a36b"},
    "KROKWIE_ODK": {"nazwa": "Krokwie 8×18 cm C24 odkryte (okapy, weranda) — przestrzeń między krokwiami otwarta",
                    "lambda": 0.25, "rho": 60, "cp": 1600, "mu": 1, "kreskowanie": "DREWNO_POPRZ", "kolor": "#b88a55"},
    "DREWNO_C24": {"nazwa": "Drewno konstrukcyjne C24, struganie czterostronne (słupy 14×14, belki, zastrzały)",
                   "lambda": 0.13, "rho": 450, "cp": 1600, "mu": 50, "kreskowanie": "DREWNO_POPRZ", "kolor": "#b88a55",
                   "ciezar": 4.2},
    "STAL_KOMIN": {"nazwa": "Komin systemowy stalowy dwuścienny Ø200 (kominek / koza), nasada", "lambda": 50.0,
                   "rho": 7850, "cp": 450, "mu": 1000000, "kreskowanie": "STAL", "kolor": "#3a3d40"},
    "ZB_C25": {"nazwa": "Żelbet C25/30, B500SP — płyta fundamentowa 20 cm, siatka Ø10 co 15 cm górą i dołem",
               "lambda": 2.3, "rho": 2400, "cp": 1000, "mu": 130, "kreskowanie": "ZELBET", "kolor": "#b9b6ae", "ciezar": 25.0},
    "BET_C25": {"nazwa": "Beton C25/30 — bloki fundamentowe werandy 24×24×80", "lambda": 2.0, "rho": 2400, "cp": 1000,
                "mu": 130, "kreskowanie": "BETON", "kolor": "#bdbab2"},
    "PIASEK": {"nazwa": "Podsypka piaskowa zagęszczona (I_s ≥ 0,97)", "lambda": 2.0, "rho": 1900, "cp": 1000, "mu": 50,
               "kreskowanie": "PIASEK", "kolor": "#d8c7a0"},
    "IZOL_PW": {"nazwa": "Izolacja przeciwwilgociowa: papa termozgrzewalna SBS 4 mm na płycie", "lambda": 0.23,
                "rho": 1100, "cp": 1000, "mu": 20000, "kreskowanie": "IZOL_PRZECIWWILGOCIOWA", "kolor": "#2f3032",
                "funkcja": "przeciwwilgociowa"},
    "EPS100": {"nazwa": "Styropian podłogowy EPS 100-036, 9 cm", "lambda": 0.036, "rho": 18, "cp": 1450, "mu": 40,
               "kreskowanie": "IZOL_TWARDA", "kolor": "#ececec", "funkcja": "izolacja"},
    "JASTRYCH": {"nazwa": "Jastrych cementowy CT-C20-F4 5 cm z ogrzewaniem podłogowym", "lambda": 1.2, "rho": 2000,
                 "cp": 1000, "mu": 50, "kreskowanie": "JASTRYCH", "kolor": "#c9c5bb", "ciezar": 22.0},
    "DESKA_POD": {"nazwa": "Deska podłogowa sosnowa / dębowa 15 mm (łazienka: płytki gres)", "lambda": 0.15, "rho": 600,
                  "cp": 1600, "mu": 50, "kreskowanie": "DREWNO_WZDL", "kolor": "#c49a64"},
    "GRES": {"nazwa": "Płytki gresowe (łazienka)", "lambda": 1.3, "rho": 2300, "cp": 840, "mu": 200,
             "kreskowanie": "PLYTKI", "kolor": "#cfc9bf"},
    "KAMIEN": {"nazwa": "Okładzina cokołu — kamień naturalny łupany (kamień polny) na zaprawie", "lambda": 2.3,
               "rho": 2600, "cp": 840, "mu": 50, "kreskowanie": "BETON", "kolor": "#8d8a84"},
    "SZKLO": {"nazwa": "Szyba zespolona 4/16/4/16/4 (stolarka drewniana)", "lambda": 1.0, "rho": 2500, "cp": 750,
              "mu": 1000000, "kreskowanie": "SZKLO", "kolor": "#bcd9e6"},
}

PRZ = {
    "SZ1": {"nazwa": "Ściana zewnętrzna szkieletowa 22 cm: boazeria, folia PE, słupki 14×14 + wełna 14, DWD 16, łaty, "
                     "deska elewacyjna (U ≈ 0,27 W/m²K — do weryfikacji wg WT 2021: U ≤ 0,20)",
            "typ": "sciana_zewn", "warstwy": [
                {"mat": "DESKA_WEW", "d": 0.020}, {"mat": "PAROIZ", "d": 0.001, "funkcja": "szczelnosc"},
                {"mat": "SZKIELET14", "d": 0.140, "konstrukcyjna": True}, {"mat": "DWD16", "d": 0.016},
                {"mat": "PUSTKA_WENT", "d": 0.025}, {"mat": "DESKA_ELEW", "d": 0.018}]},
    "SD1": {"nazwa": "Ścianka działowa szkieletowa 6 cm: boazeria 12 mm obustronnie, stelaż 36 mm + wełna",
            "typ": "scianka_dzialowa", "warstwy": [
                {"mat": "DESKA_WEW", "d": 0.012}, {"mat": "SZKIELET5", "d": 0.036, "konstrukcyjna": True},
                {"mat": "DESKA_WEW", "d": 0.012}]},
    "POD-0": {"nazwa": "Podłoga na gruncie: deska 1,5, jastrych 5, EPS 9, papa SBS na płycie fundamentowej ŻB 20 cm, "
                       "podsypka piaskowa 15", "typ": "podloga_na_gruncie", "warstwy": [
                {"mat": "DESKA_POD", "d": 0.015}, {"mat": "JASTRYCH", "d": 0.050}, {"mat": "EPS100", "d": 0.090},
                {"mat": "IZOL_PW", "d": 0.005}, {"mat": "ZB_C25", "d": 0.200, "konstrukcyjna": True},
                {"mat": "PIASEK", "d": 0.150}]},
    "DSP1": {"nazwa": "Dach nad częścią mieszkalną 16°: dachówka, łaty i kontrłaty, membrana, krokwie 8×18 + wełna 18, "
                      "folia PE, ruszt, boazeria", "typ": "dach_spadzisty", "warstwy": [
                {"mat": "DACHOWKA", "d": 0.030}, {"mat": "LATY", "d": 0.040}, {"mat": "MEMBRANA", "d": 0.001},
                {"mat": "KROKWIE", "d": 0.180, "konstrukcyjna": True}, {"mat": "PAROIZ", "d": 0.001},
                {"mat": "RUSZT", "d": 0.025}, {"mat": "DESKA_WEW", "d": 0.015}]},
    "DSP2": {"nazwa": "Okapy i dach werandy: dachówka, łaty i kontrłaty, membrana, deskowanie 25 mm na krokwiach "
                      "8×18 (krokwie odkryte)", "typ": "dach_spadzisty", "warstwy": [
                {"mat": "DACHOWKA", "d": 0.030}, {"mat": "LATY", "d": 0.040}, {"mat": "MEMBRANA", "d": 0.001},
                {"mat": "DESKOWANIE", "d": 0.025}, {"mat": "KROKWIE_ODK", "d": 0.180, "konstrukcyjna": True}]},
}
D_DSP1 = sum(w["d"] for w in PRZ["DSP1"]["warstwy"]) / math.cos(math.radians(KAT))   # grubość pionowa dachu ciepłego


def top_main(v):
    """Wierzch pokrycia dachu głównego (u w obrysie ścian)."""
    return Z_OKAP + (min(v + OKAP, LY + OKAP - v)) * T1


def spod_main(v):
    return top_main(v) - D_DSP1


def v_spod(z, side="S"):
    """v, w którym spód dachu ciepłego osiąga rzędną z (połać płd. / płn.)."""
    d = (z + D_DSP1 - Z_OKAP) / T1
    return d - OKAP if side == "S" else LY + OKAP - d


def r3(x):
    return round(float(x), 3)


def budynek() -> dict:
    v_s, v_n = v_spod(Z_SUFIT, "S"), v_spod(Z_SUFIT, "N")
    zA = r3(spod_main(OS))               # korona ścian okapowych (spód dachu w osi ściany)
    zmin = r3(spod_main(0.0))
    # profil korony ścian szczytowych (oś wzdłuż y): s mierzone od p1
    def prof_y(v_from, sign, cap=None):
        pts = []
        for v in [-0.0, OS, v_s, LY / 2, v_n, LY - OS, LY]:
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
        # C — hol | pokoje (oś wzdłuż y, od płd.)
        {"id": "S0-05", "kond": "P0", "przegroda": "SD1", "os": [M(U_C, OS), M(U_C, LY - OS)], "wnetrze": "srodek",
         "z_od": None, "z_do": zA, "profil_gorny": [q for q in prof_y(OS, 1, Z_SUFIT)]},
        # pokój 1 | pokój 2
        {"id": "S0-06", "kond": "P0", "przegroda": "SD1", "os": [M(U_C, V_POK), M(LX - OS, V_POK)], "wnetrze": "srodek",
         "z_od": None, "z_do": Z_SUFIT},
        # łazienka | hol
        {"id": "S0-07", "kond": "P0", "przegroda": "SD1", "os": [M(U_B, V_LAZ), M(U_C, V_LAZ)], "wnetrze": "srodek",
         "z_od": None, "z_do": Z_SUFIT},
        # B — kuchnia | łazienka (od ścianki łazienki do ściany płn.)
        {"id": "S0-08", "kond": "P0", "przegroda": "SD1", "os": [M(U_B, V_LAZ), M(U_B, LY - OS)], "wnetrze": "srodek",
         "z_od": None, "z_do": zA, "profil_gorny": prof_y(V_LAZ, 1, Z_SUFIT)},
    ]
    sciany[7]["profil_gorny"] = [[r3(s), z] for s, z in sciany[7]["profil_gorny"] if s >= -0.2]

    def otw(i, sc, sym, typ, odl, szer, wys, par, otw_=None, osl="okiennice drewniane (opcja)"):
        d = {"id": f"O0-{i:02d}", "sciana": sc, "symbol": sym, "typ": typ, "odl": r3(odl), "szer": szer, "wys": wys,
             "parapet": par}
        if otw_:
            d["otwieranie"] = otw_
        if typ != "drzwi":
            d["oslona"] = "brak"
        return d
    RU = {"strona": "lewa", "kierunek": "do_wewn", "rodzaj": "RU"}
    otwory = [
        # S — pokój dzienny: okno-drzwi balkonowe 130/210 i drzwi wejściowe 102/210 (skrzydło 90)
        otw(1, "S0-01", "OD1", "okno", 1.60 - OS, 1.30, 2.10, 0.00, RU),
        otw(2, "S0-01", "DZ1", "drzwi_zewn", 4.00 - OS, 1.02, 2.10, 0.00,
            {"strona": "prawa", "kierunek": "do_wewn", "rodzaj": "R"}),
        # E — pokój 2, pokój 1: okna 130/118
        otw(3, "S0-02", "OK1", "okno", 1.02 - OS, 1.30, 1.18, 0.92, RU),
        otw(4, "S0-02", "OK1", "okno", 3.93 - OS, 1.30, 1.18, 0.92, RU),
        # N — łazienka 65/118, kuchnia 130/118 (oś ściany od wsch.)
        otw(5, "S0-03", "OK2", "okno", (LX - OS) - 5.03, 0.65, 1.18, 0.92,
            {"strona": "prawa", "kierunek": "do_wewn", "rodzaj": "RU"}),
        otw(6, "S0-03", "OK1", "okno", (LX - OS) - 2.40, 1.30, 1.18, 0.92, RU),
        # W — pokój dzienny: okno-drzwi 130/210 (oś ściany od płn.)
        otw(7, "S0-04", "OD1", "okno", (LY - OS) - 2.48, 1.30, 2.10, 0.00, RU),
        # drzwi wewnętrzne 90/205
        otw(8, "S0-05", "DW1", "drzwi", 2.08 - OS, 0.90, 2.05, 0.00, {"strona": "prawa", "kierunek": "do_wewn", "rodzaj": "R"}),
        otw(9, "S0-05", "DW1", "drzwi", 3.27 - OS, 0.90, 2.05, 0.00, {"strona": "lewa", "kierunek": "do_wewn", "rodzaj": "R"}),
        otw(10, "S0-07", "DW1", "drzwi", 4.40 - U_B, 0.90, 2.05, 0.00, {"strona": "lewa", "kierunek": "do_wewn", "rodzaj": "R"}),
    ]
    otwory[0]["uwagi"] = "koncepcja: 127/210"
    for o in otwory:
        o.pop("uwagi", None)

    ui0, ui1, vi0, vi1 = T_SZ, LX - T_SZ, T_SZ, LY - T_SZ
    v_kuch = LY - T_SZ - 4.98 / (U_B - T_SD / 2 - T_SZ)          # kuchnia 4,98 m² (koncepcja)
    pom = [
        {"id": "0.01", "kond": "P0", "nazwa": "Pokój dzienny z holem", "punkt": M(2.0, 2.0),
         "wielobok": R([(ui0, vi0), (U_C - T_SD / 2, vi0), (U_C - T_SD / 2, V_LAZ - T_SD / 2),
                        (U_B - T_SD / 2, V_LAZ - T_SD / 2), (U_B - T_SD / 2, v_kuch), (ui0, v_kuch)]),
         "kategoria": "podstawowa", "pobyt_ludzi": True, "posadzka": "DESKA_POD", "sciany_wyk": "DESKA_WEW",
         "sufit": "DESKA_WEW", "temp": 20, "went": {"wyw": 0, "naw": 60}},
        {"id": "0.02", "kond": "P0", "nazwa": "Kuchnia", "punkt": M(1.7, 5.3),
         "wielobok": R([(ui0, v_kuch), (U_B - T_SD / 2, v_kuch), (U_B - T_SD / 2, vi1), (ui0, vi1)]),
         "kategoria": "podstawowa", "pobyt_ludzi": False, "posadzka": "DESKA_POD", "sciany_wyk": "DESKA_WEW",
         "sufit": "DESKA_WEW", "temp": 20, "went": {"wyw": 50, "naw": 0}},
        {"id": "0.03", "kond": "P0", "nazwa": "Łazienka", "punkt": M(4.5, 5.2), "kategoria": "pomocnicza",
         "pobyt_ludzi": False, "posadzka": "GRES", "sciany_wyk": "DESKA_WEW", "sufit": "DESKA_WEW", "temp": 24,
         "went": {"wyw": 50, "naw": 0}},
        {"id": "0.04", "kond": "P0", "nazwa": "Pokój 1", "punkt": M(7.3, 4.6), "kategoria": "podstawowa",
         "pobyt_ludzi": True, "posadzka": "DESKA_POD", "sciany_wyk": "DESKA_WEW", "sufit": "DESKA_WEW", "temp": 20,
         "went": {"wyw": 0, "naw": 30}},
        {"id": "0.05", "kond": "P0", "nazwa": "Pokój 2", "punkt": M(7.3, 1.6), "kategoria": "podstawowa",
         "pobyt_ludzi": True, "posadzka": "DESKA_POD", "sciany_wyk": "DESKA_WEW", "sufit": "DESKA_WEW", "temp": 20,
         "went": {"wyw": 0, "naw": 30}},
    ]
    # sufit płaski na jętkach (strefa, w której spód dachu jest wyżej niż +2,70)
    stropy = [{"id": "ST1", "nad": "P0", "wierzch": r3(Z_SUFIT + 0.05), "grubosc": 0.05,
               "obrys": R([(ui0, v_s), (ui1, v_s), (ui1, v_n), (ui0, v_n)]), "mat": "DESKA_WEW"}]

    zw = r3(Z_KAL)
    pol = [
        {"id": "N", "obrys": R([(-OKAP, LY / 2), (LX + OKAP, LY / 2), (LX + OKAP, LY + OKAP), (-OKAP, LY + OKAP)]),
         "okap": R([(LX + OKAP, LY + OKAP), (-OKAP, LY + OKAP)]), "z_okap": Z_OKAP, "kat": KAT},
        {"id": "S-W", "obrys": R([(-OKAP, -OKAP), (WER_DACH_U0, -OKAP), (LX / 2, LY / 2), (-OKAP, LY / 2)]),
         "okap": R([(-OKAP, -OKAP), (WER_DACH_U0, -OKAP)]), "z_okap": Z_OKAP, "kat": KAT},
        {"id": "S-E", "obrys": R([(WER_DACH_U1, -OKAP), (LX + OKAP, -OKAP), (LX + OKAP, LY / 2), (LX / 2, LY / 2)]),
         "okap": R([(WER_DACH_U1, -OKAP), (LX + OKAP, -OKAP)]), "z_okap": Z_OKAP, "kat": KAT},
        {"id": "WER-W", "obrys": R([(WER_DACH_U0, WER_DACH_V), (LX / 2, WER_DACH_V), (LX / 2, LY / 2), (WER_DACH_U0, -OKAP)]),
         "okap": R([(WER_DACH_U0, -OKAP), (WER_DACH_U0, WER_DACH_V)]), "z_okap": Z_OKAP, "kat": r3(KAT_W)},
        {"id": "WER-E", "obrys": R([(LX / 2, WER_DACH_V), (WER_DACH_U1, WER_DACH_V), (WER_DACH_U1, -OKAP), (LX / 2, LY / 2)]),
         "okap": R([(WER_DACH_U1, WER_DACH_V), (WER_DACH_U1, -OKAP)]), "z_okap": Z_OKAP, "kat": r3(KAT_W)},
    ]
    z_belki = 2.08
    dach = {"id": "DS1", "nazwa": "Dach dwuspadowy 16° z dachem poprzecznym werandy (kosze), dachówka ceramiczna",
            "przegroda": "DSP1", "przegroda_okapu": "DSP2", "obrys_cieply": R([(0, 0), (LX, 0), (LX, LY), (0, LY)]),
            "polacie": pol, "pokrycie": "dachówka ceramiczna karpiówka, czerwona",
            "szczyty": [{"id": "SZ-WER", "linia": [M(WER_U0, WER_SL_V), M(WER_U1, WER_SL_V)], "z_od": r3(z_belki + 0.20),
                         "grubosc": 0.025, "mat": "DESKA_ELEW"}],
            "rynny": [{"opis": "rynny półokrągłe stalowe Ø125 na okapach N, S oraz werandy; rury spustowe Ø90 do rozsączania"}]}

    sl_u = [WER_U0 + 0.07, U_B, LX / 2, U_C, WER_U1 - 0.07]
    slupy = [{"id": f"SL{i + 1}", "xy": M(u, WER_SL_V), "przekroj": "140x140", "mat": "DREWNO_C24", "z_od": -0.20,
              "z_do": z_belki} for i, u in enumerate(sl_u)]
    slupy.append({"id": "SL6", "xy": M(0.60, 4.70), "przekroj": "fi 200", "mat": "STAL_KOMIN", "z_od": 2.45, "z_do": 3.95})
    belki = [
        {"id": "B1", "os": [M(WER_U0, WER_SL_V), M(WER_U1, WER_SL_V)], "b": 0.14, "h": 0.20, "spod": z_belki, "mat": "DREWNO_C24"},
        {"id": "B2", "os": [M(WER_U0 + 0.07, WER_V), M(WER_U0 + 0.07, 0.0)], "b": 0.14, "h": 0.20, "spod": z_belki,
         "mat": "DREWNO_C24"},
        {"id": "B3", "os": [M(WER_U1 - 0.07, WER_V), M(WER_U1 - 0.07, 0.0)], "b": 0.14, "h": 0.20, "spod": z_belki,
         "mat": "DREWNO_C24"},
    ]
    # fundamenty: płyta 20 cm (warstwa konstr. POD-0) + żebra obwodowe 25 cm do −1,16 (strefa przemarzania 0,8 m)
    zb = -0.16 - 0.20
    e = 0.125
    fund = [
        {"id": "F1", "os": [M(e, e), M(LX - e, e)], "b": 0.25, "h": r3(zb + 1.16), "spod": -1.16, "mat": "ZB_C25"},
        {"id": "F2", "os": [M(LX - e, e), M(LX - e, LY - e)], "b": 0.25, "h": r3(zb + 1.16), "spod": -1.16, "mat": "ZB_C25"},
        {"id": "F3", "os": [M(LX - e, LY - e), M(e, LY - e)], "b": 0.25, "h": r3(zb + 1.16), "spod": -1.16, "mat": "ZB_C25"},
        {"id": "F4", "os": [M(e, LY - e), M(e, e)], "b": 0.25, "h": r3(zb + 1.16), "spod": -1.16, "mat": "ZB_C25"},
        {"id": "F5", "os": [M(U_C, e), M(U_C, LY - e)], "b": 0.24, "h": r3(zb + 1.16), "spod": -1.16, "mat": "ZB_C25"},
    ]
    for i, u in enumerate(sl_u):
        for j, v in enumerate((WER_SL_V, -0.40)):
            fund.append({"id": f"FB{i + 1}{'ab'[j]}", "os": [M(u - 0.001, v), M(u + 0.001, v)], "b": 0.24, "h": 0.80,
                         "spod": -1.00, "mat": "BET_C25"})
    tarasy = [
        {"id": "T1", "obrys": R([(WER_U0, WER_V), (WER_U1, WER_V), (WER_U1, 0.0), (WER_U0, 0.0)]), "rzedna": -0.02,
         "grubosc": 0.15, "nawierzchnia": "weranda: deski modrzewiowe 2,5×12 na kontrlegarach 10×5 i legarach 10×10 "
                                          "(na blokach betonowych 24×24×80, przekładka 2× papa)"},
        {"id": "T2", "obrys": R([(3.90, WER_V - 0.40), (5.10, WER_V - 0.40), (5.10, WER_V), (3.90, WER_V)]),
         "rzedna": -0.17, "grubosc": 0.10, "nawierzchnia": "stopień wejściowy — deska modrzewiowa (wys. 0,15)"},
    ]
    balustrady = []
    return {
        "meta": {"nazwa": "Dom w Krzemowej Dolinie", "wersja": "0.1", "data": "2026-12-06",
                 "stadium": "model koncepcyjny 3D (z koncepcji Inwestora — skany 11.11.2026, szkic, zdjęcie referencyjne)",
                 "lokalizacja": "dz. nr 412/189, obręb Mostki, gm. Lubrza, pow. świebodziński, woj. lubuskie (MPZP: MN1)",
                 "zrodlo": "tools/krzemowa_dolina/buduj_model.py (model parametryczny — NIE EDYTOWAĆ RĘCZNIE)",
                 "uwagi": ["Rzędna ±0,00 przyjęta z mapy DXF (teren 81,20–81,30 m n.p.m.); w koncepcji podano ±0,00 = 95,55 "
                           "— niezgodne z mapą, do potwierdzenia przez geodetę.",
                           f"Kalenica dachu werandy na wysokości kalenicy głównej (+{Z_KAL:.2f}) — połacie werandy "
                           f"{KAT_W:.1f}° (szkic: 16° i szer. 6,50 — niespójne; przyjęto zgodność kalenic i koszy jak na więźbie).",
                           "Sufit: skosy do +2,70, płaski na jętkach; ściany okapowe do spodu krokwi.",
                           "Zastrzały słupów werandy, łaty, kontrłaty i pojedyncze krokwie — nie modelowane (warstwy zastępcze)."]},
        "uklad": {"zero_abs": ZERO_ABS, "azymut_osi_y": 0.0},
        "osie": {"x": {"A": 0.0, "B": r3(U_B - OS), "C": r3(U_C - OS), "D": r3(LX - 2 * OS)},
                 "y": {"1": r3(WER_SL_V - OS), "2": 0.0, "4": r3(V_POK - OS), "6": r3(V_LAZ - OS), "7": r3(LY - 2 * OS)}},
        "kondygnacje": [{"id": "P0", "nazwa": "Parter", "rzedna": 0.0, "wys_kondygnacji": r3(Z_SUFIT + 0.05),
                         "wys_w_swietle": Z_SUFIT, "podloga": "POD-0"}],
        "materialy": MAT, "przegrody": PRZ, "sciany": sciany, "otwory": otwory, "pomieszczenia": pom,
        "stropy": stropy, "dachy_spadziste": [dach], "slupy": slupy, "belki": belki,
        "fundamenty": {"typ": "plyta", "elementy": fund}, "tarasy": tarasy, "balustrady": balustrady,
    }


# ------------------------------------------------------------------------------------------------ działka
GEO0 = (5526665.31, 5791308.94)      # narożnik SW działki 412/189 (PL-2000 strefa 5) = (0, 0) układu działki
DZ_OBRYS = [(5526665.31, 5791308.94), (5526707.92, 5791315.13), (5526706.39, 5791326.34), (5526699.84, 5791343.06),
            (5526693.36, 5791345.89), (5526662.84, 5791333.94)]
LINIA_SN = [[(5526633.75, 5791323.28), (5526640.05, 5791326.17), (5526661.89, 5791334.67), (5526679.85, 5791341.99),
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
DOM_SW = (21.9, 12.4)       # lico SW ściany domu w układzie działki — wschodnia, płaska część działki (teren 81,2–81,3)


def loc(p):
    return [round(p[0] - GEO0[0], 2), round(p[1] - GEO0[1], 2)]


def dzialka() -> dict:
    a = math.degrees(math.atan2(5791315.13 - 5791308.94, 5526707.92 - 5526665.31))   # równolegle do granicy płd.
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    t = [round(DOM_SW[0] + ca * OS - sa * OS, 3), round(DOM_SW[1] + sa * OS + ca * OS, 3)]
    return {
        "uklad": {"przesuniecie": t, "obrot": round(a, 3),
                  "uwagi": f"układ działki: PL-2000/5 minus ({GEO0[0]}, {GEO0[1]}); rzędne PL-EVRF2007-NH (mapa DXF 24.11.2026)"},
        "dzialka": {"nr": "412/189", "obreb": "Mostki (gm. Lubrza)", "pow": 1200,
                    "obrys": [loc(p) for p in DZ_OBRYS]},
        "teren": {"punkty": [loc(p) + [p[2]] for p in RZEDNE], "warstwice_co": 0.5},
        "uzbrojenie": {"istniejace": [{"branza": "en", "linia": [loc(p) for p in LINIA_SN[0]],
                                       "opis": "napowietrzna linia SN 15 kV — pas technologiczny 15 m (MPZP § 17) "
                                               "wolny od budynków na pobyt ludzi"}]},
        "zielen": [{"id": "Z1", "obrys": [loc(p) for p in DZ_OBRYS], "typ": "trawnik"}],
        "obszar_oddzialywania": {"opis": "Obszar oddziaływania obiektu mieści się w granicach działki 412/189."},
    }


def arkusze() -> dict:
    return {
        "wspolne": {"obiekt": "Dom w Krzemowej Dolinie — budynek mieszkalny jednorodzinny parterowy",
                    "adres": "dz. nr 412/189, obręb Mostki, gm. Lubrza", "inwestor": "(do uzupełnienia)",
                    "kategoria": "I", "stadium": "KONCEPCJA", "branza": "ARCHITEKTURA (AR)", "prefiks_nr": "KD-AR",
                    "data": "2026-12-06", "rewizja": "0",
                    "rewizje": [["0", "Model 3D z koncepcji Inwestora — rysunki z modelu", "2026-12-06"]],
                    "skala": 50, "format": "auto", "numeracja_pomieszczen": "iso", "wysokosc_ciecia": 1.10,
                    "uwagi": ["Rysunki wygenerowane z modelu 3D (model/krzemowa_dolina) — stadium koncepcji, do weryfikacji.",
                              "Wymiary w metrach, rzędne względne; ±0,00 = 81,55 m n.p.m. (przyjęto z mapy DXF)."]},
        "przekroje": [{"id": "A", "x": r3(1.75 - OS), "patrz": "W"}, {"id": "B", "y": r3(1.80 - OS), "patrz": "N"}],
        "arkusze": [
            {"nr": "KD-AR-01", "tytul": "RZUT PARTERU", "typ": "rzut", "kond": "P0"},
            {"nr": "KD-AR-02", "tytul": "RZUT DACHU", "typ": "dach"},
            {"nr": "KD-AR-03", "tytul": "PRZEKRÓJ A-A", "typ": "przekroj", "przekroj": "A"},
            {"nr": "KD-AR-04", "tytul": "PRZEKRÓJ B-B", "typ": "przekroj", "przekroj": "B"},
            {"nr": "KD-AR-05", "tytul": "ELEWACJA POŁUDNIOWA", "typ": "elewacja", "strona": "S"},
            {"nr": "KD-AR-06", "tytul": "ELEWACJA PÓŁNOCNA", "typ": "elewacja", "strona": "N"},
            {"nr": "KD-AR-07", "tytul": "ELEWACJA WSCHODNIA", "typ": "elewacja", "strona": "E"},
            {"nr": "KD-AR-08", "tytul": "ELEWACJA ZACHODNIA", "typ": "elewacja", "strona": "W"},
        ],
    }


def wyposazenie() -> dict:
    vi1, ui0 = LY - T_SZ, T_SZ
    w = [
        {"kond": "P0", "typ": "blat", "linia": [M(U_B - T_SD / 2, vi1), M(ui0, vi1)], "gl": 0.6, "strona": 1, "gorne": True},
        {"kond": "P0", "typ": "blat", "linia": [M(ui0, vi1 - 0.6), M(ui0, 4.70)], "gl": 0.6, "strona": 1, "gorne": False},
        {"kond": "P0", "typ": "zlew", "xy": M(1.75, vi1), "obrot": -90, "wym": [0.8, 0.5]},
        {"kond": "P0", "typ": "lodowka", "xy": M(2.92, vi1), "obrot": -90, "wym": [0.6, 0.65]},
        {"kond": "P0", "typ": "plyta", "xy": M(ui0, 5.10), "obrot": 0, "wym": [0.6, 0.52]},
        {"kond": "P0", "typ": "stol", "xy": M(3.95, 2.40), "obrot": 90, "wym": [1.6, 0.9], "krzesla": 6},
        {"kond": "P0", "typ": "sofa", "xy": M(ui0, 3.30), "obrot": 0, "wym": [2.0, 0.9]},
        {"kond": "P0", "typ": "prysznic", "xy": M(3.85, vi1), "obrot": -90, "wym": [0.9, 0.9]},
        {"kond": "P0", "typ": "umywalka", "xy": M(5.10, vi1), "obrot": -90, "wym": [0.6, 0.45]},
        {"kond": "P0", "typ": "wc", "xy": M(U_B + T_SD / 2, 4.85), "obrot": 0, "wym": [0.38, 0.6]},
        {"kond": "P0", "typ": "pralka", "xy": M(U_C - T_SD / 2, 5.50), "obrot": 180, "wym": [0.6, 0.6]},
        {"kond": "P0", "typ": "lozko", "xy": M(7.30, vi1), "obrot": -90, "wym": [1.6, 2.0]},
        {"kond": "P0", "typ": "szafa", "xy": M(U_C + T_SD / 2, 5.05), "obrot": 0, "wym": [1.2, 0.6]},
        {"kond": "P0", "typ": "lozko", "xy": M(7.40, T_SZ), "obrot": 90, "wym": [1.4, 2.0]},
        {"kond": "P0", "typ": "szafa", "xy": M(U_C + T_SD / 2, 1.00), "obrot": 0, "wym": [1.2, 0.6]},
    ]
    return {"wyposazenie": w}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    hdr = ("# Dom w Krzemowej Dolinie — PLIK GENEROWANY: tools/krzemowa_dolina/buduj_model.py (NIE EDYTOWAĆ RĘCZNIE).\n"
           "# Schemat: docs/SCHEMAT_MODELU.md (dachy spadziste: §11). Układ: x→E, y→N, z↑; (0,0) = oś A × oś 2; m.\n")
    for name, data in (("budynek.yaml", budynek()), ("dzialka.yaml", dzialka()), ("arkusze.yaml", arkusze()),
                       ("wyposazenie.yaml", wyposazenie())):
        txt = yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=140, default_flow_style=None)
        (OUT / name).write_text(hdr + txt, encoding="utf-8")
        print("zapisano", OUT / name)
    print(f"kalenica +{Z_KAL:.3f}, połacie werandy {KAT_W:.2f}°, grubość pionowa dachu ciepłego {D_DSP1:.3f} m")


if __name__ == "__main__":
    main()
