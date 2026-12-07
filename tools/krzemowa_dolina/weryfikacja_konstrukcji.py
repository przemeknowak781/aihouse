#!/usr/bin/env python3
"""Weryfikacja spójności konstrukcyjnej — Dom w Krzemowej Dolinie (konstrukcja szkieletowa drewniana).

Trzy poziomy kontroli, jeden raport (``projekt/krzemowa_dolina/konstrukcja/``):

1. **Spójność geometryczna modelu** (automatycznie z ``budynek.yaml`` + ``dzialka.yaml``): oparcia słupów na
   fundamentach, belek na słupach i ścianach, korony ścian pod krokwiami, ściany nośne nad żebrami płyty,
   zasięg murłat pod okapem werandy, punkty podparcia płatwi nad otworami, głębokość posadowienia (przemarzanie).
2. **Zgodność modelu z koncepcją** (skany 11.11.2026: rzut, fundamenty, więźba, przekrój) — ustrój nośny dachu,
   przekroje, rzędne, podparcia.
3. **Orientacyjne sprawdzenie nośności** ustroju zapisanego w modelu (dach płatwiowo-kleszczowy z koncepcji: krokwie
   8×20 co 0,89, płatwie i słupki odczytane z `belki`/`slupy` wraz z jawnymi podporami; weranda: murłaty, płatwie
   i stolce na słupach 14×14) wg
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
from shapely.geometry import Point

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
WARSTWY_DACH = [("Dachówka ceramiczna karpiówka w koronkę (model: 31,7 kN/m³ × 3 cm)", 0.95),
                ("Łaty 40×50 co ok. 0,15 + kontrłaty 25×50 co 0,89", 0.04 * 0.05 * 4.2 / 0.15 + 0.025 * 0.05 * 4.2 / 0.89),
                ("Membrana wysokoparoprzepuszczalna", 0.005),
                ("Krokwie 8×20 C24 co 0,89 m", 0.08 * 0.20 * 4.2 / 0.89),
                ("Wełna mineralna 20 cm (ρ ≈ 35 kg/m³)", 0.20 * 0.35),
                ("Folia paroizolacyjna", 0.005),
                ("Ruszt 25×50 co 0,40", 0.025 * 0.05 * 4.2 / 0.40),
                ("Boazeria 15 mm", 0.015 * 4.5)]
WARSTWY_WER = [("Dachówka ceramiczna karpiówka w koronkę", 0.95),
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
SL_KR = (0.08, 0.20)                      # krokwie 8×20 (koncepcja; wysokość w modelu — warstwy KROKWIE / KROKWIE_ODK)
SL_PL = (0.12, 0.20)                      # płatwie 12×20 C24 (koncepcja) — przekroje w modelu: belki[]
SL_KOSZ = (0.16, 0.20)                    # krokiew koszowa 2×(8×20) [ZAŁ — brak w koncepcji]
SL_SLUP = (0.14, 0.14)                    # słupki pod płatwiami, słupy werandy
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


KLASA = {"DREWNO_C24": "C24", "DREWNO_GL24H": "GL24h", "DREWNO_GL28H": "GL28h"}
Z_PLYTA = -0.16                           # wierzch płyty fundamentowej — stopa słupków w ścianach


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
        self.wer_sl = sorted((s for s in self.slupy.values() if s["mat"] in KLASA and s["z_od"] < -0.1
                              and s["xy"][1] < self.y2 - 0.5), key=lambda s: s["xy"][0])
        self.y_slW = self.wer_sl[0]["xy"][1]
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

    def zebro_pod(self, xy):
        for fid, e in self.fund.items():
            if np.linalg.norm(np.subtract(e["os"][1], e["os"][0])) < 0.5:
                continue
            d, _t = seg_dist(xy, *e["os"])
            if d <= e["b"] / 2 + 0.01:
                return fid
        return None

    def blok_pod(self, xy):
        for fid, e in self.fund.items():
            c = (np.asarray(e["os"][0]) + np.asarray(e["os"][1])) / 2
            if np.linalg.norm(np.subtract(e["os"][1], e["os"][0])) < 0.5 and np.linalg.norm(c - np.asarray(xy)) < e["b"] / 2:
                return fid
        return None

    def stopa(self, s):
        """('blok'|'plyta'|'nadproze'|'belka'|None, id elementu, ściana, otwór) — na czym stoi słup."""
        sc = self.sciana_slupa(s["xy"])
        if sc is None and s["z_od"] < -0.1:
            fid = self.blok_pod(s["xy"])
            return ("blok", fid, None, None) if fid else (None, None, None, None)
        if sc:
            wid, t = sc
            if abs(s["z_od"] - Z_PLYTA) < 0.005:
                return "plyta", self.zebro_pod(s["xy"]), wid, None
            o = self.otwor_pod(wid, t)
            if o is not None and abs(o["parapet"] + o["wys"] + SL_NADPR[1] - s["z_od"]) < 0.005:
                return "nadproze", o["id"], wid, o
            return None, None, wid, None
        bid = self.belka_pod(s)
        return ("belka", bid, None, None) if bid else (None, None, None, None)

    def opis_slupa(self, s):
        typ, ref, wid, _o = self.stopa(s)
        gdzie = {"S0-04": "w szczycie A", "S0-02": "w szczycie D", "S0-05": "w ścianie C"}.get(wid, f"w ścianie {wid}" if wid else "")
        if typ == "blok":
            return "Słup werandy", f"na bloku {ref}"
        if typ == "plyta":
            return f"Słupek {gdzie}", f"od płyty (żebro {ref})"
        if typ == "nadproze":
            return f"Stolec {gdzie}", f"na nadprożu otworu {ref}"
        if typ == "belka":
            return "Stolec na belce " + ref, f"na belce {ref}"
        return "Słup", "brak oparcia"

    # ================================================================ 1. spójność geometryczna modelu
    def kontrole_geometrii(self):
        K = self.kontrole.append
        # 1a. słupy — oparcie (bloki, płyta z żebrem, nadproża, belki)
        for sid, s in self.slupy.items():
            if s["mat"] not in KLASA:
                K(Kontrola("Słupy", sid, "Element ustroju?", f"{s['mat']}, z {f(s['z_od'])}…{f(s['z_do'])}",
                           "—", "INFO", "Komin systemowy zapisany jako „słup” — nie jest elementem ustroju nośnego; "
                           "przejście przez połać N wymaga wymianu i odstępu od drewna wg DTR komina."))
                continue
            typ, ref, wid, o = self.stopa(s)
            if typ == "blok":
                e = self.fund[ref]
                top = e["spod"] + e["h"]
                st = "OK" if abs(top - s["z_od"]) < 0.005 else "BŁĄD"
                K(Kontrola("Słupy", sid, f"Oparcie na bloku {ref}", f"spód słupa {f(s['z_od'])}, wierzch bloku {f(top)}",
                           "równe", st))
            elif typ == "plyta":
                K(Kontrola("Słupy", sid, f"Słupek w ścianie {wid} — oparcie", f"płyta {f(Z_PLYTA)}, żebro {ref or '—'}",
                           "żebro pod ścianą", "OK" if ref else "UWAGA",
                           "" if ref else "Pod słupkiem brak żebra — sprawdzić płytę na przebicie."))
            elif typ == "nadproze":
                K(Kontrola("Słupy", sid, f"Stolec w ścianie {wid} — oparcie",
                           f"nadproże otworu {ref} ({f(o['szer'])} m), wierzch {f(s['z_od'])}", "nadproże 14×20 pod stolcem",
                           "OK", "Nadproże obciążone siłą skupioną — §5 poz. N-…"))
            elif typ == "belka":
                K(Kontrola("Słupy", sid, f"Stolec na belce {ref}", f"spód stolca {f(s['z_od'])} = wierzch {ref}", "równe", "OK"))
            else:
                K(Kontrola("Słupy", sid, "Oparcie", f"z_od = {f(s['z_od'])}" + (f" w ścianie {wid}" if wid else ""),
                           "blok / płyta / nadproże / belka", "BŁĄD"))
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
        # 1e. ściany nośne ↔ żebra płyty
        for wid, w in self.sciany.items():
            if self.prz[w["przegroda"]]["typ"] not in ("sciana_zewn", "sciana_wewn_nosna"):
                continue
            a, c = (np.asarray(p, float) for p in w["os"])
            L = np.linalg.norm(c - a)
            u = (c - a) / L
            hit = None
            for fid, e in self.fund.items():
                fa, fc = np.asarray(e["os"][0]), np.asarray(e["os"][1])
                if np.linalg.norm(fc - fa) < 0.5:
                    continue
                d0, d1 = abs(cross2(u, fa - a)), abs(cross2(u, fc - a))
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
            z = min(self.spod_krokwi(xs, a[1] + ysgn * 0.127), self.spod_krokwi(xs, a[1] - ysgn * 0.091))
            K(Kontrola("Dach/ściany", wid, "Korona ściany okapowej pod krokwiami",
                       f"korona {f(w['z_do'], 3)}; spód krokwi {ozn(SL_KR[0], self.h_kr)}: {f(z, 3)}",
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
                   "Odległość od kalenicy tylko o 7,5 cm większa niż 1,5 m — przy przesunięciu komina bliżej kalenicy "
                   "wymóg rośnie do +3,84." if 1.5 <= d < 1.6 else ""))
        r = 0.10
        dpl = min(abs(k["xy"][1] - b["os"][0][1]) - b["b"] / 2 - r for b in (self.bS, self.bK, self.bN))
        K(Kontrola("Komin", "SL6", "Odstęp komina od płatwi (rzut)", f"{f(dpl * 100, 0)} cm", "wg DTR komina (zwykle 5–10 cm)",
                   "OK" if dpl >= 0.10 else "UWAGA"))
        # 1m. pomost ↔ bloki
        t = self.raw["tarasy"][0]
        fb = self.fund[self.blok_pod(self.wer_sl[0]["xy"])]
        top_bl = fb["spod"] + fb["h"]
        ok = abs(t["rzedna"] - t["grubosc"] - top_bl) <= 0.02
        K(Kontrola("Weranda", t["id"], "Spód pomostu ↔ wierzch bloków",
                   f"pomost {f(t['rzedna'])}…{f(t['rzedna'] - t['grubosc'])}; bloki {f(top_bl)}",
                   "legary na blokach (przekładka z papy)", "OK" if ok else "UWAGA",
                   "" if ok else "Grubość pomostu niezgodna z wierzchem bloków — ustalić układ warstw."))
        # 1n. ciężar pokrycia i krokwie w modelu
        g = self.mat["DACHOWKA"].get("ciezar", 0) * self.t_dach("DSP1", "DACHOWKA")
        K(Kontrola("Dach", "DACHOWKA", "Ciężar pokrycia w modelu", f"{f(self.mat['DACHOWKA'].get('ciezar', 0), 1)} kN/m³ × "
                   f"{f(self.t_dach('DSP1', 'DACHOWKA') * 100, 0)} cm = {f(g)} kN/m²", "karpiówka w koronkę ≈ 0,95 kN/m²",
                   "OK" if g >= 0.9 else "UWAGA"))
        K(Kontrola("Dach", "DSP1/DSP2", "Wysokość krokwi w warstwach dachu", f"{f(self.h_kr * 100, 0)} / {f(self.h_kr_w * 100, 0)} cm",
                   f"{f(SL_KR[1] * 100, 0)} cm (więźba koncepcji)",
                   "OK" if abs(self.h_kr - SL_KR[1]) < 1e-6 and abs(self.h_kr_w - SL_KR[1]) < 1e-6 else "BŁĄD"))

    # ================================================================ 2. fundamenty — przemarzanie
    def kontrole_fundamentow(self):
        K = self.kontrole.append
        self.fund_D = {}
        for fid, e in self.fund.items():
            a, c = np.asarray(e["os"][0]), np.asarray(e["os"][1])
            L = np.linalg.norm(c - a)
            pts = [a + t * (c - a) for t in np.linspace(0, 1, max(2, int(L / 0.5) + 1))]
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
            self.fund_D[fid] = (zmin, D)
            if fid == "F5":
                K(Kontrola("Przemarzanie", fid, "Żebro wewnętrzne (pod ścianą C)", f"spód {f(e['spod'])}", "w obrysie ogrzewanym",
                           "OK"))
                continue
            st = "OK" if D >= H_Z - 1e-3 else "BŁĄD"
            K(Kontrola("Przemarzanie", fid, f"Głębokość posadowienia D ≥ h_z = {f(H_Z)} m (strefa I)",
                       f"teren {f(zmin)}, spód {f(e['spod'])} → D = {f(D)} m", f"≥ {f(H_Z)} m", st,
                       ("Zapas tylko " + f((D - H_Z) * 100, 0) + " cm — przy niwelacji terenu nie obniżać go przy budynku."
                        if st == "OK" and D - H_Z < 0.05 else "")))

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
            typ = self.stopa(s)[0]
            wer = typ == "blok"
            MW = QP * 2.0 * b * L ** 2 / 8 if wer else 0.0        # wiatr na trzon słupa werandy (c_f ≈ 2,0)
            wyn = Wynik(sid, f"{sid} {nazwa} pod {', '.join(nad)}", f"{ozn(b, h)} cm (model)", "C24",
                        f"przegubowy, L = {f(L)} m ({stopa})" + ("; usztywnienie zastrzałami + połączenie z budynkiem [ZAŁ]" if wer else ""))
            sprawdz_slup(wyn, G, S, b, h, L, MW=MW)
            for bid in nad:
                bb, _hh, kl = self.sek(self.belki[bid])
                docisk(wyn, G, S, min(bb, b), h, kl, opis=f"Docisk {bid} do słupa")
            if typ == "belka":
                docisk(wyn, G, S, b, h, "C24", opis=f"Docisk stolca do {self.belka_pod(s)}")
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
            typ, ref, wid, _o = self.stopa(s)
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
        c = 1.1        # c_pe,D − c_pe,E [UPR]
        z_ok, z_k = 2.51, self.dach.z_top(1.0, self.y_kal)
        A_dl = (self.xD + 0.258) * (z_ok + 0.5 * (z_k - z_ok))
        A_kr = (self.y7 + 0.258) * z_ok + 0.5 * (self.y7 + 0.258) * (z_k - z_ok)
        self.tarcze = []
        for opis, A, sciany in (("wiatr na ścianę podłużną (N/S) → ściany szczytowe S0-02, S0-04 + ściana C", A_dl,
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
        for s in self.wer_sl:
            sid = s["id"]
            G, S = self.N_sl[sid]
            fid = self.blok_pod(s["xy"])
            e = self.fund[fid]
            B = e["b"]
            zt, D = self.fund_D[fid]
            Gb = B * B * e["h"] * 24.0
            Vd = max(GAM_G * (G + Gb), XI * GAM_G * (G + Gb) + GAM_Q * S)
            q = gam * D
            sq, sg = 1 + math.sin(phi), 0.7
            Rk = B * B * (q * Nq * sq + 0.5 * gam * B * Ng * sg)
            Rd = Rk / 1.4
            A_tr = G / self.gHW if G else 0       # odrywanie: wiatr od spodu na dach werandy, c_f = −0,9 [ZAŁ]
            Wup = 0.9 * QP * A_tr
            Nup = 0.9 * (G + Gb) - GAM_Q * Wup
            self.bloki_wyn.append(dict(slup=sid, blok=fid, teren=zt, spod=e["spod"], D=D, Dmin=H_Z, Vd=Vd, Rd=Rd,
                                       eta=Vd / Rd, A_tr=A_tr, Nup=Nup, sigma=Vd / (B * B), wym=(B, e["h"])))

    # ================================================================ zgodność z koncepcją
    def zgodnosc(self):
        bS, bK, bN = self.bS, self.bK, self.bN
        sl_pl = [sid for sid, s in self.slupy.items() if s["mat"] in KLASA and set(self.belki_nad(s)) & {bS["id"], bK["id"], bN["id"]}]
        sl_w = [sid for sid, s in self.slupy.items() if s["mat"] in KLASA and set(self.belki_nad(s)) & {self.bPW["id"], self.bPE["id"], self.bPKW["id"]}]
        d_pl = self.y_kal - self.y_pS
        wc = self.sciany["S0-05"]
        t_c = sum(x["d"] for x in self.prz[wc["przegroda"]]["warstwy"])
        f5 = self.fund.get("F5")
        fb = self.fund[self.blok_pod(self.wer_sl[0]["xy"])]
        st_ = self.raw["stropy"][0]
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
             f"{ozn(bS['b'], bS['h'])} {self.sek(bS)[2]}, spód +{f(bS['spod'], 3)} (nad sufitem +2,70)",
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
             f"{wc['przegroda']} {f(t_c * 100, 1)} cm (nośna, słupki 14×14) + żebro F5 {f(f5['b'] * 100, 0)}×{f(f5['h'] * 100, 0)}",
             "zmiana" if t_c > 0.07 else "BŁĄD"),
            ("Słupek pod płatwią N w osi B", "w przekroju — słupek od płatwi do podłogi (oś 6, ściana S0-07)",
             f"brak — {bN['id']} {self.sek(bN)[2]} na podporach A–C–D", "zmiana"),
            ("Płyta fundamentowa", "ŻB 20 cm C25/30, Ø10 co 15 górą i dołem; żebra 25 cm (obwód), 24 cm (oś C), spód −1,16",
             "ZB_C25 20 cm; F1–F4 " + ozn(self.fund["F1"]["b"], self.fund["F1"]["h"]) + ", F5 " + ozn(f5["b"], f5["h"])
             + f"; spód {f(self.fund['F1']['spod'])}", "OK"),
            ("Bloki werandy", "24×24×80 C25/30, spód −1,10 (przekrój)",
             f"{f(fb['b'] * 100, 0)}×{f(fb['b'] * 100, 0)}×{f(fb['h'] * 100, 0)}, spód {f(fb['spod'])} / wierzch {f(fb['spod'] + fb['h'])}",
             "zmiana" if fb["spod"] < -1.1 else "UWAGA"),
            ("Okap / kalenica / kąt", "+2,51 / +3,53 / 16°", f"+2,51 / +{f(self.dach.z_top(1.0, self.y_kal))} / 16°", "OK"),
            ("Dach werandy", "16° (szkic), kosze do kalenicy głównej (więźba)", f"{f(KAT_W, 2)}° — kalenice równe (uwaga w meta modelu)",
             "UWAGA"),
            ("Słupy werandy", "14×14, rozstaw 162 / 109 / 109 / 162 (w świetle), zastrzały",
             "14×14, osie " + " / ".join(f(d) for d in np.diff([s["xy"][0] for s in self.wer_sl])) + "; zastrzały tylko w wizualizacji",
             "OK"),
            ("Sufit", "płaski +2,70 na dolnej krawędzi płatwi pośrednich",
             f"{st_['id']} +{f(st_['wierzch'] - st_['grubosc'])} między licami płatwi (y {f(min(ys))}…{f(max(ys))})", "OK"),
            ("Komin", "wylot +3,95", f"SL6 do +{f(self.slupy['SL6']['z_do'])}", "OK"),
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
        if any(b["D"] < b["Dmin"] for b in self.bloki_wyn):
            Ds = [b["D"] for b in self.bloki_wyn]
            U(Ustalenie("A", "Bloki fundamentowe werandy powyżej strefy przemarzania",
                        f"D = {f(min(Ds))}…{f(max(Ds))} m < h_z = {f(H_Z)} m (strefa I).",
                        f"Spód bloków ≤ {f(min(b['teren'] for b in self.bloki_wyn) - H_Z)}.", "§4"))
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
        U(Ustalenie("B", "Usztywnienie (tarcze) ścian szkieletowych",
                    f"Zapotrzebowanie na nośność tarczową: {f(self.tarcze[0][4], 1)} kN/m (szczyty + ściana C, wiatr na ścianę "
                    f"podłużną) i {f(self.tarcze[1][4], 1)} kN/m (ściany podłużne). Poszycie z płyty DWD 16 mm (miękka płyta "
                    "pilśniowa) ma nośność tarczową zależną od ETA producenta i łączników — w koncepcji brak zastrzałów.",
                    "Potwierdzić nośność tarczową DWD wg ETA (rozstaw zszywek/gwoździ) albo dodać poszycie OSB/3 15 mm od "
                    "wewnątrz lub zastrzały w ścianach szczytowych; kotwy podwaliny do płyty.", "§5.6"))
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
        Wd = {w.id: w for w in self.wyniki}
        bS, bK, bN = self.bS, self.bK, self.bN
        n_sl = sum(1 for s in self.slupy.values() if s["mat"] in KLASA and set(self.belki_nad(s)) & {bS["id"], bK["id"], bN["id"]})
        A(f"1. **Model odwzorowuje ustrój nośny z koncepcji.** Dach jest płatwiowo-kleszczowy: płatew kalenicowa {bK['id']}, "
          f"płatwie pośrednie {bS['id']}/{bN['id']} i {n_sl} słupków lub stolców w szczytach i w ścianie C. Na werandzie "
          f"płatwie {self.bPW['id']}/{self.bPE['id']}/{self.bPKW['id']} stoją na stolcach, a murłaty i belka czołowa na słupach. "
          "Każda belka ma w modelu jawnie zapisane podpory. Rysunki, model 3D i IFC wygenerowano ponownie.")
        zle = [w for w in self.wyniki if w.eta > 1]
        A(f"2. **Płatwie pośrednie z drewna klejonego {self.sek(bS)[2]} {ozn(bS['b'], bS['h'])} zamiast 12×20 z koncepcji** "
          f"przenoszą przęsło {f(self.xC - self.xA)} m bez słupa w pokoju dziennym (η = {pct(Wd[bS['id']].eta)} / "
          f"{pct(Wd[bN['id']].eta)}). Spód płatwi +{f(bS['spod'], 3)} mieści się nad sufitem +2,70. Płatew kalenicowa "
          f"12×20 C24: η = {pct(Wd[bK['id']].eta)}. "
          + ("Wszystkie sprawdzone pozycje spełniają warunki." if not zle else
             "**Niespełnione: " + ", ".join(f"{w.id} {pct(w.eta)}" for w in zle) + ".**"))
        Ds = [b_["D"] for b_ in self.bloki_wyn]
        Bb, Hb = self.bloki_wyn[0]["wym"]
        A(f"3. Bloki werandy {f(Bb * 100, 0)}×{f(Bb * 100, 0)}×{f(Hb * 100, 0)} "
          f"ze spodem {f(self.bloki_wyn[0]['spod'])}: D = {f(min(Ds))}…{f(max(Ds))} m "
          + ("≥" if min(Ds) >= H_Z else "<") + f" h_z = {f(H_Z)} m.")
        A("4. W projekcie konstrukcji zostaje: węzły (wieszaki płatwi werandy, stolce na nadprożach, kotwy słupów i "
          "podwalin), krokwie koszowe, nośność tarczowa ścian i opinia geotechniczna (ustalenia B i C).")
        A("")
        A("### 1.1 Korekty wprowadzone w modelu (wersja 0.2) po weryfikacji z 2026-12-06")
        A("")
        A("- Krokwie 8×20 w warstwach dachu (DSP1, DSP2). Ciężar dachówki w koronkę wynosi teraz 0,95 kN/m².")
        A(f"- Płatwie pośrednie {bS['id']}/{bN['id']} to {self.sek(bS)[2]} {ozn(bS['b'], bS['h'])}, płatew kalenicowa "
          f"{bK['id']} to C24 {ozn(bK['b'], bK['h'])}. Płatwie są wysunięte pod okapy szczytów.")
        A("- Pod płatwiami stoją słupki 14×14 w szczytach A i D oraz w ścianie C. Nad oknami O0-03, O0-04 i O0-07 są stolce "
          "na nadprożach. Słupek w osi B nie jest potrzebny.")
        A(f"- Ściana C jest nośna ({self.sciany['S0-05']['przegroda']}, "
          f"{f(sum(x['d'] for x in self.prz[self.sciany['S0-05']['przegroda']]['warstwy']) * 100, 1)} cm). Powierzchnie "
          "pomieszczeń przeliczono.")
        A(f"- Weranda: płatwie {self.bPW['id']}/{self.bPE['id']} (osie B, C) i płatew kalenicowa {self.bPKW['id']} stoją na "
          f"stolcach na {self.bB1['id']} i w ścianie S0-01. Belki {self.bB1['id']}–{self.bB3['id']} obniżono do "
          f"+{f(self.bB1['spod'])}, żeby nie kolidowały z krokwiami 8×20. Murłaty i płatwie werandy wysunięto pod okap szczytu.")
        A("- Ściana S0-01 w strefie dachu poprzecznego jest teraz szczytem pod połacią werandy. Wcześniej trójkąt nad "
          "jej koroną był otwarty między wnętrzem a werandą.")
        A("- Sufit płaski +2,70 biegnie między płatwiami pośrednimi, jak w przekroju koncepcji. Bloki werandy mają "
          f"{f(self.bloki_wyn[0]['wym'][1] * 100, 0)} cm wysokości i spód {f(self.bloki_wyn[0]['spod'])}, a pomost "
          f"{f(self.raw['tarasy'][0]['grubosc'] * 100, 0)} cm grubości.")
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
        Bb, Hb = self.bloki_wyn[0]["wym"]
        A(f"**Bloki {f(Bb * 100, 0)}×{f(Bb * 100, 0)}×{f(Hb * 100, 0)} pod słupami werandy:** nośność podłoża wg PN-EN 1997-1 zał. D (DA2*, γ_R;v = 1,4) dla "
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
          f"{bS['id']}/{bK['id']}. Kosze przyjęto z krokwi 2×8×20 [ZAŁ].")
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
          "słupka, o przekroju, który mieści się nad sufitem +2,70.")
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
        A("## 6. Ogólny silnik obliczeń `lamela.obliczenia.konstrukcja` — nie stosować")
        A("")
        A("Silnik obliczeń repozytorium zakłada budynek murowano-żelbetowy. Jego wyniki **nie dotyczą tego budynku**, bo:")
        A("")
        A("- liczy nadproża jako żelbetowe, a ściany jako murowe (PN-EN 1996);")
        A("- nie prowadzi obciążeń dachu spadzistego przez krokwie i płatwie do słupków;")
        A("- przyjmuje strefę śniegową 2 i D_min = 1,0 m z innego projektu (dla Lubrzy: strefa I, h_z = 0,8 m — §4).")
        A("")
        A("W pierwszej wersji modelu trafny był tylko jego wniosek o zbyt płytkich blokach werandy. Skorygowano je w "
          "wersji 0.2.")
        A("")
        A("## 7. Dalsze kroki")
        A("")
        A("1. Projekt konstrukcji z obliczeniami połączeń:")
        A("   - wieszaki płatwi werandy przy płatwiach głównych;")
        A("   - stolce na nadprożach;")
        A("   - kotwy słupów werandy i podwalin;")
        A("   - zastrzały werandy, krokwie koszowe, kleszcze.")
        A("2. Nośność tarczowa ścian: potwierdzić z ETA płyty DWD albo dodać poszycie OSB (§5.6).")
        A("3. Opinia geotechniczna, a po niej sprawdzenie bloków i żeber na rzeczywistym gruncie.")
        A("4. Ścianki S0-07 i S0-08 pod płatwią: szczelina ugięciowa i mocowanie przesuwne.")
        A("5. Po każdej zmianie modelu ponownie wygenerować rysunki, IFC i tę weryfikację (README → „Odtworzenie”).")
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
