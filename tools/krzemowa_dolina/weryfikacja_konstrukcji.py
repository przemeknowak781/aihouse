#!/usr/bin/env python3
"""Weryfikacja spójności konstrukcyjnej — Dom w Krzemowej Dolinie (konstrukcja szkieletowa drewniana).

Trzy poziomy kontroli, jeden raport (``projekt/krzemowa_dolina/konstrukcja/``):

1. **Spójność geometryczna modelu** (automatycznie z ``budynek.yaml`` + ``dzialka.yaml``): oparcia słupów (płyta
   fundamentowa ocieplona, nadproża, belki, podstawy stalowe na trzonach stóp), belek na słupach i ścianach, korony
   ścian pod krokwiami, ściany nośne na płycie (w obrysie, odległość od krawędzi), przenikanie belek i słupów,
   głębokość posadowienia stóp tarasu (przemarzanie — teren projektowany), drewno nad terenem i pomostem; taras
   zadaszony jako obiekt odrębny (zgłoszenie — art. 29 ust. 1 pkt 22 lit. b PB): dachy bez styku, szczelina pomostu
   przy elewacji, elementy poza obrysem budynku, dach ≤ 50 m², prześwit pod belkami.
2. **Zgodność modelu z koncepcją** (skany 11.11.2026: rzut, fundamenty, więźba, przekrój) — ustrój nośny dachu,
   przekroje, rzędne, podparcia; zmiany wersji 0.3–0.7 (w tym uwagi Inwestora z 19–20.12.2026: dach 40° z blachy,
   ściany wyższe, dom dłuższy o 1 m, taras 4 m) oznaczone „zmiana”.
3. **Orientacyjne sprawdzenie nośności** ustroju zapisanego w modelu (dach płatwiowo-kleszczowy z koncepcji: krokwie
   8×20 co 0,89, płatwie i słupki odczytane z `belki`/`slupy` wraz z jawnymi podporami; zadaszenie tarasu: krokwie
   8×16, belki B1/B7 na słupach 14×14 na podstawach stalowych, ramy z zastrzałami, kotwienie na ssanie wiatru
   (wiata — PN-EN 1991-1-4 7.3), pomost) wg
   PN-EN 1990, PN-EN 1991-1-1/-1-3/-1-4 (+NA), PN-EN 1995-1-1 (+NA), PN-EN 1993-1-1, PN-EN 1992-4, PN-EN 1997-1 —
   belki ciągłe MES (Euler-Bernoulli), łańcuch reakcji krokwie → płatwie / belki → słupki → płyta / stopy; docisk
   płyty do XPS, nośność i odrywanie stóp tarasu, tarcze ścian z OSB/3 (PN-EN 1995-1-1 9.2.4.2, metoda A).

Uwaga: to WERYFIKACJA koncepcji (wychwycenie luk w drogach obciążeń i elementów do przeprojektowania), a nie
projekt konstrukcji — wymaga sprawdzenia i podpisu konstruktora z uprawnieniami. Założenia oznaczone [ZAŁ],
uproszczenia [UPR].

    PYTHONPATH=src python3 tools/krzemowa_dolina/weryfikacja_konstrukcji.py            # MD + JSON
    PYTHONPATH=src python3 tools/krzemowa_dolina/weryfikacja_konstrukcji.py --pdf      # + PDF (pandoc + Chromium)
"""
from __future__ import annotations

import argparse
import datetime
import json
import math
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import yaml
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lamela.dach_spadzisty import dachy_spadziste  # noqa: E402
from lamela.model import load_model  # noqa: E402

MODEL = ROOT / "model" / "krzemowa_dolina" / "budynek.yaml"
DZIALKA = ROOT / "model" / "krzemowa_dolina" / "dzialka.yaml"
OUT = ROOT / "projekt" / "krzemowa_dolina" / "konstrukcja"
NAZWA = "weryfikacja_spojnosci_konstrukcyjnej"


def f(v, nd=2):
    """Liczba po polsku (przecinek dziesiętny, minus typograficzny)."""
    if v is None:
        return "—"
    s = f"{v:.{nd}f}".replace(".", ",")
    return s.replace("-", "−")


def cross2(a, b):
    return float(a[0] * b[1] - a[1] * b[0])


def pct(v):
    return f"{v * 100:.0f}%"


# ================================================================================================ dane wejściowe
_RAW = yaml.safe_load(MODEL.read_text())
_MAT = _RAW["materialy"]
_PRZ = _RAW["przegrody"]
_DD = next(d for d in _RAW["dachy_spadziste"] if d.get("obrys_cieply"))         # DS1 — dach domu
_DT = next(d for d in _RAW["dachy_spadziste"] if not d.get("obrys_cieply"))     # DS2 — zadaszenie tarasu (obiekt odrębny)
_POL = {p["id"]: p for p in _DD["polacie"]}
PRZ_T = _DT["przegroda"]


def _d(prz, mat):
    """grubość warstwy `mat` w przegrodzie `prz` [m]."""
    return next(w["d"] for w in _PRZ[prz]["warstwy"] if w["mat"] == mat)


def _g_warstwy(mat, d):
    """ciężar warstwy [kN/m²]: `ciezar` [kN/m³] z modelu, a gdy brak — gęstość ρ [kg/m³] × g."""
    m = _MAT[mat]
    return d * (m["ciezar"] if m.get("ciezar") else m.get("rho", 0.0) * 9.81 / 1000)


# --- lokalizacja: Lubrza (pow. świebodziński, woj. lubuskie), teren ok. 81–86 m n.p.m. ---
A_NPM = 82.0
S_K = max(0.007 * A_NPM - 1.4, 0.70)       # strefa 1 śniegowa (PN-EN 1991-1-3 NA, rys. NA.1): s_k = 0,007A − 1,4 ≥ 0,70
V_B0 = 22.0                                # strefa 1 wiatrowa (PN-EN 1991-1-4 NA), A ≤ 300 m
H_Z = 0.80                                 # głębokość przemarzania — strefa I (PN-81/B-03020, zachodnia Polska)
QB = 0.5 * 1.25 * V_B0 ** 2 / 1000         # kN/m²

KAT = float(_POL["N"]["kat"])              # połacie domu (model)
KAT_T = float(_DT["polacie"][0]["kat"])    # zadaszenie tarasu (model)
_TG, _TGT = math.tan(math.radians(KAT)), math.tan(math.radians(KAT_T))
_xy = lambda P: [q[1] for q in P["obrys"]]                # noqa: E731 — współrzędne y obrysu połaci
L_POL_S = max(_xy(_POL["S"])) - min(_xy(_POL["S"]))        # rzut połaci płd. domu (okap → kalenica)
D_TAR = max(_xy(_DT["polacie"][0])) - min(_xy(_DT["polacie"][0]))     # głębokość zadaszenia (rzut)
Z_KALEN = float(_POL["S"]["z_okap"]) + L_POL_S * _TG
Z_TAR_TYL = float(_DT["polacie"][0]["z_okap"]) + D_TAR * _TGT          # krawędź tylna (górna) zadaszenia
H_TER = 0.50                               # teren przy budynku i przed tarasem ok. −0,45…−0,50 (najniżej)
Z_E = Z_KALEN + H_TER                      # wysokość odniesienia — dom (kalenica nad terenem)
Z_E_T = Z_TAR_TYL + H_TER                  # wysokość odniesienia — wiata (PN-EN 1991-1-4 7.3(8))


def q_p(z):
    """szczytowe ciśnienie prędkości: kat. terenu II [ZAŁ — zachowawczo; polana w lesie: III] (NA, tabl. NA.3)."""
    return 2.3 * (max(z, 2.0) / 10) ** 0.24 * QB


QP, QP_T = q_p(Z_E), q_p(Z_E_T)            # dom / zadaszenie tarasu
MU1 = 0.8                                  # 5.3.3(4): płotki przeciwśniegowe na okapach — μ ≥ 0,8 także przy α > 30° (bez nich 0,8·(60 − α)/30)
# zadaszenie tarasu niżej niż dach domu — PN-EN 1991-1-3 5.3.6: μ₂ = μ_s + μ_w, zanik na długości l_s do μ₁
H_USK = float(_POL["S"]["z_okap"]) - Z_TAR_TYL             # różnica poziomów okap domu − zadaszenie
L_S = min(max(2 * H_USK, 5.0), 15.0)
MU_W = min(max((2 * L_POL_S + D_TAR) / (2 * H_USK), 0.8), max(2.0 * H_USK / S_K, 0.8), 4.0)     # nawiewanie, γ = 2 kN/m³
MU_S = 0.0 if KAT <= 15 else 2 * (0.5 * MU1 * S_K * L_POL_S) / (L_S * S_K)   # zsuw: 50 % śniegu połaci S (trójkąt na l_s)
MU2_T = MU_S + MU_W
PSI0_W = 0.6                               # wiatr — oddziaływanie towarzyszące
# wiatr na połać (PN-EN 1991-1-4 tabl. 7.4a, θ = 0°): parcie pola H z interpolacji po kącie; ssanie — θ = 90°, pole H −0,8
CP_D_DACH = float(np.interp(KAT, [15, 30, 45], [0.2, 0.4, 0.6])) + 0.3      # pole H + c_pi = −0,3
CP_U_DACH = -(0.8 + 0.2)                                                    # θ = 90° pole H + c_pi = +0,2

# --- wiata jednospadowa (PN-EN 1991-1-4 7.3, tabl. 7.6): c_f i c_p,net (maks. dla każdego φ; min. φ = 0; min. φ = 1)
_CP_WIATA = {0.0: {"cf": (0.2, -0.5, -1.3), "A": (0.5, -0.6, -1.5), "B": (1.8, -1.3, -1.8), "C": (1.1, -1.4, -2.2)},
             5.0: {"cf": (0.4, -0.7, -1.4), "A": (0.8, -1.1, -1.6), "B": (2.1, -1.7, -2.2), "C": (1.3, -1.8, -2.5)},
             10.0: {"cf": (0.5, -0.9, -1.4), "A": (1.2, -1.5, -2.1), "B": (2.4, -2.0, -2.6), "C": (1.6, -2.1, -2.7)}}
PHI_WIATA = 1.0        # zablokowanie pod zadaszeniem: ściana domu 0,6 m za krawędzią tylną [ZAŁ — zachowawczo φ = 1]


def cp_wiata(kat, klucz, phi=PHI_WIATA):
    """(maks., min.) współczynnik wiaty jednospadowej — interpolacja liniowa po kącie i po φ (tabl. 7.6)."""
    ks = sorted(_CP_WIATA)
    mx = float(np.interp(kat, ks, [_CP_WIATA[k][klucz][0] for k in ks]))
    m0 = float(np.interp(kat, ks, [_CP_WIATA[k][klucz][1] for k in ks]))
    m1 = float(np.interp(kat, ks, [_CP_WIATA[k][klucz][2] for k in ks]))
    return mx, m0 + phi * (m1 - m0)


CF_MAX, CF_MIN = cp_wiata(KAT_T, "cf")
CPN = {z: cp_wiata(KAT_T, z) for z in "ABC"}
C_FR_X, C_FR_Y = 0.04, 0.02   # tarcie (7.5, tabl. 7.10): rąbki i krokwie poprzecznie do wiatru / wzdłuż wiatru
H_CZOLA = 0.25                # wysokość czoła dachu zadaszenia (krokiew 16 + deskowanie + pokrycie + obróbka) [ZAŁ]

# --- ciężary warstw [kN/m² połaci] (v0.7: blacha na rąbek na deskowaniu, WF 80 nadkrokwiowo; krokwie 8×20) ---
G_POKR = sum(_g_warstwy(k, _d("DSP1", k)) for k in ("BLACHA_RAB", "MATA_STR", "DESKOWANIE_P"))     # pokrycie z podkładem
WARSTWY_DACH = [(f"Blacha stalowa na rąbek stojący (model: {f(_MAT['BLACHA_RAB']['ciezar'], 1)} kN/m³ × "
                 f"{f(_d('DSP1', 'BLACHA_RAB') * 1000, 0)} mm)", _g_warstwy("BLACHA_RAB", _d("DSP1", "BLACHA_RAB"))),
                ("Mata strukturalna 8 mm", _g_warstwy("MATA_STR", _d("DSP1", "MATA_STR"))),
                (f"Deskowanie pełne {f(_d('DSP1', 'DESKOWANIE_P') * 1000, 0)} mm", _g_warstwy("DESKOWANIE_P", _d("DSP1", "DESKOWANIE_P"))),
                ("Kontrłaty 40×60 co 0,89", 0.04 * 0.06 * 4.2 / 0.89),
                ("Membrana wysokoparoprzepuszczalna", 0.005),
                (f"Płyta drzewnowłóknista WF {f(_d('DSP1', 'WF80') * 1000, 0)} mm nadkrokwiowa (model: ρ = "
                 f"{f(_MAT['WF80']['rho'], 0)} kg/m³)", _g_warstwy("WF80", _d("DSP1", "WF80"))),
                ("Krokwie 8×20 C24 co 0,89 m", 0.08 * 0.20 * 4.2 / 0.89),
                ("Wełna mineralna 20 cm między krokwiami (ρ ≈ 35 kg/m³)", 0.20 * 0.35),
                ("Folia paroizolacyjna", 0.005),
                ("Ruszt 25×50 co 0,40", 0.025 * 0.05 * 4.2 / 0.40),
                ("Boazeria 15 mm", 0.015 * 4.5)]
ROZ_KR_T = 0.64                            # krokwie zadaszenia tarasu co ok. 0,64 m (opis materiału KROKWIE_TAR)
B_KR_T = 0.08                              # szerokość krokwi 8×16 (opis KROKWIE_TAR; wysokość — warstwa modelu)
H_KR_T = _d(PRZ_T, "KROKWIE_TAR")
WARSTWY_TAR = [(f"Blacha stalowa na rąbek stojący (model: {f(_MAT['BLACHA_RAB']['ciezar'], 1)} kN/m³ × "
                f"{f(_d(PRZ_T, 'BLACHA_RAB') * 1000, 0)} mm)", _g_warstwy("BLACHA_RAB", _d(PRZ_T, "BLACHA_RAB"))),
               (f"Mata strukturalna {f(_d(PRZ_T, 'MATA_STR') * 1000, 0)} mm z membraną (model: ρ = "
                f"{f(_MAT['MATA_STR']['rho'], 0)} kg/m³)", _g_warstwy("MATA_STR", _d(PRZ_T, "MATA_STR"))),
               (f"Deskowanie pełne {f(_d(PRZ_T, 'DESKOWANIE') * 1000, 0)} mm (model: ρ = "
                f"{f(_MAT['DESKOWANIE']['rho'], 0)} kg/m³)", _g_warstwy("DESKOWANIE", _d(PRZ_T, "DESKOWANIE"))),
               (f"Krokwie {f(B_KR_T * 100, 0)}×{f(H_KR_T * 100, 0)} C24 co {f(ROZ_KR_T)} m (odkryte; nad słupami podwójne)",
                B_KR_T * H_KR_T * 4.2 / ROZ_KR_T),
               ("Obróbki blacharskie, rynna, łączniki [ZAŁ]", 0.03)]
G_DACH = sum(v for _, v in WARSTWY_DACH)          # na m² połaci
G_TAR = sum(v for _, v in WARSTWY_TAR)
G_SUF = 0.12                                       # sufit płaski między płatwiami (boazeria + ruszt + kleszcze) [ZAŁ]
G_SCIANA = sum(_g_warstwy(w["mat"], w["d"]) for w in _PRZ["SZ1"]["warstwy"])   # SZ1 v0.3 z modelu [kN/m²]
G_SW1 = sum(_g_warstwy(w["mat"], w["d"]) for w in _PRZ["SW1"]["warstwy"])      # ściana C [kN/m²]

# --- materiały drewniane (PN-EN 338, PN-EN 14080) ---
DREWNO = {"C24": dict(fm=24.0, ft0=14.5, fv=4.0, fc0=21.0, fc90=2.5, E=11000.0, E05=7400.0, rho=4.2, gM=1.3, bc=0.2,
                      kc90=1.5),
          "GL24h": dict(fm=24.0, ft0=19.2, fv=3.5, fc0=24.0, fc90=2.5, E=11500.0, E05=9600.0, rho=4.2, gM=1.25, bc=0.1,
                        kc90=1.75),
          "GL28h": dict(fm=28.0, ft0=22.3, fv=3.5, fc0=28.0, fc90=2.5, E=12600.0, E05=10500.0, rho=4.6, gM=1.25, bc=0.1,
                        kc90=1.75)}
KMOD_G, KMOD_S, KMOD_W = 0.6, 0.8, 0.9   # stałe / średniotrwałe (śnieg zachowawczo, użytkowe) / krótkotrwałe (wiatr) [ZAŁ]
KDEF = 0.8                    # kl. użytkowania 2 (dach wentylowany, zadaszenie tarasu) — zachowawczo dla wszystkich elementów dachu
KCR = 0.67
GAM_G, GAM_Q, XI, PSI0_S = 1.35, 1.5, 0.85, 0.5
PSI0_Q, PSI2_Q = 0.7, 0.3     # obciążenie użytkowe kat. A (pomost, podłoga)

# --- ustrój dachu wg koncepcji (więźba + przekrój): ---
ROZ_KR = 0.89                             # rozstaw krokwi dachu domu 81+8 [cm]
D_PLATWI = 1.19                           # płatwie pośrednie ±1,19 m od kalenicy (osie 4 i 6: 191 / 119 / 119 / 191)
SL_KR = (0.08, 0.20)                      # krokwie 8×20 (koncepcja; wysokość w modelu — warstwy KROKWIE / KROKWIE_ODK)
SL_PL = (0.12, 0.20)                      # płatwie 12×20 C24 (koncepcja) — przekroje w modelu: belki[]
SL_SLUP = (0.14, 0.14)                    # słupki pod płatwiami, słupy tarasu
SL_NADPR = (0.14, 0.20)                   # nadproża w ścianach szkieletowych [ZAŁ]
SL_STUD = (0.06, 0.14)                    # słupki ścian 6×14 (warstwa SZKIELET14 v0.3)
L_SL_POJ = 5.0                            # słupki szczytów dłuższe niż 5,0 m — podwójne 2×6×14 (v0.7, ugięcie od wiatru)
ROZ_SLUPKOW = 0.625                       # rozstaw słupków ścian ≤ 0,625 m (opis materiału SZKIELET14)
CP_SC = (0.7 + 0.1 * min(max((Z_E / 6.538 - 0.25) / 0.75, 0), 1)) + 0.3   # ściana: strefa D (h/d) z c_pi = −0,3
T_SZK = _d("SZ1", "SZKIELET14")           # grubość szkieletu (oś ściany = oś szkieletu)

# --- taras: zastrzały (wizualizacja: 10×10, ramię 0,55 od lica słupa / spodu belki) i pomost (opis tarasu T1) ---
SL_ZASTRZ = (0.10, 0.10)                  # zastrzały 10×10 C24 [ZAŁ — tylko w wizualizacji, brak w modelu]
ZASTRZ_AV, ZASTRZ_AH = 0.58, 0.62         # ramię pionowe (węzeł na słupie → spód belki) i poziome (oś słupa → węzeł) [m]
SL_KONTRLEGAR = (0.05, 0.10)              # kontrlegary 5×10 na sztorc co 0,48 m
ROZ_KONTRLEGAR = 0.48
SL_LEGAR = (0.10, 0.12)                   # legary 2×5×12
G_POMOST = 0.025 * 6.0 + 0.05 * 0.10 * 5.5 / 0.48     # deski modrzewiowe 25 mm + kontrlegary [kN/m²]
Q_POMOST = 2.0                            # obciążenie użytkowe pomostu [kN/m²] [ZAŁ — kat. A]
RK = dict(a=0.100, t=0.005, fy=235.0)     # podstawa słupa tarasu: rura 100×100×5 S235 (model: STAL_OCYNK)
E_WSP = 0.10                              # mimośród wspornika legara na podstawie [ZAŁ]
# kotwy podstawy w trzonie: 4 × M12 kl. 5.8 wklejane, h_ef = 120 mm, rozstaw 140 mm (płyta 200×200×10) [ZAŁ]
KOTWY = dict(n=4, d=12, As=84.3, fub=500.0, s=0.14, hef=0.12, k1=7.7, fck=25.0)

# --- posadowienie v0.3 ---
Q_RD_STOPY = 150.0                        # obliczeniowy opór podłoża pod stopami tarasu [kPa] [ZAŁ — brak badań]
F_CD_XPS = 130.0                          # XPS 300: obliczeniowa wytrzymałość długotrwała na ściskanie [kPa] [ZAŁ]
GAM_GRUNT = 18.0                          # ciężar gruntu zasypowego [kN/m³] [ZAŁ]
Q_PODLOGA = 2.0                           # obciążenie użytkowe podłogi [kN/m²] (kat. A) [ZAŁ]

# --- tarcze ścian: OSB/3 15 mm od wewnątrz, gwoździe 2,8×60 co 75 mm na obwodzie arkusza [ZAŁ] ---
GW_D, GW_L, GW_S = 2.8, 60.0, 0.075


# ================================================================================================ narzędzia
@dataclass
class Kontrola:
    grupa: str
    id: str
    opis: str
    wartosc: str
    wymaganie: str
    status: str           # OK | UWAGA | BŁĄD | INFO
    uwagi: str = ""


@dataclass
class Ustalenie:
    waga: str             # A (krytyczne) | B (istotne) | C (drobne)
    temat: str
    opis: str
    zalecenie: str
    ref: str = ""


@dataclass
class Wynik:
    id: str
    nazwa: str
    przekroj: str
    klasa: str
    schemat: str
    warunki: list = field(default_factory=list)   # (opis, efekt, nośność, η, podstawa)
    reakcje: dict = field(default_factory=dict)
    uwagi: list = field(default_factory=list)

    def warunek(self, opis, E, R, jedn, podst, nd=2):
        eta = abs(E) / R if R else float("inf")
        self.warunki.append((opis, f"{f(abs(E), nd)} {jedn}", f"{f(R, nd)} {jedn}", eta, podst))
        return eta

    @property
    def tytul(self):
        return self.nazwa[len(self.id) + 1:] if self.nazwa.startswith(self.id + " ") else self.nazwa

    @property
    def eta(self):
        return max((w[3] for w in self.warunki), default=0.0)


