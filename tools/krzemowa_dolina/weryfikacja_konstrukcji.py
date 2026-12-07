#!/usr/bin/env python3
"""Weryfikacja spójności konstrukcyjnej — Dom w Krzemowej Dolinie (konstrukcja szkieletowa drewniana).

Trzy poziomy kontroli, jeden raport (``projekt/krzemowa_dolina/konstrukcja/``):

1. **Spójność geometryczna modelu** (automatycznie z ``budynek.yaml`` + ``dzialka.yaml``): oparcia słupów na
   fundamentach, belek na słupach i ścianach, korony ścian pod krokwiami, ściany nośne nad żebrami płyty,
   zasięg murłat pod okapem werandy, punkty podparcia płatwi nad otworami, głębokość posadowienia (przemarzanie).
2. **Zgodność modelu z koncepcją** (skany 11.11.2026: rzut, fundamenty, więźba, przekrój) — ustrój nośny dachu,
   przekroje, rzędne, podparcia.
3. **Orientacyjne sprawdzenie nośności** ustroju z koncepcji (dach płatwiowo-kleszczowy: krokwie 8×20 co 0,89,
   płatew kalenicowa i pośrednie 12×20, słupki na ścianie C; weranda: murłaty i płatwie na słupach 14×14) wg
   PN-EN 1990, PN-EN 1991-1-3/-1-4 (+NA), PN-EN 1995-1-1 (+NA), PN-EN 1997-1 zał. D — belki ciągłe MES (Euler-Bernoulli),
   łańcuch reakcji krokwie → płatwie → słupki → fundamenty.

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
# --- lokalizacja: Lubrza (pow. świebodziński, woj. lubuskie), teren ok. 81–86 m n.p.m. ---
A_NPM = 82.0
S_K = max(0.007 * A_NPM - 1.4, 0.70)       # strefa 1 śniegowa (PN-EN 1991-1-3 NA, rys. NA.1): s_k = 0,007A − 1,4 ≥ 0,70
V_B0 = 22.0                                # strefa 1 wiatrowa (PN-EN 1991-1-4 NA), A ≤ 300 m
H_Z = 0.80                                 # głębokość przemarzania — strefa I (PN-81/B-03020, zachodnia Polska)
QB = 0.5 * 1.25 * V_B0 ** 2 / 1000         # kN/m²
QP = 2.3 * (max(3.6, 2.0) / 10) ** 0.24 * QB   # kat. terenu II [ZAŁ — zachowawczo; polana w lesie: III], z = 3,6 m

KAT = 16.0                                 # połacie główne
KAT_W = 17.552                             # połacie werandy (model)
MU1 = 0.8
MU2 = min(0.8 + 0.8 * ((KAT + KAT_W) / 2) / 30, 1.6)   # kosz (5.3.4)

# --- ciężary warstw [kN/m² połaci] (koncepcja: krokwie 8×20; pokrycie karpiówka) ---
WARSTWY_DACH = [("Dachówka ceramiczna karpiówka (koronkowa) [ZAŁ: 0,95 kN/m²; model: 19·0,03 = 0,57]", 0.95),
                ("Łaty 40×50 co ok. 0,15 + kontrłaty 25×50 co 0,89", 0.04 * 0.05 * 4.2 / 0.15 + 0.025 * 0.05 * 4.2 / 0.89),
                ("Membrana wysokoparoprzepuszczalna", 0.005),
                ("Krokwie 8×20 C24 co 0,89 m", 0.08 * 0.20 * 4.2 / 0.89),
                ("Wełna mineralna 20 cm (ρ ≈ 35 kg/m³)", 0.20 * 0.35),
                ("Folia paroizolacyjna", 0.005),
                ("Ruszt 25×50 co 0,40", 0.025 * 0.05 * 4.2 / 0.40),
                ("Boazeria 15 mm", 0.015 * 4.5)]
WARSTWY_WER = [("Dachówka ceramiczna karpiówka (koronkowa) [ZAŁ]", 0.95),
               ("Łaty + kontrłaty", 0.04 * 0.05 * 4.2 / 0.15 + 0.025 * 0.05 * 4.2 / 0.95),
               ("Membrana", 0.005),
               ("Deskowanie pełne 25 mm (widoczne od spodu)", 0.025 * 5.0),
               ("Krokwie 8×20 C24 co 0,95 m (odkryte)", 0.08 * 0.20 * 4.2 / 0.95)]
G_DACH = sum(v for _, v in WARSTWY_DACH)          # na m² połaci
G_WER = sum(v for _, v in WARSTWY_WER)
G_SUF = 0.12                                       # sufit płaski między płatwiami (boazeria + ruszt + kleszcze) [ZAŁ]
G_SCIANA = 0.45                                    # ściana szkieletowa SZ1 [kN/m²] (boazeria, słupki, wełna, DWD, deska)

# --- materiały drewniane (PN-EN 338, PN-EN 14080) ---
DREWNO = {"C24": dict(fm=24.0, fv=4.0, fc0=21.0, fc90=2.5, E=11000.0, E05=7400.0, rho=4.2, gM=1.3, bc=0.2, kc90=1.5),
          "GL24h": dict(fm=24.0, fv=3.5, fc0=24.0, fc90=2.5, E=11500.0, E05=9600.0, rho=4.2, gM=1.25, bc=0.1, kc90=1.75),
          "GL28h": dict(fm=28.0, fv=3.5, fc0=28.0, fc90=2.5, E=12600.0, E05=10500.0, rho=4.6, gM=1.25, bc=0.1, kc90=1.75)}
KMOD_G, KMOD_S = 0.6, 0.8     # stałe / średniotrwałe (śnieg — zachowawczo średniotrwały) [ZAŁ], kl. użytkowania 1–2
KDEF = 0.8                    # kl. użytkowania 2 (dach wentylowany, weranda) — zachowawczo dla wszystkich elementów dachu
KCR = 0.67
GAM_G, GAM_Q, XI, PSI0_S = 1.35, 1.5, 0.85, 0.5

# --- ustrój dachu wg koncepcji (więźba + przekrój): ---
ROZ_KR, ROZ_KR_W = 0.89, 0.95             # rozstaw krokwi: dach główny 81+8, weranda 87+8 [cm]
D_PLATWI = 1.19                           # płatwie pośrednie ±1,19 m od kalenicy (osie 4 i 6: 191 / 119 / 119 / 191)
SL_KR = (0.08, 0.20)                      # krokwie 8×20 (koncepcja); model: 8×18
SL_PL = (0.12, 0.20)                      # płatwie 12×20 (koncepcja)
SL_KOSZ = (0.16, 0.20)                    # krokiew koszowa 2×(8×20) [ZAŁ — brak w koncepcji]
SL_SLUP = (0.14, 0.14)                    # słupki pod płatwiami, słupy werandy
SL_BELKA = (0.14, 0.20)                   # B1–B3 (model)
SL_NADPR = (0.14, 0.20)                   # nadproża w ścianach szkieletowych [ZAŁ]
ROZ_SLUPKOW = 1.08                        # słupki ścian 14×14 — z udziału drewna 0,13 w warstwie SZKIELET14 (14/0,13)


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


def sprawdz_zginany(wyn: Wynik, rG, rS, b, h, klasa, L_ugiecia, lim_ug, x_wsp=None, cos_a=1.0, wsp_lim=150):
    """Zginanie (6.11), ścinanie (6.13), ugięcie końcowe (7.2) dla przekroju prostokątnego."""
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
    # ugięcie końcowe: w_fin = w_G(1 + k_def) + w_S (ψ2 = 0 dla śniegu, A < 1000 m)
    wG, wS = rG["w"], rS["w"]
    wfin = (wG * (1 + KDEF) + wS) / (cos_a ** 2)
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


def sprawdz_slup(wyn: Wynik, NG, NS, b, h, L, klasa="C24", MG=0.0, MW=0.0):
    """Ściskanie z wyboczeniem (6.23) [+ zginanie od wiatru jako oddziaływanie towarzyszące/wiodące]."""
    m = DREWNO[klasa]
    A, W = b * h, b * h * h / 6
    i_r = min(b, h) / math.sqrt(12)
    lam = L / i_r
    lam_rel = lam / math.pi * math.sqrt(m["fc0"] / m["E05"])
    k = 0.5 * (1 + m["bc"] * (lam_rel - 0.3) + lam_rel ** 2)
    kc = min(1.0, 1 / (k + math.sqrt(k * k - lam_rel ** 2)))
    combos = [(GAM_G * NG, 0.0, KMOD_G),
              (GAM_G * NG + GAM_Q * PSI0_S * NS, GAM_Q * 0.6 * MW, KMOD_S),
              (XI * GAM_G * NG + GAM_Q * NS, GAM_Q * 0.6 * MW, KMOD_S),
              (XI * GAM_G * NG + GAM_Q * PSI0_S * NS, GAM_Q * MW, 0.9)]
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
        self.y_pS, self.y_pN = self.y_kal - D_PLATWI, self.y_kal + D_PLATWI
        self.sl = self.slupy
        self.x_murW = self.belki["B2"]["os"][0][0]
        self.x_murE = self.belki["B3"]["os"][0][0]
        self.y_slW = self.slupy["SL1"]["xy"][1]
        self.x_pW = self.slupy["SL2"]["xy"][0]
        self.x_pE = self.slupy["SL4"]["xy"][0]
        # krawędź kosza W: (x_okW0, y_okS) → (x_kalW, y_kal)
        self.kosz0 = np.array([self.x_okW0, self.y_okS])
        self.kosz1 = np.array([self.x_kalW, self.y_kal])

    # ---------------------------------------------------------------- pomocnicze geometryczne
    def teren(self, xy):
        pts = self.m.dz.teren_punkty()
        from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator
        v = float(LinearNDInterpolator(pts[:, :2], pts[:, 2])(xy[0], xy[1]))
        if v != v:
            v = float(NearestNDInterpolator(pts[:, :2], pts[:, 2])(xy[0], xy[1]))
        return v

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

    def spod_krokwi(self, x, y, h_kr=None):
        """rzędna spodu krokwi w punkcie (x, y) (połać wg modelu, krokiew o wysokości h_kr)."""
        p = self.dach.polac_w(x, y)
        okap = p.id in ("WER-W", "WER-E") or not self.dach.raw["obrys_cieply"] or False
        prz = "DSP2" if p.id in ("WER-W", "WER-E") else "DSP1"
        mat = "KROKWIE_ODK" if prz == "DSP2" else "KROKWIE"
        t = self.t_dach(prz, mat)
        if h_kr is not None:
            t += h_kr - 0.18
        del okap
        return self.dach.z_top(x, y) - t / math.cos(math.radians(p.kat))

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

    # ================================================================ 1. spójność geometryczna modelu
    def kontrole_geometrii(self):
        K = self.kontrole.append
        # 1a. słupy werandy ↔ bloki
        for sid, s in self.slupy.items():
            if s["mat"] != "DREWNO_C24":
                K(Kontrola("Słupy", sid, "Element ustroju?", f"{s['mat']}, z {f(s['z_od'])}…{f(s['z_do'])}",
                           "—", "INFO", "Komin systemowy zapisany jako „słup” — nie jest elementem ustroju nośnego; "
                           "przejście przez połać N wymaga wymianu i odstępu od drewna wg DTR komina."))
                continue
            xy = np.asarray(s["xy"])
            hit = None
            for fid, e in self.fund.items():
                a = np.asarray(e["os"][0])
                bnd = np.asarray(e["os"][1])
                c = (a + bnd) / 2
                if np.linalg.norm(c - xy) < e["b"] / 2:
                    hit = (fid, e)
            if hit is None:
                K(Kontrola("Słupy", sid, "Oparcie na fundamencie", "brak bloku pod słupem", "blok pod słupem", "BŁĄD"))
            else:
                fid, e = hit
                top = e["spod"] + e["h"]
                st = "OK" if abs(top - s["z_od"]) < 0.005 else "BŁĄD"
                K(Kontrola("Słupy", sid, f"Oparcie na bloku {fid}", f"spód słupa {f(s['z_od'])}, wierzch bloku {f(top)}",
                           "równe", st))
        # 1b. słupy ↔ belki (wierzch słupa = spód belki, słup pod osią belki)
        for sid, s in self.slupy.items():
            if s["mat"] != "DREWNO_C24":
                continue
            nad = []
            for bid, b in self.belki.items():
                a, c = np.asarray(b["os"][0]), np.asarray(b["os"][1])
                u = (c - a) / np.linalg.norm(c - a)
                t = float((np.asarray(s["xy"]) - a) @ u)
                d = np.linalg.norm(np.asarray(s["xy"]) - (a + t * u))
                if -0.01 <= t <= np.linalg.norm(c - a) + 0.01 and d < b["b"] / 2 and abs(b["spod"] - s["z_do"]) < 0.005:
                    nad.append(bid)
            K(Kontrola("Słupy", sid, "Element podpierany", ", ".join(nad) or "—",
                       "belka/płatew wg więźby", ("UWAGA" if sid in ("SL2", "SL3", "SL4") else "OK") if nad else "BŁĄD",
                       {"SL2": "Wg więźby słup podpiera też płatew werandy (oś B) — w modelu brak płatwi.",
                        "SL4": "Wg więźby słup podpiera też płatew werandy (oś C) — w modelu brak płatwi.",
                        "SL3": "Wg więźby słup podpiera płatew kalenicową werandy — w modelu brak płatwi."}.get(sid, "")))
        # 1c. belki ↔ podpory (końce)
        for bid, b in self.belki.items():
            a, c = np.asarray(b["os"][0]), np.asarray(b["os"][1])
            top = b["spod"] + b["h"]
            for koniec, p in (("początek", a), ("koniec", c)):
                sl = [sid for sid, s in self.slupy.items() if np.linalg.norm(np.asarray(s["xy"]) - p) < 0.15]
                if sl:
                    K(Kontrola("Belki", bid, f"Podparcie ({koniec})", f"słup {sl[0]} (wysięg {f(np.linalg.norm(np.asarray(self.slupy[sl[0]]['xy']) - p))} m)",
                               "słup/ściana", "OK"))
                    continue
                # przy ścianie?
                sc = None
                for wid, w in self.sciany.items():
                    s0, s1 = (np.asarray(q, float) for q in w["os"])
                    u = (s1 - s0) / np.linalg.norm(s1 - s0)
                    t = float((p - s0) @ u)
                    d = abs(float(cross2(u, p - s0)))
                    if -0.2 <= t <= np.linalg.norm(s1 - s0) + 0.2 and d < 0.2:
                        sc = (wid, w, d)
                if sc:
                    wid, w, d = sc
                    st = "UWAGA" if top < (w.get("z_do") or 0) - 0.01 else "OK"
                    K(Kontrola("Belki", bid, f"Podparcie ({koniec})", f"lico ściany {wid} (wierzch belki {f(top, 3)} < korona {f(w['z_do'], 3)})",
                               "oparcie na koronie lub łącznik", st,
                               "Belka dochodzi do lica ściany poniżej jej korony — oparcie tylko przez wieszak/łącznik stalowy "
                               "do słupka ściany (lub słupek w ścianie pod belką); do zaprojektowania."))
                else:
                    K(Kontrola("Belki", bid, f"Podparcie ({koniec})", "brak", "słup/ściana", "BŁĄD"))
        # 1d. murłaty werandy ↔ okap frontowy
        for bid in ("B2", "B3"):
            b = self.belki[bid]
            y_end = min(b["os"][0][1], b["os"][1][1])
            st = "UWAGA" if y_end > self.y_frontW + 0.1 else "OK"
            K(Kontrola("Belki", bid, "Zasięg murłaty pod okapem szczytu werandy",
                       f"koniec y = {f(y_end)}; okap y = {f(self.y_frontW)}", "do krawędzi okapu (więźba)", st,
                       "Krokwie skrajne (szczytowe) werandy nie mają oparcia — murłaty i płatwie werandy wysunąć "
                       f"o {f(y_end - self.y_frontW)} m przed słupy (jak na rysunku więźby)."))
        # 1e. ściany ↔ żebra płyty
        for wid, w in self.sciany.items():
            nosna = self.prz[w["przegroda"]]["typ"] == "sciana_zewn" or wid == "S0-05"
            if not nosna:
                continue
            a, c = (np.asarray(p, float) for p in w["os"])
            L = np.linalg.norm(c - a)
            u = (c - a) / L
            hit = None
            for fid, e in self.fund.items():
                fa, fc = np.asarray(e["os"][0]), np.asarray(e["os"][1])
                if np.linalg.norm(fc - fa) < 0.5:
                    continue
                d0 = abs(float(cross2(u, fa - a)))
                d1 = abs(float(cross2(u, fc - a)))
                if d0 < 0.06 and d1 < 0.06:
                    t0, t1 = sorted([float((fa - a) @ u), float((fc - a) @ u)])
                    if t0 <= 0.01 and t1 >= L - 0.01:
                        hit = (fid, e, max(d0, d1))
            if hit:
                fid, e, d = hit
                K(Kontrola("Fundamenty", wid, "Ściana nośna nad żebrem płyty", f"{fid} {f(e['b'])}×{f(e['h'])} m, mimośród osi {f(d * 100, 1)} cm",
                           "żebro pod całą długością", "OK"))
            else:
                K(Kontrola("Fundamenty", wid, "Ściana nośna nad żebrem płyty", "brak", "żebro", "BŁĄD"))
        # 1f. ściana C — grubość a słupki pod płatwiami
        w = self.sciany["S0-05"]
        t = sum(x["d"] for x in self.prz[w["przegroda"]]["warstwy"])
        tk = [x["d"] for x in self.prz[w["przegroda"]]["warstwy"] if x.get("konstrukcyjna")][0]
        K(Kontrola("Ściany", "S0-05", "Ściana w osi C jako podpora płatwi (słupki wg fundamentów koncepcji)",
                   f"{w['przegroda']}: {f(t * 100, 0)} cm, stelaż {f(tk * 1000, 0)} mm",
                   f"słupki ≥ {f(SL_SLUP[0] * 100, 0)}×{f(SL_SLUP[1] * 100, 0)} cm w ścianie", "BŁĄD",
                   "Żebro F5 i dwa słupki na rzucie fundamentów wskazują ścianę nośną, a ściana w modelu (i na rzucie "
                   "koncepcji) ma 6 cm — słupek 14×14 się nie mieści. Ścianę C pogrubić do ≥ 16–17 cm lub słupki zostawić "
                   "widoczne (do decyzji architektonicznej)."))
        w = self.sciany["S0-07"]
        K(Kontrola("Ściany", "S0-07", "Ściana pod płatwią N (oś 6) — słupek w przekroju koncepcji",
                   f"{w['przegroda']}: 6 cm, brak żebra pod ścianą", "słupek ≥ 14×14", "UWAGA",
                   "Płatew pośrednia N leży nad ścianą S0-07 (y = 4,19); słupek pod płatwią wymaga grubszej ściany; "
                   "obciążenie punktowe ok. 10–15 kN przekazane na płytę 20 cm (bez żebra) — do sprawdzenia na przebicie."))
        # 1g. korony ścian okapowych ↔ spód krokwi (8×18 model i 8×20 koncepcja)
        for wid in ("S0-01", "S0-03"):
            w = self.sciany[wid]
            a = np.asarray(w["os"][0], float)
            ysgn = -1 if wid == "S0-01" else 1
            y_zew = a[1] + ysgn * 0.129
            y_wew = a[1] - ysgn * 0.091
            xs = 0.3 if wid == "S0-03" else 0.3
            z18 = min(self.spod_krokwi(xs, y_zew), self.spod_krokwi(xs, y_wew))
            z20 = min(self.spod_krokwi(xs, y_zew, 0.20), self.spod_krokwi(xs, y_wew, 0.20))
            K(Kontrola("Dach/ściany", wid, "Korona ściany okapowej pod krokwiami",
                       f"korona {f(w['z_do'], 3)}; spód krokwi 8×18: {f(z18, 3)}; 8×20: {f(z20, 3)}",
                       "korona ≤ spód krokwi (murłata)", "OK" if w["z_do"] <= z18 + 0.003 else "BŁĄD",
                       "" if w["z_do"] <= z20 + 0.003 else
                       f"Po zmianie krokwi na 8×20 (koncepcja) korona ściany koliduje z krokwią o {f((w['z_do'] - z20) * 1000, 0)} mm "
                       "— obniżyć koronę/murłatę albo podnieść okap (rzędna +2,51)."))
        # 1h. ściany szczytowe — profil korony ↔ spód połaci
        for wid in ("S0-02", "S0-04"):
            w = self.sciany[wid]
            a, c = (np.asarray(p, float) for p in w["os"])
            L = np.linalg.norm(c - a)
            u = (c - a) / L
            worst = 0.0
            for s, z in w["profil_gorny"]:
                if not (0 <= s <= L):
                    continue
                p = a + s * u
                zs = self.dach.z_spod(p[0] - 0.1 * np.sign(a[0] - 4.0) * 0 + (0.05 if a[0] < 4 else -0.05), p[1])
                worst = max(worst, z - zs)
            K(Kontrola("Dach/ściany", wid, "Profil korony szczytu ↔ spód połaci (z wykończeniem)",
                       f"maks. przekroczenie {f(worst * 1000, 0)} mm", "≤ 0", "OK" if worst <= 0.005 else "UWAGA"))
        # 1i. weranda: wierzch belek ↔ spód krokwi werandy
        for bid in ("B2", "B3"):
            b = self.belki[bid]
            x = b["os"][0][0]
            y = -1.2
            top = b["spod"] + b["h"]
            z18 = self.spod_krokwi(x, y)
            z20 = self.spod_krokwi(x, y, 0.20)
            st = "OK" if top <= z18 + 0.003 else "BŁĄD"
            K(Kontrola("Dach/weranda", bid, "Wierzch murłaty werandy ↔ spód krokwi",
                       f"wierzch {f(top, 3)}; spód krokwi 8×18: {f(z18, 3)}; 8×20: {f(z20, 3)}", "wierzch ≤ spód krokwi", st,
                       "" if top <= z20 + 0.003 else
                       f"Przy krokwiach 8×20 kolizja {f((top - z20) * 1000, 0)} mm — obniżyć słupy/belki werandy o tyle "
                       "(lub wcięcie krokwi na murłacie)."))
        # 1j. sufit płaski ↔ dach
        st = self.raw["stropy"][0]
        ys = [p[1] for p in st["obrys"]]
        zsuf = st["wierzch"] - st["grubosc"]
        zs = self.dach.z_spod(1.0, min(ys) - 0.002)
        K(Kontrola("Dach/sufit", st["id"], "Krawędź sufitu płaskiego ↔ skos (spód wykończenia)",
                   f"spód sufitu {f(zsuf, 3)}; skos przy krawędzi {f(zs, 3)}", "styk", "OK" if abs(zs - zsuf) < 0.02 else "UWAGA"))
        K(Kontrola("Dach/sufit", st["id"], "Szerokość sufitu płaskiego ↔ płatwie pośrednie (koncepcja)",
                   f"model y {f(min(ys))}…{f(max(ys))} ({f(max(ys) - min(ys))} m)",
                   f"koncepcja: między płatwiami y {f(self.y_pS)}…{f(self.y_pN)} (spód płatwi +2,70)", "UWAGA",
                   "W koncepcji sufit płaski mocowany do dolnej krawędzi płatwi pośrednich; w modelu sufit na jętkach jest "
                   "szerszy o ok. 0,7 m z każdej strony — przy płatwiach 12×20 będą one widoczne pod skosem (+2,72…+2,92)."))
        # 1k. kalenice i kosze
        zk = self.dach.z_top(self.xA + 1.0, self.y_kal)
        zkw = self.dach.z_top(self.x_kalW, self.y_slW)
        K(Kontrola("Dach", "DS1", "Kalenica główna = kalenica werandy (kosze schodzą do punktu)",
                   f"{f(zk, 3)} / {f(zkw, 3)}", "równe", "OK" if abs(zk - zkw) < 0.005 else "BŁĄD"))
        # 1l. komin — wylot nad kalenicą (PN-89/B-10425 p. 3.3: dach > 12°, pokrycie niepalne)
        k = self.slupy["SL6"]
        d = abs(k["xy"][1] - self.y_kal)
        if d < 1.5:
            wym, ok = zk + 0.30, k["z_do"] >= zk + 0.30
        else:
            wym = zk - (d * math.tan(math.radians(12)))
            ok = k["z_do"] >= wym
        K(Kontrola("Komin", "SL6", "Wylot komina względem kalenicy (dach > 12°)",
                   f"wylot {f(k['z_do'])}, odl. od kalenicy {f(d)} m", f"≥ {f(wym)}", "OK" if ok else "BŁĄD",
                   "Odległość od kalenicy tylko o 7,5 cm większa niż 1,5 m — przy przesunięciu komina bliżej kalenicy "
                   "wymóg rośnie do +3,84." if 1.5 <= d < 1.6 else ""))
        # 1m. taras ↔ bloki
        t = self.raw["tarasy"][0]
        top_bl = self.fund["FB1a"]["spod"] + self.fund["FB1a"]["h"]
        K(Kontrola("Weranda", t["id"], "Spód pomostu ↔ wierzch bloków",
                   f"pomost {f(t['rzedna'])}…{f(t['rzedna'] - t['grubosc'])}; bloki {f(top_bl)}",
                   "legary 10×10 + papa na blokach", "UWAGA" if abs(t["rzedna"] - t["grubosc"] - top_bl) > 0.02 else "OK",
                   "Opis nawierzchni (2,5 + 5 + 10 = 17,5 cm) nie zgadza się z grubością pomostu w modelu (15 cm) ani z "
                   "przekrojem koncepcji (spód konstrukcji −0,17, bloki do −0,30)."))

    # ================================================================ 2. fundamenty — przemarzanie
    def kontrole_fundamentow(self):
        K = self.kontrole.append
        self.fund_D = {}
        for fid, e in self.fund.items():
            a, c = np.asarray(e["os"][0]), np.asarray(e["os"][1])
            L = np.linalg.norm(c - a)
            pts = [a + t * (c - a) for t in np.linspace(0, 1, max(2, int(L / 0.5) + 1))]
            # teren po stronie zewnętrznej (żebra obwodowe) lub przy bloku
            zt = []
            for p in pts:
                n = np.array([0.0, 0.0])
                if L > 0.5:
                    u = (c - a) / L
                    n = np.array([u[1], -u[0]]) * 0.6
                    cen = np.array([self.xD / 2, self.y7 / 2])
                    if (p + n - cen) @ (p - cen) < (p - cen) @ (p - cen):
                        n = -n
                zt.append(self.teren(p + n))
            zmin = min(zt)
            D = zmin - e["spod"]
            wewn = fid == "F5"
            self.fund_D[fid] = (zmin, D)
            if wewn:
                K(Kontrola("Przemarzanie", fid, "Żebro wewnętrzne (pod ścianą C)", f"spód {f(e['spod'])}", "w obrysie ogrzewanym",
                           "OK"))
                continue
            st = "OK" if D >= H_Z - 1e-3 else "BŁĄD"
            K(Kontrola("Przemarzanie", fid, f"Głębokość posadowienia D ≥ h_z = {f(H_Z)} m (strefa I)",
                       f"teren {f(zmin)}, spód {f(e['spod'])} → D = {f(D)} m", f"≥ {f(H_Z)} m", st,
                       ("Zapas tylko " + f((D - H_Z) * 100, 0) + " cm — przy niwelacji terenu nie obniżać go przy budynku."
                        if st == "OK" and D - H_Z < 0.05 else "")))

    # ================================================================ 3. statyka (koncepcja)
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
        sgn = 1 if x_kal > x_ok else -1
        # współrzędna wzdłuż połaci s = |x − x_ok| / cos α; obciążenie prostopadłe q⊥ = q_h·cos²α
        pod = sorted(abs(p - x_ok) / ca for p in podpory)
        Ls = abs(x_kal - x_ok) / ca
        bel = Belka(0.0, Ls, pod, EI)
        rG = bel.licz(lambda x: g * roz * ca * ca * np.ones_like(x) + b * h * 4.2 * 0 * x)
        rS = bel.licz(lambda x: s * roz * ca * ca * np.ones_like(x))
        wyn = Wynik(pid, nazwa, f"{f(b * 100, 0)}×{f(h * 100, 0)} cm co {f(roz)} m", klasa,
                    "belka ciągła: " + " | ".join(f(abs(p - x_ok), 2) for p in sorted(podpory, key=lambda p: abs(p - x_ok)))
                    + f" (rzut od okapu), α = {f(alfa, 1)}°")
        # wspornik okapu: od 0 do pierwszej podpory
        sprawdz_zginany(wyn, rG, rS, b, h, klasa, max(np.diff([0] + pod)[1:]) * ca if len(pod) > 1 else Ls * ca, lim,
                        x_wsp=(pod[0], 0.0), cos_a=1.0)
        # reakcje pionowe (R⊥ / cos α ≈ pionowa składowa na podporę) — w układzie rzutu
        RG = {p: rG["R"][abs(p - x_ok) / ca] / ca for p in podpory}
        RS = {p: rS["R"][abs(p - x_ok) / ca] / ca for p in podpory}
        wyn.reakcje = {f"x/y = {f(p)}": (RG[p], RS[p]) for p in podpory}
        self.wyniki.append(wyn)
        del sgn
        return RG, RS, wyn

    def statyka(self):
        self.obciazenia()
        # ---------------- krokwie dachu głównego (strona S; N symetrycznie)
        RG, RS, _ = self.krokiew("KR-1", "Krokiew dachu głównego (koncepcja 8×20)", self.y_okS,
                                  [self.y2, self.y_pS, self.y_kal], self.y_kal, ROZ_KR, self.gH, self.sH, KAT, SL_KR)
        self.R_kr = (RG, RS)
        # wariant modelu 8×18 (porównanie)
        self.krokiew("KR-1a", "Krokiew 8×18 (model) w ustroju z koncepcji", self.y_okS, [self.y2, self.y_pS, self.y_kal],
                     self.y_kal, ROZ_KR, self.gH, self.sH, KAT, (0.08, 0.18))
        # ---------------- krokwie werandy (strona W; E symetrycznie)
        RGw, RSw, _ = self.krokiew("KR-2", "Krokiew werandy 8×20", self.x_okW0, [self.x_murW, self.x_pW, self.x_kalW],
                                   self.x_kalW, ROZ_KR_W, self.gHW, self.sH, KAT_W, SL_KR)
        self.R_krw = (RGw, RSw)
        mur, pS, kal = self.y2, self.y_pS, self.y_kal
        qG = {k: RG[k] / ROZ_KR for k in (mur, pS, kal)}
        qS = {k: RS[k] / ROZ_KR for k in (mur, pS, kal)}
        qGw = {k: RGw[k] / ROZ_KR_W for k in (self.x_murW, self.x_pW, self.x_kalW)}
        qSw = {k: RSw[k] / ROZ_KR_W for k in (self.x_murW, self.x_pW, self.x_kalW)}
        self.qkr = (qG, qS, qGw, qSw)
        self.wiersze_obc += [
            ("Krokwie dachu głównego → murłata / płatew pośrednia / płatew kalenicowa (jedna strona)",
             f"G: {f(qG[mur])} / {f(qG[pS])} / {f(qG[kal])}; S: {f(qS[mur])} / {f(qS[pS])} / {f(qS[kal])} kN/m"),
            ("Krokwie werandy → murłata B2 / płatew werandy / płatew kalenicowa werandy (jedna strona)",
             f"G: {f(qGw[self.x_murW])} / {f(qGw[self.x_pW])} / {f(qGw[self.x_kalW])}; "
             f"S: {f(qSw[self.x_murW])} / {f(qSw[self.x_pW])} / {f(qSw[self.x_kalW])} kN/m")]

        # ---------------- krokiew koszowa W
        self.kosz()
        # ---------------- weranda: murłata B2, płatew werandy, płatew kalenicowa werandy, B1
        self.weranda()
        # ---------------- płatwie dachu głównego
        self.platwie()
        # ---------------- słupy, nadproża, ściany, fundamenty
        self.slupki()
        self.nadproza()
        self.sciany_wiatr()
        self.bloki()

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

        def L_wer(s):           # krokwie kulawki werandy (od kosza do murłaty B2 / płatwi / kalenicy werandy)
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
                    f"rzut {f(Lp)} m, α = {f(alfa, 1)}°; podpory: murłata ściany S0-01 (s = {f(s_mur)}), płatew pośrednia S "
                    f"(s = {f(s_pl)}), styk kalenic (s = {f(Lp)}); obciążenie od krokwi kulawek obu połaci, śnieg μ₂ = {f(MU2)}")
        sprawdz_zginany(wyn, rG, rS, b, h, "C24", (s_pl - s_mur), 200, x_wsp=(s_mur / ca, 0.0))
        R = {k: (rG["R"][k] / ca, rS["R"][k] / ca) for k in rG["R"]}
        ks = sorted(R)
        self.R_kosz = {"mur": R[ks[0]], "pl": R[ks[1]], "kal": R[ks[2]]}
        self.x_kosz_mur = p0[0] + s_mur * ux
        self.x_kosz_pl = p0[0] + s_pl * ux
        wyn.reakcje = {f"murłata S0-01 (x = {f(self.x_kosz_mur)})": self.R_kosz["mur"],
                       f"płatew S (x = {f(self.x_kosz_pl)})": self.R_kosz["pl"],
                       f"styk kalenic (x = {f(self.x_kalW)})": self.R_kosz["kal"]}
        wyn.uwagi.append("Wymiar krokwi koszowej nie wynika z koncepcji — przyjęto 2×8×20 [ZAŁ]. Obciążenie od krokwi "
                         "kulawek jako połowa ich rozpiętości do najbliższej podpory [UPR].")
        self.wyniki.append(wyn)

    # ---------------------------------------------------------------- weranda
    def weranda(self):
        qG, qS, qGw, qSw = self.qkr
        b, h = SL_BELKA
        bp, hp = SL_PL
        yF = self.y_frontW
        y_wall = self.y2 - 0.129        # lico ściany S0-01
        y_sl = self.y_slW
        # B2 — murłata werandy (oś x_murW): wspornik od okapu frontowego (koncepcja), słup SL1, wieszak przy ścianie
        y_k = self.kosz_y(self.x_murW)          # koniec połaci werandy nad murłatą
        EI = DREWNO["C24"]["E"] * 1000 * b * h ** 3 / 12
        bel = Belka(yF, y_wall, [y_sl, y_wall], EI)

        def zakres(y0, y1, v):
            return lambda y: np.where((y >= y0) & (y <= y1), v, 0.0) + 0 * y

        sw = b * h * 4.2
        rG = bel.licz(lambda y: zakres(yF, y_k, qGw[self.x_murW])(y) + sw)
        rS = bel.licz(zakres(yF, y_k, qSw[self.x_murW]))
        wyn = Wynik("B2", "B2/B3 Murłata werandy (wysunięta do okapu szczytu)", "14×20 cm (model)", "C24",
                    f"wspornik {f(y_sl - yF)} m | przęsło {f(y_wall - y_sl)} m (słup SL1 → wieszak przy ścianie S0-01)")
        sprawdz_zginany(wyn, rG, rS, b, h, "C24", y_wall - y_sl, 200, x_wsp=(y_sl, yF))
        self.R_B2 = {"SL1": (rG["R"][y_sl], rS["R"][y_sl]), "sciana": (rG["R"][y_wall], rS["R"][y_wall])}
        wyn.reakcje = {"słup SL1": self.R_B2["SL1"], "wieszak przy S0-01": self.R_B2["sciana"]}
        self.wyniki.append(wyn)

        # płatew werandy (oś x_pW): okap frontowy | SL2 | stolec na S0-01 (y = 0) | oparcie na płatwi pośredniej S
        y_k = self.kosz_y(self.x_pW)            # koniec połaci werandy nad płatwią (kosz)
        EI = DREWNO["C24"]["E"] * 1000 * bp * hp ** 3 / 12
        bel = Belka(yF, self.y_pS, [y_sl, self.y2, self.y_pS], EI)
        sw = bp * hp * 4.2
        # kulawki między koszem a płatwią krótsze: współczynnik redukcji reakcji ~ (L_kulawki + L2)/(L1 + L2)
        L1, L2 = self.x_pW - self.x_murW, self.x_kalW - self.x_pW

        def red(y):
            xk = np.clip(self.kosz_x(np.clip(y, self.y_okS, self.y_kal)), self.x_okW0, self.x_pW)
            Lk = np.where(y < self.kosz_y(self.x_murW), L1, self.x_pW - xk)
            return (Lk + L2) / (L1 + L2)

        rG = bel.licz(lambda y: np.where(y <= y_k, qGw[self.x_pW] * red(y), 0.0) + sw)
        rS = bel.licz(lambda y: np.where(y <= y_k, qSw[self.x_pW] * red(y), 0.0))
        wyn = Wynik("PW", "PW Płatew werandy (osie B i C, na słupach SL2/SL4)", "12×20 cm [ZAŁ: jak płatwie główne]", "C24",
                    f"wspornik {f(y_sl - yF)} | SL2 → stolec na S0-01: {f(self.y2 - y_sl)} | → płatew pośrednia S: "
                    f"{f(self.y_pS - self.y2)} m [ZAŁ: oparcie na wieszaku]")
        sprawdz_zginany(wyn, rG, rS, bp, hp, "C24", self.y2 - y_sl, 200, x_wsp=(y_sl, yF))
        self.R_PW = {"SL": (rG["R"][y_sl], rS["R"][y_sl]), "stolec": (rG["R"][self.y2], rS["R"][self.y2]),
                     "pS": (rG["R"][self.y_pS], rS["R"][self.y_pS])}
        wyn.reakcje = {"słup SL2 (SL4)": self.R_PW["SL"], "stolec na S0-01": self.R_PW["stolec"],
                       "płatew pośrednia S": self.R_PW["pS"]}
        wyn.uwagi.append("Koncepcja nie pokazuje, gdzie kończą się płatwie werandy za ścianą S0-01 — przyjęto oparcie "
                         "na płatwi pośredniej S (wymian/wieszak). Różnica poziomów: wierzch płatwi werandy ok. +2,84, "
                         "spód płatwi pośredniej S ok. +2,72 — wymaga rozwiązania węzła (np. płatew werandy pod płatwią S).")
        self.wyniki.append(wyn)

        # płatew kalenicowa werandy (x = 4,371): okap | SL3 | stolec na S0-01 (nad drzwiami) | styk z kalenicą główną
        x = self.x_kalW
        bel = Belka(yF, self.y_kal, [y_sl, self.y2, self.y_kal], EI)
        y_pk = self.kosz_y(self.x_pW)

        def q_kal(qv, y):
            xk = self.kosz_x(np.clip(y, self.y_okS, self.y_kal))
            jack = np.clip(x - xk, 0, None) / 2 * (qv / (qv / 1.0)) if False else None
            del jack
            return np.where(y <= y_pk, 2 * qv, 0.0)

        gHW, sH = self.gHW, self.sH
        rG = bel.licz(lambda y: q_kal(qGw[x], y) + np.where(y > y_pk, 2 * gHW * np.clip(x - self.kosz_x(np.clip(y, self.y_okS, self.y_kal)), 0, None) / 2, 0.0) + sw)
        rS = bel.licz(lambda y: q_kal(qSw[x], y) + np.where(y > y_pk, 2 * sH * np.clip(x - self.kosz_x(np.clip(y, self.y_okS, self.y_kal)), 0, None) / 2, 0.0))
        wyn = Wynik("PKW", "PKW Płatew kalenicowa werandy (x = 4,37)", "12×20 cm [ZAŁ]", "C24",
                    f"wspornik {f(y_sl - yF)} | SL3 → stolec na S0-01 (nad drzwiami O0-02): {f(self.y2 - y_sl)} | → styk z "
                    f"płatwią kalenicową główną: {f(self.y_kal - self.y2)} m")
        sprawdz_zginany(wyn, rG, rS, bp, hp, "C24", self.y_kal - self.y2, 200, x_wsp=(y_sl, yF))
        self.R_PKW = {"SL3": (rG["R"][y_sl], rS["R"][y_sl]), "stolec": (rG["R"][self.y2], rS["R"][self.y2]),
                      "kal": (rG["R"][self.y_kal], rS["R"][self.y_kal])}
        wyn.reakcje = {"słup SL3": self.R_PKW["SL3"], "stolec nad drzwiami O0-02": self.R_PKW["stolec"],
                       "płatew kalenicowa główna (x = 4,37)": self.R_PKW["kal"]}
        self.wyniki.append(wyn)

        # B1 — belka czołowa (pod szczytem werandy)
        bb = self.belki["B1"]
        x0, x1 = bb["os"][0][0], bb["os"][1][0]
        posts = sorted(self.slupy[k]["xy"][0] for k in ("SL1", "SL2", "SL3", "SL4", "SL5"))
        EI = DREWNO["C24"]["E"] * 1000 * b * h ** 3 / 12
        bel = Belka(x0, x1, posts, EI)
        z_b = bb["spod"] + bb["h"]

        def h_szczytu(xv):
            return np.clip(np.array([self.spod_krokwi(min(max(t, self.x_okW0 + 0.01), self.x_okW1 - 0.01), self.y_frontW + 0.3)
                                     for t in np.atleast_1d(xv)]) - z_b, 0, None)

        rG = bel.licz(lambda xv: 0.30 * h_szczytu(xv) + b * h * 4.2)
        rS = bel.licz(lambda xv: 0 * xv)
        wyn = Wynik("B1", "B1 Belka czołowa werandy (pod szczytem SZ-WER)", "14×20 cm (model)", "C24",
                    "belka ciągła na SL1…SL5 (przęsła " + " | ".join(f(d) for d in np.diff(posts)) + " m); ciężar szczytu 0,30 kN/m² [ZAŁ]")
        sprawdz_zginany(wyn, rG, rS, b, h, "C24", max(np.diff(posts)), 300)
        self.R_B1 = {p: (rG["R"][p], 0.0) for p in posts}
        self.wyniki.append(wyn)

    # ---------------------------------------------------------------- płatwie główne
    def platwie(self):
        qG, qS, _, _ = self.qkr
        b, h = SL_PL
        EI = DREWNO["C24"]["E"] * 1000 * b * h ** 3 / 12
        sw = b * h * 4.2
        x0, x1 = self.x_ok0, self.x_ok1
        xW, xE = self.x_kosz_pl, 2 * self.x_kalW - self.x_kosz_pl
        xmW = self.x_kosz_mur
        mur, pS, kal = self.y2, self.y_pS, self.y_kal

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

        sufit = lambda x: np.where((x > self.xA) & (x < self.xD), G_SUF * D_PLATWI / 2 + G_SUF * (self.y_pS - self.y2) * 0, 0.0)
        # --- płatew pośrednia S
        bel = Belka(x0, x1, [self.xA, self.xC, self.xD], EI)
        PG = [(xW, self.R_kosz["pl"][0]), (xE, self.R_kosz["pl"][0]),
              (self.x_pW, self.R_PW["pS"][0]), (self.x_pE, self.R_PW["pS"][0])]
        PS = [(xW, self.R_kosz["pl"][1]), (xE, self.R_kosz["pl"][1]),
              (self.x_pW, self.R_PW["pS"][1]), (self.x_pE, self.R_PW["pS"][1])]
        rG = bel.licz(lambda x: kulawka_pS(x, qG[pS]) + sufit(x) + sw, PG)
        rS = bel.licz(lambda x: kulawka_pS(x, qS[pS]), PS)
        wyn = Wynik("PS", "PS Płatew pośrednia S (oś 4)", "12×20 cm (koncepcja)", "C24",
                    f"podpory: szczyt A (x = 0) | słupek w ścianie C (x = {f(self.xC)}) | szczyt D (x = {f(self.xD)}); "
                    f"przęsła {f(self.xC - self.xA)} / {f(self.xD - self.xC)} m; siły skupione: kosze (x = {f(xW)}, {f(xE)}), "
                    f"płatwie werandy (x = {f(self.x_pW)}, {f(self.x_pE)})")
        sprawdz_zginany(wyn, rG, rS, b, h, "C24", self.xC - self.xA, 200, x_wsp=(self.xA, x0))
        self.R_PS = {k: (rG["R"][k], rS["R"][k]) for k in rG["R"]}
        wyn.reakcje = {f"x = {f(k)}": v for k, v in self.R_PS.items()}
        self.wyniki.append(wyn)
        self.platew_wariant("PS", lambda x: kulawka_pS(x, qG[pS]) + sufit(x), lambda x: kulawka_pS(x, qS[pS]), PG, PS)

        # --- płatew kalenicowa
        bel = Belka(x0, x1, [self.xA, self.xC, self.xD], EI)
        Pk_G = self.R_PKW["kal"][0] + 2 * self.R_kosz["kal"][0]
        Pk_S = self.R_PKW["kal"][1] + 2 * self.R_kosz["kal"][1]
        rG = bel.licz(lambda x: qG[kal] + kulawka_kal(x, qG[kal], self.gH) + sw, [(self.x_kalW, Pk_G)])
        rS = bel.licz(lambda x: qS[kal] + kulawka_kal(x, qS[kal], self.sH), [(self.x_kalW, Pk_S)])
        wyn = Wynik("PK", "PK Płatew kalenicowa (oś 5)", "12×20 cm (koncepcja)", "C24",
                    f"podpory jak PS; siła skupiona w styku kalenic x = {f(self.x_kalW)}: płatew werandy + 2 kosze "
                    f"(G {f(Pk_G, 1)} kN, S {f(Pk_S, 1)} kN)")
        sprawdz_zginany(wyn, rG, rS, b, h, "C24", self.xC - self.xA, 200, x_wsp=(self.xA, x0))
        self.R_PK = {k: (rG["R"][k], rS["R"][k]) for k in rG["R"]}
        wyn.reakcje = {f"x = {f(k)}": v for k, v in self.R_PK.items()}
        self.wyniki.append(wyn)
        self.platew_wariant("PK", lambda x: qG[kal] + kulawka_kal(x, qG[kal], self.gH),
                            lambda x: qS[kal] + kulawka_kal(x, qS[kal], self.sH), [(self.x_kalW, Pk_G)], [(self.x_kalW, Pk_S)])

        # --- płatew pośrednia N (podparcie dodatkowo na ścianie S0-07 / S0-08: x = B)
        bel = Belka(x0, x1, [self.xA, self.xB, self.xC, self.xD], EI)
        rG = bel.licz(lambda x: qG[pS] + sufit(x) + sw)
        rS = bel.licz(lambda x: qS[pS] + 0 * x)
        wyn = Wynik("PN", "PN Płatew pośrednia N (oś 6)", "12×20 cm (koncepcja)", "C24",
                    f"podpory: szczyt A | słupek w ścianie S0-07/S0-08 (x = {f(self.xB)}) | ściana C | szczyt D; przęsła "
                    f"{f(self.xB - self.xA)} / {f(self.xC - self.xB)} / {f(self.xD - self.xC)} m")
        sprawdz_zginany(wyn, rG, rS, b, h, "C24", self.xB - self.xA, 200, x_wsp=(self.xA, x0))
        self.R_PN = {k: (rG["R"][k], rS["R"][k]) for k in rG["R"]}
        wyn.reakcje = {f"x = {f(k)}": v for k, v in self.R_PN.items()}
        self.wyniki.append(wyn)

    def platew_wariant(self, pid, qGf, qSf, PG, PS):
        """Warianty naprawcze płatwi: (a) dodatkowy słupek w osi B, (b) przekrój klejony."""
        x0, x1 = self.x_ok0, self.x_ok1
        warianty = [("dodatkowy słupek w osi B (x = 3,15)", [self.xA, self.xB, self.xC, self.xD], "C24", (0.12, 0.20)),
                    ("bez słupka, GL24h 14×28", [self.xA, self.xC, self.xD], "GL24h", (0.14, 0.28)),
                    ("bez słupka, GL24h 16×32", [self.xA, self.xC, self.xD], "GL24h", (0.16, 0.32))]
        self.warianty = getattr(self, "warianty", {})
        out = []
        for opis, pod, kl, (b, h) in warianty:
            EI = DREWNO[kl]["E"] * 1000 * b * h ** 3 / 12
            bel = Belka(x0, x1, pod, EI)
            sw = b * h * DREWNO[kl]["rho"]
            rG = bel.licz(lambda x: qGf(x) + sw, PG)
            rS = bel.licz(qSf, PS)
            w = Wynik(pid, opis, f"{f(b * 100, 0)}×{f(h * 100, 0)}", kl, "")
            spans = np.diff(pod)
            sprawdz_zginany(w, rG, rS, b, h, kl, max(spans), 200, x_wsp=(self.xA, x0))
            out.append((opis, kl, f"{f(b * 100, 0)}×{f(h * 100, 0)}", w.eta, max(w.warunki, key=lambda c: c[3])[0]))
        self.warianty[pid] = out

    # ---------------------------------------------------------------- słupki i słupy
    def slupki(self):
        def R_at(R, x):
            k = min(R, key=lambda t: abs(t - x))
            return R[k]

        b, h = SL_SLUP
        poz = [("SZ-A/PS", "Słupek w szczycie A pod płatwią S", R_at(self.R_PS, self.xA), self.spod_platwi(self.y_pS)),
               ("SZ-A/PK", "Słupek w szczycie A pod płatwią kalenicową", R_at(self.R_PK, self.xA), self.spod_platwi(self.y_kal)),
               ("SZ-A/PN", "Słupek w szczycie A pod płatwią N", R_at(self.R_PN, self.xA), self.spod_platwi(self.y_pN)),
               ("C/PS", "Słupek w ścianie C pod płatwią S (oś C×4)", R_at(self.R_PS, self.xC), self.spod_platwi(self.y_pS)),
               ("C/PK", "Słupek w ścianie C pod płatwią kalenicową (oś C×5)", R_at(self.R_PK, self.xC), self.spod_platwi(self.y_kal)),
               ("C/PN", "Słupek w ścianie C pod płatwią N (oś C×6)", R_at(self.R_PN, self.xC), self.spod_platwi(self.y_pN)),
               ("B/PN", "Słupek w ścianie S0-07/S0-08 pod płatwią N (oś B×6)", R_at(self.R_PN, self.xB), self.spod_platwi(self.y_pN)),
               ("SZ-D/PS", "Słupek w szczycie D pod płatwią S", R_at(self.R_PS, self.xD), self.spod_platwi(self.y_pS)),
               ("SZ-D/PK", "Słupek w szczycie D pod płatwią kalenicową", R_at(self.R_PK, self.xD), self.spod_platwi(self.y_kal))]
        self.N_slupkow = {}
        for pid, opis, (NG, NS), L in poz:
            NG += b * h * L * 4.2
            wyn = Wynik(pid, opis, "14×14 cm [ZAŁ]", "C24", f"przegubowy, L = {f(L)} m (od płyty do spodu płatwi)")
            sprawdz_slup(wyn, NG, NS, b, h, L)
            docisk(wyn, NG, NS, SL_PL[0], b, opis="Docisk płatwi do słupka")
            wyn.reakcje = {"N_k na fundament": (NG, NS)}
            self.N_slupkow[pid] = (NG, NS)
            self.wyniki.append(wyn)
        # słupy werandy
        posts = {k: self.slupy[k]["xy"][0] for k in ("SL1", "SL2", "SL3", "SL4", "SL5")}
        self.N_wer = {}
        for sid, x in posts.items():
            G = R_at(self.R_B1, x)[0]
            S = 0.0
            if sid in ("SL1", "SL5"):
                G += self.R_B2["SL1"][0]
                S += self.R_B2["SL1"][1]
            elif sid in ("SL2", "SL4"):
                G += self.R_PW["SL"][0]
                S += self.R_PW["SL"][1]
            else:
                G += self.R_PKW["SL3"][0]
                S += self.R_PKW["SL3"][1]
            L = self.slupy[sid]["z_do"] - self.slupy[sid]["z_od"]
            G += b * h * L * 4.2
            # wiatr na trzon słupa (c_f ≈ 2,0 przekrój kwadratowy) — moment jak belka swobodnie podparta
            MW = QP * 2.0 * b * L ** 2 / 8
            wyn = Wynik(sid, f"Słup werandy {sid}", "14×14 cm (model)", "C24",
                        f"przegubowy, L = {f(L)} m, usztywnienie zastrzałami + połączenie z budynkiem [ZAŁ]")
            sprawdz_slup(wyn, G, S, b, h, L, MW=MW)
            belka_nad = "B2/B3 14×20" if sid in ("SL1", "SL5") else "płatew 12×20"
            docisk(wyn, G, S, 0.14, 0.14, opis=f"Docisk {belka_nad} do słupa")
            wyn.reakcje = {"N_k na blok": (G, S)}
            self.N_wer[sid] = (G, S)
            self.wyniki.append(wyn)

    def spod_platwi(self, y):
        return self.spod_krokwi(1.0, y, SL_KR[1]) - SL_PL[1]

    # ---------------------------------------------------------------- nadproża z siłą skupioną
    def nadproza(self):
        b, h = SL_NADPR
        EI = DREWNO["C24"]["E"] * 1000 * b * h ** 3 / 12
        qG, qS, _, _ = self.qkr

        def R_at(R, x):
            k = min(R, key=lambda t: abs(t - x))
            return R[k]

        # (ściana, punkt (x,y), siła G, S, opis)
        sily = [("S0-02", (self.xD, self.y_pS), R_at(self.R_PS, self.xD), "płatew pośrednia S (stolec)"),
                ("S0-02", (self.xD, self.y_pN), R_at(self.R_PN, self.xD), "płatew pośrednia N (stolec)"),
                ("S0-02", (self.xD, self.y_kal), R_at(self.R_PK, self.xD), "płatew kalenicowa (stolec)"),
                ("S0-04", (self.xA, self.y_pS), R_at(self.R_PS, self.xA), "płatew pośrednia S (stolec)"),
                ("S0-04", (self.xA, self.y_pN), R_at(self.R_PN, self.xA), "płatew pośrednia N (stolec)"),
                ("S0-04", (self.xA, self.y_kal), R_at(self.R_PK, self.xA), "płatew kalenicowa (stolec)"),
                ("S0-01", (self.x_kalW, self.y2), self.R_PKW["stolec"], "płatew kalenicowa werandy (stolec)"),
                ("S0-01", (self.x_pW, self.y2), self.R_PW["stolec"], "płatew werandy W (stolec)"),
                ("S0-01", (self.x_pE, self.y2), self.R_PW["stolec"], "płatew werandy E (stolec)"),
                ("S0-01", (self.x_kosz_mur, self.y2), self.R_kosz["mur"], "krokiew koszowa W"),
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
            q_mur = 0.0
            # nad otworem w ścianie okapowej także krokwie (murłata) — tylko na odcinkach z pełnymi krokwiami
            rG = bel.licz(lambda x: q_mur + b * h * 4.2 + 0 * x, [(min(max(a, 0.01), L - 0.01), G)])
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
    def sciany_wiatr(self):
        qG, qS, _, _ = self.qkr
        b, h = 0.14, 0.14
        L = self.sciany["S0-03"]["z_do"]
        NG = qG[self.y2] * ROZ_SLUPKOW + G_SCIANA * L * ROZ_SLUPKOW
        NS = qS[self.y2] * ROZ_SLUPKOW
        w = QP * (0.73 + 0.3)              # parcie netto strefa D z c_pi = −0,3
        MW = w * ROZ_SLUPKOW * L ** 2 / 8
        wyn = Wynik("SC-OK", "Słupek ściany okapowej (S0-03) — krokwie + wiatr", f"14×14 co {f(ROZ_SLUPKOW)} m [ZAŁ]", "C24",
                    f"L = {f(L)} m; w = {f(w)} kN/m² (strefa D, kat. II)")
        sprawdz_slup(wyn, NG, NS, b, h, L, MW=MW)
        self.wyniki.append(wyn)
        # usztywnienie budynku (zapotrzebowanie na nośność tarczową ścian)
        c = 1.1        # c_pe,D − c_pe,E [UPR]
        z_ok, z_k = 2.51, self.dach.z_top(1.0, self.y_kal)
        A_dl = (self.xD + 0.258) * (z_ok + 0.5 * (z_k - z_ok))
        A_kr = (self.y7 + 0.258) * z_ok + 0.5 * (self.y7 + 0.258) * (z_k - z_ok)
        self.tarcze = []
        for opis, A, sciany in (("wiatr na ścianę podłużną (N/S) → ściany szczytowe S0-02, S0-04 (+ ściana C)", A_dl,
                                 ["S0-02", "S0-04", "S0-05"]),
                                ("wiatr na szczyt (E/W) → ściany S0-01, S0-03", A_kr, ["S0-01", "S0-03"])):
            Fd = GAM_Q * QP * c * A
            Leff = 0.0
            for sid in sciany:
                a, e = (np.asarray(p, float) for p in self.sciany[sid]["os"])
                Ls = float(np.linalg.norm(e - a))
                Lo = sum(o["szer"] for o in self.otwory if o["sciana"] == sid)
                Leff += Ls - Lo
            self.tarcze.append((opis, A, Fd, Leff, Fd / Leff))

    # ---------------------------------------------------------------- bloki werandy: nośność, przemarzanie, uplift
    def bloki(self):
        self.bloki_wyn = []
        phi = math.radians(33.0)
        gam = 18.5
        Nq = math.exp(math.pi * math.tan(phi)) * math.tan(math.pi / 4 + phi / 2) ** 2
        Ng = 2 * (Nq - 1) * math.tan(phi)
        for sid, (G, S) in self.N_wer.items():
            fid = {"SL1": "FB1a", "SL2": "FB2a", "SL3": "FB3a", "SL4": "FB4a", "SL5": "FB5a"}[sid]
            e = self.fund[fid]
            B = e["b"]
            zt, D = self.fund_D[fid]
            Gb = B * B * e["h"] * 24.0
            Vd = max(GAM_G * (G + Gb), XI * GAM_G * (G + Gb) + GAM_Q * S)
            q = gam * D
            sq, sg = 1 + math.sin(phi), 0.7
            Rk = B * B * (q * Nq * sq + 0.5 * gam * B * Ng * sg)
            Rd = Rk / 1.4
            # uplift: odrywanie (wiatr od spodu na dach werandy, c_f = −0,9 [ZAŁ])
            A_tr = (G - B * B * 0) / self.gHW if G else 0
            Wup = 0.9 * QP * A_tr
            Nup = 0.9 * (G + Gb) - GAM_Q * Wup
            Dmin = H_Z
            self.bloki_wyn.append(dict(slup=sid, blok=fid, teren=zt, spod=e["spod"], D=D, Dmin=Dmin, Vd=Vd, Rd=Rd,
                                       eta=Vd / Rd, A_tr=A_tr, Nup=Nup, sigma=Vd / (B * B)))

    # ================================================================ zgodność z koncepcją
    def zgodnosc(self):
        kr = [x for x in self.prz["DSP1"]["warstwy"] if x["mat"] == "KROKWIE"][0]
        self.koncepcja = [
            ("Ustrój dachu głównego", "płatwiowo-kleszczowy: płatew kalenicowa 12×20 + 2 płatwie pośrednie 12×20 (osie 4, 6 — "
             "±1,19 m od kalenicy), kleszcze/jętki, murłaty; słupki na ścianie C (rzut fundamentów)",
             "krokwie + jętki („sufit płaski na jętkach”), płatwie i słupki nie modelowane", "BŁĄD"),
            ("Krokwie", "8×20 cm co 0,89 m (81 + 8)", f"warstwa KROKWIE {f(kr['d'] * 100, 0)} cm (opis: 8×18 co 0,89)", "UWAGA"),
            ("Krokwie werandy", "8×20 co 0,95 m (87 + 8), oparte na murłatach i płatwiach werandy",
             "warstwa KROKWIE_ODK 18 cm, rozstaw nieokreślony", "UWAGA"),
            ("Weranda — płatwie", "płatwie na słupach osi B i C oraz płatew kalenicowa na słupie środkowym (więźba)",
             "tylko B1 (czołowa), B2/B3 (murłaty) — brak płatwi werandy", "BŁĄD"),
            ("Weranda — murłaty", "do krawędzi okapu szczytu (więźba)", "B2/B3 kończą się 7 cm przed osią słupów (y = −2,37), okap y = −2,83", "UWAGA"),
            ("Ściana C", "rzut: 6 cm; fundamenty: żebro 24 cm + 2 słupki (C×4, C×5)",
             "SD1 6 cm (stelaż 36 mm) + żebro F5 24×80", "BŁĄD"),
            ("Słupek pod płatwią N", "w przekroju — słupek od płatwi do podłogi (oś 6, ściana S0-07)", "brak", "UWAGA"),
            ("Płyta fundamentowa", "ŻB 20 cm C25/30, Ø10 co 15 górą i dołem; żebra 25 cm (obwód), 24 cm (oś C), spód −1,16",
             "ZB_C25 20 cm; F1–F4 25×80, F5 24×80, spód −1,16", "OK"),
            ("Bloki werandy", "24×24×80 C25/30, spód −1,10 (przekrój)", "24×24×80, spód −1,00 / wierzch −0,20", "UWAGA"),
            ("Okap / kalenica / kąt", "+2,51 / +3,53 / 16°", f"+2,51 / +{f(self.dach.z_top(1.0, self.y_kal))} / 16°", "OK"),
            ("Dach werandy", "16° (szkic), kosze do kalenicy głównej (więźba)", "17,55° — kalenice równe (uwaga w meta modelu)", "UWAGA"),
            ("Słupy werandy", "14×14, rozstaw 162 / 109 / 109 / 162 (w świetle), zastrzały", "14×14, osie 1,82 / 1,22 / 1,22 / 1,82; "
             "zastrzały tylko w wizualizacji", "OK"),
            ("Sufit", "płaski +2,70 na dolnej krawędzi płatwi pośrednich", "ST1 +2,70, szerokość 3,73 m (na jętkach)", "UWAGA"),
            ("Komin", "wylot +3,95", f"SL6 do +{f(self.slupy['SL6']['z_do'])}", "OK"),
        ]

    # ================================================================ ustalenia
    def podsumuj(self):
        U = self.ustalenia.append
        W = {w.id: w for w in self.wyniki}
        wk = self.warianty
        def war(pid):
            return "; ".join(f"{o}: η = {pct(e)}" for o, kl, s, e, _ in wk[pid])
        U(Ustalenie("A", "Model ≠ koncepcja: ustrój dachu",
                    "Koncepcja (więźba, przekrój) to dach płatwiowo-kleszczowy z płatwią kalenicową i dwiema pośrednimi 12×20 "
                    "na słupkach; model opisuje dach krokwiowo-jętkowy z krokwiami 8×18 i nie zawiera płatwi, słupków ani "
                    "krokwi koszowych. Rysunki z modelu (przekroje, opis warstw) nie pokazują więc konstrukcji z koncepcji.",
                    "Uzupełnić model o płatwie (belki), słupki pod płatwiami, krokwie koszowe i płatwie werandy; zmienić "
                    "krokwie na 8×20 w warstwach DSP1/DSP2 — następnie ponownie wygenerować rysunki.", "§3, K1–K4"))
        for pid, el in (("PS", "Płatew pośrednia S"), ("PK", "Płatew kalenicowa")):
            w = W[pid]
            mi = max(w.warunki, key=lambda c: c[3])
            zg = next(c for c in w.warunki if c[0].startswith("Zginanie"))
            if w.eta > 1.0:
                U(Ustalenie("A", f"{el} 12×20 — przęsło {f(self.xC - self.xA)} m nie spełnia warunków",
                            f"Podpory wg koncepcji: szczyty i słupek w ścianie C — przęsło zachodnie {f(self.xC - self.xA)} m, "
                            "obciążone dodatkowo w strefie styku z dachem werandy (kosz, płatew werandy). "
                            f"Miarodajne: {mi[0].split(' ≤')[0].lower()} {mi[1]} > {mi[2]} (η = {pct(mi[3])}); "
                            f"zginanie η = {pct(zg[3])}.",
                            f"Warianty (§5.4): {war(pid)}. Słupek w osi B stoi w pokoju dziennym (decyzja architektoniczna); "
                            "bez słupka — drewno klejone o podanym przekroju lub większym.", f"§5 poz. {pid}"))
            elif w.eta > 0.75:
                U(Ustalenie("C", f"{el} 12×20 — mały zapas",
                            f"η = {pct(w.eta)} ({mi[0].split(' ≤')[0].lower()}); wynik zależy od sił w styku kalenic "
                            "(płatew werandy, kosze) przyjętych w uproszczeniu.",
                            "Sprawdzić w projekcie konstrukcji po ustaleniu węzła styku kalenic.", f"§5 poz. {pid}"))
        if any(b["D"] < b["Dmin"] for b in self.bloki_wyn):
            Ds = [b["D"] for b in self.bloki_wyn]
            U(Ustalenie("A", "Bloki fundamentowe werandy powyżej strefy przemarzania",
                        f"Spód bloków −1,00 przy terenie {f(max(b['teren'] for b in self.bloki_wyn))}…"
                        f"{f(min(b['teren'] for b in self.bloki_wyn))} → D = {f(min(Ds))}…{f(max(Ds))} m < h_z = {f(H_Z)} m "
                        "(strefa I). Koncepcja podaje spód −1,10 (D ≈ 0,78 m) — też poniżej h_z.",
                        f"Spód bloków ≤ {f(min(self.fund_D[k][0] for k in self.fund if k.startswith('FB')) - H_Z)} "
                        f"(z zapasem {f(min(self.fund_D[k][0] for k in self.fund if k.startswith('FB')) - H_Z - 0.05)}): "
                        "bloki 24×24×100 lub stopa 40×40 z trzpieniem stalowym — korekta modelu (FB*: spód, h).", "§4"))
        nad = [w for w in self.wyniki if w.id.startswith("N-") and "siła skupiona" in w.nazwa]
        U(Ustalenie("B", "Płatwie i stolce oparte nad otworami",
                    "Końce płatwi pośrednich wypadają nad oknami ścian szczytowych (O0-03, O0-04, O0-07), a stolec płatwi "
                    "kalenicowej werandy nad drzwiami wejściowymi O0-02 (koncepcja ma ten sam układ). Siły skupione "
                    "przejmują nadproża — w koncepcji niezwymiarowane.",
                    "Nadproża 14×20 C24 nad tymi otworami wystarczają (η ≤ " + pct(max(w.eta for w in nad)) +
                    ") pod warunkiem słupków (stolców) od nadproża do płatwi i podwójnych słupków przy ościeżach — "
                    "wrysować w projekcie; alternatywnie przesunąć okna o ≥ 0,2 m.", "§5 poz. N-…"))
        U(Ustalenie("B", "Ściana C (i S0-07) za cienka na słupki pod płatwiami",
                    "Rzut fundamentów koncepcji ma żebro 24 cm i dwa słupki na osi C, przekrój — słupek pod płatwią N; "
                    "ściany C i S0-07 mają w koncepcji i modelu 6 cm (stelaż 36 mm).",
                    "Ścianę C wykonać jako nośną ≥ 16–17 cm (słupki 14×14) albo słupki 14×14 pozostawić widoczne; "
                    "S0-07 jak wyżej albo przenieść podparcie płatwi N na ścianę C i szczyty (przęsło 5,59 m — sprawdzić jak PS).", "§2, §5"))
        U(Ustalenie("B", "Płatwie werandy — brak w modelu, nieokreślone oparcie za ścianą",
                    "Na rysunku więźby płatwie werandy na słupach osi B i C oraz płatew kalenicowa na słupie środkowym "
                    "przechodzą nad ścianę S0-01; koncepcja nie określa stolców na ścianie ani węzła z płatwią pośrednią S "
                    "(różnica poziomów ok. 10 cm) i z płatwią kalenicową główną.",
                    "Zaprojektować: stolce na koronie S0-01 (3 szt.), wieszaki/wymiany przy płatwi S i w styku kalenic; "
                    "dodać płatwie werandy do modelu.", "§5 poz. PW, PKW"))
        U(Ustalenie("B", "Krokwie koszowe — brak wymiaru i podpory pośredniej",
                    f"Kosz (rzut 4,84 m) opiera się na murłacie S0-01 nad oknem O0-01, na płatwi S i w styku kalenic. "
                    f"Przy 2×8×20: η = {pct(W['KR-K'].eta)}.",
                    "Zwymiarować krokwie koszowe (min. 2×8×20 łączone gwoździami/śrubami), dodać do modelu.", "§5 poz. KR-K"))
        U(Ustalenie("B", "Korony ścian i murłaty werandy przy krokwiach 8×20",
                    "Po zmianie krokwi z 8×18 (model) na 8×20 (koncepcja) korony ścian okapowych (+2,375) i wierzch B2/B3 "
                    "(+2,28) kolidują ze spodem krokwi o ok. 1–2 cm.",
                    "Przy aktualizacji modelu obniżyć korony ścian okapowych i słupy werandy o 2 cm (okap +2,51 bez zmian) "
                    "albo przyjąć wcięcie krokwi na murłacie (zaciosy ≤ h/4).", "§2"))
        U(Ustalenie("B", "Usztywnienie (tarcze) ścian szkieletowych",
                    f"Zapotrzebowanie na nośność tarczową: {f(self.tarcze[0][4], 1)} kN/m (szczyty + ściana C, wiatr na ścianę "
                    f"podłużną) i {f(self.tarcze[1][4], 1)} kN/m (ściany podłużne). Poszycie z płyty DWD 16 mm (miękka płyta "
                    "pilśniowa) ma nośność tarczową zależną od ETA producenta i łączników — w koncepcji brak zastrzałów.",
                    "Potwierdzić nośność tarczową DWD wg ETA (rozstaw zszywek/gwoździ) albo dodać poszycie OSB/3 15 mm od "
                    "wewnątrz lub zastrzały w ścianach szczytowych; kotwy podwaliny do płyty.", "§5.6"))
        U(Ustalenie("C", "Ciężar pokrycia w modelu",
                    "Materiał DACHOWKA: 19 kN/m³ × 3 cm = 0,57 kN/m², a karpiówka w koronkę waży 0,90–0,95 kN/m² połaci.",
                    "W modelu przyjąć ciężar 0,95 kN/m² (np. ciezar: 31,7 kN/m³ dla d = 3 cm) — wpływa na zestawienia.", "§5.1"))
        U(Ustalenie("C", "Murłaty werandy B2/B3 za krótkie (okap szczytu)",
                    "B2/B3 kończą się 7 cm przed osią słupów (y = −2,37), a okap szczytu werandy sięga y = −2,83 — "
                    "krokwie szczytowe bez oparcia.",
                    "Wysunąć B2/B3 (i płatwie werandy) do y = −2,79 jak na więźbie.", "§2"))
        U(Ustalenie("C", "Wieszaki B2/B3 przy ścianie S0-01",
                    "Murłaty werandy dochodzą do lica ściany 10 cm poniżej jej korony — oparcie wyłącznie na łączniku.",
                    "Wieszak stalowy (np. BMF/Simpson) do słupka ściany lub słupek pod belką w ścianie; reakcja "
                    f"G {f(self.R_B2['sciana'][0], 1)} kN + S {f(self.R_B2['sciana'][1], 1)} kN.", "§5 poz. B2"))
        U(Ustalenie("C", "Pomost werandy — niespójne grubości",
                    "Opis nawierzchni (deska 2,5 + kontrlegar 5 + legar 10 = 17,5 cm) ≠ model (15 cm) ≠ przekrój koncepcji "
                    "(konstrukcja −0,02…−0,17, bloki do −0,30).",
                    "Ustalić układ warstw pomostu razem z korektą bloków (przemarzanie).", "§2"))
        U(Ustalenie("C", "Brak danych geotechnicznych",
                    "Nośność bloków policzona dla przykładowego gruntu (piasek średni, φ' = 33°) — brak opinii geotechnicznej.",
                    "Opinia geotechniczna (kat. I) przed projektem budowlanym; sprawdzić poziom wody gruntowej.", "§4"))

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
        A("1. **Model nie odwzorowuje ustroju nośnego dachu z koncepcji.** Koncepcja przewiduje dach płatwiowo-kleszczowy "
          "(płatwie 12×20 na słupkach), a model ma krokwie z jętkami, bez płatwi. Rysunki z modelu trzeba będzie uzupełnić.")
        Wd = {w.id: w for w in self.wyniki}
        zle = [(pid, Wd[pid]) for pid in ("PS", "PK") if Wd[pid].eta > 1]
        nazwy = {"PS": "płatew pośrednia S", "PK": "płatew kalenicowa"}
        if zle:
            opis = " i ".join(nazwy[p] for p, _ in zle)
            mi = "; ".join(f"{nazwy[p]}: {max(w.warunki, key=lambda c: c[3])[0].split(' ≤')[0].lower()} η = {pct(w.eta)}"
                           for p, w in zle)
            A(f"2. **Przekrój 12×20 z koncepcji nie wystarcza: {opis}** w zachodnim przęśle {f(self.xC - self.xA)} m "
              f"({mi}). Przęsło obciąża dodatkowo styk z dachem werandy, czyli kosz i płatew werandy. Potrzebny jest "
              "słupek w osi B albo płatew z drewna klejonego (§5.4).")
        else:
            A("2. Płatwie główne 12×20 spełniają warunki przy podporach z koncepcji.")
        A("3. **Bloki fundamentowe werandy są powyżej strefy przemarzania** (D ≈ 0,7 m < 0,8 m), zarówno w koncepcji, "
          "jak i w modelu.")
        A("4. Ściana C ma podpierać płatwie (żebro i słupki na rzucie fundamentów), ale ma tylko 6 cm grubości. Końce "
          "płatwi wypadają nad oknami szczytów, a stolec płatwi werandy nad drzwiami wejściowymi.")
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
        # ---- §4 fundamenty
        A("## 4. Fundamenty — głębokość posadowienia i bloki werandy")
        A("")
        A(f"Strefa przemarzania I (Lubrza, pow. świebodziński): h_z = {f(H_Z)} m (PN-81/B-03020). Teren z mapy DXF "
          "(dzialka.yaml), po zewnętrznej stronie fundamentu.")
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
        A("**Bloki 24×24×80 pod słupami werandy:** nośność podłoża wg PN-EN 1997-1 zał. D (DA2*, γ_R;v = 1,4) dla "
          "przykładowego gruntu: piasek średni, φ' = 33°, γ = 18,5 kN/m³ [ZAŁ — brak badań]. Odrywanie: wiatr od spodu "
          f"na dach werandy c_f = −0,9 [ZAŁ], q_p = {f(QP, 3)} kN/m².")
        A("")
        A("| Słup | Blok | D [m] | V_d [kN] | σ [kPa] | R_d [kN] | η | 0,9·G − 1,5·W↑ [kN] |")
        A("|---|---|---|---|---|---|---|---|")
        for b in self.bloki_wyn:
            A(f"| {b['slup']} | {b['blok']} | {f(b['D'])} | {f(b['Vd'], 1)} | {f(b['sigma'], 0)} | {f(b['Rd'], 1)} | "
              f"{pct(b['eta'])} | {f(b['Nup'], 1)} {'(docisk)' if b['Nup'] > 0 else '(**odrywanie — kotwy**)'} |")
        A("")
        A("Słupy werandy kotwić do bloków stalowymi kotwami (np. podstawa słupa na trzpieniu) — przekładka z papy nie "
          "przenosi sił poziomych.")
        A("")
        # ---- §5 statyka
        A("## 5. Orientacyjne sprawdzenie nośności ustroju z koncepcji")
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
        A("### 5.2 Ustrój przyjęty do sprawdzenia (z koncepcji)")
        A("")
        A(f"- Dach główny: krokwie 8×20 C24 co {f(ROZ_KR)} m na murłatach (ściany S0-01, S0-03), płatwiach pośrednich "
          f"(y = {f(self.y_pS)} i {f(self.y_pN)}) i płatwi kalenicowej (y = {f(self.y_kal)}); płatwie 12×20 C24 oparte na "
          f"słupkach w ścianach szczytowych (x = 0 i {f(self.xD)}) i w ścianie C (x = {f(self.xC)}); płatew N dodatkowo "
          f"na ścianie S0-07/S0-08 (x = {f(self.xB)}).")
        A(f"- Weranda: krokwie 8×20 co {f(ROZ_KR_W)} m na murłatach B2/B3, płatwiach na słupach SL2/SL4 i płatwi kalenicowej "
          "na SL3; płatwie werandy przez ścianę S0-01 (stolce) do płatwi pośredniej S / kalenicy głównej [ZAŁ]; kosze "
          "z krokwi 2×8×20 [ZAŁ].")
        A("- Elementów z dopiskiem [ZAŁ] koncepcja nie wymiaruje — przyjęte wartości są minimalnymi, przy których układ "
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
        A("### 5.4 Warianty naprawcze płatwi głównych")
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
                A("Reakcje / siły przekazywane (charakterystyczne G; S) [kN]: " +
                  "; ".join(f"{k}: {f(v[0], 2)}; {f(v[1], 2)}" for k, v in w.reakcje.items()))
            for u in w.uwagi:
                A("")
                A(f"*{u}*")
            A("")
        A("### 5.6 Usztywnienie budynku (tarcze ścian)")
        A("")
        A("| Kierunek wiatru | A [m²] | F_d [kN] | Σ L ścian bez otworów [m] | Zapotrzebowanie [kN/m] |")
        A("|---|---|---|---|---|")
        for opis, Aw, Fd, Le, q in self.tarcze:
            A(f"| {opis} | {f(Aw, 1)} | {f(Fd, 1)} | {f(Le, 2)} | {f(q, 2)} |")
        A("")
        A("Nośność tarczowa ścian z poszyciem DWD 16 mm — do potwierdzenia wg ETA producenta płyty i łączników "
          "(c_pe,D − c_pe,E = 1,1 [UPR]).")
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
        A("## 6. Wynik ogólnego silnika obliczeń `lamela.obliczenia.konstrukcja` — nie stosować")
        A("")
        A("Silnik repozytorium uruchomiony na tym modelu (32 pozycje, 9 niespełnionych) zakłada budynek murowano-żelbetowy. "
          "Jego wyniki **nie dotyczą tego budynku**, bo:")
        A("")
        A("- liczy nadproża jako żelbetowe, a ściany jako murowe (PN-EN 1996);")
        A("- nie obciąża ścian, słupów ani belek dachem spadzistym: ma tylko śnieg „dach płaski”, a słupy i ściany wychodzą z η = 0%;")
        A("- przyjmuje strefę śniegową 2 i D_min = 1,0 m z innego projektu. Jego „niespełnione” warunki dla F1–F4 to w "
          "całości D < 1,0 m. Dla Lubrzy (strefa I, h_z = 0,8 m) żebra F1–F4 spełniają warunek z niewielkim zapasem, "
          "patrz §4.")
        A("")
        A("Jedyny wniosek tego silnika, który się potwierdza, dotyczy zbyt płytkich bloków werandy.")
        A("")
        A("## 7. Dalsze kroki")
        A("")
        A("1. Decyzja projektowa dla płatwi głównych: słupek w osi B albo drewno klejone (§5.4).")
        A("2. Aktualizacja modelu (`tools/krzemowa_dolina/buduj_model.py`):")
        A("   - płatwie, słupki, kosze i płatwie werandy jako belki i słupy;")
        A("   - krokwie 8×20;")
        A("   - ściana C nośna;")
        A("   - bloki werandy poniżej h_z;")
        A("   - murłaty werandy do okapu;")
        A("   - ciężar dachówki.")
        A("3. Ponowne wygenerowanie rysunków, IFC i tej weryfikacji.")
        A("4. Opinia geotechniczna oraz projekt konstrukcji z obliczeniami połączeń: stolce, wieszaki, kotwy słupów i "
          "podwaliny, zastrzały werandy.")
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
            bloki=self.bloki_wyn)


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
