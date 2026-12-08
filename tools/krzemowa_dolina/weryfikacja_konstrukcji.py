#!/usr/bin/env python3
"""Weryfikacja spójności konstrukcyjnej — Dom w Krzemowej Dolinie (konstrukcja szkieletowa drewniana).

Trzy poziomy kontroli, jeden raport (``projekt/krzemowa_dolina/konstrukcja/``):

1. **Spójność geometryczna modelu** (automatycznie z ``budynek.yaml`` + ``dzialka.yaml``): oparcia słupów (płyta
   fundamentowa ocieplona, nadproża, belki, podstawy stalowe na trzonach stóp), belek na słupach i ścianach, korony
   ścian pod krokwiami, ściany nośne na płycie (w obrysie, odległość od krawędzi), zasięg murłat pod okapem werandy,
   głębokość posadowienia stóp werandy (przemarzanie — teren projektowany), drewno nad terenem.
2. **Zgodność modelu z koncepcją** (skany 11.11.2026: rzut, fundamenty, więźba, przekrój) — ustrój nośny dachu,
   przekroje, rzędne, podparcia; zmiany wersji 0.3 (audyt przed zgłoszeniem) oznaczone „zmiana”.
3. **Orientacyjne sprawdzenie nośności** ustroju zapisanego w modelu (dach płatwiowo-kleszczowy z koncepcji: krokwie
   8×20 co 0,89, płatwie i słupki odczytane z `belki`/`slupy` wraz z jawnymi podporami; weranda: murłaty, płatwie
   i stolce na słupach 14×14 na podstawach stalowych, zastrzały, pomost) wg
   PN-EN 1990, PN-EN 1991-1-1/-1-3/-1-4 (+NA), PN-EN 1995-1-1 (+NA), PN-EN 1993-1-1, PN-EN 1997-1 — belki ciągłe MES
   (Euler-Bernoulli), łańcuch reakcji krokwie → płatwie → słupki → płyta / stopy; docisk płyty do XPS, nośność
   i odrywanie stóp werandy, tarcze ścian z OSB/3 (PN-EN 1995-1-1 9.2.4.2, metoda A).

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
from shapely.geometry import Point, Polygon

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
_POL = {p["id"]: p for p in _RAW["dachy_spadziste"][0]["polacie"]}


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
QP = 2.3 * (max(3.6, 2.0) / 10) ** 0.24 * QB   # kat. terenu II [ZAŁ — zachowawczo; polana w lesie: III], z = 3,6 m

KAT = float(_POL["N"]["kat"])              # połacie główne (model)
KAT_W = float(_POL["WER-W"]["kat"])        # połacie werandy (model — kalenice równe)
MU1 = 0.8
MU2 = min(0.8 + 0.8 * ((KAT + KAT_W) / 2) / 30, 1.6)   # kosz (5.3.4)

# --- ciężary warstw [kN/m² połaci] (v0.3: dachówka płaska zakładkowa, WF 80 nadkrokwiowo; krokwie 8×20) ---
G_DACHOWKA = _g_warstwy("DACHOWKA", _d("DSP1", "DACHOWKA"))
LATY = 0.03 * 0.05 * 4.2 / 0.33            # łaty 30×50 co ok. 0,33 (dachówka płaska zakładkowa) [ZAŁ]
WARSTWY_DACH = [(f"Dachówka ceramiczna płaska zakładkowa (model: {f(_MAT['DACHOWKA']['ciezar'], 1)} kN/m³ × "
                 f"{f(_d('DSP1', 'DACHOWKA') * 100, 0)} cm)", G_DACHOWKA),
                ("Łaty 30×50 co ok. 0,33 + kontrłaty 40×60 co 0,89", LATY + 0.04 * 0.06 * 4.2 / 0.89),
                ("Membrana wysokoparoprzepuszczalna", 0.005),
                (f"Płyta drzewnowłóknista WF {f(_d('DSP1', 'WF80') * 1000, 0)} mm nadkrokwiowa (model: ρ = "
                 f"{f(_MAT['WF80']['rho'], 0)} kg/m³)", _g_warstwy("WF80", _d("DSP1", "WF80"))),
                ("Krokwie 8×20 C24 co 0,89 m", 0.08 * 0.20 * 4.2 / 0.89),
                ("Wełna mineralna 20 cm między krokwiami (ρ ≈ 35 kg/m³)", 0.20 * 0.35),
                ("Folia paroizolacyjna", 0.005),
                ("Ruszt 25×50 co 0,40", 0.025 * 0.05 * 4.2 / 0.40),
                ("Boazeria 15 mm", 0.015 * 4.5)]
WARSTWY_WER = [("Dachówka ceramiczna płaska zakładkowa", G_DACHOWKA),
               ("Łaty 30×50 + kontrłaty 40×60 co 0,95", LATY + 0.04 * 0.06 * 4.2 / 0.95),
               ("Membrana", 0.005),
               (f"Kontrłata podwyższająca {f(_d('DSP2', 'WYROWNANIE') * 1000, 0)} mm (szer. 60 mm [ZAŁ]) co 0,95",
                _d("DSP2", "WYROWNANIE") * 0.06 * 4.2 / 0.95),
               ("Deskowanie pełne 25 mm (widoczne od spodu)", 0.025 * 5.0),
               ("Krokwie 8×20 C24 co 0,95 m (odkryte)", 0.08 * 0.20 * 4.2 / 0.95)]
G_DACH = sum(v for _, v in WARSTWY_DACH)          # na m² połaci
G_WER = sum(v for _, v in WARSTWY_WER)
G_SUF = 0.12                                       # sufit płaski między płatwiami (boazeria + ruszt + kleszcze) [ZAŁ]
G_SCIANA = sum(_g_warstwy(w["mat"], w["d"]) for w in _PRZ["SZ1"]["warstwy"])   # SZ1 v0.3 z modelu [kN/m²]
G_SW1 = sum(_g_warstwy(w["mat"], w["d"]) for w in _PRZ["SW1"]["warstwy"])      # ściana C [kN/m²]

# --- materiały drewniane (PN-EN 338, PN-EN 14080) ---
DREWNO = {"C24": dict(fm=24.0, fv=4.0, fc0=21.0, fc90=2.5, E=11000.0, E05=7400.0, rho=4.2, gM=1.3, bc=0.2, kc90=1.5),
          "GL24h": dict(fm=24.0, fv=3.5, fc0=24.0, fc90=2.5, E=11500.0, E05=9600.0, rho=4.2, gM=1.25, bc=0.1, kc90=1.75),
          "GL28h": dict(fm=28.0, fv=3.5, fc0=28.0, fc90=2.5, E=12600.0, E05=10500.0, rho=4.6, gM=1.25, bc=0.1, kc90=1.75)}
KMOD_G, KMOD_S, KMOD_W = 0.6, 0.8, 0.9   # stałe / średniotrwałe (śnieg zachowawczo, użytkowe) / krótkotrwałe (wiatr) [ZAŁ]
KDEF = 0.8                    # kl. użytkowania 2 (dach wentylowany, weranda) — zachowawczo dla wszystkich elementów dachu
KCR = 0.67
GAM_G, GAM_Q, XI, PSI0_S = 1.35, 1.5, 0.85, 0.5
PSI0_Q, PSI2_Q = 0.7, 0.3     # obciążenie użytkowe kat. A (pomost, podłoga)

# --- ustrój dachu wg koncepcji (więźba + przekrój): ---
ROZ_KR, ROZ_KR_W = 0.89, 0.95             # rozstaw krokwi: dach główny 81+8, weranda 87+8 [cm]
D_PLATWI = 1.19                           # płatwie pośrednie ±1,19 m od kalenicy (osie 4 i 6: 191 / 119 / 119 / 191)
SL_KR = (0.08, 0.20)                      # krokwie 8×20 (koncepcja; wysokość w modelu — warstwy KROKWIE / KROKWIE_ODK)
SL_PL = (0.12, 0.20)                      # płatwie 12×20 C24 (koncepcja) — przekroje w modelu: belki[]
SL_KOSZ = (0.16, 0.20)                    # krokiew koszowa 2×(8×20) [ZAŁ — brak w koncepcji]
SL_SLUP = (0.14, 0.14)                    # słupki pod płatwiami, słupy werandy
SL_NADPR = (0.14, 0.20)                   # nadproża w ścianach szkieletowych [ZAŁ]
SL_STUD = (0.06, 0.14)                    # słupki ścian 6×14 (warstwa SZKIELET14 v0.3)
ROZ_SLUPKOW = 0.625                       # rozstaw słupków ścian ≤ 0,625 m (opis materiału SZKIELET14)
T_SZK = _d("SZ1", "SZKIELET14")           # grubość szkieletu (oś ściany = oś szkieletu)

# --- weranda v0.3: zastrzały (wizualizacja: 10×10, ramię 0,50) i pomost (opis tarasu T1) ---
SL_ZASTRZ = (0.10, 0.10)                  # zastrzały 10×10 C24 [ZAŁ — tylko w wizualizacji, brak w modelu]
ZASTRZ_AV, ZASTRZ_AH = 0.53, 0.60         # ramię pionowe (od spodu B1) i poziome (od osi słupa) zastrzału [m]
SL_KONTRLEGAR = (0.05, 0.10)              # kontrlegary 5×10 na sztorc co 0,48 m
ROZ_KONTRLEGAR = 0.48
SL_LEGAR = (0.10, 0.12)                   # legary 2×5×12
G_POMOST = 0.025 * 6.0 + 0.05 * 0.10 * 5.5 / 0.48     # deski modrzewiowe 25 mm + kontrlegary [kN/m²]
Q_POMOST = 2.0                            # obciążenie użytkowe pomostu [kN/m²] [ZAŁ — kat. A]
RK = dict(a=0.100, t=0.005, fy=235.0)     # podstawa słupa werandy: rura 100×100×5 S235 (model: STAL_OCYNK)

# --- posadowienie v0.3 ---
Q_RD_STOPY = 150.0                        # obliczeniowy opór podłoża pod stopami werandy [kPa] [ZAŁ — brak badań]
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


def comb_uls(G, S):
    """Obwiednia ULS: max(1,35G/k_mod,G ; 6.10a/6.10b z k_mod,S) — zwraca (wartość obliczeniowa, k_mod) miarodajne
    jako krotkę (E_d, k_mod) maksymalizującą E_d/k_mod."""
    cands = [(GAM_G * G, KMOD_G),
             (GAM_G * G + GAM_Q * PSI0_S * S, KMOD_S),
             (XI * GAM_G * G + GAM_Q * S, KMOD_S)]
    return max(cands, key=lambda c: np.max(np.abs(c[0])) / c[1])


def sprawdz_zginany(wyn: Wynik, rG, rS, b, h, klasa, L_ugiecia, lim_ug, x_wsp=None, cos_a=1.0, wsp_lim=150, psi2=0.0):
    """Zginanie (6.11), ścinanie (6.13), ugięcie końcowe (7.2) dla przekroju prostokątnego (S — śnieg, ψ₂ = 0,
    albo obciążenie użytkowe z `psi2`)."""
    m = DREWNO[klasa]
    W, A = b * h * h / 6, b * h
    MEd, km = comb_uls(rG["M"], rS["M"])
    VEd, kv = comb_uls(rG["V"], rS["V"])
    M = np.max(np.abs(MEd))
    V = np.max(np.abs(VEd)) * cos_a
    fmd = km * m["fm"] / m["gM"]
    fvd = kv * m["fv"] / m["gM"]
    wyn.warunek("Zginanie σ_m,d ≤ f_m,d", M / W / 1000, fmd, "MPa", "PN-EN 1995-1-1 (6.11)")
    wyn.warunek("Ścinanie τ_d ≤ f_v,d", 1.5 * V / (KCR * A) / 1000, fvd, "MPa", "(6.13), k_cr = 0,67")
    # ugięcie końcowe: w_fin = w_G(1 + k_def) + w_S(1 + ψ₂·k_def) (ψ₂ = 0 dla śniegu, A < 1000 m)
    wG, wS = rG["w"], rS["w"]
    wfin = (wG * (1 + KDEF) + wS * (1 + psi2 * KDEF)) / (cos_a ** 2)
    x = rG["x"]
    if x_wsp is not None:      # wspornik: ugięcie końca względem podpory, limit l_w/150
        xs, xe = x_wsp
        i = int(np.argmin(abs(x - xe)))
        wf = max(float(wfin[i]), 0.0)          # tylko ugięcie w dół (uniesienie końca od obrotu nad podporą pomijamy)
        wyn.warunek(f"Ugięcie wspornika w_fin ≤ l/{wsp_lim}", wf * 1000, abs(xe - xs) / cos_a / wsp_lim * 1000, "mm",
                    "(7.2), NA [ZAŁ]", nd=1)
    if L_ugiecia:
        mask = np.ones_like(x, bool)
        if x_wsp is not None:
            lo, hi = sorted(x_wsp)
            mask = ~((x > lo) & (x <= hi)) if x_wsp[1] > x_wsp[0] else ~((x >= lo) & (x < hi))
        wf = np.max(np.abs(wfin[mask]))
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
        self.dach = dachy_spadziste(self.m)[0]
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
        pol = {p["id"]: p for p in self.raw["dachy_spadziste"][0]["polacie"]}
        self.y_kal = min(p[1] for p in pol["N"]["obrys"])
        self.y_okS = pol["S-W"]["okap"][0][1]
        self.y_okN = pol["N"]["okap"][0][1]
        self.x_ok0 = pol["N"]["obrys"][0][0]
        self.x_ok1 = pol["N"]["obrys"][1][0]
        self.x_kalW = pol["WER-W"]["obrys"][1][0]
        self.x_okW0 = pol["WER-W"]["okap"][0][0]
        self.x_okW1 = pol["WER-E"]["okap"][0][0]
        self.y_frontW = pol["WER-W"]["obrys"][0][1]
        osie = self.raw["osie"]
        self.xA, self.xB, self.xC, self.xD = (osie["x"][k] for k in "ABCD")
        self.y2, self.y7 = osie["y"]["2"], osie["y"]["7"]
        # więźba z modelu: płatwie główne (poziome wzdłuż x, wysoko), płatwie werandy (wzdłuż y), belki werandy (nisko)
        B = list(self.belki.values())
        wys = 2.4
        self.bS, self.bK, self.bN = sorted((b for b in B if self.kier(b) == "x" and b["spod"] > wys),
                                           key=lambda b: b["os"][0][1])
        self.bPW, self.bPKW, self.bPE = sorted((b for b in B if self.kier(b) == "y" and b["spod"] > wys),
                                               key=lambda b: b["os"][0][0])
        self.bB2, self.bB3 = sorted((b for b in B if self.kier(b) == "y" and b["spod"] <= wys), key=lambda b: b["os"][0][0])
        self.bB1 = next(b for b in B if self.kier(b) == "x" and b["spod"] <= wys)
        self.y_pS, self.y_pN = self.bS["os"][0][1], self.bN["os"][0][1]
        self.x_murW, self.x_murE = self.bB2["os"][0][0], self.bB3["os"][0][0]
        self.x_pW, self.x_pE = self.bPW["os"][0][0], self.bPE["os"][0][0]
        # posadowienie v0.3: płyta PF1, krawędź XPS (FX), opaska (FO), stopy FS/FP z trzonami FS…T/FP…T
        self.plyta = next(e for e in self.fund.values() if "obrys" in e)
        self.plyta_poly = Polygon(self.plyta["obrys"])
        self.stopy_f = {fid: e for fid, e in self.fund.items() if e.get("mat") == "BET_C25" and not fid.endswith("T")}
        self.trzony = {fid: e for fid, e in self.fund.items() if e.get("mat") == "BET_C25" and fid.endswith("T")}
        self.opaski = {fid: e for fid, e in self.fund.items() if e.get("mat") == "XPS300"}
        self.podstawy = {sid: s for sid, s in self.slupy.items() if s["mat"] == "STAL_OCYNK"}
        self.wer_sl = sorted((s for s in self.slupy.values() if s["mat"] in KLASA and self.podstawa_pod(s)),
                             key=lambda s: s["xy"][0])
        self.y_slW = self.wer_sl[0]["xy"][1]
        self._teren = None
        self.h_kr = next(w["d"] for w in self.prz["DSP1"]["warstwy"] if w["mat"] == "KROKWIE")
        self.h_kr_w = next(w["d"] for w in self.prz["DSP2"]["warstwy"] if w["mat"] == "KROKWIE_ODK")
        # krawędź kosza W: (x_okW0, y_okS) → (x_kalW, y_kal)
        self.kosz0 = np.array([self.x_okW0, self.y_okS])
        self.kosz1 = np.array([self.x_kalW, self.y_kal])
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

    def kosz_y(self, x):
        """y kosza W dla x (rzut)."""
        (x0, y0), (x1, y1) = self.kosz0, self.kosz1
        return y0 + (x - x0) * (y1 - y0) / (x1 - x0)

    def kosz_x(self, y):
        (x0, y0), (x1, y1) = self.kosz0, self.kosz1
        return x0 + (y - y0) * (x1 - x0) / (y1 - y0)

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
        """rzędna spodu krokwi w punkcie (x, y): dach ciepły DSP1 (w obrysie domu) lub okap / weranda DSP2."""
        p = self.dach.polac_w(x, y)
        if self.cieply(x, y):
            t = self.t_dach("DSP1", "KROKWIE")
        else:
            t = self.t_dach("DSP2", "KROKWIE_ODK")
        return self.dach.z_top(x, y) - t / math.cos(math.radians(p.kat))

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
            return "Słup werandy", f"na podstawie stalowej {ref}"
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
                                                     f"trzon na stopie {tid[:-1]} {ozn(st_['b'], st_['b'])}, spód {f(st_['spod'])}"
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
                K(Kontrola("Słupy", sid, f"Słup werandy na podstawie stalowej {ref}",
                           f"spód słupa {f(s['z_od'])} = wierzch {ref}; nad pomostem {f(dz * 100, 0)} cm",
                           "oś i rzędna zgodne; drewno ≥ 15 cm nad pomostem", "OK" if dz >= 0.15 - 1e-3 else "UWAGA"))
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
                    ok = s is not None and np.linalg.norm(np.asarray(s["xy"]) - p) < 0.02 and abs(s["z_do"] - b["spod"]) < 0.005
                    opisy.append(f"słup {iid}")
                    if not ok:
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
        # 1d. belki werandy ↔ okap szczytu werandy
        for b in (self.bB2, self.bB3, self.bPW, self.bPE, self.bPKW):
            y_end = min(b["os"][0][1], b["os"][1][1])
            K(Kontrola("Belki", b["id"], "Zasięg pod okap szczytu werandy", f"koniec y = {f(y_end)}; okap y = {f(self.y_frontW)}",
                       "do krawędzi okapu (więźba)", "OK" if y_end <= self.y_frontW + 0.10 else "UWAGA",
                       "" if y_end <= self.y_frontW + 0.10 else "Krokwie skrajne werandy bez oparcia — wysunąć belkę."))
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
        # 1i. belki i płatwie ↔ spód krokwi (oparcie krokwi, kolizje)
        main = ("N", "S-W", "S-E")
        for bid, b in self.belki.items():
            top = b["spod"] + b["h"]
            x0, x1 = self.zakres_b(b)
            nosna = b is not self.bB1
            pts = []
            if self.kier(b) == "x":
                y = b["os"][0][1]
                for x in np.linspace(max(x0, self.xA) + 0.1, min(x1, self.xD) - 0.1, 80):
                    P = self.dach.polac_w(x, y)
                    if P is None:
                        continue
                    if b is self.bB1:
                        if P.id.startswith("WER"):
                            pts.append(self.spod_krokwi(x, y))
                    elif P.id in main and self.cieply(x, y):
                        pts.append(self.spod_krokwi(x, y))
            else:
                x = b["os"][0][0]
                for y in np.linspace(x0 + 0.05, min(x1, self.y2) - 0.2, 60):
                    P = self.dach.polac_w(x, y)
                    if P is not None and P.id.startswith("WER") and not self.cieply(x, y):
                        pts.append(self.spod_krokwi(x, y))
            if not pts:
                continue
            zk = np.array(pts)
            kol = float(np.max(top - zk))
            gap = float(np.min(zk - top))
            st = "BŁĄD" if kol > 0.005 else ("UWAGA" if nosna and gap > 0.01 else "OK")
            uw = ""
            if self.kier(b) == "y" and b["spod"] > 2.4:
                x = b["os"][0][0]
                gw = [self.spod_krokwi(x, y) - top for y in np.linspace(self.y2 + 0.15, x1 - 0.1, 20)
                      if self.dach.polac_w(x, y) is not None and self.dach.polac_w(x, y).id.startswith("WER") and self.cieply(x, y)]
                if gw and min(gw) > 0.01:
                    uw = (f"W obrysie domu krokwie dachu poprzecznego (warstwa DSP1) leżą {f(min(gw) * 100, 1)} cm wyżej — "
                          "różnica wynika z deskowania okapu w DSP2 (warstwy zastępcze); w realizacji krokiew ciągła, "
                          "podkładka/zacios na płatwi.")
            K(Kontrola("Dach/więźba", bid, "Wierzch belki ↔ spód krokwi" + (" (oparcie krokwi)" if nosna else " (szczyt werandy)"),
                       f"wierzch {f(top, 3)}; spód krokwi {f(zk.min(), 3)}…{f(zk.max(), 3)}; kolizja {f(max(kol, 0) * 1000, 0)} mm"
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
        # 1k. kalenice i kosze
        zk = self.dach.z_top(self.xA + 1.0, self.y_kal)
        zkw = self.dach.z_top(self.x_kalW, self.y_slW)
        K(Kontrola("Dach", "DS1", "Kalenica główna = kalenica werandy (kosze schodzą do punktu)",
                   f"{f(zk, 3)} / {f(zkw, 3)}", "równe", "OK" if abs(zk - zkw) < 0.005 else "BŁĄD"))
        K(Kontrola("Dach", "B5/B9", "Płatew kalenicowa werandy w osi kalenicy werandy",
                   f"x = {f(self.bPKW['os'][0][0], 3)}; kalenica werandy x = {f(self.x_kalW, 3)}", "równe",
                   "OK" if abs(self.bPKW["os"][0][0] - self.x_kalW) < 0.005 else "BŁĄD"))
        K(Kontrola("Dach", self.bK["id"], "Płatew kalenicowa w osi kalenicy", f"y = {f(self.bK['os'][0][1], 3)}; kalenica y = {f(self.y_kal, 3)}",
                   "równe", "OK" if abs(self.bK["os"][0][1] - self.y_kal) < 0.005 else "BŁĄD"))
        # 1l. komin — wylot nad kalenicą (PN-89/B-10425 p. 3.3: dach > 12°, pokrycie niepalne), odstęp od płatwi
        k = self.slupy["SL6"]
        d = abs(k["xy"][1] - self.y_kal)
        if d < 1.5:
            wym, ok = zk + 0.30, k["z_do"] >= zk + 0.30
        else:
            wym = zk - (d * math.tan(math.radians(12)))
            ok = k["z_do"] >= wym
        K(Kontrola("Komin", "SL6", "Wylot komina względem kalenicy (dach > 12°)",
                   f"wylot {f(k['z_do'])}, odl. od kalenicy {f(d)} m", f"≥ {f(wym)}", "OK" if ok else "BŁĄD",
                   f"Odległość od kalenicy tylko o {f((d - 1.5) * 100, 1)} cm większa niż 1,5 m — przy przesunięciu komina "
                   f"bliżej kalenicy wymóg rośnie do +{f(zk + 0.30)}." if 1.5 <= d < 1.6 else ""))
        r = 0.10
        dpl = min(abs(k["xy"][1] - b["os"][0][1]) - b["b"] / 2 - r for b in (self.bS, self.bK, self.bN))
        K(Kontrola("Komin", "SL6", "Odstęp komina od płatwi (rzut)", f"{f(dpl * 100, 0)} cm", "wg DTR komina (zwykle 5–10 cm)",
                   "OK" if dpl >= 0.10 else "UWAGA"))
        # 1m. pomost ↔ trzony stóp FP (legar tylny) i podstawy słupów (legar przedni)
        t = self.raw["tarasy"][0]
        z_sp = t["rzedna"] - t["grubosc"]
        tp = sorted((fid for fid in self.trzony if fid.startswith("FP")), key=lambda k: self.srodek(self.trzony[k])[0])
        tops = [self.trzony[k]["spod"] + self.trzony[k]["h"] for k in tp]
        ok = bool(tops) and max(abs(z_sp - z) for z in tops) <= 0.02
        K(Kontrola("Weranda", t["id"], "Spód pomostu ↔ wierzch trzonów stóp FP (legar tylny)",
                   f"pomost {f(t['rzedna'], 3)}…{f(z_sp, 3)}; trzony {tp[0]}…{tp[-1]}: {f(min(tops), 3)}…{f(max(tops), 3)}"
                   if tops else "brak stóp FP", "legar na trzonach (przekładka z papy, kotwa kątowa)",
                   "OK" if ok else "UWAGA", "" if ok else "Grubość pomostu niezgodna z wierzchem trzonów — ustalić układ warstw."))
        K(Kontrola("Weranda", t["id"], "Legar przedni pomostu", "na wspornikach podstaw stalowych "
                   + ", ".join(sorted(self.podstawy, key=lambda k: int(k[2:]))), "wsporniki — element podstawy (PT)", "INFO",
                   "Wsporniki legara nie są elementem modelu — reakcja legara przedniego obciąża podstawę mimośrodowo (§5, ST-1)."))
        # 1n. drewno nad terenem (K-B8): podwaliny na płycie, słupy werandy na podstawach
        zt_b = min(self.teren(q) for q in [(x, y) for x in np.linspace(-0.6, self.xD + 0.6, 12)
                                           for y in (-0.6, self.y7 + 0.6)]
                   + [(x, y) for y in np.linspace(-0.6, self.y7 + 0.6, 8) for x in (-0.6, self.xD + 0.6)])
        K(Kontrola("Trwałość", "PF1", "Podwalina nad terenem projektowanym (K-B8)",
                   f"spód podwaliny {f(Z_PLYTA, 3)}; teren przy budynku min. {f(zt_b, 2)} → {f((Z_PLYTA - zt_b) * 100, 0)} cm",
                   "≥ 35 cm (strefa rozbryzgu)", "OK" if Z_PLYTA - zt_b >= 0.35 - 1e-3 else "UWAGA",
                   "" if Z_PLYTA - zt_b >= 0.35 - 1e-3 else "Obniżyć teren przy budynku albo podnieść płytę."))
        zt_w = min(self.teren(s["xy"]) for s in self.wer_sl)
        z_w = min(s["z_od"] for s in self.wer_sl)
        K(Kontrola("Trwałość", "SL1–SL5", "Słupy werandy nad terenem (K-B8)",
                   f"spód słupów {f(z_w, 2)}; teren {f(zt_w, 2)} → {f((z_w - zt_w) * 100, 0)} cm", "≥ 35 cm",
                   "OK" if z_w - zt_w >= 0.35 - 1e-3 else "UWAGA"))
        # 1o. ciężar pokrycia i krokwie w modelu
        g = G_DACHOWKA
        K(Kontrola("Dach", "DACHOWKA", "Ciężar pokrycia w modelu", f"{f(self.mat['DACHOWKA'].get('ciezar', 0), 1)} kN/m³ × "
                   f"{f(self.t_dach('DSP1', 'DACHOWKA') * 100, 0)} cm = {f(g)} kN/m²",
                   "dachówka płaska zakładkowa ≈ 0,45–0,55 kN/m²", "OK" if 0.40 <= g <= 0.65 else "UWAGA",
                   "" if 0.40 <= g <= 0.65 else "Ciężar pokrycia odbiega od typowego dla dachówki płaskiej zakładkowej."))
        K(Kontrola("Dach", "DSP1/DSP2", "Wysokość krokwi w warstwach dachu", f"{f(self.h_kr * 100, 0)} / {f(self.h_kr_w * 100, 0)} cm",
                   f"{f(SL_KR[1] * 100, 0)} cm (więźba koncepcji)",
                   "OK" if abs(self.h_kr - SL_KR[1]) < 1e-6 and abs(self.h_kr_w - SL_KR[1]) < 1e-6 else "BŁĄD"))

    # ================================================================ 2. fundamenty — przemarzanie
    def kontrole_fundamentow(self):
        K = self.kontrole.append
        self.fund_D = {}
        # stopy werandy FS (pod słupami) i FP (pod legarem pomostu) — teren projektowany wokół stopy
        for fid in sorted(self.stopy_f, key=lambda k: (k[:2], int(k[2:]))):
            e = self.stopy_f[fid]
            c = self.srodek(e)
            zmin = self.teren_wokol(c, e["b"] / 2 + 0.30)
            D = zmin - e["spod"]
            self.fund_D[fid] = (zmin, D)
            st = "OK" if D >= H_Z - 1e-3 else "BŁĄD"
            K(Kontrola("Przemarzanie", fid, f"Głębokość posadowienia D ≥ h_z = {f(H_Z)} m (strefa I)",
                       f"teren {f(zmin)}, spód {f(e['spod'])} → D = {f(D)} m", f"≥ {f(H_Z)} m", st,
                       ("Zapas tylko " + f((D - H_Z) * 100, 0) + " cm — nie obniżać terenu przy werandzie."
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
        cos16, cosW = math.cos(math.radians(KAT)), math.cos(math.radians(KAT_W))
        self.gH = G_DACH / cos16          # na m² rzutu
        self.gHW = G_WER / cosW
        self.sH = MU1 * S_K
        self.sK = MU2 * S_K

    def krokiew(self, pid, nazwa, x_ok, podpory, x_kal, roz, g, s, alfa, sl, klasa="C24", lim=200):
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
        sprawdz_zginany(wyn, rG, rS, b, h, klasa, max(np.diff([0] + pod)[1:]) * ca if len(pod) > 1 else Ls * ca, lim,
                        x_wsp=(pod[0], 0.0), cos_a=1.0)
        RG = {p: rG["R"][abs(p - x_ok) / ca] / ca for p in podpory}
        RS = {p: rS["R"][abs(p - x_ok) / ca] / ca for p in podpory}
        wyn.reakcje = {f"x/y = {f(p)}": (RG[p], RS[p]) for p in podpory}
        self.wyniki.append(wyn)
        return RG, RS, wyn

    def statyka(self):
        self.obciazenia()
        sl = (SL_KR[0], self.h_kr)
        RG, RS, _ = self.krokiew("KR-1", f"Krokiew dachu głównego {ozn(*sl)}", self.y_okS,
                                 [self.y2, self.y_pS, self.y_kal], self.y_kal, ROZ_KR, self.gH, self.sH, KAT, sl)
        RGw, RSw, _ = self.krokiew("KR-2", f"Krokiew werandy {ozn(SL_KR[0], self.h_kr_w)}", self.x_okW0,
                                   [self.x_murW, self.x_pW, self.x_kalW], self.x_kalW, ROZ_KR_W, self.gHW, self.sH, KAT_W,
                                   (SL_KR[0], self.h_kr_w))
        mur, pS, kal = self.y2, self.y_pS, self.y_kal
        qG = {k: RG[k] / ROZ_KR for k in (mur, pS, kal)}
        qS = {k: RS[k] / ROZ_KR for k in (mur, pS, kal)}
        qGw = {k: RGw[k] / ROZ_KR_W for k in (self.x_murW, self.x_pW, self.x_kalW)}
        qSw = {k: RSw[k] / ROZ_KR_W for k in (self.x_murW, self.x_pW, self.x_kalW)}
        self.qkr = (qG, qS, qGw, qSw)
        self.wiersze_obc += [
            ("Krokwie dachu głównego → murłata / płatew pośrednia / płatew kalenicowa (jedna strona)",
             f"G: {f(qG[mur])} / {f(qG[pS])} / {f(qG[kal])}; S: {f(qS[mur])} / {f(qS[pS])} / {f(qS[kal])} kN/m"),
            (f"Krokwie werandy → murłata {self.bB2['id']} / płatew {self.bPW['id']} / płatew kalenicowa {self.bPKW['id']} (jedna strona)",
             f"G: {f(qGw[self.x_murW])} / {f(qGw[self.x_pW])} / {f(qGw[self.x_kalW])}; "
             f"S: {f(qSw[self.x_murW])} / {f(qSw[self.x_pW])} / {f(qSw[self.x_kalW])} kN/m")]
        self.kosz()
        self.weranda()
        self.platwie()
        self.slupki()
        self.nadproza()
        self.sciany_wiatr()
        self.pomost()
        self.zastrzaly()
        self.stopy()
        self.xps()

    # ---------------------------------------------------------------- kosz
    def kosz(self):
        p0, p1 = self.kosz0, self.kosz1
        Lp = float(np.linalg.norm(p1 - p0))
        ux, uy = (p1 - p0) / Lp
        zk0 = self.dach.z_top(*(p0 + 0.01 * (p1 - p0)))
        zk1 = self.dach.z_top(*(p1 - 0.01 * (p1 - p0)))
        alfa = math.degrees(math.atan((zk1 - zk0) / (0.98 * Lp)))
        ca = math.cos(math.radians(alfa))
        s_mur = (self.y2 - p0[1]) / uy
        s_pl = (self.y_pS - p0[1]) / uy

        def L_gl(s):            # rozpiętość krokwi kulawki dachu głównego (od kosza w górę do najbliższej podpory)
            y = p0[1] + s * uy
            return np.where(y < self.y2, self.y2 - y, np.where(y < self.y_pS, self.y_pS - y, self.y_kal - y))

        def L_wer(s):           # krokwie kulawki werandy (od kosza do murłaty / płatwi / kalenicy werandy)
            x = p0[0] + s * ux
            y = p0[1] + s * uy
            return np.where((y < -0.129) & (x < self.x_murW), self.x_murW - x,
                            np.where(x < self.x_pW, self.x_pW - x, self.x_kalW - x))

        b, h = SL_KOSZ
        EI = DREWNO["C24"]["E"] * 1000 * b * h ** 3 / 12
        bel = Belka(0.0, Lp / ca, [s_mur / ca, s_pl / ca, Lp / ca], EI)
        sw = b * h * 4.2

        def qv(g_gl, g_wer):
            return lambda x: (ux * g_gl * L_gl(x * ca) / 2 + uy * g_wer * L_wer(x * ca) / 2) * ca * ca + sw * ca

        rG = bel.licz(qv(self.gH, self.gHW))
        rS = bel.licz(lambda x: (ux * self.sK * L_gl(x * ca) / 2 + uy * self.sK * L_wer(x * ca) / 2) * ca * ca)
        wyn = Wynik("KR-K", "KR-K Krokiew koszowa (kosz W; E symetrycznie)",
                    f"{f(b * 100, 0)}×{f(h * 100, 0)} cm [ZAŁ: 2×8×20]", "C24",
                    f"rzut {f(Lp)} m, α = {f(alfa, 1)}°; podpory: murłata ściany S0-01 (s = {f(s_mur)}), płatew {self.bS['id']} "
                    f"(s = {f(s_pl)}), styk kalenic (s = {f(Lp)}); obciążenie od krokwi kulawek obu połaci, śnieg μ₂ = {f(MU2)}")
        sprawdz_zginany(wyn, rG, rS, b, h, "C24", (s_pl - s_mur), 200, x_wsp=(s_mur / ca, 0.0))
        R = {k: (rG["R"][k] / ca, rS["R"][k] / ca) for k in rG["R"]}
        ks = sorted(R)
        self.R_kosz = {"mur": R[ks[0]], "pl": R[ks[1]], "kal": R[ks[2]]}
        self.x_kosz_mur = p0[0] + s_mur * ux
        self.x_kosz_pl = p0[0] + s_pl * ux
        wyn.reakcje = {f"murłata S0-01 (x = {f(self.x_kosz_mur)})": self.R_kosz["mur"],
                       f"płatew {self.bS['id']} (x = {f(self.x_kosz_pl)})": self.R_kosz["pl"],
                       f"styk kalenic (x = {f(self.x_kalW)})": self.R_kosz["kal"]}
        wyn.uwagi.append("Krokwie koszowe nie są elementami modelu (schemat: belki poziome) — przekrój 2×8×20 [ZAŁ]. "
                         "Obciążenie od krokwi kulawek jako połowa ich rozpiętości do najbliższej podpory [UPR].")
        self.wyniki.append(wyn)

    # ---------------------------------------------------------------- weranda
    def belka_y(self, bm, nazwa, schemat, qG, qS, lim=200):
        """belka werandy wzdłuż y (B2/B3, płatwie werandy) — schemat i przekrój z modelu."""
        b, h, kl = self.sek(bm)
        y0, y1 = self.zakres_b(bm)
        pod = [p for p, _t, _i in self.podpory(bm)]
        EI = DREWNO[kl]["E"] * 1000 * b * h ** 3 / 12
        sw = b * h * DREWNO[kl]["rho"]
        bel = Belka(y0, y1, pod, EI)
        rG = bel.licz(lambda y: qG(y) + sw)
        rS = bel.licz(qS)
        sp = np.diff(pod)
        wyn = Wynik(bm["id"], f"{bm['id']} {nazwa}", f"{ozn(b, h)} cm (model)", kl,
                    f"wspornik {f(pod[0] - y0)} m | przęsła " + " / ".join(f(d) for d in sp) + " m — " + schemat)
        sprawdz_zginany(wyn, rG, rS, b, h, kl, max(sp), lim, x_wsp=(pod[0], y0))
        R = {k: (rG["R"][k], rS["R"][k]) for k in rG["R"]}
        wyn.reakcje = {f"y = {f(k)}": v for k, v in R.items()}
        self.R_bel[bm["id"]] = R
        self.wyniki.append(wyn)
        return wyn

    def weranda(self):
        qG, qS, qGw, qSw = self.qkr

        def zakres(y0, y1, v):
            return lambda y: np.where((y >= y0) & (y <= y1), v, 0.0) + 0 * y

        # murłata werandy B2 (B3 symetrycznie)
        bm = self.bB2
        y0, _y1 = self.zakres_b(bm)
        y_k = self.kosz_y(self.x_murW)
        pod = self.podpory(bm)
        self.belka_y(bm, f"Murłata werandy ({self.bB3['id']} symetrycznie)",
                     " → ".join(f"{t} {i}" for _p, t, i in pod).replace("slup", "słup").replace("sciana", "wieszak przy ścianie"),
                     zakres(y0, y_k, qGw[self.x_murW]), zakres(y0, y_k, qSw[self.x_murW]))
        self.R_bel[self.bB3["id"]] = self.R_bel[bm["id"]]

        # płatew werandy (oś B; oś C symetrycznie — dodatkowo na koronie ściany C)
        bm = self.bPW
        y_k = self.kosz_y(self.x_pW)
        L1, L2 = self.x_pW - self.x_murW, self.x_kalW - self.x_pW

        def red(y):
            xk = np.clip(self.kosz_x(np.clip(y, self.y_okS, self.y_kal)), self.x_okW0, self.x_pW)
            Lk = np.where(y < self.kosz_y(self.x_murW), L1, self.x_pW - xk)
            return (Lk + L2) / (L1 + L2)

        pod = self.podpory(bm)
        wyn = self.belka_y(bm, f"Płatew werandy w osi B ({self.bPE['id']} w osi C symetrycznie)",
                           f"stolec {pod[0][2]} na {self.bB1['id']} → słupek {pod[1][2]} w S0-01 → wieszak na {pod[2][2]}",
                           lambda y: np.where(y <= y_k, qGw[self.x_pW] * red(y), 0.0),
                           lambda y: np.where(y <= y_k, qSw[self.x_pW] * red(y), 0.0))
        o = self.belki[pod[2][2]]
        wyn.uwagi.append(f"Koniec płatwi werandy na wieszaku stalowym na boku płatwi {o['id']}: wierzch {f(bm['spod'] + bm['h'], 3)}, "
                         f"spód {f(bm['spod'], 3)} (płatew {o['id']}: {f(o['spod'], 3)}…{f(o['spod'] + o['h'], 3)}). "
                         f"{self.bPE['id']} leży dodatkowo na koronie ściany C — przyjęto jak {bm['id']} (zachowawczo).")
        self.R_bel[self.bPE["id"]] = self.R_bel[bm["id"]]

        # płatew kalenicowa werandy
        bm = self.bPKW
        x = self.x_kalW
        y_pk = self.kosz_y(self.x_pW)
        gHW, sH = self.gHW, self.sH

        def q_kal(qv, g, y):
            xk = self.kosz_x(np.clip(y, self.y_okS, self.y_kal))
            return np.where(y <= y_pk, 2 * qv, 2 * g * np.clip(x - xk, 0, None) / 2)

        pod = self.podpory(bm)
        self.belka_y(bm, "Płatew kalenicowa werandy",
                     f"stolec {pod[0][2]} na {self.bB1['id']} → stolec {pod[1][2]} nad drzwiami → wieszak na {pod[2][2]}",
                     lambda y: q_kal(qGw[x], gHW, y), lambda y: q_kal(qSw[x], sH, y))

        # B1 — belka czołowa (pod szczytem werandy); stolce płatwi werandy nad słupami
        bm = self.bB1
        b, h, kl = self.sek(bm)
        x0, x1 = self.zakres_b(bm)
        posts = [p for p, _t, _i in self.podpory(bm)]
        EI = DREWNO[kl]["E"] * 1000 * b * h ** 3 / 12
        bel = Belka(x0, x1, posts, EI)
        z_b = bm["spod"] + bm["h"]
        PG, PS = [], []
        for s in self.slupy.values():
            if s["mat"] in KLASA and self.belka_pod(s) == bm["id"]:
                for bid in self.belki_nad(s):
                    R = self.R_bel[bid]
                    k = min(R, key=lambda t: abs(t - s["xy"][1]))
                    PG.append((s["xy"][0], R[k][0] + SL_SLUP[0] * SL_SLUP[1] * (s["z_do"] - s["z_od"]) * 4.2))
                    PS.append((s["xy"][0], R[k][1]))

        def h_szczytu(xv):
            return np.clip(np.array([self.spod_krokwi(min(max(t, self.x_okW0 + 0.01), self.x_okW1 - 0.01), self.y_frontW + 0.3)
                                     for t in np.atleast_1d(xv)]) - z_b, 0, None)

        rG = bel.licz(lambda xv: 0.30 * h_szczytu(xv) + b * h * DREWNO[kl]["rho"], PG)
        rS = bel.licz(lambda xv: 0 * xv, PS)
        wyn = Wynik(bm["id"], f"{bm['id']} Belka czołowa werandy (pod szczytem SZ-WER)", f"{ozn(b, h)} cm (model)", kl,
                    "belka ciągła na słupach (przęsła " + " | ".join(f(d) for d in np.diff(posts)) + " m); ciężar szczytu "
                    "0,30 kN/m² [ZAŁ]; stolce płatwi werandy nad słupami")
        sprawdz_zginany(wyn, rG, rS, b, h, kl, max(np.diff(posts)), 300)
        self.R_bel[bm["id"]] = {k: (rG["R"][k], rS["R"][k]) for k in rG["R"]}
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
        qG, qS, _, _ = self.qkr
        self.warianty = {}
        x0, x1 = self.zakres_b(self.bS)
        xW, xE = self.x_kosz_pl, 2 * self.x_kalW - self.x_kosz_pl
        xmW = self.x_kosz_mur
        mur, pS, kal = self.y2, self.y_pS, self.y_kal
        del x0, x1

        def kulawka_pS(x, qv):
            """reakcja krokwi połaci S na płatew S [kN/m] — pełne krokwie / kulawki od kosza / brak (strefa werandy)."""
            xs = np.where(x > self.x_kalW, 2 * self.x_kalW - x, x)       # symetria
            yk = self.kosz_y(np.clip(xs, self.x_okW0, self.x_kalW))
            Lk = np.clip(self.y_pS - yk, 0, None)
            L1, L2 = self.y_pS - mur, kal - pS
            r = np.where(xs <= xmW, 1.0, (Lk + L2) / (L1 + L2))
            return np.where((xs > xW), 0.0, qv * r)

        def kulawka_kal(x, qv, qh):
            xs = np.where(x > self.x_kalW, 2 * self.x_kalW - x, x)
            yk = self.kosz_y(np.clip(xs, self.x_okW0, self.x_kalW))
            return np.where(xs <= xW, qv, qh * np.clip(kal - yk, 0, None) / 2)

        def sufit(x):
            return np.where((x > self.xA) & (x < self.xD), G_SUF * (self.y_kal - self.y_pS) / 2, 0.0)

        RW = self.R_bel[self.bPW["id"]]
        kW = max(RW)
        PG = [(xW, self.R_kosz["pl"][0]), (xE, self.R_kosz["pl"][0]), (self.x_pW, RW[kW][0]), (self.x_pE, RW[kW][0])]
        PS = [(xW, self.R_kosz["pl"][1]), (xE, self.R_kosz["pl"][1]), (self.x_pW, RW[kW][1]), (self.x_pE, RW[kW][1])]
        wyn = self.platew(self.bS, "Płatew pośrednia S (oś 4)", lambda x: kulawka_pS(x, qG[pS]) + sufit(x),
                          lambda x: kulawka_pS(x, qS[pS]), PG, PS)
        wyn.schemat += (f"; siły skupione: kosze (x = {f(xW)}, {f(xE)}), płatwie werandy {self.bPW['id']}/{self.bPE['id']} "
                        f"(x = {f(self.x_pW)}, {f(self.x_pE)})")
        self.platew_wariant(self.bS, lambda x: kulawka_pS(x, qG[pS]) + sufit(x), lambda x: kulawka_pS(x, qS[pS]), PG, PS)

        RK = self.R_bel[self.bPKW["id"]]
        kK = max(RK)
        Pk_G = RK[kK][0] + 2 * self.R_kosz["kal"][0]
        Pk_S = RK[kK][1] + 2 * self.R_kosz["kal"][1]
        wyn = self.platew(self.bK, "Płatew kalenicowa (oś 5)", lambda x: qG[kal] + kulawka_kal(x, qG[kal], self.gH),
                          lambda x: qS[kal] + kulawka_kal(x, qS[kal], self.sH), [(self.x_kalW, Pk_G)], [(self.x_kalW, Pk_S)])
        wyn.schemat += (f"; siła skupiona w styku kalenic x = {f(self.x_kalW)}: płatew {self.bPKW['id']} + 2 kosze "
                        f"(G {f(Pk_G, 1)} kN, S {f(Pk_S, 1)} kN)")

        wyn = self.platew(self.bN, "Płatew pośrednia N (oś 6)", lambda x: qG[pS] + sufit(x), lambda x: qS[pS] + 0 * x)
        self.platew_wariant(self.bN, lambda x: qG[pS] + sufit(x), lambda x: qS[pS] + 0 * x, (), ())

    # ---------------------------------------------------------------- słupki i słupy
    def slupki(self):
        b, h = SL_SLUP
        self.N_sl = {}
        for sid in sorted(self.slupy, key=lambda k: int(k[2:])):
            s = self.slupy[sid]
            if s["mat"] not in KLASA:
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
            wer = typ == "podstawa"
            MW = QP * 2.0 * b * L ** 2 / 8 if wer else 0.0        # wiatr na trzon słupa werandy (c_f ≈ 2,0)
            wyn = Wynik(sid, f"{sid} {nazwa} pod {', '.join(nad)}", f"{ozn(b, h)} cm (model)", "C24",
                        f"przegubowy, L = {f(L)} m ({stopa})" + ("; usztywnienie: zastrzały (poz. ZS-1, brak w modelu) + "
                                                                  "połączenie z budynkiem [ZAŁ]" if wer else ""))
            sprawdz_slup(wyn, G, S, b, h, L, MW=MW)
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
        qG, qS, _, _ = self.qkr
        sily = []
        for sid, s in self.slupy.items():
            if s["mat"] not in KLASA:
                continue
            typ, ref, wid, _o = self.oparcie(s)
            if typ in ("plyta", "nadproze"):
                sily.append((wid, s["xy"], self.N_sl[sid], f"{'stolec' if typ == 'nadproze' else 'słupek'} {sid} pod "
                             + "/".join(self.belki_nad(s))))
        sily += [("S0-01", (self.x_kosz_mur, self.y2), self.R_kosz["mur"], "krokiew koszowa W"),
                 ("S0-01", (2 * self.x_kalW - self.x_kosz_mur, self.y2), self.R_kosz["mur"], "krokiew koszowa E")]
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
        for oid in ("O0-06", "O0-05"):
            o = next(x for x in self.otwory if x["id"] == oid)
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
        qG, qS, _, _ = self.qkr
        b, h = SL_STUD
        L = self.sciany["S0-03"]["z_do"] - Z_PLYTA
        NG = qG[self.y2] * ROZ_SLUPKOW + G_SCIANA * L * ROZ_SLUPKOW
        NS = qS[self.y2] * ROZ_SLUPKOW
        w = QP * (0.73 + 0.3)              # parcie netto strefa D z c_pi = −0,3
        MW = w * ROZ_SLUPKOW * L ** 2 / 8
        wyn = Wynik("SC-OK", "Słupek ściany okapowej (S0-03) — krokwie + wiatr",
                    f"{ozn(b, h)} co {f(ROZ_SLUPKOW, 3)} m (model: SZKIELET14)", "C24",
                    f"L = {f(L)} m (podwalina {f(Z_PLYTA, 3)} → oczep {f(self.sciany['S0-03']['z_do'], 3)}); w = {f(w)} kN/m² "
                    f"(strefa D, kat. II); wyboczenie z płaszczyzny ściany (h = 14 cm) — w płaszczyźnie trzyma OSB [ZAŁ]; "
                    f"ciężar ściany SZ1 {f(G_SCIANA)} kN/m² (z warstw modelu)")
        sprawdz_slup(wyn, NG, NS, b, h, L, MW=MW, h_wyb=h)
        docisk(wyn, NG, NS, h, b, "C24", opis="Docisk słupka do podwaliny")
        self.wyniki.append(wyn)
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
        A_wer = (self.x_okW1 - self.x_okW0) * ((z_k - z_ok) / 2 + 0.40)    # szczyt i czoło dachu werandy [UPR]
        A_dl = Lx * (z_ok + 0.5 * (z_k - z_ok)) + A_wer
        A_kr = Ly * z_ok + 0.5 * Ly * (z_k - z_ok)
        self.tarcze = []
        for tid, opis, A, sciany in (("TS-y", "wiatr na ścianę podłużną (N/S, z werandą) → szczyty S0-02, S0-04 + ściana C",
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

    # ---------------------------------------------------------------- weranda: pomost (kontrlegary, legary)
    def pomost(self):
        t = self.raw["tarasy"][0]
        xs, ys = [q[0] for q in t["obrys"]], [q[1] for q in t["obrys"]]
        y_f, y_t = min(ys), max(ys)
        y_lf = self.y_slW                                                 # legar przedni — oś słupów (wsporniki podstaw)
        fp = sorted((e for k, e in self.stopy_f.items() if k.startswith("FP")), key=lambda e: self.srodek(e)[0])
        y_lt = float(self.srodek(fp[0])[1])                               # legar tylny — oś stóp FP
        x_fp = [float(self.srodek(e)[0]) for e in fp]
        # kontrlegar 5×10 na sztorc co 0,48 (w poprzek, wzdłuż y)
        b, h = SL_KONTRLEGAR
        EI = DREWNO["C24"]["E"] * 1000 * b * h ** 3 / 12
        bel = Belka(y_f, y_t, [y_lf, y_lt], EI)
        rG = bel.licz(lambda y: G_POMOST * ROZ_KONTRLEGAR + 0 * y)
        rQ = bel.licz(lambda y: Q_POMOST * ROZ_KONTRLEGAR + 0 * y)
        wyn = Wynik("PM-1", f"Kontrlegar pomostu werandy {ozn(b, h)} na sztorc co {f(ROZ_KONTRLEGAR)} m", f"{ozn(b, h)} cm", "C24",
                    f"wspornik {f(y_lf - y_f)} | przęsło {f(y_lt - y_lf)} (legar przedni → tylny) | wspornik "
                    f"{f(y_t - y_lt)} m do szczeliny przy ścianie; g = {f(G_POMOST)} kN/m² [ZAŁ], q = {f(Q_POMOST, 1)} kN/m² "
                    "[ZAŁ — kat. A]; kl. użytk. 2 (pod dachem)")
        sprawdz_zginany(wyn, rG, rQ, b, h, "C24", y_lt - y_lf, 300, x_wsp=(y_lt, y_t), psi2=PSI2_Q)
        RfG, RtG = rG["R"][y_lf] / ROZ_KONTRLEGAR, rG["R"][y_lt] / ROZ_KONTRLEGAR
        RfQ, RtQ = rQ["R"][y_lf] / ROZ_KONTRLEGAR, rQ["R"][y_lt] / ROZ_KONTRLEGAR
        wyn.reakcje = {"legar przedni [kN/m]": (RfG, RfQ), "legar tylny [kN/m]": (RtG, RtQ)}
        wyn.uwagi.append("Wspornik od strony ściany: kontrlegar bez podpory przy budynku (szczelina 2 cm) — przy większym "
                         "wysięgu dodać legar przyścienny na trzecim rzędzie stóp lub wspornikach z płyty [UPR].")
        self.wyniki.append(wyn)
        # legary 2×5×12 (wzdłuż x) — tylny na trzonach FP, przedni na wspornikach podstaw słupów
        b, h = SL_LEGAR
        EI = DREWNO["C24"]["E"] * 1000 * b * h ** 3 / 12
        sw = b * h * 4.2
        x0, x1 = min(xs), max(xs)
        self.R_pomost = {}
        for lid, nazwa, qg, qq, pod in (("PM-2", "Legar tylny pomostu 2×5×12 na trzonach stóp FP", RtG, RtQ, x_fp),
                                         ("PM-3", "Legar przedni pomostu 2×5×12 na wspornikach podstaw słupów", RfG, RfQ,
                                          [s["xy"][0] for s in self.wer_sl])):
            bel = Belka(x0, x1, pod, EI)
            rG = bel.licz(lambda x, v=qg: v + sw + 0 * x)
            rQ = bel.licz(lambda x, v=qq: v + 0 * x)
            wyn = Wynik(lid, nazwa, f"2×5×12 = {ozn(b, h)} cm [model: opis T1]", "C24",
                        "belka ciągła, przęsła " + " / ".join(f(d) for d in np.diff(pod)) + f" m; q_G = {f(qg)} kN/m, "
                        f"q_Q = {f(qq)} kN/m (reakcje PM-1)")
            sprawdz_zginany(wyn, rG, rQ, b, h, "C24", max(np.diff(pod)), 300, psi2=PSI2_Q)
            R = {k: (rG["R"][k], rQ["R"][k]) for k in rG["R"]}
            wyn.reakcje = {f"x = {f(k)}": v for k, v in R.items()}
            self.R_pomost[lid] = R
            self.wyniki.append(wyn)

    # ---------------------------------------------------------------- weranda: zastrzały i podstawy stalowe
    def zastrzaly(self):
        """Zastrzały w płaszczyźnie B1 (przęsła skrajne) — w modelu brak; geometria z wizualizacji [ZAŁ]."""
        b1 = self.bB1
        z_b = b1["spod"]
        xs = [s["xy"][0] for s in self.wer_sl]
        hs = z_b - min(s["z_od"] for s in self.wer_sl)                   # wysokość słupa (podstawa → spód B1)
        # wiatr wzdłuż x na werandę: rzut połaci werandy (okap → kalenica), czoło dachu, słupy [UPR]
        z_k = self.dach.z_top(self.x_kalW, self.y_slW)
        z_ok = float(_POL["WER-W"]["z_okap"])
        gl = self.y_okS - self.y_frontW
        A_dach = gl * (z_k - z_ok) + gl * 0.40
        A_sl = len(self.wer_sl) * SL_SLUP[0] * hs
        Hk = QP * (1.3 * A_dach + 2.0 * A_sl)
        Nd = sum(GAM_G * self.N_sl[s["id"]][0] + GAM_Q * self.N_sl[s["id"]][1] for s in self.wer_sl)
        H_imp = 0.005 * Nd                                                # PN-EN 1995-1-1 5.4.4: φ = 0,005 (h ≤ 5 m)
        n_ef = 2                                                          # 2 przęsła skrajne, zastrzały tylko ściskane [ZAŁ]
        Vk = Hk / n_ef
        Vimp = H_imp / n_ef
        av, ah = ZASTRZ_AV, ZASTRZ_AH
        Lz = math.hypot(av, ah)
        Fh_k = Vk * hs / av
        Nz_k = Fh_k * Lz / ah
        Nz_d = GAM_Q * Nz_k + Vimp * hs / av * Lz / ah
        b, h = SL_ZASTRZ
        m = DREWNO["C24"]
        lam = Lz / (min(b, h) / math.sqrt(12))
        lam_rel = lam / math.pi * math.sqrt(m["fc0"] / m["E05"])
        k = 0.5 * (1 + m["bc"] * (lam_rel - 0.3) + lam_rel ** 2)
        kc = min(1.0, 1 / (k + math.sqrt(k * k - lam_rel ** 2)))
        fc0d = KMOD_W * m["fc0"] / m["gM"]
        al = math.atan2(av, ah)                                           # kąt zastrzału do włókien słupa = 90° − al
        a_s = math.pi / 2 - al
        fca = fc0d / (fc0d / (m["kc90"] * KMOD_W * m["fc90"] / m["gM"]) * math.sin(a_s) ** 2 + math.cos(a_s) ** 2)
        wyn = Wynik("ZS-1", "Zastrzały werandy w płaszczyźnie B1 + słup pod zastrzałem", f"{ozn(b, h)} cm [ZAŁ — brak w modelu]",
                    "C24", f"zastrzały w przęsłach skrajnych ({f(xs[0])}–{f(xs[1])} i {f(xs[-2])}–{f(xs[-1])}), ramiona "
                    f"{f(av)} / {f(ah)} m (wizualizacja), L = {f(Lz)} m; słup przegubowy na podstawie, h = {f(hs)} m; "
                    f"H_k = {f(Hk, 2)} kN (wiatr wzdłuż x: A_dach = {f(A_dach, 2)} m², c_f 1,3; słupy {f(A_sl, 2)} m², c_f 2,0 "
                    f"[UPR]) + imperfekcja φ = 0,005 → {f(H_imp, 2)} kN; {n_ef} zastrzały czynne (tylko ściskanie)")
        wyn.warunek("Zastrzał: ściskanie z wyboczeniem N_d/(k_c·A) ≤ f_c,0,d", Nz_d / (b * h) / 1000 / kc, fc0d, "MPa",
                    f"(6.23), λ = {f(lam, 0)}, k_c = {f(kc, 3)}")
        wyn.warunek(f"Wrąb zastrzału w słupie σ_c,α,d ≤ f_c,α,d (α = {f(math.degrees(a_s), 0)}°)",
                    Nz_d / (b * h / math.cos(al)) / 1000, fca, "MPa", "(6.16) [UPR: powierzchnia czoła zastrzału]")
        sl = max(self.wer_sl[:2] + self.wer_sl[-2:], key=lambda s: self.N_sl[s["id"]][0])
        G, S = self.N_sl[sl["id"]]
        M_k = Vk * (hs - av)
        sprawdz_slup(wyn, G, S, SL_SLUP[0], SL_SLUP[1], hs, MW=M_k + Vimp * (hs - av) / GAM_Q)
        wyn.uwagi.append(f"Słup {sl['id']}: moment w węźle zastrzału M_k = V_k·(h − a_v) = {f(M_k, 2)} kNm (V_k = {f(Vk, 2)} kN); "
                         f"siła w zastrzale N_k = {f(Nz_k, 2)} kN. Kierunek y: weranda połączona z budynkiem murłatami "
                         f"{self.bB2['id']}/{self.bB3['id']} i płatwiami — zastrzały boczne przy {self.wer_sl[0]['id']}/"
                         f"{self.wer_sl[-1]['id']} konstrukcyjnie.")
        self.wyniki.append(wyn)
        self.zastrz = dict(Hk=Hk, Vk=Vk, Nz_k=Nz_k, hs=hs)
        # podstawa stalowa RK 100×100×5 (S235): N + M od siły poziomej i mimośrodu wspornika legara
        a, tt = RK["a"], RK["t"]
        A = (a * a - (a - 2 * tt) ** 2)
        Wel = (a ** 4 - (a - 2 * tt) ** 4) / 12 / (a / 2)
        worst = None
        for s in self.wer_sl:
            pid = self.podstawa_pod(s)
            p_ = self.podstawy[pid]
            hp = p_["z_do"] - p_["z_od"]
            G, S = self.N_sl[s["id"]]
            Rl = self.R_pomost["PM-3"]
            kx = min(Rl, key=lambda x, s=s: abs(x - s["xy"][0]))
            Gl, Ql = Rl[kx]
            Nd = GAM_G * (G + Gl) + GAM_Q * max(S + PSI0_Q * Ql, PSI0_S * S + Ql)
            Md = GAM_Q * Vk * hp + (GAM_G * Gl + GAM_Q * Ql) * 0.10          # mimośród wspornika legara 10 cm [ZAŁ]
            u = Nd / A / 1000 + Md / Wel / 1000
            if worst is None or u > worst[0]:
                worst = (u, pid, s["id"], Nd, Md, hp)
        u, pid, sid, Nd, Md, hp = worst
        wyn = Wynik("ST-1", f"Podstawa stalowa słupa werandy ({pid} pod {sid})", "RK 100×100×5 [model]", "S235",
                    f"wspornik utwierdzony w trzonie, h = {f(hp)} m; N_Ed = {f(Nd, 1)} kN, M_Ed = {f(Md, 2)} kNm "
                    f"(siła z zastrzałów V_k·h + reakcja legara przedniego na mimośrodzie 10 cm [ZAŁ])")
        wyn.warunek("σ = N/A + M/W_el ≤ f_y/γ_M0", u, RK["fy"], "MPa", "PN-EN 1993-1-1 (6.1) [UPR: przekrój ostrokątny]", nd=0)
        self.wyniki.append(wyn)

    # ---------------------------------------------------------------- stopy werandy: docisk, odrywanie, przemarzanie
    def stopy(self):
        self.stopy_wyn = []
        glab = self.y_okS - self.y_frontW                                 # głębokość dachu werandy (przed okapem domu)
        dz = 0.1 * glab                                                   # strefa krawędzi czołowej (d/10) [UPR]
        xs = [s["xy"][0] for s in self.wer_sl]
        for i, s in enumerate(self.wer_sl):
            sid = s["id"]
            pid = self.podstawa_pod(s)
            p_ = self.podstawy[pid]
            tid = self.trzon_pod(p_["xy"], p_["z_od"])
            fid = tid[:-1]
            e, t = self.stopy_f[fid], self.trzony[tid]
            G, S = self.N_sl[sid]
            Rl = self.R_pomost["PM-3"]
            kx = min(Rl, key=lambda x: abs(x - s["xy"][0]))
            Gl, Ql = Rl[kx]
            zt, D = self.fund_D[fid]
            B, Bt = e["b"], t["b"]
            G_st = 0.144 * (p_["z_do"] - p_["z_od"]) + Bt * Bt * t["h"] * 24.0 + B * B * e["h"] * 24.0
            G_gr = (B * B - Bt * Bt) * max(zt - (e["spod"] + e["h"]), 0.0) * GAM_GRUNT
            Gk = G + Gl + G_st + G_gr
            Vd = GAM_G * Gk + GAM_Q * max(S + PSI0_Q * Ql, PSI0_S * S + Ql)
            sig = Vd / (B * B)
            # odrywanie: c_p,net −1,55, krawędź czołowa −2,06 (audyt, część A) na powierzchni zbierania słupa
            G_top = G - SL_SLUP[0] * SL_SLUP[1] * (s["z_do"] - s["z_od"]) * 4.2
            A_tr = G_top / self.gHW
            lx = ((xs[i + 1] - xs[i]) / 2 if i + 1 < len(xs) else self.x_okW1 - xs[i]) + \
                 ((xs[i] - xs[i - 1]) / 2 if i > 0 else xs[i] - self.x_okW0)
            A_kr = min(lx * dz, A_tr)
            W = QP * (1.55 * A_tr + (2.06 - 1.55) * A_kr)
            T_kotwy = GAM_Q * W - 0.9 * G                                 # połączenie słup ↔ podstawa (łańcuch K-B5)
            N_fund = 0.9 * Gk - GAM_Q * W
            G_wyp = Gk - 10.0 * (B * B * e["h"] + Bt * Bt * max(zt - (e["spod"] + e["h"]), 0) + (B * B - Bt * Bt)
                                 * max(zt - (e["spod"] + e["h"]), 0))      # wypór przy ZWG w poziomie terenu [ZAŁ]
            N_fund_w = 0.9 * G_wyp - GAM_Q * W
            self.stopy_wyn.append(dict(slup=sid, stopa=fid, trzon=tid, podstawa=pid, teren=zt, spod=e["spod"], D=D, Dmin=H_Z,
                                       G=Gk, S=S, Q=Ql, Vd=Vd, sigma=sig, qRd=Q_RD_STOPY, eta=sig / Q_RD_STOPY, A_tr=A_tr,
                                       A_kr=A_kr, W=W, T_kotwy=T_kotwy, N_fund=N_fund, N_fund_w=N_fund_w,
                                       wym=(B, e["h"], Bt, t["h"])))
        self.stopy_fp = []
        Rt = self.R_pomost["PM-2"]
        for fid in sorted((k for k in self.stopy_f if k.startswith("FP")), key=lambda k: int(k[2:])):
            e = self.stopy_f[fid]
            t = self.trzony[fid + "T"]
            c = self.srodek(e)
            kx = min(Rt, key=lambda x: abs(x - c[0]))
            Gl, Ql = Rt[kx]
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
        wyn = Wynik("FS", f"Stopy pod słupami werandy {ozn(w1['wym'][0], w1['wym'][0])} (miarodajna {w1['stopa']} pod {w1['slup']})",
                    f"{ozn(w1['wym'][0], w1['wym'][0])}×{f(w1['wym'][1] * 100, 0)} + trzon {ozn(w1['wym'][2], w1['wym'][2])} [model]",
                    "C25/30", f"V_d = {f(w1['Vd'], 1)} kN (dach + pomost + ciężar własny stopy, trzonu i gruntu); q_Rd = "
                    f"{f(Q_RD_STOPY, 0)} kPa [ZAŁ — brak badań]")
        wyn.warunek("Docisk do podłoża σ_d ≤ q_Rd", w1["sigma"], Q_RD_STOPY, "kPa", "PN-EN 1997-1 [ZAŁ q_Rd]", nd=0)
        wu = min(self.stopy_wyn, key=lambda r: 0.9 * r["G"] / (GAM_Q * r["W"]))
        wyn.warunek(f"Odrywanie stopy {wu['stopa']} (z trzonem i gruntem): 1,5·W↑ ≤ 0,9·G", GAM_Q * wu["W"], 0.9 * wu["G"], "kN",
                    "PN-EN 1990 (UPL), c_p,net −1,55 / −2,06", nd=1)
        G_w = (wu["N_fund_w"] + GAM_Q * wu["W"]) / 0.9
        wyn.warunek(f"Odrywanie {wu['stopa']} przy wyporze (ZWG w poziomie terenu [ZAŁ])", GAM_Q * wu["W"], 0.9 * G_w, "kN",
                    "PN-EN 1990 (UPL)", nd=1)
        wyn.uwagi.append(f"Połączenie słup ↔ podstawa (łańcuch K-B5): T_d = 1,5·W↑ − 0,9·G_dachu do "
                         f"{f(max(r['T_kotwy'] for r in self.stopy_wyn), 1)} kN (§4.2).")
        self.wyniki.append(wyn)
        w2 = max(self.stopy_fp, key=lambda r: r["eta"])
        wyn = Wynik("FP", f"Stopy pod legarem pomostu {ozn(w2['wym'][0], w2['wym'][0])} (miarodajna {w2['stopa']})",
                    f"{ozn(w2['wym'][0], w2['wym'][0])}×{f(w2['wym'][1] * 100, 0)} + trzon {ozn(w2['wym'][2], w2['wym'][2])} [model]",
                    "C25/30", f"V_d = {f(w2['Vd'], 1)} kN (pomost g + q = {f(Q_POMOST, 1)} kN/m², ciężar własny); q_Rd = "
                    f"{f(Q_RD_STOPY, 0)} kPa [ZAŁ]")
        wyn.warunek("Docisk do podłoża σ_d ≤ q_Rd", w2["sigma"], Q_RD_STOPY, "kPa", "PN-EN 1997-1 [ZAŁ q_Rd]", nd=0)
        self.wyniki.append(wyn)

    # ---------------------------------------------------------------- płyta: docisk do XPS
    def xps(self):
        """Naprężenia pod płytą na XPS 300: ściany (obciążenie liniowe) i słupki (siły skupione), rozkład 45° przez
        płytę 20 cm [UPR — płyta sprężysta rozkłada szerzej]; f_cd = 130 kPa [ZAŁ]."""
        qG, qS, _, _ = self.qkr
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
            b_ = szer(w["os"][0] if wid == "S0-03" else ((self.xA + self.x_okW0) / 2, 0.0), wid, T_SZK)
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
        sl_w = [sid for sid, s in self.slupy.items() if s["mat"] in KLASA and set(self.belki_nad(s)) & {self.bPW["id"], self.bPE["id"], self.bPKW["id"]}]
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
        y_mur = min(self.bB2["os"][0][1], self.bB2["os"][1][1])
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
            ("Krokwie werandy", "8×20 co 0,95 m (87 + 8), na murłatach i płatwiach werandy",
             f"warstwa KROKWIE_ODK {f(self.h_kr_w * 100, 0)} cm; murłaty {self.bB2['id']}/{self.bB3['id']}, płatwie "
             f"{self.bPW['id']}/{self.bPE['id']}/{self.bPKW['id']}", "OK" if abs(self.h_kr_w - 0.20) < 1e-6 else "BŁĄD"),
            ("Krokwie koszowe", "kosze W i E (więźba) — przekrój niepodany",
             "warstwa zastępcza połaci (schemat modelu: belki poziome); w §5 przyjęto 2×8×20", "UWAGA"),
            ("Weranda — płatwie", "płatwie na słupach osi B i C, płatew kalenicowa na słupie środkowym (więźba)",
             f"{self.bPW['id']}/{self.bPE['id']} i {self.bPKW['id']} {ozn(self.bPW['b'], self.bPW['h'])} na stolcach "
             f"{', '.join(sl_w)}; końce na wieszakach przy {bS['id']} i {bK['id']}", "OK"),
            ("Weranda — murłaty", "do krawędzi okapu szczytu (więźba)",
             f"{self.bB2['id']}/{self.bB3['id']} od y = {f(y_mur)} (okap y = {f(self.y_frontW)})",
             "OK" if y_mur <= self.y_frontW + 0.1 else "UWAGA"),
            ("Ściana C", "rzut: 6 cm; fundamenty: żebro 24 cm + słupki",
             f"{wc['przegroda']} {f(t_c * 100, 1)} cm (nośna, słupki 14×14, OSB/3 — tarcza) na płycie {pl['id']} bez żebra",
             "zmiana" if t_c > 0.07 else "BŁĄD"),
            ("Słupek pod płatwią N w osi B", "w przekroju — słupek od płatwi do podłogi (oś 6, ściana S0-07)",
             f"brak — {bN['id']} {self.sek(bN)[2]} na podporach A–C–D", "zmiana"),
            ("Płyta fundamentowa", "ŻB 20 cm C25/30, Ø10 co 15 górą i dołem; żebra 25 cm (obwód), 24 cm (oś C), spód −1,16",
             f"{pl['id']} ŻB {f(pl['h'] * 100, 0)} cm ocieplona: XPS 2×10 pod płytą, krawędź XPS, opaska "
             + (f"{f(fo[0]['b'], 2)}×{f(fo[0]['h'], 2)} m" if fo else "—") + f"; spód {f(pl['spod'], 3)}; żebra usunięte "
             "(audyt v0.3: mostek liniowy, ISO 13793)", "zmiana"),
            ("Fundamenty werandy", "bloki 24×24×80 C25/30, spód −1,10 (przekrój)",
             f"stopy {self.stopy_wyn[0]['stopa'][:2]} {ozn(fs['b'], fs['b'])}×{f(fs['h'] * 100, 0)} + trzony {ozn(fst['b'], fst['b'])}, "
             f"spód {f(fs['spod'])}; podstawy stalowe RK 100×100×5; stopy FP {ozn(fp['b'], fp['b'])} pod legarem pomostu",
             "zmiana"),
            ("Okap / kalenica / kąt", "+2,51 / +3,53 / 16°", f"+{f(z_okap)} / +{f(z_kal)} / {f(KAT, 0)}° (WF 80 nad krokwiami, "
             "spód krokwi bez zmian)", "OK" if abs(z_okap - 2.51) < 0.01 and abs(z_kal - 3.53) < 0.01 else "zmiana"),
            ("Dach werandy", "16° (szkic), kosze do kalenicy głównej (więźba)", f"{f(KAT_W, 2)}° — kalenice równe (uwaga w meta modelu)",
             "UWAGA"),
            ("Słupy werandy", "14×14, rozstaw 162 / 109 / 109 / 162 (w świetle), zastrzały",
             "14×14 od +" + f(self.wer_sl[0]["z_od"]) + " na podstawach stalowych, osie "
             + " / ".join(f(d) for d in np.diff([s["xy"][0] for s in self.wer_sl]))
             + "; zastrzały — brak w modelu (wizualizacja; w §5 poz. ZS-1 przyjęte 10×10 [ZAŁ])", "UWAGA"),
            ("Sufit", "płaski +2,70 na dolnej krawędzi płatwi pośrednich",
             f"{st_['id']} +{f(z_suf)} między licami płatwi (y {f(min(ys))}…{f(max(ys))})",
             "OK" if abs(z_suf - 2.70) < 0.01 else "zmiana"),
            ("Komin", "wylot +3,95", f"SL6 do +{f(self.slupy['SL6']['z_do'])}",
             "OK" if self.slupy["SL6"]["z_do"] >= 3.95 - 1e-3 else "UWAGA"),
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
                            f"Miarodajne: {mi[0].split(' ≤')[0].lower()} {mi[1]} > {mi[2]} (η = {pct(w.eta)}).",
                            "Zmienić przekrój / klasę lub schemat podparcia.", f"§5 poz. {w.id}"))
            elif w.eta > 0.9 and w.id in (self.bS["id"], self.bK["id"], self.bN["id"]):
                U(Ustalenie("C", f"`{w.id}` {w.tytul} — mały zapas",
                            f"η = {pct(w.eta)} ({mi[0].split(' ≤')[0].lower()}); wynik zależy od sił w styku z dachem werandy "
                            "(kosze, płatwie werandy) przyjętych w uproszczeniu.",
                            "Potwierdzić w projekcie konstrukcji (model przestrzenny więźby).", f"§5 poz. {w.id}"))
        stopy = self.stopy_wyn + self.stopy_fp
        if any(b["D"] < H_Z - 1e-3 for b in stopy):
            Ds = [b["D"] for b in stopy]
            U(Ustalenie("A", "Stopy werandy powyżej strefy przemarzania",
                        f"D = {f(min(Ds))}…{f(max(Ds))} m < h_z = {f(H_Z)} m (strefa I, teren projektowany).",
                        f"Spód stóp ≤ {f(min(b['teren'] for b in stopy) - H_Z)}.", "§4.1"))
        T = max(self.stopy_wyn, key=lambda r: r["T_kotwy"])
        Nf = min(self.stopy_wyn, key=lambda r: r["N_fund"])
        Nw = min(self.stopy_wyn, key=lambda r: r["N_fund_w"])
        U(Ustalenie("B" if T["T_kotwy"] > 0 else "C", "Ssanie wiatru na dach werandy — łańcuch kotwień (K-B5)",
                    f"c_p,net −1,55 (krawędź czołowa −2,06): W↑ do {f(T['W'], 1)} kN na słup ({T['slup']}, A = {f(T['A_tr'], 2)} m²). "
                    + (f"Ciężar dachu nie równoważy ssania — siła w połączeniu słup ↔ podstawa T_d = {f(T['T_kotwy'], 1)} kN. "
                       if T["T_kotwy"] > 0 else "Ciężar dachu równoważy ssanie (połączenia konstrukcyjnie). ")
                    + f"Stopa z trzonem i gruntem: 0,9·G − 1,5·W↑ ≥ {f(Nf['N_fund'], 1)} kN"
                    + (f"; przy wyporze wody (ZWG w poziomie terenu) {f(Nw['N_fund_w'], 1)} kN." if Nw is not None else "."),
                    "Ciągły łańcuch kotwień: krokiew ↔ murłata/B1 (łączniki krokwiowe), B1 ↔ słup, słup ↔ podstawa "
                    "(trzpień lub blachy z łącznikami na rozciąganie), podstawa ↔ trzon (kotwy wklejane)"
                    + (" — stopa nie wystarcza na odrywanie, powiększyć." if min(Nf["N_fund"], Nw["N_fund_w"]) < 0 else "."),
                    "§4.2"))
        nad = [w for w in self.wyniki if w.id.startswith("N-") and "siła skupiona" in w.nazwa]
        if nad:
            ot = sorted({w.id[2:] for w in nad if "stolec" in w.nazwa})
            ok = sorted({w.id[2:] for w in nad if "stolec" not in w.nazwa})
            U(Ustalenie("B", "Siły skupione na nadprożach",
                        (f"Słupki pod płatwiami wypadają nad otworami {', '.join(ot)} (jak w koncepcji); w modelu stoją na "
                         "nadprożach 14×20 (stolce). " if ot else "")
                        + (f"Nad otworem {', '.join(ok)} opiera się krokiew koszowa. " if ok else "")
                        + "Nadproża w koncepcji niezwymiarowane.",
                        f"Nadproża 14×20 C24 wystarczają (η ≤ {pct(max(w.eta for w in nad))}) — podwójne słupki przy ościeżach, "
                        "połączenie stolca / kosza z nadprożem (kotwy, płytki, wieszak); wrysować w projekcie konstrukcji.", "§5 poz. N-…"))
        wz = sorted({(a, b_, t) for a, b_, t in self.wezly if t == "wieszak na belce"})
        if wz:
            U(Ustalenie("B", "Węzły płatwi werandy z płatwiami głównymi",
                        "Końce płatwi werandy dochodzą do lica płatwi głównych: " + ", ".join(f"{a} → {b_}" for a, b_, _t in wz)
                        + " (różne poziomy spodów, §2). Siły w węzłach — §5 (reakcje).",
                        "Zaprojektować wieszaki stalowe (np. belkowe z blachą ≥ 2 mm, łączniki wg ETA) lub wymiany; "
                        "sprawdzić docisk i rozwarstwienie płatwi głównej od siły z wieszaka.", "§2, §5"))
        U(Ustalenie("B", "Krokwie koszowe — wymiar przyjęty, poza modelem",
                    f"Kosz (rzut {f(float(np.linalg.norm(self.kosz1 - self.kosz0)))} m) opiera się na murłacie S0-01, na płatwi "
                    f"{self.bS['id']} i w styku kalenic. Przy 2×8×20: η = {pct(W['KR-K'].eta)}. Schemat modelu nie opisuje belek "
                    "pochyłych — kosze są w warstwie zastępczej połaci.",
                    "Zwymiarować krokwie koszowe w projekcie konstrukcji (min. 2×8×20 łączone gwoździami/śrubami).", "§5 poz. KR-K"))
        et = max(W[t].eta for t in ("TS-y", "TS-x"))
        U(Ustalenie("A" if et > 1 else "C", "Usztywnienie (tarcze) ścian szkieletowych — OSB/3 15 mm",
                    f"Metoda A (PN-EN 1995-1-1 9.2.4.2), gwoździe {f(GW_D, 1)}×{f(GW_L, 0)} co {f(GW_S * 1000, 0)} mm [ZAŁ]: "
                    f"η = {pct(W['TS-y'].eta)} (szczyty + ściana C) i {pct(W['TS-x'].eta)} (ściany podłużne). "
                    f"Siła w kotwie narożnej do {f(max(t[6] for t in self.tarcze), 1)} kN.",
                    "W PT: rozstaw gwoździ na obwodzie arkuszy, kotwy narożne (hold-down) na końcach pasm, kotwy podwalin "
                    "na ścinanie, tarcza dachu (WF 80 nie jest tarczą — wiatrownice / stężenia połaci).", "§5.6"))
        zs = W["ZS-1"]
        U(Ustalenie("A" if zs.eta > 1 else "B", "Zastrzały werandy — brak w modelu",
                    f"Słupy werandy stoją przegubowo na podstawach stalowych; wzdłuż {self.bB1['id']} bez zastrzałów weranda "
                    f"jest mechanizmem (K-B4). Zastrzały 10×10 w przęsłach skrajnych (geometria z wizualizacji) z siłą "
                    f"H_k = {f(self.zastrz['Hk'], 1)} kN: η = {pct(zs.eta)}; podstawa {W['ST-1'].przekroj}: η = {pct(W['ST-1'].eta)}.",
                    "Dodać zastrzały do modelu (rysunki KD-AR, IFC) i do PT; połączenia zastrzał–słup i zastrzał–belka "
                    "(wręby + śruby/łączniki na rozciąganie przy zmianie kierunku wiatru).", "§5 poz. ZS-1, ST-1"))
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
        if any(k.id in (self.bB2["id"], self.bB3["id"]) and k.status == "UWAGA" for k in self.kontrole if k.grupa == "Belki"):
            R = self.R_bel[self.bB2["id"]]
            k = max(R)
            U(Ustalenie("C", f"Wieszaki {self.bB2['id']}/{self.bB3['id']} przy ścianie S0-01",
                        "Murłaty werandy dochodzą do lica ściany poniżej jej korony — oparcie wyłącznie na łączniku.",
                        "Wieszak stalowy do słupka ściany lub słupek pod belką w ścianie; reakcja "
                        f"G {f(R[k][0], 1)} kN + S {f(R[k][1], 1)} kN.", f"§5 poz. {self.bB2['id']}"))
        U(Ustalenie("B", "Brak danych geotechnicznych, płytka woda gruntowa",
                    f"Opór podłoża pod stopami werandy q_Rd = {f(Q_RD_STOPY, 0)} kPa i XPS na pospółce zagęszczonej przyjęte "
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
        A(f"1. **Model odwzorowuje ustrój nośny z koncepcji.** Dach jest płatwiowo-kleszczowy: płatew kalenicowa {bK['id']}, "
          f"płatwie pośrednie {bS['id']}/{bN['id']} i {n_sl} słupków lub stolców w szczytach i w ścianie C. Na werandzie "
          f"płatwie {self.bPW['id']}/{self.bPE['id']}/{self.bPKW['id']} stoją na stolcach, a murłaty i belka czołowa na słupach. "
          "Każda belka ma w modelu jawnie zapisane podpory. Rysunki, model 3D i IFC wygenerowano ponownie.")
        zle = [w for w in self.wyniki if w.eta > 1]
        st_ = self.raw["stropy"][0]
        z_suf = st_["wierzch"] - st_["grubosc"]
        A(f"2. **Płatwie pośrednie z drewna klejonego {self.sek(bS)[2]} {ozn(bS['b'], bS['h'])} zamiast 12×20 z koncepcji** "
          f"przenoszą przęsło {f(self.xC - self.xA)} m bez słupa w pokoju dziennym (η = {pct(Wd[bS['id']].eta)} / "
          f"{pct(Wd[bN['id']].eta)}). Spód płatwi +{f(bS['spod'], 3)} = sufit +{f(z_suf)}. Płatew kalenicowa "
          f"{ozn(bK['b'], bK['h'])} {self.sek(bK)[2]}: η = {pct(Wd[bK['id']].eta)}. Krokwie: η = {pct(Wd['KR-1'].eta)} "
          f"(dach główny) / {pct(Wd['KR-2'].eta)} (weranda). "
          + ("Wszystkie sprawdzone pozycje spełniają warunki." if not zle else
             "**Niespełnione: " + ", ".join(f"{w.id} {pct(w.eta)}" for w in zle) + ".**"))
        Ds = [b_["D"] for b_ in self.stopy_wyn + self.stopy_fp]
        B_, H_, Bt, _Ht = self.stopy_wyn[0]["wym"]
        A(f"3. **Posadowienie v0.3:** płyta {self.plyta['id']} ocieplona (XPS pod płytą, opaska przeciwmrozowa) — docisk do XPS "
          f"η = {pct(Wd['XPS'].eta)}. Weranda na stopach {ozn(B_, B_)}×{f(H_ * 100, 0)} z trzonami {ozn(Bt, Bt)} "
          f"(spód {f(self.stopy_wyn[0]['spod'])}): D = {f(min(Ds))}…{f(max(Ds))} m "
          + ("≥" if min(Ds) >= H_Z - 1e-3 else "<") + f" h_z = {f(H_Z)} m (teren projektowany, zapas {round((min(Ds) - H_Z) * 100)}–{round((max(Ds) - H_Z) * 100)} cm), docisk "
          f"η = {pct(Wd['FS'].warunki[0][3])} (q_Rd [ZAŁ]), odrywanie od ssania η = {pct(Wd['FS'].warunki[1][3])} "
          f"(przy wyporze wody {pct(Wd['FS'].warunki[2][3])}), stopy pomostu η = {pct(Wd['FP'].eta)}. Tarcze ścian z OSB/3: "
          f"η = {pct(Wd['TS-y'].eta)} / {pct(Wd['TS-x'].eta)}.")
        A(f"4. **Zastrzały werandy nie są elementem modelu** (tylko wizualizacja). Przy przyjętych 10×10 w przęsłach skrajnych "
          f"η = {pct(Wd['ZS-1'].eta)} — trzeba je wprowadzić do modelu i rysunków. W projekcie konstrukcji zostaje też: "
          "węzły (wieszaki płatwi werandy, stolce na nadprożach, łańcuch kotwień na ssanie), krokwie koszowe, kotwy "
          "tarcz i opinia geotechniczna z ZWG (ustalenia B i C).")
        A("")
        A(f"### 1.1 Korekty w modelu w. {meta['wersja']} (audyt przed zgłoszeniem) — wpływ na konstrukcję")
        A("")
        A(f"- Ściana SZ1: płyta WF 160 od zewnątrz zamiast DWD 16, OSB/3 15 mm od wewnątrz jako tarcza, słupki "
          f"{ozn(*SL_STUD)} co ≤ {f(ROZ_SLUPKOW, 3)} m; ciężar z warstw modelu {f(G_SCIANA)} kN/m². Ściana C (SW1) też z OSB/3.")
        A(f"- Dach DSP1: WF 80 nad krokwiami + membrana, kontrłaty 40×60; pokrycie: dachówka ceramiczna płaska zakładkowa "
          f"{f(G_DACHOWKA)} kN/m² (zamiast karpiówki 0,95 kN/m² — wymaga ≈ 30°). Spód krokwi bez zmian; okap "
          f"+{f(float(_POL['N']['z_okap']))}, kalenica +{f(self.dach.z_top(1.0, self.y_kal))}, połacie werandy "
          f"{f(KAT_W, 1)}°. Ciężar dachu: {f(G_DACH, 3)} kN/m² połaci (dom), {f(G_WER, 3)} kN/m² (weranda, okapy).")
        A(f"- Posadowienie: płyta {self.plyta['id']} ŻB {f(self.plyta['h'] * 100, 0)} cm ocieplona (wierzch {f(Z_PLYTA, 3)}, "
          "XPS 2×10, pospółka 30 cm, opaska XPS) zamiast płyty z żebrami — słupki i ściany stoją bezpośrednio na płycie "
          "(§4.3). ±0,00 = 81,80 m n.p.m. (v0.2: 81,55); teren projektowany −0,45.")
        A(f"- Weranda: słupy 14×14 od +{f(self.wer_sl[0]['z_od'])} na podstawach stalowych RK 100×100×5 "
          f"({self.podstawa_pod(self.wer_sl[0])}–{self.podstawa_pod(self.wer_sl[-1])}) z trzonów stóp "
          f"{ozn(B_, B_)} (spód {f(self.stopy_wyn[0]['spod'])}) zamiast bloków; pomost "
          f"{f(self.raw['tarasy'][0]['grubosc'] * 100, 1)} cm na legarach (przedni na wspornikach podstaw, tylny na stopach FP).")
        A("- Stolce nad oknami i drzwiami stoją na nadprożach 14×20 (spód stolca = nadproże + 0,20). Bez zmian w v0.3: "
          "więźba (krokwie 8×20, płatwie, słupki), podpory belek i schemat werandy z wersji 0.2.")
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
        A("## 4. Posadowienie — przemarzanie, stopy werandy, docisk płyty do XPS")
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
        A("### 4.2 Stopy werandy — docisk i odrywanie")
        A("")
        A(f"Docisk: σ_d = V_d / B² ≤ q_Rd = {f(Q_RD_STOPY, 0)} kPa [ZAŁ — brak badań; do potwierdzenia opinią]; V_d — dach "
          f"(łańcuch §5), pomost (g + q = {f(Q_POMOST, 1)} kN/m²), podstawa, trzon, stopa i grunt nad odsadzkami "
          f"({f(GAM_GRUNT, 0)} kN/m³). Odrywanie: ssanie dachu werandy c_p,net = −1,55, w pasie krawędzi czołowej (d/10) "
          f"−2,06 (audyt, część A), q_p = {f(QP, 3)} kN/m², A — powierzchnia zbierania słupa; T_d = 1,5·W↑ − 0,9·G_dachu "
          "(połączenie słup ↔ podstawa), stopa: 0,9·G − 1,5·W↑ (bez i z wyporem wody przy ZWG w poziomie terenu [ZAŁ]).")
        A("")
        A("| Słup | Stopa | D [m] | G_k [kN] | S_k; Q_k [kN] | V_d [kN] | σ_d [kPa] | η | A [m²] | W↑_k [kN] | T_d kotwy [kN] | "
          "0,9G − 1,5W↑ [kN] | z wyporem [kN] |")
        A("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for b in self.stopy_wyn:
            A(f"| {b['slup']} | {b['stopa']} | {f(b['D'])} | {f(b['G'], 1)} | {f(b['S'], 1)}; {f(b['Q'], 1)} | {f(b['Vd'], 1)} | "
              f"{f(b['sigma'], 0)} | {pct(b['eta'])} | {f(b['A_tr'], 2)} | {f(b['W'], 2)} | "
              f"{f(b['T_kotwy'], 1) if b['T_kotwy'] > 0 else '— (docisk)'} | {f(b['N_fund'], 1)} | {f(b['N_fund_w'], 1)} |")
        A("")
        A("| Stopa pod legarem | D [m] | G_k [kN] | Q_k [kN] | V_d [kN] | σ_d [kPa] | η |")
        A("|---|---|---|---|---|---|---|")
        for b in self.stopy_fp:
            A(f"| {b['stopa']} | {f(b['D'])} | {f(b['G'], 1)} | {f(b['Q'], 1)} | {f(b['Vd'], 1)} | {f(b['sigma'], 0)} | {pct(b['eta'])} |")
        A("")
        A("Słupy werandy kotwić do podstaw na rozciąganie (łańcuch K-B5); podstawy — blacha z kotwami wklejanymi w trzonie. "
          "Przekładka z papy pod legarem nie przenosi sił poziomych — kątowniki do trzonów FP.")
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
          f"kosz μ₂ = {f(MU2, 3)} → {f(MU2 * S_K, 3)} kN/m² (PN-EN 1991-1-3 + NA) |")
        A(f"| Wiatr: strefa 1, v_b,0 = {f(V_B0, 0)} m/s, kat. terenu II [ZAŁ] | q_b = {f(QB, 4)}, q_p(3,6 m) = {f(QP, 3)} kN/m² |")
        for n, v in WARSTWY_DACH:
            A(f"| Dach główny: {n} | {f(v, 3)} kN/m² |")
        A(f"| **Dach główny razem** | **{f(G_DACH, 3)} kN/m² połaci = {f(self.gH, 3)} kN/m² rzutu** |")
        for n, v in WARSTWY_WER:
            A(f"| Weranda/okapy: {n} | {f(v, 3)} kN/m² |")
        A(f"| **Weranda razem** | **{f(G_WER, 3)} kN/m² połaci = {f(self.gHW, 3)} kN/m² rzutu** |")
        A(f"| Sufit płaski między płatwiami (boazeria, ruszt, kleszcze) [ZAŁ] | {f(G_SUF)} kN/m² |")
        for n, v in self.wiersze_obc:
            A(f"| {n} | {v} |")
        A("")
        A("Kombinacje PN-EN 1990 + NA: 6.10a (1,35G + 1,5·0,5S), 6.10b (0,85·1,35G + 1,5S); k_mod = 0,6 (G) / 0,8 (G+S, "
          "śnieg zachowawczo średniotrwały) [ZAŁ], γ_M = 1,3 (C24) / 1,25 (GL); k_def = 0,8 (kl. użytk. 2), ψ₂,S = 0. "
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
        A(f"- Weranda: krokwie {ozn(SL_KR[0], self.h_kr_w)} co {f(ROZ_KR_W)} m na murłatach {self.bB2['id']}/{self.bB3['id']}, "
          f"płatwiach {self.bPW['id']}/{self.bPE['id']} i płatwi kalenicowej {self.bPKW['id']}. Płatwie werandy oparto na "
          f"stolcach na belce czołowej {self.bB1['id']} i w ścianie S0-01, a ich końce na wieszakach przy płatwiach "
          f"{bS['id']}/{bK['id']}. Kosze przyjęto z krokwi 2×8×20 [ZAŁ]. Słupy werandy stoją na podstawach stalowych "
          f"(poz. ST-1), usztywnienie wzdłuż {self.bB1['id']} — zastrzały (poz. ZS-1, przyjęte [ZAŁ]); pomost — poz. PM-1…PM-3.")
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
          "(zachowawczo). Tarcza dachu: WF 80 i dachówka nie tworzą tarczy — wiatrownice / stężenia połaci w PT.")
        A("")
        A("### 5.7 Punkty podparcia na ścianach (stolce, końce płatwi, kosze)")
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
        A("W pierwszej wersji modelu trafny był tylko jego wniosek o zbyt płytkich blokach werandy. Skorygowano je w "
          "wersji 0.2, a w wersji 0.3 bloki zastąpiono stopami z trzonami i podstawami stalowymi (§4.2).")
        A("")
        A("## 7. Dalsze kroki")
        A("")
        A("1. Model: dodać zastrzały werandy (płaszczyzna B1 i boczne) — dziś są tylko w wizualizacji; poz. ZS-1 liczona "
          "dla przekroju przyjętego.")
        A("2. Projekt konstrukcji z obliczeniami połączeń:")
        A("   - wieszaki płatwi werandy przy płatwiach głównych;")
        A("   - stolce na nadprożach;")
        A("   - łańcuch kotwień na ssanie: krokwie ↔ B1/murłaty ↔ słupy ↔ podstawy ↔ trzony (§4.2);")
        A("   - kotwy podwalin i kotwy narożne tarcz (§5.6), wsporniki legara przedniego na podstawach;")
        A("   - zastrzały werandy, krokwie koszowe, kleszcze, stężenia połaci.")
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