class Belka:
    """Belka ciągła na podporach przegubowych (MES Euler-Bernoulli); obciążenia q(x) [kN/m] i P [kN] w dół.

    Liczone osobno dla przypadków G i S (superpozycja); współrzędna x [m] wzdłuż elementu (rzut lub długość).
    """

    def __init__(self, x0, x1, podpory, EI, n=800):
        self.x0, self.x1, self.pod = x0, x1, sorted(podpory)
        self.EI = EI
        self.n = n

    def licz(self, q, P=()):
        siatka = np.linspace(self.x0, self.x1, self.n + 1)
        spec = np.unique(np.round(np.asarray(list(self.pod) + [p for p, _ in P], float), 6))
        h = (self.x1 - self.x0) / self.n
        # węzły siatki zbyt bliskie punktom szczególnym usuwamy (krótkie elementy → złe uwarunkowanie K)
        siatka = siatka[[np.min(np.abs(spec - t)) > 0.3 * h or t in (self.x0, self.x1) for t in siatka]]
        x = np.unique(np.round(np.concatenate([siatka, spec]), 6))
        x = x[np.concatenate([[True], np.diff(x) > 1e-4])]
        N = len(x)
        K = np.zeros((2 * N, 2 * N))
        F = np.zeros(2 * N)
        qm = np.asarray(q(0.5 * (x[1:] + x[:-1])), float) * np.ones(N - 1)
        for e in range(N - 1):
            L = x[e + 1] - x[e]
            k = self.EI / L ** 3 * np.array([[12, 6 * L, -12, 6 * L], [6 * L, 4 * L * L, -6 * L, 2 * L * L],
                                             [-12, -6 * L, 12, -6 * L], [6 * L, 2 * L * L, -6 * L, 4 * L * L]])
            i = 2 * e
            K[i:i + 4, i:i + 4] += k
            F[i:i + 4] += qm[e] * np.array([L / 2, L * L / 12, L / 2, -L * L / 12])
        for xp, Pv in P:
            F[2 * int(np.argmin(abs(x - xp)))] += Pv
        fix = [2 * int(np.argmin(abs(x - s))) for s in self.pod]
        free = np.array([d for d in range(2 * N) if d not in fix])
        u = np.zeros(2 * N)
        u[free] = np.linalg.solve(K[np.ix_(free, free)], F[free])
        r = K @ u - F
        R = [-r[d] for d in fix]
        # siły wewnętrzne ze statyki (V tuż za węzłem, M — całkowanie V)
        Rx = np.zeros(N)
        for d, Rv in zip(fix, R):
            Rx[d // 2] += Rv
        Px = np.zeros(N)
        for xp, Pv in P:
            Px[int(np.argmin(abs(x - xp)))] += Pv
        V = np.zeros(N)
        M = np.zeros(N)
        Vc = 0.0
        for j in range(N):
            Vc += Rx[j] - Px[j]
            V[j] = Vc
            if j < N - 1:
                L = x[j + 1] - x[j]
                M[j + 1] = M[j] + L * (Vc - qm[j] * L / 2)
                Vc -= qm[j] * L
        return dict(x=x, M=M, V=V, w=u[0::2], R=dict(zip(self.pod, R)))


def comb_uls(G, S, W=None, Wu=None):
    """Obwiednia ULS: max(1,35G/k_mod,G ; 6.10a/6.10b z k_mod,S) — zwraca (wartość obliczeniowa, k_mod) miarodajne
    jako krotkę (E_d, k_mod) maksymalizującą E_d/k_mod. Opcjonalnie wiatr: W — parcie (6.10a/b, ψ₀,W = 0,6,
    k_mod krótkotrwałe), Wu — ssanie (wartości ujemne) z korzystnym ciężarem: 1,0·G + 1,5·Wu."""
    cands = [(GAM_G * G, KMOD_G),
             (GAM_G * G + GAM_Q * PSI0_S * S, KMOD_S),
             (XI * GAM_G * G + GAM_Q * S, KMOD_S)]
    if W is not None:
        cands += [(GAM_G * G + GAM_Q * (PSI0_S * S + PSI0_W * W), KMOD_W),
                  (XI * GAM_G * G + GAM_Q * (S + PSI0_W * W), KMOD_W),
                  (XI * GAM_G * G + GAM_Q * (W + PSI0_S * S), KMOD_W)]
    if Wu is not None:
        cands += [(G + GAM_Q * Wu, KMOD_W)]
    return max(cands, key=lambda c: np.max(np.abs(c[0])) / c[1])


def sprawdz_zginany(wyn: Wynik, rG, rS, b, h, klasa, L_ugiecia, lim_ug, x_wsp=None, cos_a=1.0, wsp_lim=150, psi2=0.0,
                    rW=None, rWu=None):
    """Zginanie (6.11), ścinanie (6.13), ugięcie końcowe (7.2) dla przekroju prostokątnego (S — śnieg, ψ₂ = 0,
    albo obciążenie użytkowe z `psi2`; opcjonalnie wiatr: rW — parcie, rWu — ssanie)."""
    m = DREWNO[klasa]
    W, A = b * h * h / 6, b * h
    MEd, km = comb_uls(rG["M"], rS["M"], rW and rW["M"], rWu and rWu["M"])
    VEd, kv = comb_uls(rG["V"], rS["V"], rW and rW["V"], rWu and rWu["V"])
    M = np.max(np.abs(MEd))
    V = np.max(np.abs(VEd)) * cos_a
    fmd = km * m["fm"] / m["gM"]
    fvd = kv * m["fv"] / m["gM"]
    wyn.warunek("Zginanie σ_m,d ≤ f_m,d", M / W / 1000, fmd, "MPa", "PN-EN 1995-1-1 (6.11)")
    wyn.warunek("Ścinanie τ_d ≤ f_v,d", 1.5 * V / (KCR * A) / 1000, fvd, "MPa", "(6.13), k_cr = 0,67")
    # ugięcie końcowe: w_fin = w_G(1 + k_def) + w_S(1 + ψ₂·k_def) (ψ₂ = 0 dla śniegu, A < 1000 m)
    wG, wS = rG["w"], rS["w"]
    wfin = wG * (1 + KDEF) + wS * (1 + psi2 * KDEF)
    if rW is not None:         # w_fin z wiatrem: w_inst,Q1 + ψ₀·w_inst,Qi (ψ₂ = 0 dla śniegu i wiatru)
        wfin = np.maximum(wfin, wG * (1 + KDEF) + np.maximum(wS + PSI0_W * rW["w"], rW["w"] + PSI0_S * wS))
    wfin = wfin / (cos_a ** 2)
    wup =(wG + rWu["w"]) / (cos_a ** 2) if rWu is not None else np.zeros_like(wfin)   # ssanie: uniesienie (bez pełzania G)
    x = rG["x"]
    if x_wsp is not None:      # wspornik: ugięcie końca względem podpory, limit l_w/150
        xs, xe = x_wsp
        i = int(np.argmin(abs(x - xe)))
        wf = max(float(wfin[i]), -float(wup[i]), 0.0)   # w dół; uniesienie od obrotu nad podporą pomijamy (od ssania — nie)
        wyn.warunek(f"Ugięcie wspornika w_fin ≤ l/{wsp_lim}", wf * 1000, abs(xe - xs) / cos_a / wsp_lim * 1000, "mm",
                    "(7.2), NA [ZAŁ]", nd=1)
    if L_ugiecia:
        mask = np.ones_like(x, bool)
        if x_wsp is not None:
            lo, hi = sorted(x_wsp)
            mask = ~((x > lo) & (x <= hi)) if x_wsp[1] > x_wsp[0] else ~((x >= lo) & (x < hi))
        wf = max(np.max(np.abs(wfin[mask])), np.max(np.abs(wup[mask])))
        wyn.warunek(f"Ugięcie w_fin ≤ l/{lim_ug}", wf * 1000, L_ugiecia / cos_a / lim_ug * 1000, "mm",
                    "(7.2), NA [ZAŁ]", nd=1)
    return M, V


def sprawdz_slup(wyn: Wynik, NG, NS, b, h, L, klasa="C24", MG=0.0, MW=0.0, h_wyb=None):
    """Ściskanie z wyboczeniem (6.23) [+ zginanie od wiatru jako oddziaływanie towarzyszące/wiodące];
    `h_wyb` — wymiar przekroju w płaszczyźnie wyboczenia (domyślnie mniejszy; słupki ścian — h, poszycie trzyma b)."""
    m = DREWNO[klasa]
    A, W = b * h, b * h * h / 6
    i_r = (h_wyb or min(b, h)) / math.sqrt(12)
    lam = L / i_r
    lam_rel = lam / math.pi * math.sqrt(m["fc0"] / m["E05"])
    k = 0.5 * (1 + m["bc"] * (lam_rel - 0.3) + lam_rel ** 2)
    kc = min(1.0, 1 / (k + math.sqrt(k * k - lam_rel ** 2)))
    combos = [(GAM_G * NG, 0.0, KMOD_G),
              (GAM_G * NG + GAM_Q * PSI0_S * NS, GAM_Q * 0.6 * MW, KMOD_S),
              (XI * GAM_G * NG + GAM_Q * NS, GAM_Q * 0.6 * MW, KMOD_S),
              (XI * GAM_G * NG + GAM_Q * PSI0_S * NS, GAM_Q * MW, KMOD_W)]
    best = None
    for N, M, km in combos:
        fc = km * m["fc0"] / m["gM"]
        fm = km * m["fm"] / m["gM"]
        u = N / A / 1000 / (kc * fc) + M / W / 1000 / fm
        if best is None or u > best[0]:
            best = (u, N, M, km)
    u, N, M, km = best
    wyn.uwagi.append(f"L_cr = {f(L)} m, λ = {f(lam, 0)}, λ_rel = {f(lam_rel)}, k_c = {f(kc, 3)}; N_Ed = {f(N, 1)} kN"
                     + (f", M_Ed = {f(M)} kNm (wiatr)" if M else ""))
    eta = wyn.warunek("Ściskanie z wyboczeniem σ_c/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1", u, 1.0, "", "(6.23)/(6.24)", nd=2)
    return eta, N


def docisk(wyn: Wynik, NG, NS, b_ln, l_opar, klasa="C24", opis="Docisk w poprzek włókien"):
    m = DREWNO[klasa]
    N, km = comb_uls(np.array([NG]), np.array([NS]))
    Aef = b_ln * (l_opar + 0.06)
    fc90 = km * m["fc90"] / m["gM"]
    wyn.warunek(opis + " σ_c,90,d ≤ k_c,90·f_c,90,d", float(N[0]) / Aef / 1000, m["kc90"] * fc90, "MPa", "(6.3), l_ef = l + 2·30 mm")


KLASA = {"DREWNO_C24": "C24", "DREWNO_GL24H": "GL24h", "DREWNO_GL28H": "GL28h"}
_PF = next(e for e in _RAW["fundamenty"]["elementy"] if "obrys" in e)
Z_PLYTA = _PF["spod"] + _PF["h"]          # wierzch płyty fundamentowej PF1 — spód podwalin i słupków w ścianach


def gwozdz_FvRk(d, t1, t2, rho_k=350.0, fu=600.0):
    """Nośność charakterystyczna gwoździa gładkiego na ścinanie [kN], jednocięte połączenie płyta OSB (t1) — drewno
    (t2 = zagłębienie ostrza), PN-EN 1995-1-1 (8.6), (8.14), (8.15), (8.22); bez efektu liny [UPR]."""
    fh1 = 65 * d ** -0.7 * t1 ** 0.1               # OSB (8.22)
    fh2 = 0.082 * rho_k * d ** -0.3                # drewno, bez nawiercania (8.15)
    My = 0.3 * fu * d ** 2.6                       # (8.14) [Nmm]
    be = fh2 / fh1
    r = t2 / t1
    tryby = {
        "a": fh1 * t1 * d,
        "b": fh2 * t2 * d,
        "c": fh1 * t1 * d / (1 + be) * (math.sqrt(be + 2 * be ** 2 * (1 + r + r * r) + be ** 3 * r * r) - be * (1 + r)),
        "d": 1.05 * fh1 * t1 * d / (2 + be) * (math.sqrt(2 * be * (1 + be) + 4 * be * (2 + be) * My / (fh1 * d * t1 ** 2)) - be),
        "e": 1.05 * fh1 * t2 * d / (1 + 2 * be) * (math.sqrt(2 * be ** 2 * (1 + be) + 4 * be * (1 + 2 * be) * My / (fh1 * d * t2 ** 2)) - be),
        "f": 1.15 * math.sqrt(2 * be / (1 + be)) * math.sqrt(2 * My * fh1 * d),
    }
    k = min(tryby, key=tryby.get)
    return tryby[k] / 1000, k, fh1, fh2


def ozn(b, h):
    return f"{f(b * 100, 0)}×{f(h * 100, 0)}"


def rzut_st(e):
    """rzut stopy: kwadrat b×b albo prostokąt (oś + b/2 poza końce)."""
    return LineString(e["os"]).buffer(e["b"] / 2, cap_style=3)


def wym_st(e):
    """wymiary stopy w rzucie (wzdłuż x, wzdłuż y) [m]."""
    x0, y0, x1, y1 = rzut_st(e).bounds
    return round(x1 - x0, 2), round(y1 - y0, 2)


def seg_dist(p, a, c):
    """odległość punktu p od odcinka a–c (rzut) i parametr t ∈ [0, L]."""
    a, c, p = (np.asarray(q, float) for q in (a, c, p))
    L = float(np.linalg.norm(c - a))
    u = (c - a) / L
    t = float(np.clip((p - a) @ u, 0.0, L))
    return float(np.linalg.norm(p - (a + t * u))), t


# ================================================================================================ weryfikacja
class Weryfikacja:
    def __init__(self):
        self.m = load_model(str(MODEL), str(DZIALKA), strict=False)
        self.raw = self.m.raw
        dachy = dachy_spadziste(self.m)
        self.dach = next(D for D in dachy if D.obrys_cieply is not None)           # DS1 — dom
        self.dach_t = next(D for D in dachy if D.obrys_cieply is None)             # DS2 — zadaszenie tarasu
        self.kontrole: list[Kontrola] = []
        self.ustalenia: list[Ustalenie] = []
        self.wyniki: list[Wynik] = []
        self.wiersze_obc: list = []
        self.sciany = {s["id"]: s for s in self.raw["sciany"]}
        self.otwory = self.raw["otwory"]
        self.slupy = {s["id"]: s for s in self.raw["slupy"]}
        self.belki = {b["id"]: b for b in self.raw["belki"]}
        self.fund = {e["id"]: e for e in self.raw["fundamenty"]["elementy"]}
        self.prz = self.raw["przegrody"]
        self.mat = self.raw["materialy"]
        # geometria dachu z modelu
        pol = {p["id"]: p for p in self.dach.raw["polacie"]}
        self.y_kal = min(p[1] for p in pol["N"]["obrys"])
        self.y_okS = pol["S"]["okap"][0][1]
        self.y_okN = pol["N"]["okap"][0][1]
        osie = self.raw["osie"]
        self.xA, self.xB, self.xC, self.xD = (osie["x"][k] for k in "ABCD")
        self.y2, self.y7 = osie["y"]["2"], osie["y"]["7"]
        # posadowienie v0.3: płyta PF1, krawędź XPS (FX), opaska (FO), stopy FS/FP z trzonami FS…T/FP…T
        self.plyta = next(e for e in self.fund.values() if "obrys" in e)
        self.plyta_poly = Polygon(self.plyta["obrys"])
        self.stopy_f = {fid: e for fid, e in self.fund.items() if e.get("mat") == "BET_C25" and not fid.endswith("T")}
        self.trzony = {fid: e for fid, e in self.fund.items() if e.get("mat") == "BET_C25" and fid.endswith("T")}
        self.opaski = {fid: e for fid, e in self.fund.items() if e.get("mat") == "XPS300"}
        self.podstawy = {sid: s for sid, s in self.slupy.items() if s["mat"] == "STAL_OCYNK"}
        self.komin = next((s for s in self.slupy.values() if s["mat"] == "STAL_KOMIN"), None)
        # taras zadaszony: słupy drewniane na podstawach stalowych w dwóch rzędach, belki oparte na tych słupach
        self.tar_sl = sorted((s for s in self.slupy.values() if s["mat"] in KLASA and self.podstawa_pod(s)),
                             key=lambda s: (s["xy"][1], s["xy"][0]))
        ids_t = {s["id"] for s in self.tar_sl}
        B = list(self.belki.values())
        self.belki_tar = [b for b in B if any(q["typ"] == "slup" and str(q["id"]) in ids_t for q in b.get("podpory") or [])]
        self.y_f = min(s["xy"][1] for s in self.tar_sl)                   # rząd przedni (oś 1)
        self.y_t = max(s["xy"][1] for s in self.tar_sl)                   # rząd tylny (przy domu)
        self.sl_f = sorted((s for s in self.tar_sl if abs(s["xy"][1] - self.y_f) < 0.01), key=lambda s: s["xy"][0])
        self.sl_t = sorted((s for s in self.tar_sl if abs(s["xy"][1] - self.y_t) < 0.01), key=lambda s: s["xy"][0])
        bx = [b for b in self.belki_tar if self.kier(b) == "x"]
        self.bT1 = next(b for b in bx if abs(b["os"][0][1] - self.y_f) < 0.01)      # belka czołowa (przód)
        self.bT7 = next(b for b in bx if abs(b["os"][0][1] - self.y_t) < 0.01)      # belka tylna
        self.bTp = sorted((b for b in self.belki_tar if self.kier(b) == "y"), key=lambda b: b["os"][0][0])   # ramy skrajne
        # więźba domu: płatwie (belki wzdłuż x poza tarasem) — S, kalenicowa, N
        self.bS, self.bK, self.bN = sorted((b for b in B if b not in self.belki_tar and self.kier(b) == "x"),
                                           key=lambda b: b["os"][0][1])
        self.y_pS, self.y_pN = self.bS["os"][0][1], self.bN["os"][0][1]
        # zadaszenie tarasu DS2: krawędź okapu (przód) i krawędź tylna (górna)
        Pt = self.dach_t.polacie[0]
        bx0, by0, bx1, by1 = Pt.obrys.bounds
        self.x_t0, self.x_t1 = bx0, bx1
        self.y_okT = float(Pt.okap[0][1])
        self.y_grT = by1 if abs(self.y_okT - by0) < 1e-6 else by0
        self.d_T = abs(self.y_grT - self.y_okT)
        self._teren = None
        self.h_kr = next(w["d"] for w in self.prz["DSP1"]["warstwy"] if w["mat"] == "KROKWIE")
        self.h_kr_w = next(w["d"] for w in self.prz["DSP2"]["warstwy"] if w["mat"] == "KROKWIE_ODK")   # okapy domu
        self.h_kr_t = H_KR_T
        self.R_bel: dict = {}
        self.wfin: dict = {}
        self.pod_dzialowe: list = []

    # ---------------------------------------------------------------- pomocnicze geometryczne
    @staticmethod
    def kier(b):
        (x0, y0), (x1, y1) = b["os"]
        return "x" if abs(x1 - x0) >= abs(y1 - y0) else "y"

    def wsp(self, b, pt):
        """współrzędna punktu wzdłuż osi belki (x — belki wzdłuż x, y — wzdłuż y)."""
        return float(pt[0] if self.kier(b) == "x" else pt[1])

    def zakres_b(self, b):
        i = 0 if self.kier(b) == "x" else 1
        return float(b["os"][0][i]), float(b["os"][1][i])

    def podpory(self, b):
        """[(współrzędna, typ, id)] — podpory belki zapisane w modelu (`belki[].podpory`)."""
        a, c = (np.asarray(p, float) for p in b["os"])
        u = (c - a) / np.linalg.norm(c - a)
        return sorted((self.wsp(b, a + q["s"] * u), q["typ"], str(q["id"])) for q in b.get("podpory") or [])

    @staticmethod
    def sek(b):
        return b["b"], b["h"], KLASA.get(b["mat"], "C24")

    def teren(self, xy):
        """rzędna terenu (względna) — teren projektowany z widoków (`teren.w_widokach`), inaczej istniejący."""
        if self._teren is None:
            from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator
            try:
                pts = self.m.dz.teren_punkty_widokow()
            except AttributeError:
                pts = self.m.dz.teren_punkty()
            self._teren = (LinearNDInterpolator(pts[:, :2], pts[:, 2]), NearestNDInterpolator(pts[:, :2], pts[:, 2]))
        v = float(self._teren[0](xy[0], xy[1]))
        if v != v:
            v = float(self._teren[1](xy[0], xy[1]))
        return v

    def teren_wokol(self, xy, r):
        """najniższa rzędna terenu na okręgu o promieniu r wokół punktu (i w punkcie)."""
        return min([self.teren(xy)] + [self.teren((xy[0] + r * math.cos(a), xy[1] + r * math.sin(a)))
                                       for a in np.linspace(0, 2 * math.pi, 12, endpoint=False)])

    @staticmethod
    def srodek(e):
        return (np.asarray(e["os"][0], float) + np.asarray(e["os"][1], float)) / 2

    def t_dach(self, prz, do_mat):
        """grubość warstw od wierzchu do spodu warstwy `do_mat` włącznie (prostopadle)."""
        t = 0.0
        for w in self.prz[prz]["warstwy"]:
            t += w["d"]
            if w["mat"] == do_mat:
                return t
        return t

    def cieply(self, x, y):
        oc = self.dach.obrys_cieply
        return oc is not None and oc.contains(Point(float(x), float(y)))

    def spod_krokwi(self, x, y):
        """rzędna spodu krokwi dachu domu w punkcie (x, y): dach ciepły DSP1 (w obrysie domu) lub okap DSP2."""
        p = self.dach.polac_w(x, y)
        if self.cieply(x, y):
            t = self.t_dach("DSP1", "KROKWIE")
        else:
            t = self.t_dach("DSP2", "KROKWIE_ODK")
        return self.dach.z_top(x, y) - t / math.cos(math.radians(p.kat))

    def spod_krokwi_tar(self, x, y):
        """rzędna spodu krokwi zadaszenia tarasu (DS2, przegroda DSP3) w punkcie (x, y)."""
        P = self.dach_t.polacie[0]
        return float(P.z_top(x, y)) - self.t_dach(PRZ_T, "KROKWIE_TAR") / P.cos

    def z_korony(self, sid, s):
        w = self.sciany[sid]
        pr = w.get("profil_gorny")
        if not pr:
            return w["z_do"]
        return float(np.interp(s, [q[0] for q in pr], [q[1] for q in pr]))

    def otwor_pod(self, sid, s_pt, z=None):
        """otwór ściany `sid` pod punktem s (od początku osi) — zwraca dict lub None."""
        for o in self.otwory:
            if o["sciana"] == sid and o["odl"] - 0.07 <= s_pt <= o["odl"] + o["szer"] + 0.07:
                return o
        return None

    def s_na_scianie(self, sid, xy):
        a, b = (np.asarray(p, float) for p in self.sciany[sid]["os"])
        u = (b - a) / np.linalg.norm(b - a)
        return float((np.asarray(xy) - a) @ u)

    def sciana_slupa(self, xy, tol=0.03):
        """(id ściany, s) — ściana, w której osi stoi słup, albo None."""
        for wid, w in self.sciany.items():
            d, t = seg_dist(xy, *w["os"])
            L = float(np.linalg.norm(np.subtract(w["os"][1], w["os"][0])))
            if d < tol and -tol <= t <= L + tol:
                return wid, t
        return None

    def belki_nad(self, s):
        """belki, których spód = wierzch słupa, a oś przechodzi nad słupem."""
        out = []
        for bid, b in self.belki.items():
            d, _t = seg_dist(s["xy"], *b["os"])
            if d < b["b"] / 2 and abs(b["spod"] - s["z_do"]) < 0.005:
                out.append(bid)
        return out

    def belka_pod(self, s):
        for bid, b in self.belki.items():
            d, _t = seg_dist(s["xy"], *b["os"])
            if d < b["b"] / 2 and abs(b["spod"] + b["h"] - s["z_od"]) < 0.005:
                return bid
        return None

    def podstawa_pod(self, s):
        """id podstawy stalowej, na której stoi słup drewniany (oś i rzędna zgodne), albo None."""
        for pid, p in self.podstawy.items():
            if np.linalg.norm(np.subtract(p["xy"], s["xy"])) < 0.02 and abs(p["z_do"] - s["z_od"]) < 0.005:
                return pid
        return None

    def trzon_pod(self, xy, z):
        """id trzonu stopy, którego wierzch = z, a oś przechodzi pod punktem xy, albo None."""
        for fid, e in self.trzony.items():
            if np.linalg.norm(self.srodek(e) - np.asarray(xy, float)) < e["b"] / 2 and abs(e["spod"] + e["h"] - z) < 0.005:
                return fid
        return None

    def na_plycie(self, xy):
        return self.plyta_poly.contains(Point(float(xy[0]), float(xy[1])))

    def oparcie(self, s):
        """('podstawa'|'plyta'|'nadproze'|'belka'|None, id elementu, ściana, otwór) — na czym stoi słup."""
        sc = self.sciana_slupa(s["xy"])
        pid = self.podstawa_pod(s)
        if pid:
            return "podstawa", pid, None, None
        if sc:
            wid, t = sc
            if abs(s["z_od"] - Z_PLYTA) < 0.005:
                return "plyta", self.plyta["id"] if self.na_plycie(s["xy"]) else None, wid, None
            o = self.otwor_pod(wid, t)
            if o is not None and abs(o["parapet"] + o["wys"] + SL_NADPR[1] - s["z_od"]) < 0.005:
                return "nadproze", o["id"], wid, o
            return None, None, wid, None
        bid = self.belka_pod(s)
        return ("belka", bid, None, None) if bid else (None, None, None, None)

    def opis_slupa(self, s):
        typ, ref, wid, _o = self.oparcie(s)
        gdzie = {"S0-04": "w szczycie A", "S0-02": "w szczycie D", "S0-05": "w ścianie C"}.get(wid, f"w ścianie {wid}" if wid else "")
        if typ == "podstawa":
            return f"Słup tarasu ({'przedni' if abs(s['xy'][1] - self.y_f) < 0.01 else 'tylny'})", \
                f"na podstawie stalowej {ref}"
        if typ == "plyta":
            return f"Słupek {gdzie}", f"od płyty {ref} (podwalina)"
        if typ == "nadproze":
            return f"Stolec {gdzie}", f"na nadprożu otworu {ref}"
        if typ == "belka":
            return "Stolec na belce " + ref, f"na belce {ref}"
        return "Słup", "brak oparcia"

    # ================================================================ 1. spójność geometryczna modelu
    def kontrole_geometrii(self):
        K = self.kontrole.append
        # 1a. słupy — oparcie (płyta PF1, nadproża, belki, podstawy stalowe na trzonach stóp)
        for sid, s in self.slupy.items():
            if s["mat"] == "STAL_OCYNK":
                tid = self.trzon_pod(s["xy"], s["z_od"])
                st_ = self.stopy_f.get(tid[:-1]) if tid else None
                ok = tid is not None and st_ is not None and abs(st_["spod"] + st_["h"] - self.trzony[tid]["spod"]) < 0.005
                K(Kontrola("Słupy", sid, f"Podstawa stalowa {s['przekroj']} — oparcie",
                           f"spód {f(s['z_od'])}" + (f" = wierzch trzonu {tid} ({ozn(self.trzony[tid]['b'], self.trzony[tid]['b'])}); "
                                                     f"trzon na stopie {tid[:-1]} {ozn(*wym_st(st_))}, spód {f(st_['spod'])}"
                                                     if ok else ""),
                           "trzon → stopa w osi słupa", "OK" if ok else "BŁĄD",
                           "" if ok else "Podstawa stalowa bez trzonu / stopy pod spodem."))
                continue
            if s["mat"] not in KLASA:
                K(Kontrola("Słupy", sid, "Element ustroju?", f"{s['mat']}, z {f(s['z_od'])}…{f(s['z_do'])}",
                           "—", "INFO", "Komin systemowy zapisany jako „słup” — nie jest elementem ustroju nośnego; "
                           "przejście przez połać N wymaga wymianu i odstępu od drewna wg DTR komina."))
                continue
            typ, ref, wid, o = self.oparcie(s)
            if typ == "podstawa":
                t = self.raw["tarasy"][0]
                dz = s["z_od"] - t["rzedna"]
                K(Kontrola("Słupy", sid, f"Słup tarasu na podstawie stalowej {ref}",
                           f"spód słupa {f(s['z_od'])} = wierzch {ref}; nad pomostem {f(dz * 100, 0)} cm",
                           "oś i rzędna zgodne; drewno ≥ 15 cm nad pomostem (K-B8)", "OK" if dz >= 0.15 - 1e-3 else "UWAGA"))
            elif typ == "plyta":
                K(Kontrola("Słupy", sid, f"Słupek w ścianie {wid} — oparcie", f"wierzch płyty {f(Z_PLYTA, 3)}, "
                           f"{'w obrysie ' + ref if ref else 'poza obrysem płyty'}",
                           "płyta ocieplona pod słupkiem", "OK" if ref else "BŁĄD",
                           "Siła skupiona na płycie — docisk do XPS (§4.3); przebicie płyty — w PT." if ref else
                           "Słupek poza obrysem płyty fundamentowej."))
            elif typ == "nadproze":
                K(Kontrola("Słupy", sid, f"Stolec w ścianie {wid} — oparcie",
                           f"nadproże otworu {ref} ({f(o['szer'])} m), wierzch {f(s['z_od'])}", "nadproże 14×20 pod stolcem",
                           "OK", "Nadproże obciążone siłą skupioną — §5 poz. N-…"))
            elif typ == "belka":
                K(Kontrola("Słupy", sid, f"Stolec na belce {ref}", f"spód stolca {f(s['z_od'])} = wierzch {ref}", "równe", "OK"))
            else:
                K(Kontrola("Słupy", sid, "Oparcie", f"z_od = {f(s['z_od'])}" + (f" w ścianie {wid}" if wid else ""),
                           "płyta / nadproże / belka / podstawa", "BŁĄD"))
        # 1b. słupy ↔ belki (wierzch słupa = spód belki, słup pod osią belki)
        for sid, s in self.slupy.items():
            if s["mat"] not in KLASA:
                continue
            nad = self.belki_nad(s)
            K(Kontrola("Słupy", sid, "Element podpierany", ", ".join(nad) or "—", "belka/płatew nad słupem",
                       "OK" if nad else "BŁĄD"))
        # 1c. belki ↔ podpory zapisane w modelu
        self.wezly = []
        self.boczne = set()
        for bid, b in self.belki.items():
            a, c = (np.asarray(p, float) for p in b["os"])
            L = float(np.linalg.norm(c - a))
            u = (c - a) / L
            top = b["spod"] + b["h"]
            opisy, st, uw = [], "OK", []
            for q in b.get("podpory") or []:
                p = a + q["s"] * u
                typ, iid = q["typ"], str(q["id"])
                if typ == "slup":
                    s = self.slupy.get(iid)
                    na_osi = s is not None and np.linalg.norm(np.asarray(s["xy"]) - p) < 0.02
                    if na_osi and abs(s["z_do"] - b["spod"]) < 0.005:
                        opisy.append(f"słup {iid}")
                    elif na_osi and s["z_od"] < b["spod"] and s["z_do"] >= top - 0.005:
                        opisy.append(f"bok słupa {iid}")
                        st = "UWAGA" if st == "OK" else st
                        nad = ", ".join(self.belki_nad(s)) or "—"
                        uw.append(f"{iid} przechodzi obok belki do +{f(s['z_do'], 2)} ({nad}) — połączenie boczne (śruby, "
                                  "wieszak); w modelu przekroje słupa i belki nachodzą na siebie: w PT kleszcze 2× "
                                  "obejmujące słup albo wrąb w słupie.")
                        self.boczne.add((bid, iid))
                    else:
                        opisy.append(f"słup {iid}")
                        st = "BŁĄD"
                        uw.append(f"{iid}: słup nie stoi pod belką lub wierzch ≠ spód belki.")
                elif typ == "sciana":
                    d, t = seg_dist(p, *self.sciany[iid]["os"])
                    zk = self.z_korony(iid, t)
                    if abs(zk - b["spod"]) < 0.005 and d < 0.05:
                        opisy.append(f"korona {iid}")
                    elif d < 0.25 and top <= zk + 0.005:
                        opisy.append(f"wieszak przy {iid}")
                        st = "UWAGA" if st == "OK" else st
                        uw.append(f"Koniec belki przy licu ściany {iid}, wierzch {f(top, 3)} — {f((zk - top) * 100, 0)} cm poniżej "
                                  "korony: oparcie tylko przez wieszak stalowy do słupka ściany (lub słupek pod belką).")
                        self.wezly.append((bid, iid, "wieszak przy ścianie"))
                    else:
                        st = "BŁĄD"
                        opisy.append(f"{iid}?")
                        uw.append(f"{iid}: podpora poza ścianą / poniżej korony.")
                elif typ == "belka":
                    o = self.belki[iid]
                    d, _t = seg_dist(p, *o["os"])
                    if abs(d - o["b"] / 2) < 0.02 and self.kier(o) != self.kier(b):
                        opisy.append(f"wieszak na {iid}")
                        uw.append(f"Koniec przy licu {iid}: wieszak stalowy na boku {iid} (spód {f(b['spod'], 3)} / {f(o['spod'], 3)}, "
                                  f"wierzch {f(top, 3)} / {f(o['spod'] + o['h'], 3)}).")
                        self.wezly.append((bid, iid, "wieszak na belce"))
                    else:
                        st = "BŁĄD"
                        opisy.append(f"{iid}?")
                        uw.append(f"{iid}: koniec belki nie dochodzi do lica belki podpierającej.")
            ss = sorted(q["s"] for q in b.get("podpory") or [])
            if not ss:
                K(Kontrola("Belki", bid, "Podparcie wg modelu (`podpory`)", "brak", "słup / ściana / belka", "BŁĄD"))
                continue
            K(Kontrola("Belki", bid, "Podparcie wg modelu (`podpory`)",
                       "; ".join(opisy) + f"; wsporniki {f(ss[0])} / {f(L - ss[-1])} m", "pod osią belki, rzędne zgodne", st,
                       " ".join(uw)))
        # 1d. belki tarasu ↔ krawędzie boczne zadaszenia (krokwie skrajne na belkach B1/B7)
        for b in (self.bT1, self.bT7):
            x0, x1 = self.zakres_b(b)
            d0, d1 = x0 - self.x_t0, self.x_t1 - x1
            ok = max(d0, d1) <= 0.15 + 1e-3
            K(Kontrola("Belki", b["id"], "Zasięg pod krawędzie boczne zadaszenia (krokwie skrajne)",
                       f"końce x = {f(x0, 3)} / {f(x1, 3)}; krawędzie połaci {f(self.x_t0, 3)} / {f(self.x_t1, 3)} → "
                       f"{f(d0 * 100, 0)} / {f(d1 * 100, 0)} cm", "czoło belki ≤ 15 cm za krawędzią (C-08)",
                       "OK" if ok else "UWAGA",
                       f"Krokiew skrajna w osi ≥ {f((max(d0, d1) + B_KR_T / 2) * 100, 0)} cm od krawędzi połaci (na belce), "
                       "deskowanie wysunięte wspornikowo, wiatrownica." if ok else
                       "Krokwie skrajne poza belką — wysunąć belki lub skrócić okap boczny."))
        # 1e. ściany nośne na płycie PF1 (w obrysie, odległość szkieletu od krawędzi płyty)
        kraw = self.plyta_poly.exterior
        self.kraw_scian = {}
        for wid, w in self.sciany.items():
            if self.prz[w["przegroda"]]["typ"] not in ("sciana_zewn", "sciana_wewn_nosna"):
                continue
            a, c = (np.asarray(p, float) for p in w["os"])
            L = np.linalg.norm(c - a)
            u = (c - a) / L
            n = np.array([-u[1], u[0]])
            pts = [a + t * u + sg * (T_SZK / 2) * n for t in np.linspace(0, L, 25) for sg in (-1, 1)]
            wew = all(self.na_plycie(q) for q in pts)
            dmin = min(kraw.distance(Point(*q)) for q in pts)
            self.kraw_scian[wid] = dmin
            zew = self.prz[w["przegroda"]]["typ"] == "sciana_zewn"
            st = "OK" if wew and dmin >= 0.05 - 1e-3 else ("UWAGA" if wew else "BŁĄD")
            K(Kontrola("Fundamenty", wid, f"Ściana nośna na płycie {self.plyta['id']} (w obrysie, odległość od krawędzi)",
                       f"szkielet {f(T_SZK * 100, 0)} cm {'w obrysie' if wew else 'POZA obrysem'}; lico szkieletu od krawędzi "
                       f"płyty {f(dmin * 100, 1)} cm", "w obrysie; ≥ 5 cm (kotwy podwaliny)", st,
                       ("Płyta ocieplona bez żeber — obciążenie liniowe przez płytę na XPS (§4.3); kotwy podwaliny "
                        "z odległością od krawędzi wg ETA kotwy." if zew else
                        "Ściana wewnętrzna na płycie bez żebra — docisk do XPS (§4.3), zginanie płyty w PT.")
                       if wew else "Szkielet wystaje poza płytę."))
        # 1f. ściany ze słupkami — grubość warstwy konstrukcyjnej; ścianki działowe pod płatwiami (ugięcie)
        w_sl = {}
        for sid, s in self.slupy.items():
            sc = self.sciana_slupa(s["xy"]) if s["mat"] in KLASA else None
            if sc:
                w_sl.setdefault(sc[0], []).append(sid)
        for wid, ids in w_sl.items():
            w = self.sciany[wid]
            tk = [x["d"] for x in self.prz[w["przegroda"]]["warstwy"] if x.get("konstrukcyjna")][0]
            t = sum(x["d"] for x in self.prz[w["przegroda"]]["warstwy"])
            K(Kontrola("Ściany", wid, "Słupki pod płatwiami w ścianie", f"{', '.join(ids)}; {w['przegroda']} {f(t * 100, 1)} cm, "
                       f"warstwa konstr. {f(tk * 100, 0)} cm", f"słupek {f(SL_SLUP[0] * 100, 0)}×{f(SL_SLUP[1] * 100, 0)} w warstwie",
                       "OK" if tk >= SL_SLUP[0] - 1e-6 else "BŁĄD"))
        for wid, w in self.sciany.items():
            if self.prz[w["przegroda"]]["typ"] != "scianka_dzialowa":
                continue
            a, c = (np.asarray(p, float) for p in w["os"])
            for bm in (self.bS, self.bK, self.bN):
                y, hb = bm["os"][0][1], bm["b"] / 2
                ys = sorted([a[1], c[1]])
                if ys[1] < y - hb or ys[0] > y + hb:
                    continue
                if abs(c[1] - a[1]) < 1e-6:
                    xs = sorted([a[0], c[0]])
                    zk = w["z_do"]
                else:
                    xs = [a[0], a[0]]
                    sm = (max(ys[0], y - hb) + min(ys[1], y + hb)) / 2 - ys[0]
                    zk = self.z_korony(wid, sm)
                gap = bm["spod"] - zk
                if gap > 0.05:
                    continue
                self.pod_dzialowe.append((wid, bm["id"], xs[0], xs[1]))
                K(Kontrola("Ściany", wid, f"Ścianka działowa pod płatwią {bm['id']} (bez słupka)",
                           f"korona {f(zk, 3)}, spód płatwi {f(bm['spod'], 3)} (między nimi sufit {f(gap * 1000, 0)} mm)",
                           "szczelina ≥ ugięcie płatwi", "UWAGA",
                           "Ścianka nie może podpierać płatwi: mocowanie przesuwne do sufitu, szczelina ≥ w_fin płatwi (§1, §5)."))
        # 1g. korony ścian okapowych ↔ spód krokwi
        for wid in ("S0-01", "S0-03"):
            w = self.sciany[wid]
            a = np.asarray(w["os"][0], float)
            ysgn = -1 if wid == "S0-01" else 1
            xs = 0.3
            z = min(self.spod_krokwi(xs, a[1] + ysgn * T_SZK / 2), self.spod_krokwi(xs, a[1] - ysgn * T_SZK / 2))
            K(Kontrola("Dach/ściany", wid, "Korona ściany okapowej (szkielet, oczep) pod krokwiami",
                       f"korona {f(w['z_do'], 3)}; spód krokwi {ozn(SL_KR[0], self.h_kr)} nad szkieletem: {f(z, 3)}",
                       "korona ≤ spód krokwi (murłata)", "OK" if w["z_do"] <= z + 0.003 else "BŁĄD"))
        # 1h. ściany z profilem korony ↔ spód połaci (z wykończeniem)
        cen = np.array([self.xD / 2, self.y7 / 2])
        for wid, w in self.sciany.items():
            if not w.get("profil_gorny"):
                continue
            a, c = (np.asarray(p, float) for p in w["os"])
            L = np.linalg.norm(c - a)
            u = (c - a) / L
            zew = self.prz[w["przegroda"]]["typ"] == "sciana_zewn"
            worst = -1.0
            for s in sorted(set([q[0] for q in w["profil_gorny"]] + list(np.arange(0.0, L, 0.25)))):
                if not (0 <= s <= L):
                    continue
                p = a + s * u
                if zew:
                    p = p + 0.05 * (cen - p) / np.linalg.norm(cen - p)
                zs = self.dach.z_spod(p[0], p[1])
                worst = max(worst, self.z_korony(wid, s) - zs)
            K(Kontrola("Dach/ściany", wid, "Profil korony ↔ spód połaci (z wykończeniem)",
                       f"maks. przekroczenie {f(max(worst, 0) * 1000, 0)} mm", "≤ 0", "OK" if worst <= 0.005 else "UWAGA"))
        # 1i. belki i płatwie ↔ spód krokwi (oparcie krokwi, kolizje): dom — DSP1 w obrysie, taras — DS2 (DSP3)
        dom = {P.id for P in self.dach.polacie}
        for bid, b in self.belki.items():
            top = b["spod"] + b["h"]
            x0, x1 = self.zakres_b(b)
            tar = b in self.belki_tar
            nosna = not (tar and self.kier(b) == "y")
            pts = []
            if tar:
                if self.kier(b) == "x":
                    y = b["os"][0][1]
                    pts = [self.spod_krokwi_tar(x, y) for x in np.linspace(max(x0, self.x_t0) + 0.05,
                                                                           min(x1, self.x_t1) - 0.05, 60)]
                else:
                    x = b["os"][0][0]
                    lo, hi = sorted((x0, x1))
                    pts = [self.spod_krokwi_tar(x, y) for y in np.linspace(lo + 0.05, hi - 0.05, 40)
                           if self.dach_t.polac_w(x, y) is not None]
            elif self.kier(b) == "x":
                y = b["os"][0][1]
                for x in np.linspace(max(x0, self.xA) + 0.1, min(x1, self.xD) - 0.1, 80):
                    P = self.dach.polac_w(x, y)
                    if P is not None and P.id in dom and self.cieply(x, y):
                        pts.append(self.spod_krokwi(x, y))
            if not pts:
                continue
            zk = np.array(pts)
            kol = float(np.max(top - zk))
            gap = float(np.min(zk - top))
            st = "BŁĄD" if kol > 0.005 else ("UWAGA" if nosna and gap > 0.01 else "OK")
            uw = ""
            if tar and nosna and gap > 0.002:
                uw = (f"Szczelina {f(gap * 1000, 0)} mm (rzędna belki zaokrąglona w dół do 1 cm) — podkładka lub zacios "
                      "krokwi na belce.")
            elif tar and not nosna:
                uw = (f"Belka ramy poprzecznej (zastrzały) pod krokwiami podwójnymi; krokwie opierają się na "
                      f"{self.bT1['id']} i {self.bT7['id']}.")
            K(Kontrola("Dach/więźba", bid, "Wierzch belki ↔ spód krokwi" + (" (oparcie krokwi)" if nosna else " (rama poprzeczna)"),
                       f"wierzch {f(top, 3)}; spód krokwi {f(zk.min(), 3)}…{f(zk.max(), 3)}"
                       + (" (zadaszenie DS2)" if tar else "") + f"; kolizja {f(max(kol, 0) * 1000, 0)} mm"
                       + (f", szczelina min. {f(max(gap, 0) * 1000, 0)} mm" if nosna else ""),
                       "wierzch = spód krokwi" if nosna else "wierzch ≤ spód krokwi", st, uw))
        # 1j. sufit płaski ↔ płatwie pośrednie
        st_ = self.raw["stropy"][0]
        ys = [p[1] for p in st_["obrys"]]
        y0, y1 = min(ys), max(ys)
        zsuf = st_["wierzch"] - st_["grubosc"]
        e0, e1 = self.y_pS - self.bS["b"] / 2, self.y_pN + self.bN["b"] / 2
        K(Kontrola("Dach/sufit", st_["id"], "Zasięg sufitu płaskiego ↔ płatwie pośrednie", f"y {f(y0, 3)}…{f(y1, 3)}",
                   f"lica zewn. płatwi {f(e0, 3)}…{f(e1, 3)} (koncepcja: sufit na dolnej krawędzi płatwi)",
                   "OK" if abs(y0 - e0) < 0.01 and abs(y1 - e1) < 0.01 else "UWAGA"))
        zp = min(self.bS["spod"], self.bN["spod"])
        K(Kontrola("Dach/sufit", st_["id"], "Sufit pod płatwiami", f"spód sufitu {f(zsuf, 3)}, wierzch {f(st_['wierzch'], 3)}; "
                   f"spód płatwi {f(zp, 3)}", "wierzch sufitu ≤ spód płatwi", "OK" if st_["wierzch"] <= zp + 0.002 else "BŁĄD"))
        zs = self.dach.z_spod(1.0, e0 - 0.002)
        self.h_widoczna = zs - zsuf
        K(Kontrola("Dach/sufit", st_["id"], "Skos przy licu płatwi", f"skos {f(zs, 3)}; sufit {f(zsuf, 3)}", "—", "INFO",
                   f"Lico płatwi widoczne na {f(self.h_widoczna * 100, 0)} cm między skosem a sufitem (jak w przekroju koncepcji)."))
        # 1k. kalenica
        zk = self.dach.z_top(self.xA + 1.0, self.y_kal)
        K(Kontrola("Dach", self.bK["id"], "Płatew kalenicowa w osi kalenicy", f"y = {f(self.bK['os'][0][1], 3)}; kalenica y = {f(self.y_kal, 3)}",
                   "równe", "OK" if abs(self.bK["os"][0][1] - self.y_kal) < 0.005 else "BŁĄD"))
        # 1l. komin — wylot nad kalenicą (PN-89/B-10425 p. 3.3: dach > 12°, pokrycie niepalne), odstęp od płatwi
        k = self.komin
        if k is not None:
            d = abs(k["xy"][1] - self.y_kal)
            if d < 1.5:
                wym, ok = zk + 0.30, k["z_do"] >= zk + 0.30
            else:
                wym = zk - (d * math.tan(math.radians(12)))
                ok = k["z_do"] >= wym
            K(Kontrola("Komin", k["id"], "Wylot komina względem kalenicy (dach > 12°)",
                       f"wylot {f(k['z_do'])}, odl. od kalenicy {f(d)} m", f"≥ {f(wym)}", "OK" if ok else "BŁĄD",
                       f"Odległość od kalenicy tylko o {f((d - 1.5) * 100, 1)} cm większa niż 1,5 m — przy przesunięciu "
                       f"komina bliżej kalenicy wymóg rośnie do +{f(zk + 0.30)}." if 1.5 <= d < 1.6 else ""))
            r = 0.10
            dpl = min(abs(k["xy"][1] - b["os"][0][1]) - b["b"] / 2 - r for b in (self.bS, self.bK, self.bN))
            K(Kontrola("Komin", k["id"], "Odstęp komina od płatwi (rzut)", f"{f(dpl * 100, 0)} cm",
                       "≥ 30 cm od drewna nieosłoniętego (WT 2026 § 277 ust. 4)", "OK" if dpl >= 0.30 - 1e-3 else "UWAGA",
                       f"Między krokwiami (81 cm w świetle) komin w osi pola: ({f(81 - 2 * r * 100, 0)} − 0)/2 = "
                       f"{f((0.81 - 2 * r) / 2 * 100, 0)} cm do krokwi — rozstaw krokwi dostosować do komina."))
        # 1l'. okna połaciowe — w polu między krokwiami (bez wymianów)
        for p in self.dach.raw["polacie"]:
            for o in p.get("okna") or []:
                w_sw = ROZ_KR - SL_KR[0]
                ok = o["szer"] <= w_sw + 1e-6
                K(Kontrola("Dach", o["id"], "Okno połaciowe w polu między krokwiami", f"szerokość {f(o['szer'])} m; światło "
                           f"między krokwiami {f(w_sw)} m", "szer. ≤ światło pola", "OK" if ok else "UWAGA",
                           f"Układ krokwi z krokwią w x = {f(o['srodek'][0] - ROZ_KR / 2)} i {f(o['srodek'][0] + ROZ_KR / 2)} m; "
                           "wymiany poprzeczne 8×20 nad i pod oknem." if ok else "Wymiany krokwi — sprawdzić w PT."))
        # 1m. pomost ↔ trzony stóp FP (legary) i podstawy słupów (wsporniki legarów przedniego i tylnego)
        t = self.raw["tarasy"][0]
        z_sp = t["rzedna"] - t["grubosc"]
        tp = sorted((fid for fid in self.trzony if fid.startswith("FP")), key=lambda k: int(k[2:-1]))
        tops = [self.trzony[k]["spod"] + self.trzony[k]["h"] for k in tp]
        ok = bool(tops) and max(abs(z_sp - z) for z in tops) <= 0.02
        rz = sorted({round(float(self.srodek(self.trzony[k])[1]), 2) for k in tp})
        K(Kontrola("Taras", t["id"], "Spód pomostu ↔ wierzch trzonów stóp FP (legary)",
                   f"pomost {f(t['rzedna'], 3)}…{f(z_sp, 3)}; trzony {tp[0]}…{tp[-1]} ({len(rz)} rzędy legarów): "
                   f"{f(min(tops), 3)}…{f(max(tops), 3)}" if tops else "brak stóp FP",
                   "legar na trzonach (przekładka z papy, kotwa kątowa)",
                   "OK" if ok else "UWAGA", "" if ok else "Grubość pomostu niezgodna z wierzchem trzonów — ustalić układ warstw."))
        K(Kontrola("Taras", t["id"], "Legary przedni i tylny pomostu przy słupach", "na wspornikach podstaw stalowych "
                   + ", ".join(sorted(self.podstawy, key=lambda k: int(k[2:]))), "wsporniki — element podstawy (PT)", "INFO",
                   "Wsporniki legarów nie są elementem modelu — reakcja legara obciąża podstawę mimośrodowo (§5, ST-1)."))
        # 1n. drewno nad terenem (K-B8): podwaliny na płycie (konstrukcja tarasu — kontrole „Taras”)
        zt_b = min(self.teren(q) for q in [(x, y) for x in np.linspace(-0.6, self.xD + 0.6, 12)
                                           for y in (-0.6, self.y7 + 0.6)]
                   + [(x, y) for y in np.linspace(-0.6, self.y7 + 0.6, 8) for x in (-0.6, self.xD + 0.6)])
        K(Kontrola("Trwałość", "PF1", "Podwalina nad terenem projektowanym (K-B8)",
                   f"spód podwaliny {f(Z_PLYTA, 3)}; teren przy budynku min. {f(zt_b, 2)} → {f((Z_PLYTA - zt_b) * 100, 0)} cm",
                   "≥ 35 cm (strefa rozbryzgu)", "OK" if Z_PLYTA - zt_b >= 0.35 - 1e-3 else "UWAGA",
                   "" if Z_PLYTA - zt_b >= 0.35 - 1e-3 else "Obniżyć teren przy budynku albo podnieść płytę."))
        # 1o. ciężar pokrycia i krokwie w modelu
        g = G_POKR
        K(Kontrola("Dach", "BLACHA_RAB", "Ciężar pokrycia domu w modelu (blacha, mata, deskowanie)", f"{f(g, 3)} kN/m²",
                   "blacha na rąbek z deskowaniem ≈ 0,15–0,25 kN/m²", "OK" if 0.15 <= g <= 0.25 else "UWAGA",
                   "" if 0.15 <= g <= 0.25 else "Ciężar pokrycia odbiega od typowego dla blachy na rąbek na deskowaniu."))
        K(Kontrola("Dach", f"DSP1/DSP2/{PRZ_T}", "Wysokość krokwi w warstwach dachu (dom / okapy domu / zadaszenie tarasu)",
                   f"{f(self.h_kr * 100, 0)} / {f(self.h_kr_w * 100, 0)} / {f(self.h_kr_t * 100, 0)} cm",
                   f"{f(SL_KR[1] * 100, 0)} / {f(SL_KR[1] * 100, 0)} cm (więźba koncepcji) / 16 cm (krokwie 8×16)",
                   "OK" if abs(self.h_kr - SL_KR[1]) < 1e-6 and abs(self.h_kr_w - SL_KR[1]) < 1e-6
                   and abs(self.h_kr_t - 0.16) < 1e-6 else "BŁĄD"))
        # 1p. przenikanie belek i słupów (rzut + rzędne), z pominięciem połączeń bocznych z 1c
        self.kontrole_kolizji()
        # 1q. taras zadaszony — obiekt odrębny od budynku (zgłoszenie) i geometria
        self.kontrole_tarasu()

    def _rzut_el(self, e, belka):
        """rzut elementu: belka — prostokąt wzdłuż osi, słup — kwadrat / koło z `przekroj`."""
        if belka:
            return LineString(e["os"]).buffer(e["b"] / 2, cap_style=2)
        p = str(e["przekroj"])
        if p.startswith("fi"):
            return Point(*e["xy"]).buffer(float(p.split()[1]) / 2000)
        a = float(p.replace("RK", "").strip().split("x")[0]) / 1000
        x, y = e["xy"]
        return box(x - a / 2, y - a / 2, x + a / 2, y + a / 2)

    def kontrole_kolizji(self):
        K = self.kontrole.append
        el = [(bid, b, True, b["spod"], b["spod"] + b["h"]) for bid, b in self.belki.items()] + \
             [(sid, s, False, s["z_od"], s["z_do"]) for sid, s in self.slupy.items()]
        rz = {i: self._rzut_el(e, bel) for i, e, bel, _z0, _z1 in el}
        n = 0
        for i, (ia, ea, ba, za0, za1) in enumerate(el):
            for ib, eb, bb, zb0, zb1 in el[i + 1:]:
                if not (ba or bb):
                    continue
                if (ia, ib) in self.boczne or (ib, ia) in self.boczne:
                    continue
                dz = min(za1, zb1) - max(za0, zb0)
                A = rz[ia].intersection(rz[ib]).area
                if dz <= 0.005 or A < 1e-4:
                    continue
                n += 1
                obie = ba and bb
                K(Kontrola("Kolizje", f"{ia} × {ib}", "Przenikanie elementów (rzut i rzędne)",
                           f"rzut wspólny {f(A * 1e4, 0)} cm², rzędne {f(max(za0, zb0), 2)}…{f(min(za1, zb1), 2)}",
                           "brak przenikania albo połączenie ciesielskie", "UWAGA",
                           (f"Skrzyżowanie belek na tej samej rzędnej — w PT połączenie na wręby/zakładkę (osłabienie "
                            f"przekroju nad podporą) albo {ib if self.kier(eb) == 'y' else ia} jako kleszcze 2× poniżej "
                            "belki podłużnej.") if obie else "Słup przechodzi przez belkę — wrąb, kleszcze lub zmiana rzędnej."))
        if n == 0:
            K(Kontrola("Kolizje", "belki/słupy", "Przenikanie elementów (rzut i rzędne)", "brak", "brak przenikania", "OK"))

    def kontrole_tarasu(self):
        """Taras zadaszony jako obiekt odrębny (zgłoszenie — art. 29 ust. 1 pkt 22 lit. b PB) i jego geometria."""
        K = self.kontrole.append
        G1, G2 = "Taras — zgłoszenie", "Taras — geometria"
        dom = self.dach.obrys_cieply                      # obrys budynku po licach elewacji
        rzut_d = self.dach.rzut()
        rzut_t = self.dach_t.rzut()
        tar = self.raw["tarasy"]
        pom = [Polygon(t["obrys"]) for t in tar]
        self.tar_geo = {}
        # a. dachy bez styku: zadaszenie pod okapem domu — szczelina pionowa w najwęższym miejscu (krawędź okapu domu)
        wsp = rzut_d.intersection(rzut_t)
        ys_ = (wsp.bounds[1], wsp.bounds[3]) if not wsp.is_empty else None
        if ys_:
            gap = min(float(self.spod_krokwi(1.0, y)) - float(self.dach_t.z_top(1.0, y))
                      for y in np.linspace(ys_[0] + 1e-3, ys_[1] - 1e-3, 9))
            rynna = float(_POL["S"]["z_okap"]) - 0.20 - float(self.dach_t.z_top(1.0, ys_[0] + 1e-3))
            st = "OK" if gap >= 0.05 else ("UWAGA" if gap > 0 else "BŁĄD")
            K(Kontrola(G1, f"{self.dach.id}/{self.dach_t.id}", "Dach zadaszenia bez styku z dachem domu (szczelina pod okapem)",
                       f"zadaszenie wsunięte pod okap domu na {f((ys_[1] - ys_[0]) * 100, 0)} cm; szczelina pionowa min. "
                       f"{f(gap * 100, 1)} cm; spód rynny Ø125 domu ≈ {f(rynna * 100, 0)} cm nad zadaszeniem [ZAŁ]",
                       "brak połączenia, ≥ 5 cm", st, "Szczelina osłonięta obróbką mocowaną wyłącznie do ściany domu; "
                       "czyszczenie rynny z drabiny znad zadaszenia (deskowanie nośne dla obsługi — PT)."))
        else:
            gap = rzut_d.distance(rzut_t)
            K(Kontrola(G1, f"{self.dach.id}/{self.dach_t.id}", "Dach zadaszenia rozłączny z dachem domu (rzut)",
                       f"odstęp połaci {f(gap * 100, 1)} cm", "rozłączne, ≥ 2 cm", "OK" if gap >= 0.02 - 1e-3 else "BŁĄD"))
        d_sc = rzut_t.distance(dom)
        K(Kontrola(G1, self.dach_t.id, "Szczelina krawędzi tylnej zadaszenia przy elewacji", f"{f(d_sc * 100, 1)} cm",
                   "≥ 2 cm", "OK" if d_sc >= 0.02 - 1e-4 else "BŁĄD"))
        self.tar_geo["odstep_dachow"] = gap
        self.tar_geo["szczelina_dachu"] = d_sc
        # b. pomost i stopnie przy elewacji
        dmin = min(p.distance(dom) for p in pom)
        K(Kontrola(G1, tar[0]["id"], "Szczelina pomostu przy elewacji (brak połączenia z budynkiem)",
                   f"{f(dmin * 100, 1)} cm", "≥ 2 cm", "OK" if dmin >= 0.02 - 1e-4 else "BŁĄD"))
        self.tar_geo["szczelina"] = dmin
        # c. elementy tarasu poza obrysem budynku
        el = [(t["id"], p) for t, p in zip(tar, pom)] + [(self.dach_t.id, rzut_t)]
        el += [(s["id"], self._rzut_el(s, False)) for s in self.tar_sl]
        el += [(pid, self._rzut_el(p, False)) for pid, p in self.podstawy.items()]
        el += [(b["id"], self._rzut_el(b, True)) for b in self.belki_tar]
        el += [(fid, rzut_st(e)) for fid, e in self.trzony.items()]
        wew = [i for i, g in el if g.intersection(dom).area > 1e-6]
        d_el = min(g.distance(dom) for _i, g in el)
        K(Kontrola(G1, "taras", "Elementy tarasu poza obrysem budynku (rzut)",
                   f"{len(el)} elementów (pomost, stopnie, dach, słupy, podstawy, belki, trzony); w obrysie: "
                   + (", ".join(wew) if wew else "brak") + f"; najbliżej elewacji {f(d_el * 100, 1)} cm",
                   "żaden element w obrysie budynku", "OK" if not wew else "BŁĄD"))
        # d. powierzchnie: taras > 35 m² powierzchni zabudowy → zgłoszenie, dach ≤ 50 m² (art. 29 ust. 1 pkt 22 lit. b PB)
        P = self.dach_t.polacie[0]
        A_d, A_dr = P.obrys.area / P.cos, P.obrys.area
        ster = [t["id"] for t in tar if t["id"] in ("T1", "T2", "T3", "T4")]
        A_p = sum(p.area for t, p in zip(tar, pom) if t["id"] in ster)
        self.tar_geo.update(A_dach=A_d, A_dach_rzut=A_dr, A_pomost=A_p)
        K(Kontrola(G1, self.dach_t.id, "Powierzchnia dachu tarasu (wzdłuż połaci) — art. 29 ust. 1 pkt 22 lit. b PB",
                   f"{f(A_d)} m² (zapas {f(50 - A_d)} m²)", "≤ 50 m²", "OK" if A_d <= 50 + 1e-6 else "BŁĄD",
                   f"rzut {f(A_dr)} m²; {f(self.x_t1 - self.x_t0)} × {f(self.d_T)} m, α = {f(KAT_T, 0)}°"))
        K(Kontrola(G1, f"{ster[0]}–{ster[-1]}", "Powierzchnia pomostu ze stopniami — tryb formalny",
                   f"{f(A_p)} m²", "> 35 m² → zgłoszenie (nie zwolnienie z ust. 2 pkt 31)", "OK",
                   " + ".join(f"{t['id']} {f(p.area)}" for t, p in zip(tar, pom) if t["id"] in ster) + " m²"))
        # e. prześwit pod belkami nad pomostem
        zp = tar[0]["rzedna"]
        hb = [(b["id"], b["spod"] - zp) for b in self.belki_tar]
        hmin = min(h for _i, h in hb)
        K(Kontrola(G2, "/".join(i for i, _h in hb), "Prześwit pod belkami nad pomostem",
                   "; ".join(f"{i} {f(h)}" for i, h in hb) + " m", "≥ 2,20 m [ZAŁ]", "OK" if hmin >= 2.20 - 1e-3 else "UWAGA",
                   ("" if hmin >= 2.20 - 1e-3 else "Wynika ze szkicu Inwestora (krawędź przednia zadaszenia +2,54, taras 4 m); "
                    "przejście ≥ 2,0 m zachowane. ") + f"Zastrzały (brak w modelu) — dolne węzły na słupach +{f(min(b['spod'] for b in self.belki_tar) - ZASTRZ_AV, 2)}"
                   f"…+{f(max(b['spod'] for b in self.belki_tar) - ZASTRZ_AV, 2)}, w pasie ≤ {f(ZASTRZ_AH, 2)} m od osi "
                   "słupów (przejście między słupami w świetle zastrzałów)."))
        # f. drewno nad terenem pod pomostem / stopnie (K-B8)
        xs, ys = zip(*tar[0]["obrys"])
        zt = min(self.teren((x, y)) for x in np.linspace(min(xs), max(xs), 9) for y in np.linspace(min(ys), max(ys), 5))
        z_leg = tar[0]["rzedna"] - tar[0]["grubosc"]
        K(Kontrola("Trwałość", tar[0]["id"], "Konstrukcja pomostu (legary) nad terenem (K-B8)",
                   f"spód legarów {f(z_leg, 3)}; teren pod pomostem min. {f(zt, 2)} → {f((z_leg - zt) * 100, 0)} cm",
                   "≥ 15 cm, przestrzeń przewietrzana", "OK" if z_leg - zt >= 0.15 - 1e-3 else "UWAGA"))
        for t, p in list(zip(tar, pom))[1:]:
            c = p.centroid
            zt_s = min(self.teren((x, y)) for x, y in list(p.exterior.coords) + [(c.x, c.y)])
            dz = t["rzedna"] - t["grubosc"] - zt_s
            if not (t.get("deski") or "desk" in str(t.get("nawierzchnia", "")).lower()):
                K(Kontrola("Trwałość", t["id"], "Stopień kamienny/betonowy na podbudowie",
                           f"wierzch {f(t['rzedna'], 2)}; teren {f(zt_s, 2)}", "materiał odporny na wilgoć gruntu", "OK"))
                continue
            K(Kontrola("Trwałość", t["id"], "Stopień drewniany nad terenem (K-B8)",
                       f"spód {f(t['rzedna'] - t['grubosc'], 2)}; teren {f(zt_s, 2)} → {f(dz * 100, 0)} cm", "≥ 15 cm",
                       "OK" if dz >= 0.15 - 1e-3 else "UWAGA",
                       "" if dz >= 0.15 - 1e-3 else "Stopień przy terenie: podparcie na bloczkach betonowych/kostce, drewno "
                       "UC4 (modrzew z impregnacją) albo stopień betonowy/kamienny."))
        # g. stopy tylne ↔ fundament domu (płyta, krawędź XPS, opaska przeciwmrozowa)
        fx = [e for fid, e in self.opaski.items() if e["h"] > e["b"]]          # krawędź XPS (pion)
        fo = [e for fid, e in self.opaski.items() if e["h"] < e["b"]]          # opaska (poziom)
        rz_fx = unary_union([LineString(e["os"]).buffer(e["b"] / 2, cap_style=2) for e in fx]) if fx else None
        rz_fo = unary_union([LineString(e["os"]).buffer(e["b"] / 2, cap_style=2) for e in fo]) if fo else None
        z_posp = min(e["spod"] for e in fx) if fx else self.plyta["spod"]
        worst = None
        for fid, e in self.stopy_f.items():
            if not fid.startswith("FS"):
                continue
            g = rzut_st(e)
            a = g.distance(rz_fx) if rz_fx is not None else g.distance(self.plyta_poly)
            ov = g.intersection(rz_fo) if rz_fo is not None else None
            ovw = (ov.bounds[3] - ov.bounds[1]) if ov is not None and not ov.is_empty else 0.0
            dz = z_posp - e["spod"]
            if worst is None or dz - a > worst[1] - worst[2]:
                worst = (fid, dz, a, ovw, e)
        if worst:
            fid, dz, a, ovw, e = worst
            ids = sorted((k for k in self.stopy_f if k.startswith("FS")
                          and abs(self.srodek(self.stopy_f[k])[1] - self.srodek(e)[1]) < 0.01), key=lambda k: int(k[2:]))
            st = "UWAGA" if dz > a or ovw > 0 else "OK"
            K(Kontrola(G2, f"{ids[0]}–{ids[-1]}", "Stopy tylne przy fundamencie domu (płyta, krawędź XPS, opaska)",
                       f"krawędź stopy {f(a * 100, 0)} cm od krawędzi płyty/XPS, spód {f(dz * 100, 0)} cm poniżej spodu "
                       f"pospółki ({f(z_posp, 3)}); opaska XPS nad stopą: {f(ovw * 100, 1)} cm",
                       "poza strefą 1:1 pod krawędzią płyty, opaska nienaruszona", st,
                       "Wykop stopy wchodzi w strefę podłoża płyty (nachylenie 1:1) i dochodzi do opaski — stopy tylne "
                       "wykonać przed zasypaniem/w jednym wykopie z płytą (zagęszczenie warstwami) albo odsunąć rząd "
                       "tylny; opaska XPS ciągła nad stopą." if st == "UWAGA" else ""))

    # ================================================================ 2. fundamenty — przemarzanie
    def kontrole_fundamentow(self):
        K = self.kontrole.append
        self.fund_D = {}
        # stopy tarasu FS (pod słupami) i FP (pod legarami pomostu) — teren projektowany wokół stopy
        for fid in sorted(self.stopy_f, key=lambda k: (k[:2], int(k[2:]))):
            e = self.stopy_f[fid]
            c = self.srodek(e)
            zmin = self.teren_wokol(c, max(wym_st(e)) / 2 + 0.30)
            D = zmin - e["spod"]
            self.fund_D[fid] = (zmin, D)
            st = "OK" if D >= H_Z - 1e-3 else "BŁĄD"
            K(Kontrola("Przemarzanie", fid, f"Głębokość posadowienia D ≥ h_z = {f(H_Z)} m (strefa I)",
                       f"teren {f(zmin)}, spód {f(e['spod'])} → D = {f(D)} m", f"≥ {f(H_Z)} m", st,
                       ("Zapas tylko " + f((D - H_Z) * 100, 0) + " cm — nie obniżać terenu przy tarasie."
                        if st == "OK" and D - H_Z < 0.05 else "")))
        # płyta ocieplona: posadowienie płytkie, ochrona przed przemarzaniem izolacją (PN-EN ISO 13793)
        e = self.plyta
        oc = self.plyta_poly.exterior.coords
        zt = min(self.teren((x, y)) for (x, y) in oc)
        self.fund_D[e["id"]] = (zt, None)                                 # D ≥ h_z nie dotyczy płyty ocieplonej
        fo = list(self.opaski.values())
        szer = max((x["b"] for x in fo if x["h"] < x["b"]), default=0.0)
        gr = min((x["h"] for x in fo if x["h"] < x["b"]), default=0.0)
        K(Kontrola("Przemarzanie", e["id"], "Płyta fundamentowa ocieplona (posadowienie płytkie)",
                   f"teren {f(zt)}, spód płyty {f(e['spod'], 3)}; XPS pod płytą, krawędź XPS, opaska "
                   f"{f(szer, 2)} × {f(gr, 2)} m", "PN-EN ISO 13793 (ochrona przed przemarzaniem izolacją)", "INFO",
                   "Wymiar opaski (szerokość, grubość) wg ISO 13793 dla wskaźnika mrozowego F_d Lubrzy — w PT; "
                   "podsypka niewysadzinowa (pospółka) i odwodnienie wokół płyty. Wymóg D ≥ h_z nie dotyczy płyty "
                   "ocieplonej z opaską."))
        if fo:
            zo = max(x["spod"] + x["h"] for x in fo if x["h"] < x["b"])
            fid = next(k for k, x in self.opaski.items() if x["h"] < x["b"])
            Do = zt - zo
            self.fund_D[fid] = (zt, Do)
            K(Kontrola("Przemarzanie", fid, "Opaska przeciwmrozowa XPS — przykrycie gruntem",
                       f"teren {f(zt)}, wierzch opaski {f(zo, 3)} → {f(Do * 100, 0)} cm", "≥ 30 cm [ZAŁ]",
                       "OK" if Do >= 0.30 - 1e-3 else "UWAGA"))

    # ================================================================ 3. statyka
    def obciazenia(self):
        self.gH = G_DACH / math.cos(math.radians(KAT))          # na m² rzutu
        self.gT = G_TAR / math.cos(math.radians(KAT_T))
        self.sH = MU1 * S_K

    def s_tar(self, y):
        """śnieg na zadaszeniu [kN/m² rzutu]: μ₂ = μ_s + μ_w przy ścianie domu → μ₁ w odległości l_s (PN-EN 1991-1-3 5.3.6)."""
        d = np.abs(np.asarray(y, float) - self.y_grT)                    # odległość od krawędzi tylnej (ściany domu)
        return S_K * (MU1 + (MU2_T - MU1) * np.clip(1 - d / L_S, 0.0, 1.0))

    def krokiew(self, pid, nazwa, x_ok, podpory, x_kal, roz, g, s, alfa, sl, klasa="C24", lim=200, wd=0.0, wu=0.0):
        """Krokiew ciągła (rzut → długość połaci), obciążenia pionowe na m rzutu; zwraca reakcje na krokiew [kN]."""
        ca = math.cos(math.radians(alfa))
        b, h = sl
        EI = DREWNO[klasa]["E"] * 1000 * b * h ** 3 / 12
        pod = sorted(abs(p - x_ok) / ca for p in podpory)
        Ls = abs(x_kal - x_ok) / ca
        bel = Belka(0.0, Ls, pod, EI)
        rG = bel.licz(lambda x: g * roz * ca * ca * np.ones_like(x))
        rS = bel.licz(lambda x: s * roz * ca * ca * np.ones_like(x))
        wyn = Wynik(pid, nazwa, f"{f(b * 100, 0)}×{f(h * 100, 0)} cm co {f(roz)} m", klasa,
                    "belka ciągła: " + " | ".join(f(abs(p - x_ok), 2) for p in sorted(podpory, key=lambda p: abs(p - x_ok)))
                    + f" (rzut od okapu), α = {f(alfa, 1)}°")
        rW = bel.licz(lambda x: wd * roz * np.ones_like(x)) if wd else None        # wiatr prostopadle do połaci
        rWu = bel.licz(lambda x: wu * roz * np.ones_like(x)) if wu else None
        sprawdz_zginany(wyn, rG, rS, b, h, klasa, max(np.diff([0] + pod)[1:]) * ca if len(pod) > 1 else Ls * ca, lim,
                        x_wsp=(pod[0], 0.0), cos_a=1.0, rW=rW, rWu=rWu)
        RG = {p: rG["R"][abs(p - x_ok) / ca] / ca for p in podpory}
        RS = {p: rS["R"][abs(p - x_ok) / ca] / ca for p in podpory}
        self.RW_kr = {p: (rW["R"][abs(p - x_ok) / ca] * ca if rW else 0.0) for p in podpory}     # składowa pionowa parcia
        if rWu is not None:
            Td = max(-(rG["R"][k] + GAM_Q * rWu["R"][k]) for k in rG["R"])
            wyn.uwagi.append(f"Wiatr na połać: parcie {f(wd)} / ssanie {f(wu)} kN/m² (prostopadle). Łącznik krokwi na "
                             f"odrywanie: T_d = {f(max(Td, 0.0), 2)} kN" + ("" if Td > 0 else " (ciężar własny równoważy ssanie)")
                             + "; łączniki krokwiowe i tak na każdej krokwi (pas okapu, naroża).")
        wyn.reakcje = {f"x/y = {f(p)}": (RG[p], RS[p]) for p in podpory}
        self.wyniki.append(wyn)
        return RG, RS, wyn

    def statyka(self):
        self.obciazenia()
        sl = (SL_KR[0], self.h_kr)
        RG, RS, _ = self.krokiew("KR-1", f"Krokiew dachu głównego {ozn(*sl)}", self.y_okS,
                                 [self.y2, self.y_pS, self.y_kal], self.y_kal, ROZ_KR, self.gH, self.sH, KAT, sl,
                                 wd=CP_D_DACH * QP, wu=CP_U_DACH * QP)
        mur, pS, kal = self.y2, self.y_pS, self.y_kal
        qG = {k: RG[k] / ROZ_KR for k in (mur, pS, kal)}
        # dalej w dół łańcucha: śnieg + towarzyszące parcie wiatru 0,6·W z nawietrznej połaci (k_mod jak dla śniegu) [UPR]
        qW = {k: self.RW_kr[k] / ROZ_KR for k in (mur, pS, kal)}
        qS = {k: RS[k] / ROZ_KR + PSI0_W * qW[k] * (0.5 if k == kal else 1.0) for k in (mur, pS, kal)}
        self.qkr = (qG, qS)
        self.wiersze_obc += [
            ("Krokwie dachu głównego → murłata / płatew pośrednia / płatew kalenicowa (jedna strona)",
             f"G: {f(qG[mur])} / {f(qG[pS])} / {f(qG[kal])}; S + 0,6·W: {f(qS[mur])} / {f(qS[pS])} / {f(qS[kal])} kN/m "
             f"(w tym wiatr 0,6·W: {f(PSI0_W * qW[mur])} / {f(PSI0_W * qW[pS])} / {f(PSI0_W * qW[kal] / 2)})")]
        self.platwie()
        self.slupki()
        self.nadproza()
        self.sciany_wiatr()
        self.xps()
        # taras zadaszony — obiekt odrębny (własne słupy, ramy z zastrzałami, stopy)
        self.taras_krokwie()
        self.taras_belki()
        self.pomost()
        self.taras_slupy()
        self.taras_ramy()
        self.taras_slupy_wyniki()
        self.taras_podstawy()
        self.stopy()

    # ---------------------------------------------------------------- taras: krokwie zadaszenia
    def taras_krokwie(self):
        b, h = B_KR_T, self.h_kr_t
        y0, y1, yf, yt = self.y_okT, self.y_grT, self.y_f, self.y_t
        m = DREWNO["C24"]
        EI = m["E"] * 1000 * b * h ** 3 / 12
        bel = Belka(y0, y1, [yf, yt], EI)
        roz = ROZ_KR_T
        cpd = max(CPN["B"][0], CPN["C"][0])            # parcie — pas krawędziowy, zachowawczo na całej długości
        cpu = min(CPN["B"][1], CPN["C"][1])            # ssanie
        rG = bel.licz(lambda y: self.gT * roz + 0 * y)
        rS = bel.licz(lambda y: self.s_tar(y) * roz)
        rW = bel.licz(lambda y: cpd * QP_T * roz + 0 * y)
        rWu = bel.licz(lambda y: cpu * QP_T * roz + 0 * y)
        wyn = Wynik("KR-T", f"Krokiew zadaszenia tarasu {ozn(b, h)} (pas krawędziowy)", f"{ozn(b, h)} cm co {f(roz)} m "
                    f"[model: {PRZ_T}]", "C24",
                    f"na {self.bT7['id']} i {self.bT1['id']}: przęsło {f(yt - yf)} m, wsporniki {f(yf - y0)} (okap) / "
                    f"{f(y1 - yt)} m (rzut, α = {f(KAT_T, 0)}°); g = {f(self.gT, 3)} kN/m², s = "
                    f"{f(float(self.s_tar(y0)))}…{f(MU2_T * S_K)} kN/m² (okap → krawędź tylna, μ₂ = {f(MU2_T)}, l_s = {f(L_S, 1)} m); wiatr "
                    f"c_p,net = +{f(cpd, 1)} / {f(cpu, 1)} (strefy B/C, φ = {f(PHI_WIATA, 0)}) na całej długości "
                    "[ZAŁ — zachowawczo]")
        sprawdz_zginany(wyn, rG, rS, b, h, "C24", yt - yf, 200, x_wsp=(yf, y0), rW=rW, rWu=rWu)
        Md, _km = comb_uls(rG["M"], rS["M"], rW["M"], rWu["M"])
        self.M_krT_d = float(np.max(np.abs(Md)))
        # zwichrowanie przy ssaniu: krawędź dolna ściskana, bez stężeń między podporami (6.33)–(6.34)
        l_ef = 0.9 * (yt - yf) + 2 * h
        s_crit = 0.78 * b ** 2 * m["E05"] / (h * l_ef)
        lam_m = math.sqrt(m["fm"] / s_crit)
        kcrit = 1.0 if lam_m <= 0.75 else (1.56 - 0.75 * lam_m if lam_m <= 1.4 else 1 / lam_m ** 2)
        Mu = float(np.max(np.abs(rG["M"] + GAM_Q * rWu["M"])))
        wyn.warunek("Zwichrowanie przy ssaniu σ_m,d ≤ k_crit·f_m,d", Mu / (b * h * h / 6) / 1000,
                    kcrit * KMOD_W * m["fm"] / m["gM"], "MPa", f"(6.33), λ_rel,m = {f(lam_m)}, k_crit = {f(kcrit, 2)}")
        R = {k: (rG["R"][k], rS["R"][k], rW["R"][k], rWu["R"][k]) for k in (yf, yt)}
        self.T_kr = {k: max(-(v[0] + GAM_Q * v[3]), 0.0) for k, v in R.items()}
        wyn.reakcje = {self.bT1["id"]: R[yf][:2], self.bT7["id"]: R[yt][:2]}
        wyn.uwagi.append(f"Łącznik krokiew ↔ belka na ssanie: T_d = 1,5·W↑ − 1,0·G = {f(self.T_kr[yf], 2)} kN "
                         f"({self.bT1['id']}) / {f(self.T_kr[yt], 2)} kN ({self.bT7['id']}) na krokiew w pasie krawędziowym "
                         "— łączniki krokwiowe na każdej krokwi (K-B5). Krokwie podwójne nad słupami — poz. ZS-2.")
        self.wyniki.append(wyn)
        # obciążenie belek B1/B7 z pasa 1 m (reakcje statycznie wyznaczalne): wiatr — c_f wiaty, wypadkowa w d/4 od
        # krawędzi nawietrznej (PN-EN 1991-1-4 7.3(6)) ≙ c_f·q_p × 2 na połowie nawietrznej [UPR]
        yc = (y0 + y1) / 2

        def R1(q):
            r = bel.licz(q)
            return r["R"][yf], r["R"][yt]
        qG, qS = R1(lambda y: self.gT + 0 * y), R1(lambda y: self.s_tar(y))
        poz = {"przód": lambda y: y <= yc, "tył": lambda y: y >= yc}
        Wd = {k: R1(lambda y, w=w: np.where(w(y), 2 * CF_MAX * QP_T, 0.0)) for k, w in poz.items()}
        Wu = {k: R1(lambda y, w=w: np.where(w(y), 2 * CF_MIN * QP_T, 0.0)) for k, w in poz.items()}
        self.q_tar = {yf: dict(G=qG[0], S=qS[0], W=max(v[0] for v in Wd.values()), Wu=min(v[0] for v in Wu.values())),
                      yt: dict(G=qG[1], S=qS[1], W=max(v[1] for v in Wd.values()), Wu=min(v[1] for v in Wu.values()))}
        a, c = self.q_tar[yf], self.q_tar[yt]
        self.wiersze_obc += [
            (f"Krokwie zadaszenia → {self.bT1['id']} / {self.bT7['id']} (pas 1 m)",
             f"G: {f(a['G'])} / {f(c['G'])}; S: {f(a['S'])} / {f(c['S'])}; W↓: {f(a['W'])} / {f(c['W'])}; "
             f"W↑: {f(a['Wu'])} / {f(c['Wu'])} kN/m (wiatr: obwiednia dwóch położeń wypadkowej)")]

    # ---------------------------------------------------------------- taras: belki B1/B7 (ciągłe na słupach), B2/B3
    def taras_belki(self):
        self.R_tar = {}
        for bm, nazwa in ((self.bT1, "Belka czołowa zadaszenia (przód)"), (self.bT7, "Belka tylna zadaszenia")):
            b, h, kl = self.sek(bm)
            x0, x1 = self.zakres_b(bm)
            pp = self.podpory(bm)
            pod = [p for p, _t, _i in pp]
            q = self.q_tar[self.y_f if bm is self.bT1 else self.y_t]
            k = (self.x_t1 - self.x_t0) / (x1 - x0)          # krokwie skrajne poza końcami belki [UPR]
            EI = DREWNO[kl]["E"] * 1000 * b * h ** 3 / 12
            sw = b * h * DREWNO[kl]["rho"]
            bel = Belka(x0, x1, pod, EI)
            rG = bel.licz(lambda x: q["G"] * k + sw + 0 * x)
            rS = bel.licz(lambda x: q["S"] * k + 0 * x)
            rW = bel.licz(lambda x: q["W"] * k + 0 * x)
            rWu = bel.licz(lambda x: q["Wu"] * k + 0 * x)
            wyn = Wynik(bm["id"], f"{bm['id']} {nazwa}", f"{ozn(b, h)} cm (model)", kl,
                        "belka ciągła na słupach " + ", ".join(i for _p, _t, i in pp) + "; przęsła "
                        + " / ".join(f(d) for d in np.diff(pod)) + f" m; wsporniki {f(pod[0] - x0)} / {f(x1 - pod[-1])} m; "
                        f"q z krokwi: G {f(q['G'] * k)}, S {f(q['S'] * k)}, W↓ {f(q['W'] * k)}, W↑ {f(q['Wu'] * k)} kN/m "
                        f"(c_f = +{f(CF_MAX, 1)} / {f(CF_MIN, 1)})")
            sprawdz_zginany(wyn, rG, rS, b, h, kl, max(np.diff(pod)), 200, x_wsp=(pod[0], x0), rW=rW, rWu=rWu)
            R = {p: (rG["R"][p], rS["R"][p], rW["R"][p], rWu["R"][p]) for p in pod}
            self.R_tar[bm["id"]] = R
            wyn.reakcje = {f"{i} (x = {f(p)})": (R[p][0], R[p][1]) for p, _t, i in pp}
            wyn.uwagi.append("Ssanie na słupy W↑_k: " + ", ".join(f"{i} {f(-R[p][3], 2)} kN" for p, _t, i in pp)
                             + f". Krawędź górna stężona krokwiami co {f(ROZ_KR_T)} m (zwichrowanie przy ssaniu — "
                             "dolna krawędź nad podporami, h/b = " + f(h / b, 2) + " — pomijalne).")
            self.wyniki.append(wyn)
        for bm in self.bTp:                                    # belki ram skrajnych — ciężar własny na słupy
            b, h, kl = self.sek(bm)
            y0, y1 = sorted(self.zakres_b(bm))
            pod = [p for p, _t, _i in self.podpory(bm)]
            bel = Belka(y0, y1, pod, DREWNO[kl]["E"] * 1000 * b * h ** 3 / 12)
            rG = bel.licz(lambda y: b * h * DREWNO[kl]["rho"] + 0 * y)
            self.R_tar[bm["id"]] = {p: (rG["R"][p], 0.0, 0.0, 0.0) for p in pod}

    def taras_slupy(self):
        """siły pionowe w słupach tarasu (G, S, W↓, W↑) z reakcji belek opartych na słupie."""
        self.N_tar = {}
        for s in self.tar_sl:
            G = S = W = Wu = 0.0
            for bid, R in self.R_tar.items():
                for p, _t, i in self.podpory(self.belki[bid]):
                    if i == s["id"]:
                        G, S, W, Wu = G + R[p][0], S + R[p][1], W + R[p][2], Wu + R[p][3]
            G += SL_SLUP[0] * SL_SLUP[1] * (s["z_do"] - s["z_od"]) * 4.2
            self.N_tar[s["id"]] = dict(G=G, S=S, W=W, Wu=Wu)

    # ---------------------------------------------------------------- taras: ramy z zastrzałami (wiatr, imperfekcja)
    @staticmethod
    def zastrzal_sily(V, z_od, z_top, z_n, zt):
        """Słup przegubowy u dołu (z_od), połączony z ryglem na z_top; zastrzał z węzła z_n na słupie do spodu rygla zt
        w odległości ZASTRZ_AH od osi słupa. V — siła pozioma na słup [kN] → siły w zastrzale i moment w słupie."""
        av, ah = zt - z_n, ZASTRZ_AH
        Fh = V * (z_top - z_od) / (z_top - z_n)
        Lz = math.hypot(av, ah)
        return dict(V=V, Fh=Fh, Nz=Fh * Lz / ah, Fv=Fh * av / ah, M=V * (z_n - z_od), av=av, ah=ah, Lz=Lz, z_n=z_n,
                    ramie=z_n - z_od)

    def sprawdz_zastrzal(self, wyn, Nz_d, Lz, av, ah):
        b, h = SL_ZASTRZ
        m = DREWNO["C24"]
        lam = Lz / (min(b, h) / math.sqrt(12))
        lam_rel = lam / math.pi * math.sqrt(m["fc0"] / m["E05"])
        k = 0.5 * (1 + m["bc"] * (lam_rel - 0.3) + lam_rel ** 2)
        kc = min(1.0, 1 / (k + math.sqrt(k * k - lam_rel ** 2)))
        fc0d = KMOD_W * m["fc0"] / m["gM"]
        al = math.atan2(av, ah)                                           # kąt zastrzału do poziomu
        a_s = math.pi / 2 - al                                            # kąt do włókien słupa
        fca = fc0d / (fc0d / (m["kc90"] * KMOD_W * m["fc90"] / m["gM"]) * math.sin(a_s) ** 2 + math.cos(a_s) ** 2)
        wyn.warunek("Zastrzał: ściskanie z wyboczeniem N_d/(k_c·A) ≤ f_c,0,d", Nz_d / (b * h) / 1000 / kc, fc0d, "MPa",
                    f"(6.23), λ = {f(lam, 0)}, k_c = {f(kc, 3)}")
        wyn.warunek(f"Wrąb zastrzału w słupie σ_c,α,d ≤ f_c,α,d (α = {f(math.degrees(a_s), 0)}°)",
                    Nz_d / (b * h / math.cos(al)) / 1000, fca, "MPa", "(6.16) [UPR: powierzchnia czoła zastrzału]")

    @staticmethod
    def kc_(L, d, klasa="C24"):
        m = DREWNO[klasa]
        lam_rel = L / (d / math.sqrt(12)) / math.pi * math.sqrt(m["fc0"] / m["E05"])
        k = 0.5 * (1 + m["bc"] * (lam_rel - 0.3) + lam_rel ** 2)
        return min(1.0, 1 / (k + math.sqrt(k * k - lam_rel ** 2)))

    def taras_ramy(self):
        A_dach = (self.x_t1 - self.x_t0) * self.d_T
        A_sl = sum(SL_SLUP[0] * (s["z_do"] - s["z_od"]) for s in self.tar_sl)
        bp, b1 = self.bTp[0], self.bT1
        L_bp = abs(bp["os"][1][1] - bp["os"][0][1])
        L_b1 = abs(b1["os"][1][0] - b1["os"][0][0])
        skl_x = [("czoło boczne dachu", self.d_T * H_CZOLA, 1.3), (f"belka {bp['id']}", L_bp * bp["h"], 2.0),
                 ("słupy", A_sl, 2.0), ("tarcie: pokrycie i spód z krokwiami", 2 * A_dach, C_FR_X)]
        skl_y = [("czoło dachu przy okapie z rynną", (self.x_t1 - self.x_t0) * H_CZOLA, 1.3),
                 (f"belka {b1['id']}", L_b1 * b1["h"], 2.0), ("słupy", A_sl, 2.0),
                 ("tarcie: pokrycie i spód", 2 * A_dach, C_FR_Y),
                 (f"składowa pozioma ssania c_f = {f(CF_MIN, 1)} (α = {f(KAT_T, 0)}°)",
                  A_dach * math.sin(math.radians(KAT_T)), abs(CF_MIN))]
        Hx = QP_T * sum(A * c for _n, A, c in skl_x)
        Hy = QP_T * sum(A * c for _n, A, c in skl_y)
        Nd = sum(GAM_G * n["G"] + GAM_Q * n["S"] for n in self.N_tar.values())
        H_imp = 0.005 * Nd                                    # PN-EN 1995-1-1 5.4.4: φ = 0,005 (h ≤ 5 m)
        n = len(self.sl_f)
        Vx, Vx_i = Hx / 2 / (n - 1), H_imp / 2 / (n - 1)      # rama podłużna: H/2 na rząd, n − 1 zastrzałów ściskanych
        Vy, Vy_i = Hy / n, H_imp / n                          # n ram poprzecznych, w każdej 1 zastrzał ściskany
        self.M_tar, self.V_tar = {}, {}
        zx, zy = [], []
        for s in self.tar_sl:
            z_top = s["z_do"]
            rx = self.zastrzal_sily(Vx, s["z_od"], z_top, z_top - ZASTRZ_AV, z_top)
            bpp = next((b for b in self.bTp if abs(b["os"][0][0] - s["xy"][0]) < 0.01), None)
            sy = 1 if abs(s["xy"][1] - self.y_f) < 0.01 else -1
            if bpp is not None:                                # rama skrajna: zastrzał do belki poprzecznej
                zt, zt_top, rig = bpp["spod"], min(z_top, bpp["spod"]), f"belka {bpp['id']}"
            else:                                              # rama pośrednia: zastrzał do krokwi podwójnej
                zt, zt_top, rig = self.spod_krokwi_tar(s["xy"][0], s["xy"][1] + sy * ZASTRZ_AH), z_top, "krokiew podwójna"
            ry = self.zastrzal_sily(Vy, s["z_od"], zt_top, min(zt_top, zt) - ZASTRZ_AV, zt)
            ry.update(rygiel=rig, bp=bpp)
            self.M_tar[s["id"]] = (rx["M"], ry["M"], Vx_i * rx["ramie"], Vy_i * ry["ramie"])
            self.V_tar[s["id"]] = (Vx, Vy, Vx_i, Vy_i)
            zx.append((s, rx))
            zy.append((s, ry))
        self.ramy = dict(Hx=Hx, Hy=Hy, H_imp=H_imp, Vx=Vx, Vy=Vy, skl_x=skl_x, skl_y=skl_y, n=n)
        # ZS-1 — rama podłużna (płaszczyzny B1 i B7)
        s, r = max(zx, key=lambda t: t[1]["Nz"])
        Nz_d = GAM_Q * r["Nz"] + r["Nz"] * Vx_i / Vx
        wyn = Wynik("ZS-1", f"Zastrzały ram podłużnych (płaszczyzny {self.bT1['id']}, {self.bT7['id']})",
                    f"{ozn(*SL_ZASTRZ)} cm [ZAŁ — brak w modelu]", "C24",
                    f"przy każdym słupie w stronę sąsiednich przęseł (wizualizacja), ramiona {f(r['av'])} / {f(r['ah'])} m, "
                    f"L = {f(r['Lz'])} m; słupy przegubowe na podstawach; H_k = {f(Hx, 2)} kN (wiatr wzdłuż okapu: "
                    + ", ".join(f"{nm} {f(A, 2)} m² × {f(c, 2)}" for nm, A, c in skl_x)
                    + f") + imperfekcja φ = 0,005 → {f(H_imp, 2)} kN; H/2 na rząd (tarcza deskowania [ZAŁ]), "
                    f"{n - 1} zastrzały ściskane w rzędzie → V_k = {f(Vx, 2)} kN na słup")
        self.sprawdz_zastrzal(wyn, Nz_d, r["Lz"], r["av"], r["ah"])
        wyn.uwagi.append(f"Miarodajny słup {s['id']}: siła w zastrzale N_k = {f(r['Nz'], 2)} kN, składowa pozioma w węźle "
                         f"F_h = {f(r['Fh'], 2)} kN, moment w słupie w węźle zastrzału M_k = {f(r['M'], 2)} kNm "
                         f"(słupy — poz. {self.sl_f[0]['id']}…{self.sl_t[-1]['id']}).")
        self.wyniki.append(wyn)
        # ZS-2 — ramy poprzeczne (skrajne z belkami B2/B3, pośrednie z krokwiami podwójnymi)
        s, r = max(zy, key=lambda t: t[1]["Nz"])
        Nz_d = GAM_Q * r["Nz"] + r["Nz"] * Vy_i / Vy
        bez_belki = any(t[1]["bp"] is None for t in zy)
        wyn = Wynik("ZS-2", "Zastrzały ram poprzecznych + belki " + "/".join(b["id"] for b in self.bTp)
                    + (" i krokwie podwójne" if bez_belki else ""), f"{ozn(*SL_ZASTRZ)} cm [ZAŁ — brak w modelu]", "C24",
                    f"przy każdym słupie w stronę drugiego rzędu: "
                    + (f"ramy skrajne do {'/'.join(b['id'] for b in self.bTp)}, pośrednie do krokwi podwójnych "
                       f"2×{ozn(B_KR_T, self.h_kr_t)}" if bez_belki else
                       f"do belek poprzecznych {'/'.join(b['id'] for b in self.bTp)} w każdej ramie")
                    + f"; H_k = {f(Hy, 2)} kN (wiatr prostopadle "
                    "do okapu: " + ", ".join(f"{nm} {f(A, 2)} m² × {f(c, 2)}" for nm, A, c in skl_y)
                    + f") + imperfekcja {f(H_imp, 2)} kN; {n} ram, w każdej 1 zastrzał ściskany → V_k = {f(Vy, 2)} kN")
        self.sprawdz_zastrzal(wyn, Nz_d, r["Lz"], r["av"], r["ah"])
        L = abs(self.y_t - self.y_f)
        a = ZASTRZ_AH
        k_i = 1 + Vy_i / Vy / GAM_Q
        rb = max((t[1] for t in zy if t[1]["bp"] is not None), key=lambda q: q["Fv"])
        bb, hb, kl = self.sek(rb["bp"])
        mm = DREWNO[kl]
        M_d = GAM_Q * k_i * rb["Fv"] * a * (L - a) / L + GAM_G * bb * hb * mm["rho"] * L ** 2 / 8
        N_d = GAM_Q * k_i * rb["Fh"]
        kc = self.kc_(L, bb, kl)
        wyn.warunek(f"Belka {rb['bp']['id']}: siły z zastrzału N/(k_c·f_c,0,d) + σ_m/f_m,d ≤ 1",
                    N_d / (bb * hb) / 1000 / (kc * KMOD_W * mm["fc0"] / mm["gM"])
                    + M_d / (bb * hb * hb / 6) / 1000 / (KMOD_W * mm["fm"] / mm["gM"]), 1.0, "", f"(6.23), k_c = {f(kc, 3)}")
        ri = max((t[1] for t in zy if t[1]["bp"] is None), key=lambda q: q["Fv"], default=None)
        if ri is not None:
            b2, h2 = 2 * B_KR_T, self.h_kr_t
            M_d = GAM_Q * k_i * ri["Fv"] * a * (L - a) / L + self.M_krT_d
            N_d = GAM_Q * k_i * ri["Fh"]
            kc = self.kc_(L, min(b2, h2))
            wyn.warunek(f"Krokiew podwójna 2×{ozn(B_KR_T, h2)}: siły z zastrzału + krokiew KR-T (zachowawczo) ≤ 1",
                        N_d / (b2 * h2) / 1000 / (kc * KMOD_W * DREWNO['C24']["fc0"] / DREWNO['C24']["gM"])
                        + M_d / (b2 * h2 * h2 / 6) / 1000 / (KMOD_W * DREWNO["C24"]["fm"] / DREWNO["C24"]["gM"]), 1.0, "",
                        f"(6.23), k_c = {f(kc, 3)}")
        wyn.uwagi.append(f"Miarodajny słup {s['id']} ({r['rygiel']}): ramiona zastrzału {f(r['av'])} / {f(r['ah'])} m, "
                         f"N_k = {f(r['Nz'], 2)} kN, F_h = {f(r['Fh'], 2)} kN, M_k w słupie = {f(r['M'], 2)} kNm. Wiatr od "
                         "południa: czynne zastrzały słupów tylnych, od północy — przednich. Węzły zastrzałów z łącznikami "
                         "na rozciąganie (zmiana kierunku wiatru).")
        self.wyniki.append(wyn)
        self.zastrz = dict(Hx=Hx, Hy=Hy, H_imp=H_imp, Vx=Vx, Vy=Vy, Nz_x=max(t[1]["Nz"] for t in zx),
                           Nz_y=max(t[1]["Nz"] for t in zy))

    def taras_slupy_wyniki(self):
        b, h = SL_SLUP
        m = DREWNO["C24"]
        for s in self.tar_sl:
            sid = s["id"]
            n = self.N_tar[sid]
            L = s["z_do"] - s["z_od"]
            Mx, My, Mxi, Myi = self.M_tar[sid]
            M, Mi = (Mx, Mxi) if Mx >= My else (My, Myi)
            nazwa, stopa = self.opis_slupa(s)
            nad = self.belki_nad(s)
            wyn = Wynik(sid, f"{sid} {nazwa} pod {', '.join(nad)}", f"{ozn(b, h)} cm (model)", "C24",
                        f"przegubowy, L = {f(L)} m ({stopa}); zastrzały (poz. ZS-1, ZS-2 — brak w modelu [ZAŁ]); M_k w węźle "
                        f"zastrzału {f(Mx)} (rama podłużna) / {f(My)} kNm (poprzeczna) + imperfekcja")
            sprawdz_slup(wyn, n["G"], n["S"], b, h, L, MW=M + Mi / GAM_Q)
            Td = GAM_Q * (-n["Wu"]) - 1.0 * n["G"]
            if Td > 0:
                wyn.warunek("Ssanie: rozciąganie + zginanie σ_t,d/f_t,0,d + σ_m,d/f_m,d ≤ 1",
                            Td / (b * h) / 1000 / (KMOD_W * m["ft0"] / m["gM"])
                            + (GAM_Q * M + Mi) / (b * h * h / 6) / 1000 / (KMOD_W * m["fm"] / m["gM"]), 1.0, "",
                            "(6.17) [UPR: ssanie i moment jednocześnie]")
            for bid in nad:
                bb, _hh, kl = self.sek(self.belki[bid])
                docisk(wyn, n["G"], n["S"], min(bb, b), h, kl, opis=f"Docisk {bid} do słupa")
            wyn.reakcje = {"N_k na podstawę": (n["G"], n["S"]), "W↓; W↑": (n["W"], n["Wu"])}
            self.wyniki.append(wyn)

    def legar_przy(self, s):
        """reakcja legara pomostu (G, Q) na wsporniku podstawy słupa s — (0, 0), gdy w osi słupa nie ma legara."""
        for y, R in self.R_pomost.items():
            if abs(y - s["xy"][1]) < 0.01:
                k = min(R, key=lambda x: abs(x - s["xy"][0]))
                return R[k] if abs(k - s["xy"][0]) < 0.02 else (0.0, 0.0)
        return 0.0, 0.0

    # ---------------------------------------------------------------- taras: podstawy stalowe i kotwy na ssanie
    def taras_podstawy(self):
        a, tt = RK["a"], RK["t"]
        A = a * a - (a - 2 * tt) ** 2
        Wel = (a ** 4 - (a - 2 * tt) ** 4) / 12 / (a / 2)
        g_rk = A * 78.5
        Kt = KOTWY
        FtRd = 0.9 * Kt["fub"] * Kt["As"] / 1.25 / 1000                  # PN-EN 1993-1-8 tabl. 3.4 [kN]
        self.podst = {}
        for s in self.tar_sl:
            sid = s["id"]
            pid = self.podstawa_pod(s)
            p_ = self.podstawy[pid]
            hp = p_["z_do"] - p_["z_od"]
            n = self.N_tar[sid]
            Gl, Ql = self.legar_przy(s)
            Vx, Vy, Vxi, Vyi = self.V_tar[sid]
            V_d = max(GAM_Q * Vx + Vxi, GAM_Q * Vy + Vyi)
            M_V = V_d * hp
            Gp = n["G"] + Gl + g_rk * hp
            Nd = GAM_G * Gp + GAM_Q * max(n["S"] + PSI0_Q * Ql, PSI0_S * n["S"] + Ql) + GAM_Q * PSI0_W * n["W"]
            Md = M_V + (GAM_G * Gl + GAM_Q * Ql) * E_WSP
            sc = Nd / A / 1000 + Md / Wel / 1000
            Td = GAM_Q * (-n["Wu"]) - 0.9 * Gp                           # kotwy podstawa ↔ trzon
            Ts = GAM_Q * (-n["Wu"]) - 0.9 * n["G"]                       # połączenie słup ↔ podstawa
            stt = max(Td, 0.0) / A / 1000 + (M_V + 0.9 * Gl * E_WSP) / Wel / 1000
            tz = self.trzony[self.trzon_pod(p_["xy"], p_["z_od"])]
            c = tz["b"] / 2 - Kt["s"] / 2
            Ft = max(Td, 0.0) / Kt["n"] + M_V / (2 * Kt["s"])
            Ng = 2 * max(Td / 4 + M_V / (2 * Kt["s"]), 0) + 2 * max(Td / 4 - M_V / (2 * Kt["s"]), 0)
            self.podst[sid] = dict(pid=pid, hp=hp, Nd=Nd, Md=Md, sc=sc, Td=Td, Ts=Ts, st=stt, Ft=Ft, Ng=Ng, c=c, V_d=V_d,
                                   M_V=M_V, Gl=Gl, Ql=Ql)
        # nośność stożka betonu grupy 2×2 w trzonie (PN-EN 1992-4 7.2.1.4, beton zarysowany) [ZAŁ]
        c = min(r["c"] for r in self.podst.values())
        hef, s_ = Kt["hef"], Kt["s"]
        # trzon węższy niż stożek (4 krawędzie bliżej niż 1,5·h_ef): h'_ef = max(c/c_cr; s/s_cr)·h_ef — PN-EN 1992-4 7.2.1.4
        hef1 = max(c / (1.5 * hef), s_ / (3 * hef)) * hef if c < 1.5 * hef else hef
        N0 = Kt["k1"] * math.sqrt(Kt["fck"]) * (hef1 * 1000) ** 1.5 / 1000
        ccr, scr = 1.5 * hef1, 3 * hef1
        Ac = (2 * min(c, ccr) + min(s_, scr)) ** 2
        psi_s = min(1.0, 0.7 + 0.3 * c / ccr)
        NRdc = N0 * Ac / scr ** 2 * psi_s / 1.5
        self.kotwy = dict(FtRd=FtRd, NRdc=NRdc, N0=N0, Ac=Ac, psi_s=psi_s, c=c)
        w = max(self.podst.items(), key=lambda t: max(t[1]["sc"], t[1]["st"]))
        sid, r = w
        wyn = Wynik("ST-1", f"Podstawa stalowa słupa tarasu ({r['pid']} pod {sid})", "RK 100×100×5 [model]", "S235",
                    f"wspornik utwierdzony w trzonie, h = {f(r['hp'])} m; N_Ed = {f(r['Nd'], 1)} kN, M_Ed = {f(r['Md'], 2)} kNm "
                    f"(V_d = {f(r['V_d'], 2)} kN z ram × h + legar na mimośrodzie {f(E_WSP * 100, 0)} cm [ZAŁ]); ssanie: "
                    f"N_t,Ed = {f(max(r['Td'], 0), 1)} kN")
        wyn.warunek("Ściskanie: σ = N/A + M/W_el ≤ f_y/γ_M0", max(t["sc"] for t in self.podst.values()), RK["fy"], "MPa",
                    "PN-EN 1993-1-1 (6.1) [UPR]", nd=0)
        wyn.warunek("Ssanie: σ = N_t/A + M/W_el ≤ f_y/γ_M0", max(t["st"] for t in self.podst.values()), RK["fy"], "MPa",
                    "PN-EN 1993-1-1 (6.1) [UPR]", nd=0)
        self.wyniki.append(wyn)
        wt = max(self.podst.items(), key=lambda t: t[1]["Ft"])
        wg = max(self.podst.items(), key=lambda t: t[1]["Ng"])
        wyn = Wynik("KT-1", f"Kotwy podstawy w trzonie (miarodajne {wt[0]})",
                    f"{Kt['n']} × M{Kt['d']} kl. 5.8 wklejane, h_ef = {f(hef * 1000, 0)} mm, rozstaw {f(s_ * 1000, 0)} mm "
                    "[ZAŁ]", "5.8 / C25/30",
                    f"rozciąganie od ssania T_d = 1,5·W↑ − 0,9·G (dach, słup, podstawa, legar) + moment M = V_d·h; trzon "
                    f"{ozn(2 * (c + s_ / 2), 2 * (c + s_ / 2))}, odległość od krawędzi c = {f(c * 1000, 0)} mm")
        wyn.warunek("Kotwa skrajna: F_t,Ed ≤ F_t,Rd (stal)", wt[1]["Ft"], FtRd, "kN", "PN-EN 1993-1-8 tabl. 3.4", nd=1)
        wyn.warunek("Grupa: N_Ed ≤ N_Rd,c (stożek betonu)", wg[1]["Ng"], NRdc, "kN",
                    f"PN-EN 1992-4 (7.1) z h'_ef = {f(hef1 * 1000, 0)} mm (wąski trzon), k₁ = {f(Kt['k1'], 1)}, ψ_s,N = {f(psi_s, 2)}, A_c,N/A⁰_c,N = {f(Ac / scr ** 2, 2)}",
                    nd=1)
        wyn.uwagi.append(f"Połączenie słup ↔ podstawa na ssanie: T_d = 1,5·W↑ − 0,9·G do "
                         f"{f(max(max(t['Ts'], 0) for t in self.podst.values()), 1)} kN (blachy/trzpień z łącznikami na "
                         "rozciąganie). Trzon zbroić podłużnie na siłę ssania (przekazanie z kotew na stopę). Nośność na wyrywanie (przyczepność) i rozłupanie trzonu — wg ETA kotwy w PT.")
        self.wyniki.append(wyn)

    # ---------------------------------------------------------------- płatwie główne
    def platew(self, bm, nazwa, qGf, qSf, PG=(), PS=()):
        b, h, kl = self.sek(bm)
        x0, x1 = self.zakres_b(bm)
        pp = self.podpory(bm)
        pod = [p for p, _t, _i in pp]
        EI = DREWNO[kl]["E"] * 1000 * b * h ** 3 / 12
        sw = b * h * DREWNO[kl]["rho"]
        bel = Belka(x0, x1, pod, EI)
        rG = bel.licz(lambda x: qGf(x) + sw, PG)
        rS = bel.licz(qSf, PS)
        wyn = Wynik(bm["id"], f"{bm['id']} {nazwa}", f"{ozn(b, h)} cm (model)", kl,
                    "podpory: " + " | ".join(f"{i} (x = {f(p)})" for p, _t, i in pp) + "; przęsła "
                    + " / ".join(f(d) for d in np.diff(pod)) + f" m; wsporniki {f(pod[0] - x0)} / {f(x1 - pod[-1])} m")
        sprawdz_zginany(wyn, rG, rS, b, h, kl, max(np.diff(pod)), 200, x_wsp=(pod[0], x0))
        R = {k: (rG["R"][k], rS["R"][k]) for k in rG["R"]}
        wyn.reakcje = {f"x = {f(k)}": v for k, v in R.items()}
        self.R_bel[bm["id"]] = R
        self.wfin[bm["id"]] = (rG["x"], rG["w"] * (1 + KDEF) + rS["w"])
        self.wyniki.append(wyn)
        return wyn

    def platew_wariant(self, bm, qGf, qSf, PG, PS):
        """Warianty płatwi pośredniej: koncepcja 12×20 C24, koncepcja + słupek w osi B, przekrój z modelu."""
        b, h, kl = self.sek(bm)
        x0, x1 = self.zakres_b(bm)
        pod = [p for p, _t, _i in self.podpory(bm)]
        warianty = [("koncepcja: podpory jak w modelu (A–C–D)", pod, "C24", SL_PL),
                    (f"koncepcja + słupek w osi B (x = {f(self.xB)}) — odrzucony: słup w pokoju dziennym / holu",
                     sorted(pod + [self.xB]), "C24", SL_PL),
                    ("model: bez słupka w osi B — **przyjęty**", pod, kl, (b, h))]
        out = []
        for opis, pp, k, (bb, hh) in warianty:
            EI = DREWNO[k]["E"] * 1000 * bb * hh ** 3 / 12
            bel = Belka(x0, x1, pp, EI)
            sw = bb * hh * DREWNO[k]["rho"]
            rG = bel.licz(lambda x: qGf(x) + sw, PG)
            rS = bel.licz(qSf, PS)
            w = Wynik(bm["id"], opis, ozn(bb, hh), k, "")
            sprawdz_zginany(w, rG, rS, bb, hh, k, max(np.diff(pp)), 200, x_wsp=(pp[0], x0))
            out.append((opis, k, ozn(bb, hh), w.eta, max(w.warunki, key=lambda c: c[3])[0]))
        self.warianty[bm["id"]] = out

    def platwie(self):
        qG, qS = self.qkr
        self.warianty = {}
        pS, kal = self.y_pS, self.y_kal

        def sufit(x):
            return np.where((x > self.xA) & (x < self.xD), G_SUF * (self.y_kal - self.y_pS) / 2, 0.0)

        self.platew(self.bS, "Płatew pośrednia S (oś 4)", lambda x: qG[pS] + sufit(x), lambda x: qS[pS] + 0 * x)
        self.platew_wariant(self.bS, lambda x: qG[pS] + sufit(x), lambda x: qS[pS] + 0 * x, (), ())
        self.platew(self.bK, "Płatew kalenicowa (oś 5)", lambda x: 2 * qG[kal] + 0 * x, lambda x: 2 * qS[kal] + 0 * x)
        self.platew(self.bN, "Płatew pośrednia N (oś 6)", lambda x: qG[pS] + sufit(x), lambda x: qS[pS] + 0 * x)
        self.platew_wariant(self.bN, lambda x: qG[pS] + sufit(x), lambda x: qS[pS] + 0 * x, (), ())

    # ---------------------------------------------------------------- słupki i słupy
    def slupki(self):
        b, h = SL_SLUP
        self.N_sl = {}
        for sid in sorted(self.slupy, key=lambda k: int(k[2:])):
            s = self.slupy[sid]
            if s["mat"] not in KLASA or self.podstawa_pod(s):       # słupy tarasu — poz. taras_slupy_wyniki
                continue
            nad = self.belki_nad(s)
            G = S = 0.0
            for bid in nad:
                R = self.R_bel[bid]
                k = min(R, key=lambda t, bm=self.belki[bid]: abs(t - self.wsp(bm, s["xy"])))
                G += R[k][0]
                S += R[k][1]
            L = s["z_do"] - s["z_od"]
            G += b * h * L * 4.2
            nazwa, stopa = self.opis_slupa(s)
            typ, ref, _wid, _o = self.oparcie(s)
            wyn = Wynik(sid, f"{sid} {nazwa} pod {', '.join(nad)}", f"{ozn(b, h)} cm (model)", "C24",
                        f"przegubowy, L = {f(L)} m ({stopa})")
            zew = _wid is not None and self.prz[self.sciany[_wid]["przegroda"]]["typ"] == "sciana_zewn"
            MWs = QP * CP_SC * ROZ_SLUPKOW * L ** 2 / 8 if zew else 0.0      # słupek szczytu — pas wiatru jak słupek ściany
            sprawdz_slup(wyn, G, S, b, h, L, MW=MWs)
            for bid in nad:
                bb, _hh, kl = self.sek(self.belki[bid])
                docisk(wyn, G, S, min(bb, b), h, kl, opis=f"Docisk {bid} do słupa")
            if typ == "belka":
                docisk(wyn, G, S, b, h, "C24", opis=f"Docisk stolca do {self.belka_pod(s)}")
            elif typ == "plyta":
                docisk(wyn, G, S, b, h, "C24", opis="Docisk słupka do podwaliny")
            elif typ == "nadproze":
                docisk(wyn, G, S, b, h, "C24", opis=f"Docisk stolca do nadproża {ref}")
            wyn.reakcje = {"N_k na podporę": (G, S)}
            self.N_sl[sid] = (G, S)
            self.wyniki.append(wyn)

    # ---------------------------------------------------------------- nadproża z siłą skupioną
    def nadproza(self):
        b, h = SL_NADPR
        EI = DREWNO["C24"]["E"] * 1000 * b * h ** 3 / 12
        qG, qS = self.qkr
        sily = []
        for sid, s in self.slupy.items():
            if s["mat"] not in KLASA:
                continue
            typ, ref, wid, _o = self.oparcie(s)
            if typ in ("plyta", "nadproze"):
                sily.append((wid, s["xy"], self.N_sl[sid], f"{'stolec' if typ == 'nadproze' else 'słupek'} {sid} pod "
                             + "/".join(self.belki_nad(s))))
        self.punkty_scian = []
        for sid, xy, (G, S), opis in sily:
            s = self.s_na_scianie(sid, xy)
            o = self.otwor_pod(sid, s)
            self.punkty_scian.append((sid, opis, s, G, S, o))
            if o is None:
                continue
            L = o["szer"] + 0.14
            a = s - (o["odl"] - 0.07)
            bel = Belka(0.0, L, [0.0, L], EI)
            rG = bel.licz(lambda x: b * h * 4.2 + 0 * x, [(min(max(a, 0.01), L - 0.01), G)])
            rS = bel.licz(lambda x: 0 * x, [(min(max(a, 0.01), L - 0.01), S)])
            wyn = Wynik(f"N-{o['id']}", f"Nadproże {o['id']} w ścianie {sid} — siła skupiona: {opis}",
                        f"{f(b * 100, 0)}×{f(h * 100, 0)} cm [ZAŁ]", "C24",
                        f"belka swobodnie podparta L = {f(L)} m, siła w odległości {f(a)} m od podpory "
                        f"(G {f(G, 1)} kN, S {f(S, 1)} kN)")
            sprawdz_zginany(wyn, rG, rS, b, h, "C24", L, 300)
            self.wyniki.append(wyn)
        # nadproża ścian okapowych z obciążeniem od krokwi (murłata)
        for o in [x for x in self.otwory if x["sciana"] in ("S0-01", "S0-03")]:
            oid = o["id"]
            L = o["szer"] + 0.14
            bel = Belka(0.0, L, [0.0, L], EI)
            rG = bel.licz(lambda x: qG[self.y2] + b * h * 4.2 + 0 * x)
            rS = bel.licz(lambda x: qS[self.y2] + 0 * x)
            wyn = Wynik(f"N-{oid}", f"Nadproże {oid} w ścianie okapowej {o['sciana']} — krokwie przez murłatę",
                        f"{f(b * 100, 0)}×{f(h * 100, 0)} cm [ZAŁ]", "C24", f"L = {f(L)} m, q z reakcji krokwi")
            sprawdz_zginany(wyn, rG, rS, b, h, "C24", L, 300)
            self.wyniki.append(wyn)

    # ---------------------------------------------------------------- ściany: słupki + wiatr, tarcze
    def korona_min(self, sid):
        w = self.sciany[sid]
        pr = w.get("profil_gorny")
        return min(q[1] for q in pr) if pr else w["z_do"]

    def sciany_wiatr(self):
        qG, qS = self.qkr
        b, h = SL_STUD
        L = self.sciany["S0-03"]["z_do"] - Z_PLYTA
        NG = qG[self.y2] * ROZ_SLUPKOW + G_SCIANA * L * ROZ_SLUPKOW
        NS = qS[self.y2] * ROZ_SLUPKOW
        w = QP * CP_SC                     # parcie netto strefa D z c_pi = −0,3
        MW = w * ROZ_SLUPKOW * L ** 2 / 8
        wyn = Wynik("SC-OK", "Słupek ściany okapowej (S0-03) — krokwie + wiatr",
                    f"{ozn(b, h)} co {f(ROZ_SLUPKOW, 3)} m (model: SZKIELET14)", "C24",
                    f"L = {f(L)} m (podwalina {f(Z_PLYTA, 3)} → oczep {f(self.sciany['S0-03']['z_do'], 3)}); w = {f(w)} kN/m² "
                    f"(strefa D, kat. II); wyboczenie z płaszczyzny ściany (h = 14 cm) — w płaszczyźnie trzyma OSB [ZAŁ]; "
                    f"ciężar ściany SZ1 {f(G_SCIANA)} kN/m² (z warstw modelu)")
        sprawdz_slup(wyn, NG, NS, b, h, L, MW=MW, h_wyb=h)
        docisk(wyn, NG, NS, h, b, "C24", opis="Docisk słupka do podwaliny")
        self.wyniki.append(wyn)
        # najwyższy słupek szczytu (obok słupa kalenicowego): wiatr na wysokości od płyty do spodu dachu, ciężar ściany
        pr = self.sciany["S0-02"]["profil_gorny"]
        Lg = max(q[1] for q in pr) - ROZ_SLUPKOW * _TG - Z_PLYTA
        NGg, MWg = G_SCIANA * Lg * ROZ_SLUPKOW, w * ROZ_SLUPKOW * Lg ** 2 / 8
        n_sz = 2 if Lg > L_SL_POJ else 1       # słupki dłuższe niż L_SL_POJ podwójne (nazwa warstwy SZKIELET14 modelu)
        b = n_sz * b
        wyn = Wynik("SC-SZ", "Słupek ściany szczytowej przy kalenicy (S0-02, S0-04) — wiatr", (f"{n_sz}×" if n_sz > 1 else "")
                    + f"{ozn(b / n_sz, h)} co "
                    f"{f(ROZ_SLUPKOW, 3)} m (model: SZKIELET14)", "C24", f"L = {f(Lg)} m (ciągły od podwaliny do krokwi "
                    f"szczytowej, bez podpory w poziomie sufitu [ZAŁ]); w = {f(w)} kN/m²")
        sprawdz_slup(wyn, NGg, 0.0, b, h, Lg, MW=MWg, h_wyb=h)
        EI = DREWNO["C24"]["E"] * 1000 * b * h ** 3 / 12
        wyn.warunek("Ugięcie od wiatru w ≤ l/200", 5 / 384 * w * ROZ_SLUPKOW * Lg ** 4 / EI * 1000, Lg / 200 * 1000, "mm",
                    "(7.2), NA [ZAŁ]", nd=1)
        w1 = 5 / 384 * w * ROZ_SLUPKOW * L_SL_POJ ** 4 / (EI / n_sz) * 1000
        wyn.warunek(f"Ugięcie najdłuższego słupka pojedynczego (l = {f(L_SL_POJ)} m) ≤ l/200", w1, L_SL_POJ / 200 * 1000, "mm",
                    "(7.2), NA [ZAŁ]", nd=1)
        self.wyniki.append(wyn)
        self.strop_laz()
        # --- tarcze: PN-EN 1995-1-1 9.2.4.2 (metoda A), OSB/3 jednostronnie, gwoździe na obwodzie arkusza
        t1 = _d("SZ1", "OSB15") * 1000
        FvRk, tryb, fh1, fh2 = gwozdz_FvRk(GW_D, t1, GW_L - t1)
        kmod = math.sqrt(KMOD_W * KMOD_W)          # OSB/3 (kl. 1) i drewno C24 — oddziaływanie krótkotrwałe [ZAŁ]
        FfRd = kmod * FvRk / 1.3
        qv = 1.2 * FfRd / GW_S                     # 9.2.4.2(5): ×1,2 dla łączników na obwodzie arkusza [kN/m]
        self.gwozdz = dict(FvRk=FvRk, tryb=tryb, fh1=fh1, fh2=fh2, FfRd=FfRd, kmod=kmod, qv=qv, t1=t1)

        def panele(sid):
            a, e = (np.asarray(p, float) for p in self.sciany[sid]["os"])
            Ls = float(np.linalg.norm(e - a))
            hw = self.korona_min(sid) - Z_PLYTA
            b0 = hw / 2
            segs, x = [], 0.0
            for o0, o1 in sorted((o["odl"], o["odl"] + o["szer"]) for o in self.otwory if o["sciana"] == sid):
                segs.append(o0 - x)
                x = o1
            segs.append(Ls - x)
            uzyte = [(bi, min(1.0, bi / b0)) for bi in segs if bi >= hw / 4 - 1e-6]
            return hw, segs, uzyte

        c = 1.1        # c_pe,D − c_pe,E [UPR]
        z_ok = float(_POL["N"]["z_okap"])
        z_k = self.dach.z_top(1.0, self.y_kal)
        lico = 2 * (_d("SZ1", "WF160") + _d("SZ1", "PUSTKA_WENT") + _d("SZ1", "DESKA_ELEW") + T_SZK / 2)
        Lx, Ly = self.xD + lico, self.y7 + lico
        A_dl = Lx * (z_ok + 0.5 * (z_k - z_ok))
        A_kr = Ly * z_ok + 0.5 * Ly * (z_k - z_ok)
        self.tarcze = []
        for tid, opis, A, sciany in (("TS-y", "wiatr na ścianę podłużną (N/S) → szczyty S0-02, S0-04 + ściana C",
                                      A_dl, ["S0-02", "S0-04", "S0-05"]),
                                     ("TS-x", "wiatr na szczyt (E/W) → ściany S0-01, S0-03", A_kr, ["S0-01", "S0-03"])):
            Fd = GAM_Q * QP * c * A
            Leq, Lsum, hmax, opisy = 0.0, 0.0, 0.0, []
            for sid in sciany:
                hw, segs, uz = panele(sid)
                hmax = max(hmax, hw)
                Leq += sum(bi * ci for bi, ci in uz)
                Lsum += sum(segs)
                opisy.append(f"{sid}: h {f(hw)}, pasma " + " / ".join(f(bi) for bi in segs)
                             + (" (pominięte < h/4: " + ", ".join(f(bi) for bi in segs if bi < hw / 4 - 1e-6) + ")"
                                if any(bi < hw / 4 - 1e-6 for bi in segs) else ""))
            FvRd = qv * Leq
            T_d = Fd * hmax / Leq                          # siła w kotwie narożnej (hold-down) pasma o c_i = 1
            wyn = Wynik(tid, f"Tarcze ścian — {opis}", f"OSB/3 {f(t1, 0)} mm jednostronnie, gwoździe {f(GW_D, 1)}×{f(GW_L, 0)} "
                        f"co {f(GW_S * 1000, 0)} mm [ZAŁ]", "OSB/3 + C24",
                        f"9.2.4.2 metoda A: F_f,Rd = {f(FfRd, 3)} kN (tryb ({tryb}), k_mod = {f(kmod, 2)}), ×1,2 na obwodzie → "
                        f"{f(qv, 2)} kN/m; Σ b_i·c_i = {f(Leq, 2)} m; " + "; ".join(opisy))
            wyn.warunek("Nośność tarczowa F_v,Ed ≤ F_v,Rd", Fd, FvRd, "kN", "PN-EN 1995-1-1 9.2.4.2 (9.21)–(9.23)", nd=1)
            wyn.uwagi.append(f"Wiatr: A = {f(A, 1)} m², q_p = {f(QP, 3)} kN/m², c_pe,D − c_pe,E = {f(c, 1)} [UPR], γ_Q = 1,5. "
                             f"Siła w kotwie narożnej (hold-down) pasma o pełnej szerokości: T_d ≈ F_v,Ed·h/Σb_i·c_i = {f(T_d, 1)} kN; "
                             "kotwy podwaliny na ścinanie i kotwy narożne — w PT.")
            self.wyniki.append(wyn)
            self.tarcze.append((opis, A, Fd, Leq, Fd / Leq, FvRd, T_d))

    # ---------------------------------------------------------------- strop nad łazienką (półka techniczna)
    def strop_laz(self):
        st = next((x for x in self.raw["stropy"] if x["id"] == "ST2"), None)
        if st is None:
            return
        xs, ys = [q[0] for q in st["obrys"]], [q[1] for q in st["obrys"]]
        L = min(max(xs) - min(xs), max(ys) - min(ys)) + 0.05
        b, h, roz = 0.06, 0.10, 0.50
        g, q = 0.45, 1.50                                     # strop z wełną i okładziną; półka techniczna (centrala, składowanie)
        EI = DREWNO["C24"]["E"] * 1000 * b * h ** 3 / 12
        bel = Belka(0.0, L, [0.0, L], EI)
        rG, rQ = bel.licz(lambda x: g * roz + 0 * x), bel.licz(lambda x: q * roz + 0 * x)
        wyn = Wynik("ST2", "Belka stropu nad łazienką (półka techniczna)", f"{ozn(b, h)} cm co {f(roz)} m (opis materiału)",
                    "C24", f"swobodnie podparta L = {f(L)} m (krótszy kierunek) na ściankach działowych z podwaliną; g = {f(g)}, "
                    f"q = {f(q)} kN/m² [ZAŁ: centrala wentylacyjna, schowek — bez pobytu ludzi]")
        sprawdz_zginany(wyn, rG, rQ, b, h, "C24", L, 250, psi2=0.8)
        self.wyniki.append(wyn)

    # ---------------------------------------------------------------- taras: pomost (kontrlegary, legary)
    def pomost(self):
        t = self.raw["tarasy"][0]
        xs, ys = [q[0] for q in t["obrys"]], [q[1] for q in t["obrys"]]
        y_p0, y_p1 = min(ys), max(ys)
        fp = {k: e for k, e in self.stopy_f.items() if k.startswith("FP")}
        rzedy = sorted({round(float(self.srodek(e)[1]), 3) for e in fp.values()})     # rzędy legarów (osie stóp FP)
        # kontrlegar 5×10 na sztorc co 0,48 (w poprzek, wzdłuż y) na legarach
        b, h = SL_KONTRLEGAR
        EI = DREWNO["C24"]["E"] * 1000 * b * h ** 3 / 12
        bel = Belka(y_p0, y_p1, rzedy, EI)
        rG = bel.licz(lambda y: G_POMOST * ROZ_KONTRLEGAR + 0 * y)
        rQ = bel.licz(lambda y: Q_POMOST * ROZ_KONTRLEGAR + 0 * y)
        sp = np.diff(rzedy)
        w_t = y_p1 - rzedy[-1]
        wyn = Wynik("PM-1", f"Kontrlegar pomostu {ozn(b, h)} na sztorc co {f(ROZ_KONTRLEGAR)} m", f"{ozn(b, h)} cm", "C24",
                    f"na {len(rzedy)} legarach: wspornik {f(rzedy[0] - y_p0)} (przód) | przęsła " + " / ".join(f(d) for d in sp)
                    + f" | wspornik {f(w_t)} m do szczeliny przy elewacji; g = {f(G_POMOST)} kN/m² [ZAŁ], "
                    f"q = {f(Q_POMOST, 1)} kN/m² [ZAŁ — kat. A]; kl. użytk. 2 (pod dachem)")
        sprawdz_zginany(wyn, rG, rQ, b, h, "C24", max(sp), 300, x_wsp=(rzedy[-1], y_p1), psi2=PSI2_Q)
        Rr = {y: (rG["R"][y] / ROZ_KONTRLEGAR, rQ["R"][y] / ROZ_KONTRLEGAR) for y in rzedy}
        wyn.reakcje = {f"legar y = {f(y)} [kN/m]": v for y, v in Rr.items()}
        if w_t > 0.5:
            wyn.uwagi.append(f"Wspornik {f(w_t)} m od strony elewacji bez podpory przy budynku (szczelina, obiekt odrębny) — "
                             "przy odczuwalnych drganiach legar dodatkowy na stopach przy elewacji, poza fundamentem domu.")
        self.wyniki.append(wyn)
        # legary 2×5×12 (wzdłuż x) w każdym rzędzie: na trzonach stóp FP i wspornikach podstaw słupów
        b, h = SL_LEGAR
        EI = DREWNO["C24"]["E"] * 1000 * b * h ** 3 / 12
        sw = b * h * 4.2
        x0, x1 = min(xs), max(xs)
        self.R_pomost, res = {}, []
        for y in rzedy:
            fpr = [float(self.srodek(e)[0]) for e in fp.values() if abs(self.srodek(e)[1] - y) < 0.01]
            slr = [float(s["xy"][0]) for s in self.tar_sl if abs(s["xy"][1] - y) < 0.01]
            pod = sorted(fpr + slr)
            qg, qq = Rr[y]
            bel = Belka(x0, x1, pod, EI)
            rG = bel.licz(lambda x, v=qg: v + sw + 0 * x)
            rQ = bel.licz(lambda x, v=qq: v + 0 * x)
            self.R_pomost[y] = {k: (rG["R"][k], rQ["R"][k]) for k in pod}
            res.append((y, pod, bool(slr), qg, qq, rG, rQ))
        for lid, nazwa, cand in (("PM-2", "Legar pośredni pomostu 2×5×12 na stopach FP", [r for r in res if not r[2]]),
                                 ("PM-3", "Legar pomostu 2×5×12 w rzędzie słupów (stopy FP i wsporniki podstaw)",
                                  [r for r in res if r[2]])):
            if not cand:
                continue
            y, pod, _sl, qg, qq, rG, rQ = max(cand, key=lambda r: r[3] + r[4])
            wyn = Wynik(lid, f"{nazwa} (y = {f(y)})", f"2×5×12 = {ozn(b, h)} cm [model: opis T1]", "C24",
                        "belka ciągła, przęsła " + " / ".join(f(d) for d in np.diff(pod)) + f" m, wsporniki {f(pod[0] - x0)} / "
                        f"{f(x1 - pod[-1])} m; q_G = {f(qg)} kN/m, q_Q = {f(qq)} kN/m (reakcje PM-1)")
            sprawdz_zginany(wyn, rG, rQ, b, h, "C24", max(np.diff(pod)), 300, psi2=PSI2_Q)
            wyn.reakcje = {f"x = {f(k)}": v for k, v in self.R_pomost[y].items()}
            self.wyniki.append(wyn)

    # ---------------------------------------------------------------- stopy tarasu: docisk, odrywanie, przemarzanie
    def stopy(self):
        self.stopy_wyn = []
        a_, t_ = RK["a"], RK["t"]
        g_rk = (a_ * a_ - (a_ - 2 * t_) ** 2) * 78.5
        for s in self.tar_sl:
            sid = s["id"]
            pid = self.podstawa_pod(s)
            p_ = self.podstawy[pid]
            hp = p_["z_do"] - p_["z_od"]
            tid = self.trzon_pod(p_["xy"], p_["z_od"])
            fid = tid[:-1]
            e, t = self.stopy_f[fid], self.trzony[tid]
            n = self.N_tar[sid]
            Gl, Ql = self.legar_przy(s)
            zt, D = self.fund_D[fid]
            Bt, he = t["b"], e["h"]
            top = e["spod"] + he
            gl = max(zt - top, 0.0)                                       # grunt nad odsadzkami stopy

            Bx, By = wym_st(e)
            A = Bx * By

            def G_f(A_):
                return g_rk * hp + Bt * Bt * t["h"] * 24.0 + A_ * he * 24.0 + (A_ - Bt * Bt) * gl * GAM_GRUNT

            def G_w(A_):                                                  # wypór przy ZWG w poziomie terenu [ZAŁ]
                return G_f(A_) - 10.0 * (A_ * he + Bt * Bt * min(gl, t["h"]) + (A_ - Bt * Bt) * gl)
            Gk = n["G"] + Gl + G_f(A)
            Vd = GAM_G * Gk + GAM_Q * max(n["S"] + PSI0_Q * Ql, PSI0_S * n["S"] + Ql) + GAM_Q * PSI0_W * n["W"]
            # mimośród: siły poziome ram × wysokość od głowicy podstawy do spodu stopy (bez odporu gruntu) — ψ₀,W = 0,6
            ram = p_["z_do"] - e["spod"]
            Vx, Vy, Vxi, Vyi = self.V_tar[sid]
            ex = (GAM_Q * PSI0_W * Vx + Vxi) * ram / Vd
            ey = (GAM_Q * PSI0_W * Vy + Vyi) * ram / Vd
            sig = Vd / max((Bx - 2 * ex) * By, 1e-6) if ex / Bx > ey / By else Vd / max((By - 2 * ey) * Bx, 1e-6)
            W = max(-n["Wu"], 0.0)
            G0 = n["G"] + Gl                                              # nad podstawą (dach, słup, legar)
            N_fund = 0.9 * Gk - GAM_Q * W
            N_fund_w = 0.9 * (G0 + G_w(A)) - GAM_Q * W
            Amin = next((float(x) for x in np.arange(A, 4.001, 0.02) if 0.9 * (G0 + G_f(x)) >= GAM_Q * W), None)
            Amin_w = next((float(x) for x in np.arange(A, 6.001, 0.02) if 0.9 * (G0 + G_w(x)) >= GAM_Q * W), None)
            self.stopy_wyn.append(dict(slup=sid, stopa=fid, trzon=tid, podstawa=pid, teren=zt, spod=e["spod"], D=D, Dmin=H_Z,
                                       G=Gk, G0=G0, Gf=G_f(A), S=n["S"], Q=Ql, Vd=Vd, sigma=sig, qRd=Q_RD_STOPY,
                                       eta=sig / Q_RD_STOPY, W=W, T_kotwy=self.podst[sid]["Td"], T_slup=self.podst[sid]["Ts"],
                                       N_fund=N_fund, N_fund_w=N_fund_w, Amin=Amin, Amin_w=Amin_w, A=A, ex=ex, ey=ey,
                                       wym=(Bx, By, he, Bt, t["h"])))
        self.stopy_fp = []
        for fid in sorted((k for k in self.stopy_f if k.startswith("FP")), key=lambda k: int(k[2:])):
            e = self.stopy_f[fid]
            t = self.trzony[fid + "T"]
            c = self.srodek(e)
            ry = min(self.R_pomost, key=lambda y: abs(y - c[1]))
            Rr = self.R_pomost[ry]
            kx = min(Rr, key=lambda x: abs(x - c[0]))
            Gl, Ql = Rr[kx]
            zt, D = self.fund_D[fid]
            B, Bt = e["b"], t["b"]
            G_st = Bt * Bt * t["h"] * 24.0 + B * B * e["h"] * 24.0
            G_gr = (B * B - Bt * Bt) * max(zt - (e["spod"] + e["h"]), 0.0) * GAM_GRUNT
            Gk = Gl + G_st + G_gr
            Vd = GAM_G * Gk + GAM_Q * Ql
            sig = Vd / (B * B)
            self.stopy_fp.append(dict(stopa=fid, trzon=fid + "T", teren=zt, spod=e["spod"], D=D, G=Gk, Q=Ql, Vd=Vd,
                                      sigma=sig, eta=sig / Q_RD_STOPY, wym=(B, e["h"], Bt, t["h"])))
        # zestawienie jako pozycje statyczne (η w tabeli §5.3)
        w1 = max(self.stopy_wyn, key=lambda r: r["eta"])
        rodz = sorted({r["wym"][:3] for r in self.stopy_wyn}, reverse=True)
        self.opis_stop = " / ".join(f"{ozn(a_, b_)}×{f(c_ * 100, 0)}" for a_, b_, c_ in rodz)
        wyn = Wynik("FS", f"Stopy pod słupami tarasu (docisk: {w1['stopa']} pod {w1['slup']})",
                    f"{self.opis_stop} + trzon {ozn(w1['wym'][3], w1['wym'][3])} [model]",
                    "C25/30", f"V_d = {f(w1['Vd'], 1)} kN (dach, pomost, podstawa, trzon, stopa i grunt); q_Rd = "
                    f"{f(Q_RD_STOPY, 0)} kPa [ZAŁ — brak badań]; ssanie wiaty c_f = {f(CF_MIN, 1)} (φ = {f(PHI_WIATA, 0)})")
        wyn.warunek("Docisk do podłoża σ_d ≤ q_Rd (z mimośrodem od sił poziomych)", w1["sigma"], Q_RD_STOPY, "kPa",
                    "PN-EN 1997-1 [ZAŁ q_Rd]", nd=0)
        wu = max(self.stopy_wyn, key=lambda r: GAM_Q * r["W"] / (0.9 * r["G"]))
        wyn.warunek(f"Odrywanie stopy {wu['stopa']} (ciężar własny z gruntem): 1,5·W↑ ≤ 0,9·G", GAM_Q * wu["W"], 0.9 * wu["G"],
                    "kN", "PN-EN 1990 (UPL), bez oporu bocznego gruntu", nd=1)
        ww = max(self.stopy_wyn, key=lambda r: GAM_Q * r["W"] / max(GAM_Q * r["W"] + r["N_fund_w"], 1e-6))
        wyn.warunek(f"Odrywanie {ww['stopa']} przy wyporze (ZWG w poziomie terenu [ZAŁ])", GAM_Q * ww["W"],
                    GAM_Q * ww["W"] + ww["N_fund_w"], "kN", "PN-EN 1990 (UPL)", nd=1)
        zle = [r for r in self.stopy_wyn if r["N_fund"] < 0]
        if zle:
            Am = max(r["Amin"] or 9.9 for r in zle)
            wyn.uwagi.append("Ciężar stopy z gruntem nie równoważy ssania pod " + ", ".join(f"{r['slup']} ({r['stopa']})" for r in zle)
                             + f" — przy tej samej głębokości i grubości rzut stopy min. {f(Am)} m² (bez wyporu) — §4.2.")
        self.wyniki.append(wyn)
        w2 = max(self.stopy_fp, key=lambda r: r["eta"])
        wyn = Wynik("FP", f"Stopy pod legarami pomostu {ozn(w2['wym'][0], w2['wym'][0])} (miarodajna {w2['stopa']})",
                    f"{ozn(w2['wym'][0], w2['wym'][0])}×{f(w2['wym'][1] * 100, 0)} + trzon {ozn(w2['wym'][2], w2['wym'][2])} [model]",
                    "C25/30", f"V_d = {f(w2['Vd'], 1)} kN (pomost g + q = {f(Q_POMOST, 1)} kN/m², ciężar własny); q_Rd = "
                    f"{f(Q_RD_STOPY, 0)} kPa [ZAŁ]")
        wyn.warunek("Docisk do podłoża σ_d ≤ q_Rd", w2["sigma"], Q_RD_STOPY, "kPa", "PN-EN 1997-1 [ZAŁ q_Rd]", nd=0)
        self.wyniki.append(wyn)

    # ---------------------------------------------------------------- płyta: docisk do XPS
    def xps(self):
        """Naprężenia pod płytą na XPS 300: ściany (obciążenie liniowe) i słupki (siły skupione), rozkład 45° przez
        płytę 20 cm [UPR — płyta sprężysta rozkłada szerzej]; f_cd = 130 kPa [ZAŁ]."""
        qG, qS = self.qkr
        hp = self.plyta["h"]
        g_pow = hp * 25.0 + 0.015 * 5.0 + 0.05 * 22.0 + 0.03 * 0.2          # płyta + podłoga (deska, jastrych, EPS)
        self.xps_wyn = []

        def szer(xy, wid, b0):
            """szerokość rozkładu w poprzek ściany: 45° w obie strony, przy krawędzi płyty ograniczona."""
            d_kr = self.plyta_poly.exterior.distance(Point(float(xy[0]), float(xy[1])))
            return b0 + hp + min(hp, max(d_kr - b0 / 2, 0.0))

        def sigma(Gk, Sk, A, opis, el):
            sd = max(GAM_G * (Gk / A + g_pow) + GAM_Q * (Sk / A + PSI0_Q * Q_PODLOGA),
                     GAM_G * (Gk / A + g_pow) + GAM_Q * (PSI0_S * Sk / A + Q_PODLOGA))
            sk = (Gk + Sk) / A + g_pow + PSI2_Q * Q_PODLOGA
            self.xps_wyn.append(dict(el=el, opis=opis, A=A, Gk=Gk, Sk=Sk, sd=sd, sk=sk, eta=sd / F_CD_XPS))

        # ściany okapowe: krokwie przez murłatę + ciężar ściany (pas 1 m)
        for wid in ("S0-01", "S0-03"):
            w = self.sciany[wid]
            Lw = w["z_do"] - Z_PLYTA
            b_ = szer(w["os"][0] if wid == "S0-03" else (self.xD / 2, 0.0), wid, T_SZK)
            sigma(qG[self.y2] + G_SCIANA * Lw, qS[self.y2], b_ * 1.0, f"ściana okapowa {wid}: krokwie + ściana "
                  f"(q_G {f(qG[self.y2] + G_SCIANA * Lw)} / q_S {f(qS[self.y2])} kN/m), szer. rozkładu {f(b_)} m", wid)
        # słupki pod płatwiami na płycie (siły skupione), z ciężarem ściany na szerokości rozkładu
        for sid in sorted(self.N_sl, key=lambda k: int(k[2:])):
            s = self.slupy[sid]
            typ, _ref, wid, _o = self.oparcie(s)
            if typ != "plyta":
                continue
            G, S = self.N_sl[sid]
            b_ = szer(s["xy"], wid, SL_SLUP[0])
            l_ = SL_SLUP[1] + 2 * hp
            gw = (G_SW1 if self.prz[self.sciany[wid]["przegroda"]]["typ"] == "sciana_wewn_nosna" else G_SCIANA) \
                * (self.korona_min(wid) - Z_PLYTA) * l_
            sigma(G + gw, S, b_ * l_, f"słupek {sid} w {wid}: N_k = {f(G, 1)} + {f(S, 1)} kN, pole {f(b_)}×{f(l_)} m", sid)
        w = max(self.xps_wyn, key=lambda r: r["eta"])
        wyn = Wynik("XPS", f"Płyta {self.plyta['id']} na XPS 300 — docisk (miarodajne: {w['el']})", f"płyta {f(hp * 100, 0)} cm na "
                    "XPS 2×10 cm [model]", "XPS 300",
                    f"rozkład 45° przez płytę [UPR], przy krawędzi ograniczony; płyta + podłoga {f(g_pow)} kN/m², "
                    f"q = {f(Q_PODLOGA, 1)} kN/m² [ZAŁ]; {w['opis']}")
        wyn.warunek("Docisk do XPS σ_d ≤ f_cd", w["sd"], F_CD_XPS, "kPa", "f_cd = 130 kPa [ZAŁ: XPS 300, pełzanie 2 % / 50 lat]", nd=0)
        self.wyniki.append(wyn)

    # ================================================================ zgodność z koncepcją
    def zgodnosc(self):
        bS, bK, bN = self.bS, self.bK, self.bN
        sl_pl = [sid for sid, s in self.slupy.items() if s["mat"] in KLASA and set(self.belki_nad(s)) & {bS["id"], bK["id"], bN["id"]}]
        d_pl = self.y_kal - self.y_pS
        wc = self.sciany["S0-05"]
        t_c = sum(x["d"] for x in self.prz[wc["przegroda"]]["warstwy"])
        pl = self.plyta
        fs = self.stopy_f[self.stopy_wyn[0]["stopa"]]
        fst = self.trzony[self.stopy_wyn[0]["trzon"]]
        fp = self.stopy_f[self.stopy_fp[0]["stopa"]]
        fo = [x for x in self.opaski.values() if x["h"] < x["b"]]
        st_ = self.raw["stropy"][0]
        z_suf = st_["wierzch"] - st_["grubosc"]
        z_okap = float(_POL["N"]["z_okap"])
        z_kal = self.dach.z_top(1.0, self.y_kal)
        ys = [p[1] for p in st_["obrys"]]
        g = self.tar_geo
        xs_f = [s["xy"][0] for s in self.sl_f]
        k = self.komin
        self.koncepcja = [
            ("Ustrój dachu głównego", "płatwiowo-kleszczowy: płatew kalenicowa + 2 płatwie pośrednie (osie 4, 6 — ±1,19 m od "
             "kalenicy), kleszcze, murłaty; słupki w szczytach i na ścianie C",
             f"płatew kalenicowa {bK['id']}, pośrednie {bS['id']}/{bN['id']} (±{f(d_pl)} m), słupki/stolce "
             f"{sl_pl[0]}–{sl_pl[-1]} ({len(sl_pl)} szt.); kleszcze — warstwa zastępcza",
             "OK" if abs(d_pl - D_PLATWI) < 0.01 and abs(self.y_pN - self.y_kal - D_PLATWI) < 0.01 else "BŁĄD"),
            ("Płatew kalenicowa", f"{ozn(*SL_PL)} C24", f"{ozn(bK['b'], bK['h'])} {self.sek(bK)[2]}",
             "OK" if (bK["b"], bK["h"]) == SL_PL else "zmiana"),
            ("Płatwie pośrednie", f"{ozn(*SL_PL)} C24 (przęsło A–C 5,59 m — niewystarczające, §5.4)",
             f"{ozn(bS['b'], bS['h'])} {self.sek(bS)[2]}, spód +{f(bS['spod'], 3)} (sufit +{f(z_suf)} na dolnej krawędzi)",
             "OK" if (bS["b"], bS["h"]) == SL_PL else "zmiana"),
            ("Krokwie", "8×20 cm co 0,89 m (81 + 8)", f"warstwa KROKWIE {f(self.h_kr * 100, 0)} cm (8×{f(self.h_kr * 100, 0)} co 0,89)",
             "OK" if abs(self.h_kr - 0.20) < 1e-6 else "BŁĄD"),
            ("Dach od południa", "dach poprzeczny 16° nad częścią elewacji płd. (więźba, szkic)",
             f"połać płd. domu ciągła; taras zadaszony na całą szerokość (wizualizacja Inwestora) — obiekt odrębny: dach "
             f"{self.dach_t.id} {f(KAT_T, 0)}° z blachy na rąbek, {f(self.x_t1 - self.x_t0)} × {f(self.d_T)} m, "
             f"{f(g['odstep_dachow'] * 100, 1)} cm pod okapem domu, bez styku", "zmiana"),
            ("Ściana C", "rzut: 6 cm; fundamenty: żebro 24 cm + słupki",
             f"{wc['przegroda']} {f(t_c * 100, 1)} cm (nośna, słupki 14×14, OSB/3 — tarcza) na płycie {pl['id']} bez żebra",
             "zmiana" if t_c > 0.07 else "BŁĄD"),
            ("Słupek pod płatwią N w osi B", "w przekroju — słupek od płatwi do podłogi (oś 6, ściana S0-07)",
             f"brak — {bN['id']} {self.sek(bN)[2]} na podporach A–C–D", "zmiana"),
            ("Płyta fundamentowa", "ŻB 20 cm C25/30, Ø10 co 15 górą i dołem; żebra 25 cm (obwód), 24 cm (oś C), spód −1,16",
             f"{pl['id']} ŻB {f(pl['h'] * 100, 0)} cm ocieplona: XPS 2×10 pod płytą, krawędź XPS, opaska "
             + (f"{f(fo[0]['b'], 2)}×{f(fo[0]['h'], 2)} m" if fo else "—") + f"; spód {f(pl['spod'], 3)}; żebra usunięte "
             "(audyt v0.3: mostek liniowy, ISO 13793)", "zmiana"),
            ("Fundamenty słupów od południa", "bloki 24×24×80 C25/30, spód −1,10 (przekrój)",
             f"stopy {self.stopy_wyn[0]['stopa'][:2]} {self.opis_stop} + trzony "
             f"{ozn(fst['b'], fst['b'])}, spód {f(fs['spod'])}; podstawy stalowe RK 100×100×5; stopy FP "
             f"{ozn(fp['b'], fp['b'])} pod legarami pomostu ({len(self.stopy_fp)} szt.)", "zmiana"),
            ("Okap / kalenica / kąt", "+2,51 / +3,53 / 16°", f"+{f(z_okap)} / +{f(z_kal)} / {f(KAT, 0)}° (uwagi Inwestora z "
             "19–20.12.2026: ściany wyższe, dach bardziej stromy)", "zmiana"),
            ("Słupy od południa", "14×14, rozstaw 162 / 109 / 109 / 162 (w świetle), zastrzały",
             f"14×14, {len(self.sl_f)} + {len(self.sl_t)} (rzędy y = {f(self.y_f)} / {f(self.y_t)}), od +"
             + f(self.tar_sl[0]["z_od"]) + " na podstawach stalowych, osie " + " / ".join(f(d) for d in np.diff(xs_f))
             + " m; zastrzały — brak w modelu (wizualizacja; §5 poz. ZS-1, ZS-2 przyjęte 10×10 [ZAŁ])", "UWAGA"),
            ("Sufit", "płaski +2,70 na dolnej krawędzi płatwi pośrednich",
             f"{st_['id']} +{f(z_suf)} między licami płatwi (y {f(min(ys))}…{f(max(ys))})",
             "OK" if abs(z_suf - 2.70) < 0.01 else "zmiana"),
            ("Komin", "wylot +3,95", f"{k['id']} do +{f(k['z_do'])}" if k else "brak",
             "OK" if k and k["z_do"] >= 3.95 - 1e-3 else "UWAGA"),
        ]

    # ================================================================ ustalenia
    def podsumuj(self):
        U = self.ustalenia.append
        W = {w.id: w for w in self.wyniki}
        for k in self.kontrole:
            if k.status == "BŁĄD":
                U(Ustalenie("A", f"Niespójność modelu: {k.grupa} `{k.id}`", f"{k.opis}: {k.wartosc} (wymagane: {k.wymaganie}).",
                            k.uwagi or "Poprawić model i ponowić weryfikację.", "§2"))
        for w in self.wyniki:
            mi = max(w.warunki, key=lambda c: c[3]) if w.warunki else None
            if w.eta > 1.0:
                U(Ustalenie("A", f"`{w.id}` {w.tytul} — warunek niespełniony",
                            f"Miarodajne: {(lambda t: t[:1].lower() + t[1:])(mi[0].split(' ≤')[0])} {mi[1]} > {mi[2]} (η = {pct(w.eta)}).",
                            "Zmienić przekrój / klasę lub schemat podparcia." if w.id != "FS" else
                            "Powiększyć stopy (§4.2) albo uwzględnić opór gruntu po opinii geotechnicznej.", f"§5 poz. {w.id}"))
            elif w.eta > 0.9 and w.id in (self.bS["id"], self.bK["id"], self.bN["id"]):
                U(Ustalenie("C", f"`{w.id}` {w.tytul} — mały zapas",
                            f"η = {pct(w.eta)} ({mi[0].split(' ≤')[0].lower()}); przęsło bez słupka w osi B, wynik czuły na "
                            "przyjęte obciążenie sufitu i śniegu.",
                            "Potwierdzić w projekcie konstrukcji (model przestrzenny więźby).", f"§5 poz. {w.id}"))
        stopy = self.stopy_wyn + self.stopy_fp
        if any(b["D"] < H_Z - 1e-3 for b in stopy):
            Ds = [b["D"] for b in stopy]
            U(Ustalenie("A", "Stopy tarasu powyżej strefy przemarzania",
                        f"D = {f(min(Ds))}…{f(max(Ds))} m < h_z = {f(H_Z)} m (strefa I, teren projektowany).",
                        f"Spód stóp ≤ {f(min(b['teren'] for b in stopy) - H_Z)}.", "§4.1"))
        # zadaszenie tarasu: ssanie wiatru — łańcuch kotwień i stopy
        T = max(self.stopy_wyn, key=lambda r: r["W"])
        zle = [r for r in self.stopy_wyn if r["N_fund"] < 0]
        zle_w = [r for r in self.stopy_wyn if r["N_fund_w"] < 0]
        Am = max((r["Amin"] or 9.9) for r in zle) if zle else None
        Aw = max((r["Amin_w"] or 9.9) for r in zle_w) if zle_w else None
        kt = W["KT-1"]
        U(Ustalenie("A" if zle else "B", "Ssanie wiatru na zadaszenie tarasu — łańcuch kotwień i stopy (K-B5)",
                    f"Wiata jednospadowa {f(KAT_T, 0)}° przy ścianie domu (φ = {f(PHI_WIATA, 0)}): c_f = {f(CF_MIN, 1)}, "
                    f"wypadkowa w d/4 od krawędzi nawietrznej — W↑_k do {f(T['W'], 1)} kN na słup ({T['slup']}) wobec "
                    f"G_k dachu i słupa {f(self.N_tar[T['slup']]['G'], 1)} kN. Krokiew ↔ belka: T_d do "
                    f"{f(max(self.T_kr.values()), 2)} kN; słup ↔ podstawa: T_d do "
                    f"{f(max(max(r['T_slup'], 0) for r in self.stopy_wyn), 1)} kN; kotwy podstawy η = {pct(kt.eta)}. "
                    + (f"Stopy {self.opis_stop} z trzonem i gruntem nie równoważą ssania pod "
                       + ", ".join(r["slup"] for r in zle) + f" (0,9·G − 1,5·W↑ do {f(min(r['N_fund'] for r in zle), 1)} kN)."
                       if zle else "Stopy z trzonem i gruntem równoważą ssanie."),
                    "Ciągły łańcuch kotwień: łączniki krokwiowe na każdej krokwi, B1/B7 ↔ słup (blachy/śruby), słup ↔ "
                    "podstawa (trzpień lub blachy na rozciąganie), podstawa ↔ trzon (kotwy wklejane wg ETA)"
                    + (f"; stopy pod {', '.join(r['slup'] for r in zle)} powiększyć do min. {f(Am)} m²"
                       + (f" (przy wyporze wody {f(Aw)} m²)" if Aw else "") + " albo uwzględnić opór gruntu (stożek) "
                       "po opinii geotechnicznej." if zle else "."), "§4.2, §5 poz. KT-1, FS"))
        zs1, zs2 = W["ZS-1"], W["ZS-2"]
        U(Ustalenie("A" if max(zs1.eta, zs2.eta) > 1 else "B", "Zastrzały i krokwie podwójne zadaszenia — brak w modelu",
                    f"Słupy tarasu stoją przegubowo na podstawach stalowych — bez zastrzałów zadaszenie jest mechanizmem w obu "
                    f"kierunkach (K-B4). Zastrzały 10×10 przy każdym słupie (geometria z wizualizacji): rama podłużna "
                    f"η = {pct(zs1.eta)}, ramy poprzeczne η = {pct(zs2.eta)}; słupy do η = "
                    f"{pct(max(W[s['id']].eta for s in self.tar_sl))}, podstawy {W['ST-1'].przekroj}: η = {pct(W['ST-1'].eta)}.",
                    "Dodać zastrzały i krokwie podwójne nad słupami do modelu (rysunki, IFC) i do PT; połączenia zastrzał–słup "
                    "i zastrzał–belka/krokiew z łącznikami na rozciąganie (zmiana kierunku wiatru); tarcza z deskowania "
                    "dachu (gwoździe do krokwi) rozdziela siły na ramy."
                    + (" Mały zapas ram poprzecznych (" + (lambda t: t[:1].lower() + t[1:])(
                        max(zs2.warunki, key=lambda c: c[3])[0].split(" ≤")[0].split(":")[0])
                       + f", η = {pct(zs2.eta)}) i słupów — w ramach pośrednich belka poprzeczna 14×20 pod krokwiami "
                       "(jak B2/B3) zamiast krokwi podwójnej albo zastrzały o dłuższych ramionach."
                       if max(zs2.eta, max(W[s['id']].eta for s in self.tar_sl)) > 0.85 else ""),
                    "§5 poz. ZS-1, ZS-2, ST-1"))
        kol = [k for k in self.kontrole if k.grupa == "Kolizje" and k.status != "OK"]
        bok = sorted(self.boczne)
        if kol or bok:
            U(Ustalenie("B", "Węzły ram zadaszenia — przenikanie belek i słupów w modelu",
                        ("Skrzyżowania belek na tej samej rzędnej: " + ", ".join(k.id for k in kol) + ". " if kol else "")
                        + ("Belki ram skrajnych przy słupach tylnych przechodzących do belki tylnej: "
                           + ", ".join(f"{b_} ↔ {s_}" for b_, s_ in bok) + "." if bok else ""),
                        "W modelu i PT rozwiązać węzły: belki poprzeczne jako kleszcze 2× poniżej belki czołowej i obejmujące "
                        "słupy tylne (śruby) albo wręby z osłabieniem przekroju — sprawdzić w PT.", "§2"))
        ft = [k for k in self.kontrole if k.grupa == "Taras — geometria" and k.status == "UWAGA" and k.id.startswith("FS")]
        for k in ft:
            U(Ustalenie("B", f"Stopy tylne tarasu {k.id} przy fundamencie domu", f"{k.wartosc}.", k.uwagi, "§2"))
        zg = [k for k in self.kontrole if k.grupa == "Taras — zgłoszenie"]
        if zg:
            zb = [k for k in zg if k.status != "OK"]
            A_ = self.tar_geo
            U(Ustalenie("A" if any(k.status == "BŁĄD" for k in zb) else "C",
                        "Taras zadaszony jako obiekt odrębny — zgłoszenie (art. 29 ust. 1 pkt 22 lit. b PB)",
                        f"Dach {f(A_['A_dach'])} m² wzdłuż połaci (rzut {f(A_['A_dach_rzut'])} m²), pomost ze stopniami "
                        f"{f(A_['A_pomost'])} m² (> 35 m² — taras wymaga zgłoszenia, dach ≤ 50 m²: zapas "
                        f"{f(50 - A_['A_dach'])} m²); dach {f(A_['odstep_dachow'] * 100, 1)} cm pod okapem domu bez styku, "
                        f"szczelina przy elewacji: dach {f(A_['szczelina_dachu'] * 100, 1)} cm, pomost "
                        f"{f(A_['szczelina'] * 100, 1)} cm; żaden element w obrysie budynku."
                        + (" Niespełnione: " + "; ".join(f"{k.id} {k.opis}" for k in zb) + "." if zb else ""),
                        "Nie powiększać dachu tarasu (≤ 50 m²); bez połączeń z budynkiem (rynna, obróbki, pomost) — także w "
                        "wykonawstwie.", "§2"))
        U(Ustalenie("C", "Śnieg z dachu domu nad zadaszeniem tarasu",
                    f"Zadaszenie leży {f(H_USK)} m pod okapem połaci płd. domu ({f(KAT, 0)}° > 15°) — zsuw śniegu i zaspa wg "
                    f"PN-EN 1991-1-3 5.3.6: μ_s = {f(MU_S)}, μ_w = {f(MU_W)}, μ₂ = {f(MU2_T)} na długości l_s = {f(L_S, 1)} m; "
                    f"policzone (KR-T {pct(W['KR-T'].eta)}, B7 {pct(W[self.bT7['id']].eta)}).",
                    "Płotki śniegowe na połaci płd. domu (pas przy okapie), osłona rynny; w PT zaspa także dla śniegu wyjątkowego.",
                    "§5.1, poz. KR-T"))
        nad = [w for w in self.wyniki if w.id.startswith("N-") and "siła skupiona" in w.nazwa]
        if nad:
            ot = sorted({w.id[2:] for w in nad if "stolec" in w.nazwa})
            U(Ustalenie("B", "Siły skupione na nadprożach",
                        (f"Słupki pod płatwiami wypadają nad otworami {', '.join(ot)} (jak w koncepcji); w modelu stoją na "
                         "nadprożach 14×20 (stolce). " if ot else "")
                        + "Nadproża w koncepcji niezwymiarowane.",
                        f"Nadproża 14×20 C24 wystarczają (η ≤ {pct(max(w.eta for w in nad))}) — podwójne słupki przy ościeżach, "
                        "połączenie stolca z nadprożem (kotwy, płytki); wrysować w projekcie konstrukcji.", "§5 poz. N-…"))
        wz = sorted({(a, b_, t) for a, b_, t in self.wezly if t == "wieszak na belce"})
        if wz:
            U(Ustalenie("B", "Węzły belek na wieszakach",
                        "Końce belek dochodzą do lica innych belek: " + ", ".join(f"{a} → {b_}" for a, b_, _t in wz) + ".",
                        "Zaprojektować wieszaki stalowe (łączniki wg ETA), sprawdzić docisk i rozwarstwienie belki "
                        "podpierającej.", "§2, §5"))
        et = max(W[t].eta for t in ("TS-y", "TS-x"))
        U(Ustalenie("A" if et > 1 else "C", "Usztywnienie (tarcze) ścian szkieletowych — OSB/3 15 mm",
                    f"Metoda A (PN-EN 1995-1-1 9.2.4.2), gwoździe {f(GW_D, 1)}×{f(GW_L, 0)} co {f(GW_S * 1000, 0)} mm [ZAŁ]: "
                    f"η = {pct(W['TS-y'].eta)} (szczyty + ściana C) i {pct(W['TS-x'].eta)} (ściany podłużne). "
                    f"Siła w kotwie narożnej do {f(max(t[6] for t in self.tarcze), 1)} kN.",
                    "W PT: rozstaw gwoździ na obwodzie arkuszy, kotwy narożne (hold-down) na końcach pasm, kotwy podwalin "
                    "na ścinanie, tarcza dachu (WF 80 nie jest tarczą — wiatrownice / stężenia połaci).", "§5.6"))
        wx = W["XPS"]
        rx = max(self.xps_wyn, key=lambda r: r["eta"])
        U(Ustalenie("B" if wx.eta > 1 else "C", "Docisk płyty do XPS pod słupkami i ścianami",
                    f"Rozkład 45° przez płytę {f(self.plyta['h'] * 100, 0)} cm: σ_d do {f(rx['sd'], 0)} kPa ({rx['el']}) "
                    f"wobec f_cd = {f(F_CD_XPS, 0)} kPa [ZAŁ] (η = {pct(wx.eta)}).",
                    ("Pod słupkami: pogrubienie płyty / XPS 500 lub 700 w pasie pod ścianą / płyta sprężysta na podłożu "
                     "w PT." if wx.eta > 1 else
                     "Potwierdzić w PT (płyta sprężysta na podłożu, przebicie pod słupkami, zbrojenie pasm pod ścianami)."),
                    "§4.3"))
        for wid, bid, x0, x1 in self.pod_dzialowe:
            x, wf = self.wfin[bid]
            m = (x >= x0 - 0.10) & (x <= x1 + 0.10)       # szerokość ścianki + zapas (ścianka poprzeczna = punkt)
            w_mm = max(float(np.max(np.abs(wf[m]))) if m.any() else 0.0,
                       abs(float(np.interp(x0, x, wf))), abs(float(np.interp(x1, x, wf)))) * 1000
            U(Ustalenie("C", f"Ścianka {wid} pod płatwią {bid}",
                        f"Ścianka działowa stoi pod płatwią {bid} bez słupka (podpory płatwi: A–C–D); ugięcie końcowe płatwi "
                        f"nad ścianką do {f(w_mm, 1)} mm.",
                        f"Szczelina pod sufitem ≥ {f(math.ceil(w_mm / 5) * 5, 0)} mm i mocowanie przesuwne ścianki (kątowniki "
                        "z otworem fasolowym) — ścianka nie może podpierać płatwi.", "§2, §5"))
        U(Ustalenie("B", "Brak danych geotechnicznych, płytka woda gruntowa",
                    f"Opór podłoża pod stopami tarasu q_Rd = {f(Q_RD_STOPY, 0)} kPa i XPS na pospółce zagęszczonej przyjęte "
                    "[ZAŁ]; teren: pierwszy poziom wodonośny ≤ 1 m p.p.t. (ONGEO) — spód stóp −1,40 może być pod ZWG.",
                    "Opinia geotechniczna (kat. I) z ZWG przed projektem budowlanym; przy ZWG nad spodem stóp — wypór (§4.2), "
                    "drenaż opaskowy i warstwa odcinająca pod płytą.", "§4"))

    # ================================================================ raport
    def raport(self) -> str:
        L = []
        A = L.append
        now = datetime.date.today().isoformat()
        meta = self.raw["meta"]
        ust_A = sum(1 for u in self.ustalenia if u.waga == "A")
        ust_B = sum(1 for u in self.ustalenia if u.waga == "B")
        ust_C = sum(1 for u in self.ustalenia if u.waga == "C")
        nbl = sum(1 for k in self.kontrole if k.status == "BŁĄD")
        nuw = sum(1 for k in self.kontrole if k.status == "UWAGA")
        nok = sum(1 for k in self.kontrole if k.status == "OK")
        A(f"# Weryfikacja spójności konstrukcyjnej — {meta['nazwa']}")
        A("")
        A(f"Model `budynek.yaml` w. {meta['wersja']} ({meta['data']}) · koncepcja Inwestora (skany 11.11.2026: rzut, "
          f"fundamenty, więźba, przekrój) · wygenerowano {now} skryptem `tools/krzemowa_dolina/weryfikacja_konstrukcji.py`")
        A("")
        A("> **Charakter dokumentu:** weryfikacja spójności koncepcji i modelu (drogi obciążeń, podparcia, zgodność rysunków) "
          "z orientacyjnym sprawdzeniem nośności. To nie jest projekt konstrukcji — wymaga weryfikacji i podpisu konstruktora "
          "z uprawnieniami. [ZAŁ] — założenie, [UPR] — uproszczenie.")
        A("")
        A("## 1. Wynik")
        A("")
        A(f"**Ustalenia:** {ust_A} krytyczne (A), {ust_B} istotne (B), {ust_C} drobne (C). "
          f"**Kontrole modelu:** {nok} OK, {nuw} uwag, {nbl} błędów.")
        A("")
        A("Najważniejsze:")
        A("")
        Wd = {w.id: w for w in self.wyniki}
        bS, bK, bN = self.bS, self.bK, self.bN
        n_sl = sum(1 for s in self.slupy.values() if s["mat"] in KLASA and set(self.belki_nad(s)) & {bS["id"], bK["id"], bN["id"]})
        A(f"1. **Model odwzorowuje ustrój nośny z koncepcji.** Dach domu jest płatwiowo-kleszczowy: płatew kalenicowa "
          f"{bK['id']}, płatwie pośrednie {bS['id']}/{bN['id']} i {n_sl} słupków lub stolców w szczytach i w ścianie C; "
          "połać płd. jest ciągła. Każda belka ma w modelu jawnie zapisane podpory.")
        zle = [w for w in self.wyniki if w.eta > 1]
        st_ = self.raw["stropy"][0]
        z_suf = st_["wierzch"] - st_["grubosc"]
        A(f"2. **Płatwie pośrednie z drewna klejonego {self.sek(bS)[2]} {ozn(bS['b'], bS['h'])} zamiast 12×20 z koncepcji** "
          f"przenoszą przęsło {f(self.xC - self.xA)} m bez słupa w pokoju dziennym (η = {pct(Wd[bS['id']].eta)} / "
          f"{pct(Wd[bN['id']].eta)}). Spód płatwi +{f(bS['spod'], 3)} = sufit +{f(z_suf)}. Płatew kalenicowa "
          f"{ozn(bK['b'], bK['h'])} {self.sek(bK)[2]}: η = {pct(Wd[bK['id']].eta)}. Krokwie: η = {pct(Wd['KR-1'].eta)} "
          f"(dach domu) / {pct(Wd['KR-T'].eta)} (zadaszenie tarasu). "
          + ("Wszystkie sprawdzone pozycje spełniają warunki." if not zle else
             "**Niespełnione: " + ", ".join(f"{w.id} {pct(w.eta)}" for w in zle) + ".**"))
        tg = self.tar_geo
        ts = [Wd[s["id"]].eta for s in self.tar_sl]
        A(f"3. **Taras zadaszony 4 m na całą szerokość — obiekt odrębny od budynku.** Dach {self.dach_t.id} "
          f"{f(KAT_T, 0)}° {f(tg['A_dach'])} m² wzdłuż połaci (≤ 50 m²), pomost ze stopniami {f(tg['A_pomost'])} m² (zgłoszenie — "
          f"art. 29 ust. 1 pkt 22 lit. b PB); dach {f(tg['odstep_dachow'] * 100, 1)} cm pod okapem domu, bez styku. "
          f"Ustrój: krokwie 8×16 (η = {pct(Wd['KR-T'].eta)}), belki {self.bT1['id']}/{self.bT7['id']} "
          f"(η = {pct(Wd[self.bT1['id']].eta)} / {pct(Wd[self.bT7['id']].eta)}), {len(self.tar_sl)} słupów 14×14 "
          f"(η ≤ {pct(max(ts))}), zastrzały (η = {pct(Wd['ZS-1'].eta)} / {pct(Wd['ZS-2'].eta)}), podstawy "
          f"(η = {pct(Wd['ST-1'].eta)}), kotwy (η = {pct(Wd['KT-1'].eta)}), pomost (η ≤ "
          f"{pct(max(Wd[k].eta for k in ('PM-1', 'PM-2', 'PM-3') if k in Wd))}). Wiata przy ścianie domu: ssanie "
          f"c_f = {f(CF_MIN, 1)} (φ = {f(PHI_WIATA, 0)}) — odrywanie stóp η = {pct(Wd['FS'].warunki[1][3])} (przy wyporze "
          f"wody {pct(Wd['FS'].warunki[2][3])}).")
        Ds = [b_["D"] for b_ in self.stopy_wyn + self.stopy_fp]
        Bt = self.stopy_wyn[0]["wym"][3]
        A(f"4. **Posadowienie:** płyta {self.plyta['id']} ocieplona (XPS pod płytą, opaska przeciwmrozowa) — docisk do XPS "
          f"η = {pct(Wd['XPS'].eta)}. Taras na stopach {self.opis_stop} z trzonami {ozn(Bt, Bt)} "
          f"(spód {f(self.stopy_wyn[0]['spod'])}): D = {f(min(Ds))}…{f(max(Ds))} m "
          + ("≥" if min(Ds) >= H_Z - 1e-3 else "<") + f" h_z = {f(H_Z)} m (teren projektowany, zapas "
          f"{round((min(Ds) - H_Z) * 100)}–{round((max(Ds) - H_Z) * 100)} cm), docisk η = {pct(Wd['FS'].warunki[0][3])} "
          f"(q_Rd [ZAŁ]), stopy pomostu η = {pct(Wd['FP'].eta)}. Tarcze ścian z OSB/3: η = {pct(Wd['TS-y'].eta)} / "
          f"{pct(Wd['TS-x'].eta)}.")
        A("5. **Zastrzały i krokwie podwójne zadaszenia nie są elementami modelu** (tylko wizualizacja i niniejsze "
          "obliczenia [ZAŁ]) — trzeba je wprowadzić do modelu i rysunków. W projekcie konstrukcji zostaje też: węzły ram "
          "(przenikanie belek poprzecznych, §2), łańcuch kotwień na ssanie, stolce na nadprożach, kotwy tarcz i opinia "
          "geotechniczna z ZWG (ustalenia B i C).")
        A("")
        A("### 1.1 Zmiany w modelu od w. 0.3 — wpływ na konstrukcję")
        A("")
        A(f"- **v0.7 — dach domu {f(KAT, 0)}° z blachy** (v0.6: 30° i dachówka): pokrycie z deskowaniem {f(G_POKR, 3)} kN/m² zamiast "
          f"0,50 kN/m², ściany wyższe o dalsze 0,36 m, zadaszenie tarasu {f(KAT_T, 0)}° zamiast 3°. Lżejszy dach = większe "
          "znaczenie ssania wiatru; wyższy budynek = większe siły w tarczach ścian.")
        A(f"- **v0.6 i v0.7 — uwagi Inwestora z 19–20.12.2026.** Dach domu {f(KAT, 0)}° (v0.5: 16°), ściany wyższe o 1,16 m, dom dłuższy "
          f"o 1,00 m: okap +{f(float(_POL['N']['z_okap']))}, kalenica +{f(self.dach.z_top(1.0, self.y_kal))}, sufit płaski "
          f"+{f(z_suf)}. Rozpiętości płatwi {f(self.xC - self.xA)} m i {f(self.xD - self.xC)} m; słupki szczytów do "
          f"{f(max(q[1] for q in self.sciany['S0-02']['profil_gorny']) - Z_PLYTA)} m. Doszły: parcie i ssanie wiatru na połać, "
          "słupek szczytu na wiatr (SC-SZ), strop nad łazienką (ST2), nadproża wszystkich otworów w ścianach okapowych, "
          "okna połaciowe w polach między krokwiami (bez wymianów).")
        A(f"- **v0.6 — taras 4 m**, dach {self.dach_t.id} {f(KAT_T, 0)}° niżej niż okap domu: krokwie 8×16 co {f(ROZ_KR_T)} m "
          f"({f(G_TAR, 3)} kN/m² połaci) na belkach {self.bT1['id']} (spód +{f(self.bT1['spod'])}) i {self.bT7['id']} (spód "
          f"+{f(self.bT7['spod'])}), belki poprzeczne {'/'.join(b['id'] for b in self.bTp)}; słupy {self.tar_sl[0]['id']}…"
          f"{self.tar_sl[-1]['id']} 14×14 od +{f(self.tar_sl[0]['z_od'])} na podstawach RK 100×100×5; stopy {self.opis_stop} "
          f"(spód {f(self.stopy_wyn[0]['spod'])}); słupy tylne przy ścianie domu, więc stopy tylne wydłużone wzdłuż ściany; śnieg "
          "z zaspą i zsuwem z dachu domu; pomost na "
          f"legarach w {len(self.R_pomost)} rzędach. Obiekt bez połączeń z budynkiem — usztywnienie wyłącznie zastrzałami.")
        A(f"- v0.3 — ściana SZ1: płyta WF 160 od zewnątrz zamiast DWD 16, OSB/3 15 mm od wewnątrz jako tarcza, słupki "
          f"{ozn(*SL_STUD)} co ≤ {f(ROZ_SLUPKOW, 3)} m; ciężar z warstw modelu {f(G_SCIANA)} kN/m². Ściana C (SW1) też z OSB/3.")
        A(f"- v0.3 — dach DSP1: WF 80 nad krokwiami + membrana, kontrłaty 40×60; pokrycie od v0.7: blacha na rąbek na deskowaniu "
          f"{f(G_POKR, 3)} kN/m². Ciężar dachu: "
          f"{f(G_DACH, 3)} kN/m² połaci.")
        A(f"- v0.3 — posadowienie: płyta {self.plyta['id']} ŻB {f(self.plyta['h'] * 100, 0)} cm ocieplona (wierzch "
          f"{f(Z_PLYTA, 3)}, XPS 2×10, pospółka 30 cm, opaska XPS) zamiast płyty z żebrami — słupki i ściany stoją "
          "bezpośrednio na płycie (§4.3). ±0,00 = 81,80 m n.p.m. (v0.2: 81,55); teren projektowany −0,45.")
        A("- Stolce nad oknami i drzwiami stoją na nadprożach 14×20 (spód stolca = nadproże + 0,20). Bez zmian: więźba "
          "domu (krokwie 8×20, płatwie, słupki) i podpory jej belek.")
        A("")
        A("| # | Waga | Temat | Ustalenie | Zalecenie | Odn. |")
        A("|---|---|---|---|---|---|")
        for i, u in enumerate(sorted(self.ustalenia, key=lambda u: u.waga), 1):
            A(f"| {i} | **{u.waga}** | {u.temat} | {u.opis} | {u.zalecenie} | {u.ref} |")
        A("")
        # ---- §2 kontrole geometrii
        A("## 2. Spójność geometryczna modelu (kontrole automatyczne)")
        A("")
        A("| Grupa | Element | Kontrola | Wartość w modelu | Wymaganie | Stan | Uwagi |")
        A("|---|---|---|---|---|---|---|")
        for k in self.kontrole:
            if k.grupa == "Przemarzanie":
                continue
            st = {"BŁĄD": "**BŁĄD**", "UWAGA": "uwaga"}.get(k.status, k.status)
            A(f"| {k.grupa} | `{k.id}` | {k.opis} | {k.wartosc} | {k.wymaganie} | {st} | {k.uwagi} |")
        A("")
        A("Walidacja schematu modelu (`lamela.model`): " + self.m.raport_walidacji().strip())
        A("")
        # ---- §3 koncepcja
        A("## 3. Zgodność modelu z koncepcją (ustrój nośny)")
        A("")
        A("| # | Element | Koncepcja (skany) | Model | Stan |")
        A("|---|---|---|---|---|")
        for i, (el, k, m, st) in enumerate(self.koncepcja, 1):
            A(f"| K{i} | {el} | {k} | {m} | {'**BŁĄD**' if st == 'BŁĄD' else ('uwaga' if st == 'UWAGA' else st)} |")
        A("")
        A("Stan „zmiana” oznacza świadomą korektę koncepcji wynikającą z weryfikacji (§1.1, §5.4).")
        A("")
        # ---- §4 fundamenty
        A("## 4. Posadowienie — przemarzanie, stopy tarasu, docisk płyty do XPS")
        A("")
        A("### 4.1 Głębokość posadowienia")
        A("")
        A(f"Strefa przemarzania I (Lubrza, pow. świebodziński): h_z = {f(H_Z)} m (PN-81/B-03020). Teren projektowany "
          "(`dzialka.yaml`, `teren.w_widokach`), najniższy w promieniu 0,30 m od krawędzi stopy.")
        A("")
        A("| Element | Teren | Spód | D | Wymaganie | Stan | Uwagi |")
        A("|---|---|---|---|---|---|---|")
        for k in self.kontrole:
            if k.grupa != "Przemarzanie":
                continue
            st = {"BŁĄD": "**BŁĄD**"}.get(k.status, k.status)
            zt, D = self.fund_D[k.id]
            A(f"| `{k.id}` | {f(zt)} | {f(self.fund[k.id]['spod'])} | {f(D)} | {k.wymaganie} | {st} | {k.uwagi} |")
        A("")
        A("### 4.2 Stopy tarasu — docisk i odrywanie")
        A("")
        A(f"Docisk: σ_d = V_d / A′ ≤ q_Rd = {f(Q_RD_STOPY, 0)} kPa [ZAŁ — brak badań; do potwierdzenia opinią]; V_d — "
          f"zadaszenie (łańcuch §5: krokwie → {self.bT1['id']}/{self.bT7['id']} → słupy), pomost (g + q = {f(Q_POMOST, 1)} "
          f"kN/m²), podstawa, trzon, stopa i grunt nad odsadzkami ({f(GAM_GRUNT, 0)} kN/m³), wiatr ψ₀ = {f(PSI0_W, 1)}. "
          f"Odrywanie: zadaszenie jest wiatą wolnostojącą (PN-EN 1991-1-4 §7.3, dach jednospadowy α = {f(KAT_T, 0)}°) — "
          f"c_f = +{f(CF_MAX, 1)} / {f(CF_MIN, 1)} przy φ = {f(PHI_WIATA, 0)} (ściana domu za zadaszeniem blokuje przepływ "
          f"pod dachem), wypadkowa w d/4 od krawędzi nawietrznej; krokwie — strefy krawędziowe c_p,net B/C; "
          f"q_p = {f(QP_T, 3)} kN/m². T_d = 1,5·W↑ − 0,9·G (połączenie słup ↔ podstawa i kotwy w trzonie), stopa: "
          "0,9·G − 1,5·W↑ (bez i z wyporem wody przy ZWG w poziomie terenu [ZAŁ]); A_min — najmniejszy rzut stopy "
          "(ta sama głębokość i grubość), przy którym 0,9·G ≥ 1,5·W↑. Docisk z mimośrodem od sił poziomych ram (bez odporu "
          "gruntu na trzonie).")
        A("")
        A("| Słup | Stopa | D [m] | G_k [kN] | S_k; Q_k [kN] | V_d [kN] | σ_d [kPa] | η | W↑_k [kN] | T_d słup [kN] | "
          "T_d kotwy [kN] | 0,9G − 1,5W↑ [kN] | z wyporem [kN] | A stopy / A_min (z wyporem) [m²] |")
        A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")

        def td(v):
            return f(v, 1) if v > 0 else "— (docisk)"
        for b in self.stopy_wyn:
            nf = f(b['N_fund'], 1) if b['N_fund'] >= 0 else f"**{f(b['N_fund'], 1)}**"
            nfw = f(b['N_fund_w'], 1) if b['N_fund_w'] >= 0 else f"**{f(b['N_fund_w'], 1)}**"
            A(f"| {b['slup']} | {b['stopa']} | {f(b['D'])} | {f(b['G'], 1)} | {f(b['S'], 1)}; {f(b['Q'], 1)} | {f(b['Vd'], 1)} | "
              f"{f(b['sigma'], 0)} | {pct(b['eta'])} | {f(b['W'], 2)} | {td(b['T_slup'])} | {td(b['T_kotwy'])} | {nf} | {nfw} | "
              f"{f(b['A'])} / {f(b['Amin']) if b['Amin'] else '> 4,00'} ({f(b['Amin_w']) if b['Amin_w'] else '> 6,00'}) |")
        A("")
        A("| Stopa pod legarem | D [m] | G_k [kN] | Q_k [kN] | V_d [kN] | σ_d [kPa] | η |")
        A("|---|---|---|---|---|---|---|")
        for b in self.stopy_fp:
            A(f"| {b['stopa']} | {f(b['D'])} | {f(b['G'], 1)} | {f(b['Q'], 1)} | {f(b['Vd'], 1)} | {f(b['sigma'], 0)} | {pct(b['eta'])} |")
        A("")
        A("Słupy tarasu kotwić do podstaw na rozciąganie (łańcuch K-B5: krokwie ↔ belki ↔ słupy ↔ podstawy ↔ trzony); "
          "podstawy — blacha z kotwami wklejanymi w trzonie (poz. ST-1, KT-1). Taras nie ma połączeń z budynkiem — siły "
          "poziome przenoszą wyłącznie zastrzały (poz. ZS-1, ZS-2) i zginanie słupów. Przekładka z papy pod legarem nie "
          "przenosi sił poziomych — kątowniki do trzonów FP.")
        A("")
        A("### 4.3 Płyta ocieplona — docisk do XPS 300")
        A("")
        A(f"Rozkład 45° przez płytę {f(self.plyta['h'] * 100, 0)} cm (szerokość b + 2h; przy krawędzi płyty ograniczona do "
          f"odległości od krawędzi) [UPR — płyta sprężysta na podłożu rozkłada szerzej]; + ciężar płyty i podłogi oraz "
          f"q = {f(Q_PODLOGA, 1)} kN/m². f_cd = {f(F_CD_XPS, 0)} kPa [ZAŁ: XPS 300 — wytrzymałość długotrwała przy pełzaniu "
          "≤ 2 % w 50 lat, wg DWU producenta].")
        A("")
        A("| Miejsce | Opis | Pole [m²] | σ_k [kPa] | σ_d [kPa] | η |")
        A("|---|---|---|---|---|---|")
        for r in self.xps_wyn:
            A(f"| `{r['el']}` | {r['opis']} | {f(r['A'], 3)} | {f(r['sk'], 0)} | {f(r['sd'], 0)} | "
              f"{'**' + pct(r['eta']) + '**' if r['eta'] > 1 else pct(r['eta'])} |")
        A("")
        # ---- §5 statyka
        A("## 5. Orientacyjne sprawdzenie nośności ustroju (model w. " + meta["wersja"] + ")")
        A("")
        A("### 5.1 Obciążenia")
        A("")
        A("| Pozycja | Wartość |")
        A("|---|---|")
        A(f"| Śnieg: strefa 1, A ≈ {f(A_NPM, 0)} m n.p.m. | s_k = {f(S_K)} kN/m²; μ₁ = {f(MU1, 1)} → s = {f(MU1 * S_K, 3)} kN/m²; "
          f"zadaszenie tarasu {f(KAT_T, 0)}°: μ₁ = {f(MU1, 1)}, przy ścianie domu μ₂ = μ_s + μ_w = {f(MU_S)} + {f(MU_W)} = "
          f"{f(MU2_T, 2)} → {f(MU2_T * S_K, 3)} kN/m², zanik na l_s = {f(L_S, 1)} m (dach niższy, 5.3.6) (PN-EN 1991-1-3 + NA) |")
        A(f"| Wiatr: strefa 1, v_b,0 = {f(V_B0, 0)} m/s, kat. terenu II [ZAŁ] | q_b = {f(QB, 4)}, q_p({f(Z_E)} m) = {f(QP, 3)} kN/m² (dom), "
          f"q_p({f(Z_E_T)} m) = {f(QP_T, 3)} kN/m² (zadaszenie tarasu) |")
        A(f"| Wiatr na połać {f(KAT, 0)}° (tabl. 7.4a) | parcie c_pe − c_pi = {f(CP_D_DACH, 1)}, ssanie {f(CP_U_DACH, 1)} |")
        for n, v in WARSTWY_DACH:
            A(f"| Dach główny: {n} | {f(v, 3)} kN/m² |")
        A(f"| **Dach główny razem** | **{f(G_DACH, 3)} kN/m² połaci = {f(self.gH, 3)} kN/m² rzutu** |")
        for n, v in WARSTWY_TAR:
            A(f"| Zadaszenie tarasu: {n} | {f(v, 3)} kN/m² |")
        A(f"| **Zadaszenie tarasu razem** | **{f(G_TAR, 3)} kN/m² połaci = {f(self.gT, 3)} kN/m² rzutu** |")
        A(f"| Wiatr na zadaszenie — wiata jednospadowa {f(KAT_T, 0)}°, φ = {f(PHI_WIATA, 0)} (PN-EN 1991-1-4 tabl. 7.6) | "
          f"c_f = +{f(CF_MAX, 1)} / {f(CF_MIN, 1)}; c_p,net A {f(CPN['A'][0], 1)} / {f(CPN['A'][1], 1)}, "
          f"B {f(CPN['B'][0], 1)} / {f(CPN['B'][1], 1)}, C {f(CPN['C'][0], 1)} / {f(CPN['C'][1], 1)}; tarcie c_fr = "
          f"{f(C_FR_X, 2)} / {f(C_FR_Y, 2)} |")
        A(f"| Sufit płaski między płatwiami (boazeria, ruszt, kleszcze) [ZAŁ] | {f(G_SUF)} kN/m² |")
        for n, v in self.wiersze_obc:
            A(f"| {n} | {v} |")
        A("")
        A("Kombinacje PN-EN 1990 + NA: 6.10a (1,35G + 1,5·0,5S), 6.10b (0,85·1,35G + 1,5S); na zadaszeniu tarasu także z "
          "wiatrem (ψ₀,W = 0,6): 6.10b z wiodącym śniegiem lub wiatrem oraz ssanie 1,0G + 1,5W↑ (UPL: 0,9G − 1,5W↑); "
          "k_mod = 0,6 (G) / 0,8 (G+S, śnieg zachowawczo średniotrwały) / 0,9 (z wiatrem) [ZAŁ], γ_M = 1,3 (C24) / 1,25 (GL); "
          "k_def = 0,8 (kl. użytk. 2), ψ₂,S = 0. "
          "Ugięcia graniczne w_net,fin: krokwie i płatwie l/200, nadproża i belki pod szczytem l/300, wsporniki l/150 [ZAŁ wg NA]. "
          "Analiza: belki ciągłe MES; krokwie w układzie połaci (q⊥ = q·cos²α); reakcje przekazywane łańcuchem "
          "krokwie → płatwie → słupki → fundamenty.")
        A("")
        A("### 5.2 Ustrój przyjęty do sprawdzenia (z modelu)")
        A("")
        bS, bK, bN = self.bS, self.bK, self.bN

        def pods(bm):
            return ", ".join(i for _p, _t, i in self.podpory(bm))
        A(f"- Dach główny: krokwie {ozn(SL_KR[0], self.h_kr)} C24 co {f(ROZ_KR)} m na murłatach (ściany S0-01, S0-03), "
          f"płatwiach pośrednich {bS['id']}/{bN['id']} {ozn(bS['b'], bS['h'])} {self.sek(bS)[2]} (y = {f(self.y_pS)} i "
          f"{f(self.y_pN)}) i płatwi kalenicowej {bK['id']} {ozn(bK['b'], bK['h'])} {self.sek(bK)[2]} (y = {f(self.y_kal)}). "
          f"Podpory płatwi według modelu: {bS['id']} na {pods(bS)}, {bK['id']} na {pods(bK)}, {bN['id']} na {pods(bN)}. "
          "Słupki stoją w szczytach A i D oraz w ścianie C.")
        A(f"- Zadaszenie tarasu {self.dach_t.id}: krokwie {ozn(B_KR_T, H_KR_T)} C24 co {f(ROZ_KR_T)} m (poz. KR-T) na belce "
          f"przedniej {self.bT1['id']} ({ozn(self.bT1['b'], self.bT1['h'])}, oś słupów y = {f(self.y_f)}) i tylnej "
          f"{self.bT7['id']} ({ozn(self.bT7['b'], self.bT7['h'])}, y = {f(self.y_t)}); obie ciągłe na "
          f"{len(self.sl_f)} słupach ze wspornikami na boki. Słupy {self.tar_sl[0]['id']}…{self.tar_sl[-1]['id']} 14×14 na "
          f"podstawach stalowych (poz. ST-1, KT-1) i stopach FS (§4.2). Usztywnienie: zastrzały w płaszczyznach "
          f"{self.bT1['id']} i {self.bT7['id']} (poz. ZS-1) i ramy poprzeczne w osiach skrajnych z belkami "
          f"{'/'.join(b['id'] for b in self.bTp)} (poz. ZS-2) — przyjęte [ZAŁ], w modelu ich brak. Pomost — poz. PM-1…PM-3.")
        A(f"- Ściany: słupki {ozn(*SL_STUD)} co {f(ROZ_SLUPKOW, 3)} m na podwalinie na płycie (poz. SC-OK), tarcze z OSB/3 "
          "(poz. TS-y, TS-x); posadowienie — poz. XPS, FS, FP (§4).")
        A("- Elementy z dopiskiem [ZAŁ] nie są zwymiarowane w koncepcji. Przyjęte wartości to minimum, przy którym układ "
          "się zamyka.")
        A("")
        A("### 5.3 Zestawienie wyników")
        A("")
        A("| Poz. | Element | Przekrój | Klasa | η_max | Stan |")
        A("|---|---|---|---|---|---|")
        for w in self.wyniki:
            st = "**niespełnione**" if w.eta > 1.0 else ("blisko granicy" if w.eta > 0.9 else "spełnione")
            A(f"| `{w.id}` | {w.tytul} | {w.przekroj} | {w.klasa} | {pct(w.eta)} | {st} |")
        A("")
        A("### 5.4 Płatwie pośrednie — warianty i decyzja")
        A("")
        A("Przekrój 12×20 C24 z koncepcji nie przenosi przęsła A–C. Słupek w osi B rozwiązywałby problem, ale stałby w "
          "pokoju dziennym (płatew S) i w holu przy łazience (płatew N). Przyjęto więc płatew z drewna klejonego bez "
          f"słupka; sufit płaski +{f(self.raw['stropy'][0]['wierzch'] - self.raw['stropy'][0]['grubosc'])} leży na jej "
          "dolnej krawędzi.")
        A("")
        A("| Płatew | Wariant | Klasa | Przekrój | η_max | Miarodajne |")
        A("|---|---|---|---|---|---|")
        for pid, lst in self.warianty.items():
            for opis, kl, s, e, mi in lst:
                A(f"| {pid} | {opis} | {kl} | {s} | {pct(e)} | {mi.split(' ≤')[0]} |")
        A("")
        A("### 5.5 Szczegóły pozycji")
        A("")
        for w in self.wyniki:
            A(f"**`{w.id}` — {w.tytul}** · {w.przekroj}, {w.klasa} · {w.schemat}")
            A("")
            A("| Warunek | Efekt | Nośność / limit | η | Podstawa |")
            A("|---|---|---|---|---|")
            for opis, E, R, eta, pod in w.warunki:
                A(f"| {opis} | {E} | {R} | {'**' + pct(eta) + '**' if eta > 1 else pct(eta)} | {pod} |")
            if w.reakcje:
                A("")
                A(f"Reakcje / siły przekazywane (charakterystyczne G; {'Q' if w.id.startswith('PM') else 'S'}) [kN]: " +
                  "; ".join(f"{k}: {f(v[0], 2)}; {f(v[1], 2)}" for k, v in w.reakcje.items()))
            for u in w.uwagi:
                A("")
                A(f"*{u}*")
            A("")
        A("### 5.6 Usztywnienie budynku (tarcze ścian z OSB/3)")
        A("")
        g = self.gwozdz
        A(f"PN-EN 1995-1-1 9.2.4.2, metoda A: OSB/3 {f(g['t1'], 0)} mm od wewnątrz, gwoździe gładkie {f(GW_D, 1)}×{f(GW_L, 0)} "
          f"co {f(GW_S * 1000, 0)} mm na obwodzie arkusza [ZAŁ]. Łącznik (8.6): f_h,1 = {f(g['fh1'], 1)} MPa (OSB, 8.22), "
          f"f_h,2 = {f(g['fh2'], 1)} MPa (C24), F_v,Rk = {f(g['FvRk'], 3)} kN (tryb ({g['tryb']}), bez efektu liny), "
          f"k_mod = {f(g['kmod'], 2)}, γ_M = 1,3 → F_f,Rd = {f(g['FfRd'], 3)} kN; ×1,2 (9.2.4.2(5)) / s → "
          f"{f(g['qv'], 2)} kN/m. Pasma ścian między otworami: b_i ≥ h/4, c_i = min(1; b_i/b_0), b_0 = h/2; pasma z otworami "
          "pominięte.")
        A("")
        A("| Kierunek wiatru | A [m²] | F_v,Ed [kN] | Σ b_i·c_i [m] | F_v,Ed/Σ [kN/m] | F_v,Rd [kN] | η | Kotwa narożna T_d [kN] |")
        A("|---|---|---|---|---|---|---|---|")
        for opis, Aw, Fd, Le, q, FvRd, Td in self.tarcze:
            A(f"| {opis} | {f(Aw, 1)} | {f(Fd, 1)} | {f(Le, 2)} | {f(q, 2)} | {f(FvRd, 1)} | {pct(Fd / FvRd)} | {f(Td, 1)} |")
        A("")
        A("c_pe,D − c_pe,E = 1,1 [UPR]; siła z wysokości ściany i połowy wysokości dachu przypisana w całości tarczom "
          "(zachowawczo). Tarcza dachu: WF 80 na kontrłatach nie tworzy tarczy, deskowania pod blachą nie liczono — wiatrownice / stężenia połaci w PT.")
        A("")
        A("### 5.7 Punkty podparcia na ścianach (stolce, końce płatwi)")
        A("")
        A("| Ściana | Element podpierany | x; y [m] | G_k [kN] | S_k [kN] | Pod spodem |")
        A("|---|---|---|---|---|---|")
        for sid, opis, s, G, S, o in self.punkty_scian:
            a, c = (np.asarray(p, float) for p in self.sciany[sid]["os"])
            xy = a + s * (c - a) / np.linalg.norm(c - a)
            pod = (f"**otwór {o['id']}** ({o['typ'].replace('_', ' ')}, {f(o['szer'])} m) → nadproże" if o
                   else "słupek ściany (pełny odcinek)")
            A(f"| {sid} | {opis} | {f(xy[0])}; {f(xy[1])} | {f(G, 1)} | {f(S, 1)} | {pod} |")
        A("")
        # ---- §6 silnik ogólny
        A("## 6. Ogólny silnik obliczeń `lamela.obliczenia.konstrukcja` — nie stosować")
        A("")
        A("Silnik obliczeń repozytorium zakłada budynek murowano-żelbetowy. Jego wyniki **nie dotyczą tego budynku**, bo:")
        A("")
        A("- liczy nadproża jako żelbetowe, a ściany jako murowe (PN-EN 1996);")
        A("- nie prowadzi obciążeń dachu spadzistego przez krokwie i płatwie do słupków;")
        A("- przyjmuje strefę śniegową 2 i D_min = 1,0 m z innego projektu (dla Lubrzy: strefa I, h_z = 0,8 m — §4).")
        A("")
        A("W pierwszej wersji modelu trafny był tylko jego wniosek o zbyt płytkich blokach fundamentowych słupów od "
          "południa. Skorygowano je w wersji 0.2, w wersji 0.3 zastąpiono stopami z trzonami i podstawami stalowymi, a w "
          "wersjach 0.4–0.6 — stopami słupów tarasu zadaszonego (§4.2).")
        A("")
        A("## 7. Dalsze kroki")
        A("")
        A("1. Model: dodać zastrzały tarasu (płaszczyzny B1 i B7, ramy poprzeczne) i krokwie podwójne nad B2/B3 — dziś "
          "są tylko w wizualizacji; poz. ZS-1 i ZS-2 liczone dla przekrojów przyjętych. Rozwiązać węzły przenikania belek "
          "(§2, „Kolizje”).")
        A("2. Projekt konstrukcji z obliczeniami połączeń:")
        A("   - węzły ram tarasu: B2/B3 ↔ słupy (kleszcze lub wrąb), B1/B7 ↔ słupy, zastrzały (wręby, śruby);")
        A("   - stolce na nadprożach;")
        A("   - łańcuch kotwień na ssanie: krokwie ↔ B1/B7 ↔ słupy ↔ podstawy ↔ trzony ↔ stopy (§4.2);")
        A("   - kotwy podwalin i kotwy narożne tarcz (§5.6), wsporniki legara przedniego na podstawach;")
        A("   - kleszcze, stężenia połaci domu, rynna między dachem domu a zadaszeniem tarasu.")
        A("3. Płyta ocieplona: płyta sprężysta na XPS (docisk pod słupkami, przebicie, zbrojenie pasm pod ścianami), "
          "opaska przeciwmrozowa wg PN-EN ISO 13793 (§4.1, §4.3).")
        A("4. Opinia geotechniczna z ZWG, a po niej sprawdzenie stóp (docisk, wypór) i podłoża płyty na rzeczywistym gruncie.")
        A("5. Ścianki S0-07 i S0-08 pod płatwią: szczelina ugięciowa i mocowanie przesuwne.")
        A("6. Po każdej zmianie modelu ponownie wygenerować rysunki, IFC i tę weryfikację (README → „Odtworzenie”).")
        A("")
        return "\n".join(L)

    def json(self):
        return dict(
            data=datetime.date.today().isoformat(),
            ustalenia=[u.__dict__ for u in self.ustalenia],
            kontrole=[k.__dict__ for k in self.kontrole],
            wyniki=[dict(id=w.id, nazwa=w.tytul, przekroj=w.przekroj, klasa=w.klasa, eta=round(w.eta, 3),
                         warunki=[dict(opis=c[0], efekt=c[1], nosnosc=c[2], eta=round(c[3], 3), podstawa=c[4]) for c in w.warunki])
                    for w in self.wyniki],
            warianty={k: [dict(opis=o, klasa=kl, przekroj=s, eta=round(e, 3)) for o, kl, s, e, _ in v] for k, v in self.warianty.items()},
            stopy=self.stopy_wyn, stopy_pomostu=self.stopy_fp, xps=self.xps_wyn,
            tarcze=[dict(opis=t[0], A=t[1], F_Ed=t[2], suma_bc=t[3], F_Rd=t[5], T_kotwy=t[6]) for t in self.tarcze],
            zastrzaly=self.zastrz)


CSS = """
body { font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 9.2pt; line-height: 1.35; color: #1d1d1d; margin: 0; }
h1 { font-size: 16pt; margin: 0 0 6pt; } h2 { font-size: 12.5pt; margin: 16pt 0 6pt; border-bottom: 1px solid #999; }
h3 { font-size: 10.5pt; margin: 12pt 0 4pt; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0 8pt; page-break-inside: auto; table-layout: auto; }
col { width: auto !important; } td:first-child, th:first-child { white-space: nowrap; }
th, td { border: 1px solid #bbb; padding: 2.5pt 4pt; vertical-align: top; text-align: left; }
th { background: #eee; } tr { page-break-inside: avoid; }
blockquote { margin: 6pt 0; padding: 4pt 8pt; background: #f6f3e8; border-left: 3px solid #c9a24a; }
code { font-size: 8.6pt; } strong { color: #000; }
@page { size: A4; margin: 14mm 12mm 14mm 12mm; }
"""


def pdf(md: Path, out_pdf: Path):
    html = md.with_suffix(".html")
    css = md.parent / "_styl.css"
    css.write_text(CSS)
    subprocess.run(["pandoc", str(md), "-f", "markdown", "-t", "html5", "-s", "--metadata",
                    f"title={md.stem}", "-c", css.name, "-o", str(html)], check=True, cwd=md.parent)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception:  # noqa: BLE001 — Playwright w innej wersji niż zainstalowana przeglądarka
            b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        pg = b.new_page()
        pg.goto(html.resolve().as_uri())
        pg.add_style_tag(content="header#title-block-header{display:none}")
        pg.pdf(path=str(out_pdf), format="A4", print_background=True,
               margin=dict(top="14mm", bottom="14mm", left="12mm", right="12mm"),
               display_header_footer=True, header_template="<span></span>",
               footer_template="<div style='font-size:7pt;width:100%;text-align:center;color:#666'>"
                               "Weryfikacja spójności konstrukcyjnej — Dom w Krzemowej Dolinie · "
                               "<span class='pageNumber'></span>/<span class='totalPages'></span></div>")
        b.close()
    html.unlink()
    css.unlink()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--pdf", action="store_true")
    a = ap.parse_args(argv)
    v = Weryfikacja()
    v.kontrole_geometrii()
    v.kontrole_fundamentow()
    v.statyka()
    v.zgodnosc()
    v.podsumuj()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    md = out / f"{NAZWA}.md"
    md.write_text(v.raport())
    (out / f"{NAZWA}.json").write_text(json.dumps(v.json(), ensure_ascii=False, indent=1, default=float))
    if a.pdf:
        pdf(md, out / f"{NAZWA}.pdf")
    n_bl = sum(1 for k in v.kontrole if k.status == "BŁĄD")
    print(f"{md}: ustalenia A/B/C = " + "/".join(str(sum(1 for u in v.ustalenia if u.waga == w)) for w in "ABC")
          + f"; kontrole: {n_bl} błędów; pozycje statyczne: {len(v.wyniki)} (niespełnione: "
          + ", ".join(f"{w.id} {pct(w.eta)}" for w in v.wyniki if w.eta > 1) + ")")
    return 0


if __name__ == "__main__":
    sys.exit(main())
