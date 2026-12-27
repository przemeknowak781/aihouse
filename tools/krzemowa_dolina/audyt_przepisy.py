#!/usr/bin/env python3
"""Obliczenia do audytu zgodności z WT — „Dom w Krzemowej Dolinie” (model `model/krzemowa_dolina`).

Liczy z modelu wielkości, których wymagają przepisy rozporządzenia w sprawie warunków technicznych
(Dz.U. 2026 poz. 1579 — „nowe WT”; w nawiasach numeracja WT z 2002 r., t.j. Dz.U. 2022 poz. 1225):

* § 67 (§ 72) — wysokość pomieszczeń przy stropie pochyłym: średnia z najniższej i najwyższej, min. ≥ 1,9 m;
  § 71 (§ 80) — wysokość łazienki (≥ 2,2 m przy wentylacji mechanicznej);
* § 12 (§ 13) — przesłanianie okien: sektor 60° (ramię ≥ 30° od lica), obiekt przesłaniający bliżej niż wysokość
  przesłaniania; ust. 5 — elementy drugorzędne tego samego budynku do 1,8 m od ściany pomija się;
* § 53 (§ 57) — stosunek powierzchni okien (w świetle ościeżnicy) do powierzchni pomieszczenia ≥ 1:8, z oknami
  spełniającymi § 12 (§ 53 ust. 4: okna ponad minimum nie muszą go spełniać);
* § 56 (§ 60) — czas nasłonecznienia w dniu równonocy, ±5 h od górowania, punkt nasłoneczniony przy kącie padania
  ≥ 12° na rzucie, przesłanianie przez zadaszenie tarasu, jego słupy i okapy dachu (promień → przeszkoda);
* § 58, § 70, § 74 (§ 62, § 75, § 79) — drzwi: wymiary w świetle ościeżnicy, kierunek otwierania drzwi łazienki;
* § 63–64 (§ 68–69) — stopnie schodów zewnętrznych do budynku.

Założenia (jawne): rama okna/ościeżnica 0,08 m na stronę (światło ościeżnicy = światło muru − 2·0,08; jak
`tools/audyt_wt.py`), okno połaciowe 0,06 m na stronę, drzwi zewnętrzne przeszklone liczone jak okna, drzwi wewnętrzne: światło ościeżnicy = otwór − 0,10 m (szer.) i − 0,05 m (wys.), drzwi zewnętrzne:
− 0,16 m (szer.) i − 0,08 m (wys.); lokalizacja 52,27° N, 15,43° E (jak wizualizacja); równonoc 23.09.2026.
Model nie jest zmieniany. Wynik: JSON + Markdown.

    python3 tools/krzemowa_dolina/audyt_przepisy.py [--out projekt/krzemowa_dolina/audyt/zgodnosc_obliczenia]
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import math
import sys
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import yaml
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from lamela.model import load_model  # noqa: E402
from lamela.sun import sun_position  # noqa: E402

LAT, LON = 52.27, 15.43
DZIEN_ROWNONOCY = "2026-09-23"
RAMA_OKNA = 0.08
RAMA_POLAC = 0.06                  # okno połaciowe
DRZWI_WEWN = (0.10, 0.05)
DRZWI_ZEWN = (0.16, 0.08)
KROK_MIN = 3                       # krok czasu nasłonecznienia [min]


def _bm():
    """Moduł modelu parametrycznego (geometria dachu: spód dachu ciepłego, sufit płaski)."""
    spec = importlib.util.spec_from_file_location("buduj_model", ROOT / "tools/krzemowa_dolina/buduj_model.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def f(x, n=2):
    return f"{x:.{n}f}".replace(".", ",")


class Audyt:
    def __init__(self, md: Path):
        self.md = md
        self.m = load_model(str(md / "budynek.yaml"), str(md / "dzialka.yaml"), strict=False)
        self.raw = yaml.safe_load((md / "budynek.yaml").read_text(encoding="utf-8"))
        self.bm = _bm()
        self.OS = self.bm.OS
        self.az_y = float(self.raw["uklad"].get("azymut_osi_y", 0.0))
        self.rooms = [r for r in self.m.pomieszczenia() if r.polygon is not None]
        self.laz = next((r.polygon for r in self.rooms if r.nazwa == "Łazienka"), None)
        self.grub = {k: sum(float(w["d"]) for w in v["warstwy"]) for k, v in self.raw["przegrody"].items()
                     if isinstance(v, dict) and v.get("warstwy")}
        self.przeszkody = self._przeszkody()

    # ------------------------------------------------------------------ geometria pomocnicza
    def sufit(self, x, y):
        """Wysokość w świetle nad posadzką ±0,00 w punkcie (x, y) modelu: skos dachu ciepłego, sufit płaski albo strop
        łazienki."""
        h = min(self.bm.spod_main(y + self.OS), self.bm.Z_SUFIT)
        if self.laz is not None and self.laz.contains(Point(x, y)):
            h = min(h, self.bm.Z_SUF_LAZ)
        return h

    def _przeszkody(self):
        """Przeszkody 3D: [(nazwa, wielobok w rzucie, z_dol(x, y), z_gora(x, y), drugorzedna_tego_budynku)]."""
        out = []
        for d in self.raw["dachy_spadziste"]:
            for p in d["polacie"]:
                pol = Polygon(p["obrys"])
                okap = np.asarray(p["okap"], float)
                a, b = okap[0], okap[1]
                t = (b - a) / np.linalg.norm(b - a)
                n_in = np.array([-t[1], t[0]])
                if Polygon(p["obrys"]).contains(Point(*(a + (b - a) / 2 + n_in * 0.05))) is False:
                    n_in = -n_in
                tg = math.tan(math.radians(float(p["kat"])))
                z0 = float(p["z_okap"])
                sym = (d.get("przegroda_okap") or d["przegroda"]) if d.get("obrys_cieply") else d["przegroda"]
                gr = self.grub[sym] / math.cos(math.radians(float(p["kat"])))   # grubość pionowa: okap domu / zadaszenie

                def zt(x, y, a=a, n_in=n_in, tg=tg, z0=z0):
                    return z0 + float(np.dot(np.array([x, y]) - a, n_in)) * tg

                def zb(x, y, zt=zt, gr=gr):
                    return zt(x, y) - gr
                if d.get("obrys_cieply"):                               # dom: tylko okapy poza obrysem ścian
                    pol = pol.difference(Polygon(d["obrys_cieply"]))
                    out.append((f"{d['id']} okap {p['id']}", pol, zb, zt, True))
                else:
                    out.append((f"{d['id']} (zadaszenie tarasu)", pol, zb, zt, False))
        for s in self.raw["slupy"]:
            if s.get("mat") == "DREWNO_C24" and s["xy"][1] < -0.3:      # słupy tarasu
                x, y = s["xy"]
                out.append((s["id"], box(x - 0.07, y - 0.07, x + 0.07, y + 0.07),
                            (lambda x, y, z=s["z_od"]: z), (lambda x, y, z=s["z_do"]: z), False))
        for b in self.raw["belki"]:
            (x0, y0), (x1, y1) = b["os"]
            if min(y0, y1) < -0.3:                                       # belki tarasu
                ln = LineString([(x0, y0), (x1, y1)]).buffer(b["b"] / 2, cap_style=2)
                out.append((b["id"], ln, (lambda x, y, z=b["spod"]: z), (lambda x, y, z=b["spod"] + b["h"]: z), False))
        return out

    def okna(self):
        """Otwory w ścianach zewnętrznych: punkt osi na licu zewn., normalna, wymiary, pomieszczenie."""
        res = []
        for o in self.m.otwory():
            w = o.sciana
            if w is None or w.ext_side is None:
                continue
            n = o.kierunek_zewn
            t_face = w.face_t(w.ext_side, "all")
            sm = (o.s0 + o.s1) / 2
            P = w.pt(sm, t_face)
            Pin = w.pt(sm, -w.ext_side * (abs(t_face) + 0.5))
            room = next((r for r in self.rooms if r.polygon.buffer(0.05).contains(Point(*Pin))), None)
            tang = (o.p1 - o.p0) / np.linalg.norm(o.p1 - o.p0)
            res.append(dict(o=o, P=np.asarray(P, float), n=np.asarray(n, float), t=tang, room=room,
                            a=w.pt(o.s0, t_face), b=w.pt(o.s1, t_face)))
        return res + self.okna_polaciowe()

    def okna_polaciowe(self):
        """Okna w połaciach: środek na wierzchu pokrycia, normalna w rzucie (w dół połaci), punkty w płaszczyźnie szyby."""
        res = []
        for d in self.raw["dachy_spadziste"]:
            for p in d["polacie"]:
                if not p.get("okna"):
                    continue
                a, b = np.asarray(p["okap"][0], float), np.asarray(p["okap"][1], float)
                t = (b - a) / np.linalg.norm(b - a)
                n_in = np.array([-t[1], t[0]])
                if not Polygon(p["obrys"]).contains(Point(*((a + b) / 2 + n_in * 0.05))):
                    n_in = -n_in
                kat = math.radians(float(p["kat"]))
                for o in p["okna"]:
                    c = np.asarray(o["srodek"], float)
                    z = float(p["z_okap"]) + float((c - a) @ n_in) * math.tan(kat)
                    sz, dl = float(o["szer"]), float(o["dl"])
                    pts = [np.array([*(c + t * i * (sz / 2 - 0.1) + n_in * j * (dl / 2 - 0.1) * math.cos(kat)),
                                     z + j * (dl / 2 - 0.1) * math.sin(kat) + 0.05]) for i in (-1, 0, 1) for j in (-1, 0, 1)]
                    ns = SimpleNamespace(id=o["id"], symbol=o.get("symbol", ""), typ="okno_polaciowe", szer=sz, wys=dl, z0=z,
                                         z1=z, parapet=None, sciana_id=f"połać {p['id']}", otwieranie=None)
                    room = next((r for r in self.rooms if r.polygon.contains(Point(*c))), None)
                    res.append(dict(o=ns, P=c, n=-n_in, t=t, room=room, pts=pts))
        return res

    # ------------------------------------------------------------------ § 67, § 71 — wysokości
    def wysokosci(self):
        out = []
        for r in self.rooms:
            g = r.polygon
            xs, ys = np.meshgrid(np.arange(g.bounds[0], g.bounds[2] + 1e-9, 0.02),
                                 np.arange(g.bounds[1], g.bounds[3] + 1e-9, 0.02))
            pts = [(x, y) for x, y in zip(xs.ravel(), ys.ravel()) if g.contains(Point(x, y))]
            h = np.array([self.sufit(x, y) for x, y in pts])
            out.append(dict(id=r.id, nazwa=r.nazwa, pow=r.pow_netto, pobyt=bool(r.pobyt_ludzi), h_min=float(h.min()),
                            h_max=float(h.max()), h_sr=float((h.min() + h.max()) / 2), h_sr_pow=float(h.mean()),
                            udzial_ponizej_2_2=float((h < 2.2).mean())))
        return out

    # ------------------------------------------------------------------ § 12 — przesłanianie (sektor 60°)
    def przeslanianie(self, ok):
        o = ok["o"]
        z_ref = max(o.z0, 0.85)
        P, n, t = ok["P"], ok["n"], ok["t"]
        pts = []
        for nazwa, pol, zb, zt, drug in self.przeszkody:
            if drug and pol.distance(Point(*P)) <= 1.8 + 1e-6:
                continue                                                  # § 12 ust. 5
            if pol.is_empty:
                continue
            for g in getattr(pol, "geoms", [pol]):
                x0, y0, x1, y1 = g.bounds
                for x in np.arange(x0, x1 + 1e-9, 0.05):
                    for y in np.arange(y0, y1 + 1e-9, 0.05):
                        if not g.buffer(1e-6).contains(Point(x, y)):
                            continue
                        v = np.array([x, y]) - P
                        d = float(np.linalg.norm(v))
                        if d < 1e-6 or float(np.dot(v, n)) <= 0:
                            continue
                        h = zt(x, y) - z_ref
                        if h <= 0 or d >= h:
                            continue
                        ang = math.degrees(math.atan2(float(np.dot(v, n)), float(np.dot(v, t))))   # 0..180 od lica
                        pts.append((ang, d, h, nazwa))
        wolne = []
        for a0 in range(30, 91):
            if not any(a0 - 1e-9 <= p[0] <= a0 + 60 + 1e-9 for p in pts):
                wolne.append(a0)
        naj = min(pts, key=lambda p: p[1] - p[2]) if pts else None
        return dict(z_ref=z_ref, spelnione=bool(wolne), sektory_wolne=(min(wolne), max(wolne) + 60) if wolne else None,
                    przeszkoda=(naj[3], naj[1], naj[2]) if naj else None)

    # ------------------------------------------------------------------ § 53 — oświetlenie dzienne
    @staticmethod
    def pow_osc(o):
        if o.typ == "okno_polaciowe":
            return (o.szer - 2 * RAMA_POLAC) * (o.wys - 2 * RAMA_POLAC)
        if o.typ in ("okno", "fix", "drzwi_przesuwne_HS") or (getattr(o, "raw", None) or {}).get("przeszklone"):
            return max(o.szer - 2 * RAMA_OKNA, 0) * max(o.wys - 2 * RAMA_OKNA, 0)
        return 0.0                                                        # drzwi pełne — nie doświetlają

    # ------------------------------------------------------------------ § 56 — nasłonecznienie
    def _zaslonieta(self, p3, s):
        """Czy promień z punktu p3 w kierunku Słońca s (wektor jednostkowy) trafia w przeszkodę (do 15 m w rzucie)."""
        sh = math.hypot(s[0], s[1])
        if sh < 1e-9:
            return False
        for nazwa, pol, zb, zt, _drug in self.przeszkody:
            if pol.is_empty:
                continue
            ray = LineString([(p3[0], p3[1]), (p3[0] + s[0] / sh * 15, p3[1] + s[1] / sh * 15)])
            seg = ray.intersection(pol)
            if seg.is_empty:
                continue
            for g in getattr(seg, "geoms", [seg]):
                cs = list(g.coords)
                for i in range(len(cs) - 1 if len(cs) > 1 else 1):
                    qa = np.array(cs[i])
                    qb = np.array(cs[i + 1]) if len(cs) > 1 else qa
                    for k in np.linspace(0, 1, max(2, int(np.linalg.norm(qb - qa) / 0.02) + 1)):
                        q = qa + (qb - qa) * k
                        dh = float(np.linalg.norm(q - p3[:2]))
                        z = p3[2] + dh * s[2] / sh
                        if zb(*q) - 1e-6 <= z <= zt(*q) + 1e-6:
                            return True
        return False

    def nasl(self, okna):
        t0 = datetime.fromisoformat(DZIEN_ROWNONOCY + " 06:00")
        czasy = [t0 + timedelta(minutes=k) for k in range(0, 13 * 60, KROK_MIN)]
        pos = [sun_position(c, LAT, LON) for c in czasy]
        i_gor = int(np.argmax([e for _a, e in pos]))
        gor = czasy[i_gor]
        az_y = self.az_y
        wyn = {}
        for ok in okna:
            o = ok["o"]
            if self.pow_osc(o) <= 0:
                continue
            pts = ok.get("pts") or []
            if not pts:
                a, b = np.asarray(ok["a"], float), np.asarray(ok["b"], float)
                for u in np.linspace(0.12, 0.88, 4):
                    for zz in np.linspace(o.z0 + 0.1, o.z1 - 0.1, 4):
                        xy = a + (b - a) * u
                        pts.append(np.array([xy[0], xy[1], zz]))
            sl = []
            for c, (az, el) in zip(czasy, pos):
                if abs((c - gor).total_seconds()) > 5 * 3600 or el <= 0:
                    sl.append(False)
                    continue
                azm = math.radians(az - az_y)                           # azymut w układzie modelu (oś y = azymut_osi_y)
                s = np.array([math.sin(azm) * math.cos(math.radians(el)), math.cos(azm) * math.cos(math.radians(el)),
                              math.sin(math.radians(el))])
                sp = s[:2] / np.linalg.norm(s[:2])
                kat = math.degrees(math.asin(max(-1.0, min(1.0, float(np.dot(sp, ok["n"]))))))   # od płaszczyzny okna
                if kat < 12.0:
                    sl.append(False)
                    continue
                sl.append(any(not self._zaslonieta(p, s) for p in pts))
            wyn[o.id] = dict(minuty=sum(sl) * KROK_MIN, maska=sl)
        return wyn, gor, czasy

    # ------------------------------------------------------------------ całość
    def licz(self):
        W = {"wersja": self.raw["meta"]["wersja"], "wysokosci": self.wysokosci()}
        okna = self.okna()
        O = []
        for ok in okna:
            o = ok["o"]
            pr = self.przeslanianie(ok) if self.pow_osc(o) > 0 or o.typ == "drzwi_zewn" else None
            O.append(dict(id=o.id, symbol=o.symbol, typ=o.typ, sciana=o.sciana_id, szer=o.szer, wys=o.wys,
                          parapet=o.parapet, pomieszczenie=ok["room"].id if ok["room"] else None,
                          A_osc=self.pow_osc(o), p12=pr))
        W["okna"] = O
        nas, gor, czasy = self.nasl(okna)
        W["gorowanie"] = gor.strftime("%H:%M")
        # § 53 — stosunek okien do podłogi (wszystkie okna / tylko spełniające § 12)
        S = []
        for r in self.rooms:
            ok_r = [x for x in O if x["pomieszczenie"] == r.id and x["A_osc"] > 0]
            A_all = sum(x["A_osc"] for x in ok_r)
            A_12 = sum(x["A_osc"] for x in ok_r if x["p12"] and x["p12"]["spelnione"])
            # nasłonecznienie pomieszczenia — suma po oknach (dowolny punkt dowolnego okna)
            maski = [nas[x["id"]]["maska"] for x in ok_r if x["id"] in nas]
            minuty = sum(any(ms) for ms in zip(*maski)) * KROK_MIN if maski else 0
            S.append(dict(id=r.id, nazwa=r.nazwa, pow=r.pow_netto, pobyt=bool(r.pobyt_ludzi), okna=[x["id"] for x in ok_r],
                          A_all=A_all, A_12=A_12, k_all=A_all / r.pow_netto, k_12=A_12 / r.pow_netto,
                          nasl_h=minuty / 60.0))
        W["pomieszczenia"] = S
        # pokój dzienny + kuchnia jako jedna przestrzeń (kuchnia otwarta, bez ścianki)
        dz = next((s for s in S if s["nazwa"].startswith("Pokój dzienny")), None)
        ku = next((s for s in S if s["nazwa"] == "Kuchnia"), None)
        if dz and ku:
            W["dzienny_z_kuchnia"] = dict(pow=dz["pow"] + ku["pow"], A_12=dz["A_12"] + ku["A_12"],
                                          k_12=(dz["A_12"] + ku["A_12"]) / (dz["pow"] + ku["pow"]))
        # drzwi
        D = []
        for o in self.m.otwory():
            if o.typ not in ("drzwi", "drzwi_zewn"):
                continue
            ds, dh = DRZWI_ZEWN if o.typ == "drzwi_zewn" else DRZWI_WEWN
            w = o.sciana
            mid = (o.s0 + o.s1) / 2
            r_p = next((r for r in self.rooms if r.polygon.buffer(0.02).contains(Point(*w.pt(mid, w.t_max + 0.35)))), None)
            r_m = next((r for r in self.rooms if r.polygon.buffer(0.02).contains(Point(*w.pt(mid, w.t_min - 0.35)))), None)
            skr = int((o.otwieranie or {}).get("skrzydla", 1) or 1)
            D.append(dict(id=o.id, symbol=o.symbol, typ=o.typ, szer_osc=o.szer - ds, wys_osc=o.wys - dh, skrzydla=skr,
                          skrzydlo=(o.szer - ds) / skr,
                          otwieranie=o.otwieranie, pomieszczenia=[r.nazwa for r in (r_p, r_m) if r]))
        W["drzwi"] = D
        # stopnie tarasu (schody zewnętrzne do wejścia)
        tar = {t["id"]: t for t in self.raw.get("tarasy", [])}
        stp = []
        for nazwa, ids in (("stopnie tarasu (S)", ("T1", "T2", "T3", "T4")), ("podest i stopnie W", ("T5", "T6", "T7"))):
            ids = [k for k in ids if k in tar]
            z_prev = None
            for k in ids:
                x0, y0, x1, y1 = Polygon(tar[k]["obrys"]).bounds
                if z_prev is not None:
                    stp.append(dict(id=f"{nazwa}: {k}", h=z_prev - tar[k]["rzedna"], szer=x1 - x0, gl=y1 - y0))
                elif k == "T5":
                    stp.append(dict(id=f"{nazwa}: {k} (podest, od progu)", h=-tar[k]["rzedna"], szer=y1 - y0, gl=x1 - x0))
                z_prev = tar[k]["rzedna"]
            if ids:
                stp.append(dict(id=f"{nazwa}: teren", h=z_prev - self.teren_przy(Polygon(tar[ids[-1]]["obrys"])), szer=None,
                                gl=None))
        W["stopnie"] = stp
        return W

    def teren_przy(self, g):
        pts = self.m.dz.teren_punkty_widokow() if self.m.dz is not None else None
        if pts is None or len(pts) < 3:
            return -0.50
        from scipy.interpolate import LinearNDInterpolator
        F = LinearNDInterpolator(pts[:, :2], pts[:, 2])
        x0, y0, x1, y1 = g.bounds
        c = [(x, y0 - 0.05) for x in np.linspace(x0, x1, 5)]
        return float(np.nanmin([F(x, y) for x, y in c]))


def raport(W) -> str:
    L = [f"# Obliczenia do audytu zgodności z WT — model v{W['wersja']}", "",
         f"Wygenerowano skryptem `tools/krzemowa_dolina/audyt_przepisy.py` ({datetime.now():%Y-%m-%d}). "
         f"Założenia: rama okna {f(RAMA_OKNA)} m na stronę; równonoc {DZIEN_ROWNONOCY}, górowanie {W['gorowanie']} CEST; "
         f"{LAT}° N, {LON}° E.", "",
         "## Wysokości pomieszczeń (§ 67, § 71)", "",
         "| Nr | Pomieszczenie | Pow. [m²] | h min [m] | h max [m] | h śr. (min+max)/2 [m] | h śr. po powierzchni [m] |",
         "|---|---|---|---|---|---|---|"]
    for r in W["wysokosci"]:
        L.append(f"| {r['id']} | {r['nazwa']} | {f(r['pow'])} | {f(r['h_min'], 3)} | {f(r['h_max'], 3)} | "
                 f"{f(r['h_sr'], 3)} | {f(r['h_sr_pow'], 3)} |")
    L += ["", "## Okna — przesłanianie (§ 12) i powierzchnia w świetle ościeżnicy", "",
          "| Otwór | Symbol | Ściana | Pomieszczenie | Wymiary [m] | A w świetle ościeżnicy [m²] | § 12 | Przeszkoda (d / h) |",
          "|---|---|---|---|---|---|---|---|"]
    for o in W["okna"]:
        p = o["p12"]
        st = "—" if p is None else ("spełniony" if p["spelnione"] else "**niespełniony**")
        prz = "—" if not p or not p["przeszkoda"] else f"{p['przeszkoda'][0]}: {f(p['przeszkoda'][1])} / {f(p['przeszkoda'][2])}"
        L.append(f"| {o['id']} | {o['symbol']} | {o['sciana']} | {o['pomieszczenie']} | {f(o['szer'])} × {f(o['wys'])} | "
                 f"{f(o['A_osc'])} | {st} | {prz} |")
    L += ["", "## Oświetlenie dzienne (§ 53) i nasłonecznienie (§ 56)", "",
          "| Nr | Pomieszczenie | Pow. [m²] | Okna | ΣA okien [m²] | ΣA okien spełn. § 12 [m²] | A/F (wszystkie) | A/F (§ 12) | Nasłonecznienie [h] |",
          "|---|---|---|---|---|---|---|---|---|"]
    for r in W["pomieszczenia"]:
        L.append(f"| {r['id']} | {r['nazwa']} | {f(r['pow'])} | {', '.join(r['okna']) or '—'} | {f(r['A_all'])} | {f(r['A_12'])} | "
                 f"1:{f(1 / r['k_all'], 1) if r['k_all'] else '—'} | 1:{f(1 / r['k_12'], 1) if r['k_12'] else '—'} | {f(r['nasl_h'], 1)} |")
    if "dzienny_z_kuchnia" in W:
        d = W["dzienny_z_kuchnia"]
        L.append(f"\nPokój dzienny z kuchnią (przestrzeń otwarta): {f(d['pow'])} m², okna spełniające § 12: {f(d['A_12'])} m² → "
                 f"1:{f(1 / d['k_12'], 1)}.")
    L += ["", "## Drzwi (§ 58, § 70, § 74)", "", "| Otwór | Typ | Między | Światło ościeżnicy (szac.) [m] | Otwieranie |",
          "|---|---|---|---|---|"]
    for d in W["drzwi"]:
        ow = d["otwieranie"] or {}
        L.append(f"| {d['id']} | {d['typ']} | {' / '.join(d['pomieszczenia'])} | {f(d['szer_osc'])} × {f(d['wys_osc'])}"
                 f"{' (2 skrzydła po ' + f(d['skrzydlo']) + ')' if d['skrzydla'] > 1 else ''} | "
                 f"{ow.get('rodzaj', '')} {ow.get('strona', '')} {ow.get('kierunek', '')} |")
    L += ["", "## Stopnie przy wejściu (§ 63–64)", "", "| Element | Wysokość stopnia [m] | Szerokość biegu [m] | Głębokość stopnia [m] |",
          "|---|---|---|---|"]
    for s in W["stopnie"]:
        L.append(f"| {s['id']} | {f(s['h'], 3)} | {f(s['szer']) if s['szer'] else '—'} | {f(s['gl']) if s['gl'] else '—'} |")
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default=str(ROOT / "model/krzemowa_dolina"))
    ap.add_argument("--out", default=str(ROOT / "projekt/krzemowa_dolina/audyt/zgodnosc_obliczenia"))
    a = ap.parse_args(argv)
    A = Audyt(Path(a.model))
    W = A.licz()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.with_suffix(".md").write_text(raport(W), encoding="utf-8")
    js = json.loads(json.dumps(W, default=lambda x: x.tolist() if hasattr(x, "tolist") else str(x)))
    for v in js.get("okna", []):
        pass
    out.with_suffix(".json").write_text(json.dumps(js, ensure_ascii=False, indent=1), encoding="utf-8")
    print(raport(W))
    return 0


if __name__ == "__main__":
    sys.exit(main())
