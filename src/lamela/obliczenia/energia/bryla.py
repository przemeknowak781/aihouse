"""Geometria cieplna budynku z modelu `lamela.model` — elementy przegród pomieszczeń (strefa ogrzewana).

System wymiarów: **wewnętrzne całkowite** (PN-EN ISO 13789:2017 p. 5.? — „overall internal”; PN-EN ISO 14683 Ψ_oi):
* ściany: długość krawędzi wieloboku pomieszczenia (lica wykończone) × wysokość kondygnacji „od podłogi do podłogi”
  (kondygnacja najwyższa / pod dachem: do spodu płyty dachu);
* podłogi i stropy: pole wieloboku podłogi pomieszczenia (lica wykończone);
* okna i drzwi: wymiary otworu w świetle muru (metodologia wzór (59): „pole … w świetle otworu w przegrodzie”);
* mostki: Ψ_oi (węzły liniowe) — `fizyka.mostki`.
Rozpoznanie sąsiedztwa krawędzi pomieszczenia: próbkowanie krawędzi co ≤ 2 cm, dopasowanie do lica ściany
(odległość < 2 cm, kierunek równoległy), po drugiej stronie ściany — pomieszczenie (ta sama kondygnacja) albo
powietrze zewnętrzne; krawędzie bez ściany — granica „wirtualna” (otwarta przestrzeń) albo ostrzeżenie.
Podłogi: najniższa kondygnacja — grunt; wyżej — części nad pomieszczeniami niższej kondygnacji (ogrzewanymi /
nieogrzewanymi) i poza obrysem niższej kondygnacji (strop nad powietrzem zewnętrznym). Stropy/dachy: część nad
pomieszczeniem poza obrysem kondygnacji wyższej, przykryta elementem `dachy` (lub płytą wspornikową typu taras/stropodach).
Pomieszczenie ogrzewane: `temp` ≥ 8 °C i brak `ogrzewane: false`; pozostałe (garaż nieogrzewany) — przestrzenie
nieogrzewane (b_u z bilansu wg PN-EN ISO 13789 p. 6.4 / PN-EN 12831-1).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any

import numpy as np
from shapely.geometry import LineString, Point, Polygon
from shapely.geometry.polygon import orient

from ...dach_spadzisty import OknoPolaciowe, rzut_okna
from ..fizyka.okna import Lamele, Okap
from ..fizyka.u_przegrody import warstwy_stropu

TOL_LICO = 0.02
KROK = 0.02
PRZERWA_OKAPU = 1.0    # [m] maks. szczelina między licem ściany a zadaszeniem odsuniętym, liczonym jak okap (np. taras)


@dataclass
class Element:
    id: str
    rodzaj: str               # sciana | okno | drzwi | brama | podloga | strop | dach
    rola: str                 # sciana_zewn | sciana_nieogrz | sciana_wewn | dach | strop_zewn | strop_nieogrz | strop_nieogrz_gora | strop_wewn | podloga_grunt | okno | drzwi | brama
    pom: str
    sasiad: str               # 'zewn' | 'grunt' | id pomieszczenia
    A: float
    azymut: float | None = None
    nachylenie: float = 90.0
    przegroda: str | None = None       # kod przegrody (nieprzezroczyste) / symbol (otwory)
    uklad: str | None = None           # klucz układu warstw (cache U)
    warstwy: list | None = None        # pełny układ warstw (stropy złożone)
    otwor: Any = None
    sciana: str | None = None
    dlugosc: float = 0.0
    wysokosc: float = 0.0
    zacienienie: dict | None = None    # {"okap": Okap, "lamele": Lamele}
    dach: dict | None = None
    uwagi: str = ""


@dataclass
class PomE:
    id: str
    nazwa: str
    kond: str
    theta: float | None
    ogrzewane: bool
    A: float
    V: float
    h: float
    kategoria: str
    pobyt: bool
    went: dict | None
    raw: dict
    elementy: list[Element] = field(default_factory=list)
    krawedzie: list[dict] = field(default_factory=list)   # {dl, sasiad, sciana, zewn, p, q}

    @property
    def okna(self):
        return [e for e in self.elementy if e.rodzaj == "okno"]


@dataclass
class Bryla:
    model: Any
    pomieszczenia: dict[str, PomE]
    elementy: list[Element]
    wezly_auto: list[dict]
    ostrzezenia: list[str]
    azymut_osi_y: float
    grunt: dict                       # {"A", "P", "w", "przegroda"} — podłoga na gruncie strefy ogrzewanej
    grunt_nieogrz: dict               # to samo dla pomieszczeń nieogrzewanych (garaż)

    @property
    def ogrzewane(self) -> list[PomE]:
        return [p for p in self.pomieszczenia.values() if p.ogrzewane]

    @property
    def nieogrzewane(self) -> list[PomE]:
        return [p for p in self.pomieszczenia.values() if not p.ogrzewane]

    @property
    def A_f(self) -> float:
        return sum(p.A for p in self.ogrzewane)

    @property
    def V_netto(self) -> float:
        return sum(p.V for p in self.ogrzewane)

    def theta_srednia(self) -> float:
        V = sum(p.V for p in self.ogrzewane)
        return sum((p.theta or 20.0) * p.V for p in self.ogrzewane) / V if V else 20.0

    def elementy_obudowy(self, rola: str | None = None) -> list[Element]:
        """Elementy pomieszczeń ogrzewanych do zewnątrz / gruntu / przestrzeni nieogrzewanych."""
        out = []
        for e in self.elementy:
            pm = self.pomieszczenia[e.pom]
            if not pm.ogrzewane:
                continue
            if e.sasiad in ("zewn", "grunt") or (e.sasiad in self.pomieszczenia and not self.pomieszczenia[e.sasiad].ogrzewane):
                if rola is None or e.rola == rola:
                    out.append(e)
        return out


def _az(nx: float, ny: float, azymut_osi_y: float) -> float:
    return (math.degrees(math.atan2(nx, ny)) + azymut_osi_y) % 360.0


def _polys(g):
    if g is None or g.is_empty:
        return []
    if g.geom_type == "Polygon":
        return [g]
    return [x for x in getattr(g, "geoms", []) if x.geom_type == "Polygon"]


def czy_ogrzewane(raw: dict, nazwa: str = "", kategoria: str = "") -> bool:
    """Pomieszczenie ogrzewane: `ogrzewane: false` → nie; `temp` podane → temp ≥ 8 °C; brak `temp` → tak, chyba że
    rodzaj „garaż” (temperatura domyślna — `theta_domyslna`)."""
    if raw.get("ogrzewane") is False:
        return False
    t = raw.get("temp")
    if t is not None:
        return float(t) >= 8.0
    from .wentylacja import rodzaj_pomieszczenia
    return rodzaj_pomieszczenia(nazwa or str(raw.get("nazwa", "")), kategoria, raw) != "garaz"


def theta_domyslna(nazwa: str, kategoria: str = "", raw: dict | None = None) -> float:
    """θ_int wg WT § 134 ust. 2 (rejestr W-150): łazienki 24 °C, pozostałe pomieszczenia mieszkania 20 °C."""
    from .wentylacja import rodzaj_pomieszczenia
    return 24.0 if rodzaj_pomieszczenia(nazwa, kategoria, raw) == "lazienka" else 20.0


def buduj_bryle(m) -> Bryla:
    """Elementy przegród wszystkich pomieszczeń modelu (ogrzewanych i nieogrzewanych)."""
    azy = float(getattr(m, "azymut_osi_y", 0.0) or 0.0)
    ostrz: list[str] = []
    P: dict[str, PomE] = {}
    for r in m.pomieszczenia():
        if r.polygon is None or r.polygon.is_empty:
            ostrz.append(f"pomieszczenie {r.id}: brak wieloboku — pominięte")
            continue
        og = czy_ogrzewane(r.raw, r.nazwa, r.kategoria)
        h = r.wysokosc or 2.5
        th = float(r.temp) if r.temp is not None else None
        if og and th is None:
            th = theta_domyslna(r.nazwa, r.kategoria, r.raw)
            ostrz.append(f"pomieszczenie {r.id} ({r.nazwa}): brak `temp` — przyjęto θ_int = {th:.0f} °C wg WT § 134 ust. 2")
        P[r.id] = PomE(r.id, r.nazwa, r.kond, th, og, r.pow_netto, r.pow_netto * h, h, r.kategoria, r.pobyt_ludzi,
                       r.went, r.raw)
    polys = {r.id: orient(r.polygon, 1.0) for r in m.pomieszczenia() if r.id in P}
    kond_ids = [k.id for k in m.kondygnacje]
    elems: list[Element] = []
    wezly: dict[str, float] = {}
    wezly_opis: dict[str, str] = {}
    n_el = [0]

    def eid(prefix):
        n_el[0] += 1
        return f"{prefix}{n_el[0]:03d}"

    def add_w(typ, dl, opis):
        wezly[typ] = wezly.get(typ, 0.0) + dl
        wezly_opis.setdefault(typ, opis)

    def pom_w(kid, pt, exclude=None):
        pnt = Point(pt)
        for rid, pg in polys.items():
            if rid != exclude and P[rid].kond == kid and pg.buffer(1e-3).contains(pnt):
                return rid
        return None

    outline = {k: m.obrys_kondygnacji(k, "zewn") for k in kond_ids}
    plyty = m.plyty()
    dachy_sp = _dachy_spadziste(m, ostrz)
    oslony_dachow = _polacie_jako_okapy(m)

    def z_dachu(p):
        """Rzędna spodu ciepłego dachu spadzistego nad punktem (None — brak)."""
        from lamela.dach_spadzisty import dachy_spadziste as _ds
        v = [D.z_spod(*p) for D in _ds(m) if D.obrys_cieply is not None and D.obrys_cieply.buffer(0.01).contains(Point(tuple(p)))]
        v = [x for x in v if x is not None]
        return min(v) if v else None

    def h_kond(pm: PomE, kid: str) -> float:
        """Wysokość „od podłogi do podłogi” (wymiary wewnętrzne całkowite); pod dachem — do spodu płyty."""
        k = m.kondygnacja(kid)
        i = kond_ids.index(kid)
        nxt = m.kondygnacja(kond_ids[i + 1]) if i + 1 < len(kond_ids) else None
        c = polys[pm.id].representative_point()
        # płyta bezpośrednio nad pomieszczeniem
        best = None
        for sl in plyty:
            if sl["typ"] == "strop" and sl["nad"] != kid:
                continue
            if sl["spod"] <= k.rzedna + 1.0:
                continue
            if sl["poly_full"].buffer(0.02).contains(c) and (best is None or sl["spod"] < best["spod"]):
                best = sl
        if best is not None and best["typ"] == "strop" and nxt is not None:
            return nxt.rzedna - k.rzedna
        if best is not None:
            return best["spod"] - k.rzedna
        return nxt.rzedna - k.rzedna if nxt else pm.h

    if dachy_sp:                       # pomieszczenia pod połaciami — kubatura z wysokości średniej (skosy + sufity płaskie)
        for pm in P.values():
            if pm.kond != kond_ids[-1]:
                continue
            pg, z0 = polys[pm.id], m.kondygnacja(pm.kond).rzedna
            x0, y0, x1, y1 = pg.bounds
            hs = []
            for x in np.arange(x0 + 0.05, x1, 0.10):
                for y in np.arange(y0 + 0.05, y1, 0.10):
                    pt = Point(x, y)
                    if not pg.contains(pt):
                        continue
                    z = [sl["spod"] for sl in plyty if sl["typ"] == "strop" and sl["spod"] > z0 + 1.0
                         and sl["poly_full"].contains(pt)]
                    zd = z_dachu((x, y))
                    z += [zd] if zd is not None else []
                    if z:
                        hs.append(min(z) - z0)
            if hs:
                pm.V = pm.A * float(np.mean(hs))
    for pm in P.values():
        pg = polys[pm.id]
        kid = pm.kond
        k = m.kondygnacja(kid)
        H = h_kond(pm, kid)
        walls = m.sciany(kid)
        coords = list(pg.exterior.coords)
        # --- krawędzie / ściany ---
        for a, b in zip(coords[:-1], coords[1:]):
            p = np.array(a)
            q = np.array(b)
            L = float(np.hypot(*(q - p)))
            if L < 0.02:
                continue
            u = (q - p) / L
            nout = np.array([u[1], -u[0]])            # CCW → na prawo = na zewnątrz pomieszczenia
            ns = max(2, int(math.ceil(L / KROK)))
            # kandydaci: ściany równoległe, których lico leży na linii krawędzi i których zakres pokrywa krawędź
            kand = []
            for w in walls:
                if abs(u[0] * w.u[1] - u[1] * w.u[0]) > 0.02:
                    continue
                sa_, ta_ = w.st(p)
                sb_, tb_ = w.st(q)
                if max(sa_, sb_) < -TOL_LICO or min(sa_, sb_) > w.L + TOL_LICO:
                    continue
                for side, tf in ((+1, w.t_max), (-1, w.t_min)):
                    if abs(ta_ - tf) < TOL_LICO and abs(tb_ - tf) < TOL_LICO:
                        kand.append((w, side, sa_, sb_))
            klas = []
            for j in range(ns):
                f = (j + 0.5) / ns
                hit = None
                for w, side, sa_, sb_ in kand:
                    s_ = sa_ + (sb_ - sa_) * f
                    if -TOL_LICO <= s_ <= w.L + TOL_LICO:
                        hit = (w.id, side)
                        break
                klas.append(hit)
            # grupowanie
            j = 0
            while j < ns:
                j2 = j
                while j2 + 1 < ns and klas[j2 + 1] == klas[j]:
                    j2 += 1
                dl = (j2 - j + 1) / ns * L
                xa = p + u * (j / ns * L)
                xb = p + u * ((j2 + 1) / ns * L)
                xm = 0.5 * (xa + xb)
                hit = klas[j]
                if hit is None:
                    nb = pom_w(kid, xm + nout * 0.05, exclude=pm.id)
                    if nb is None:
                        ostrz.append(f"{pm.id}: krawędź {dl:.2f} m bez ściany i bez sąsiedniego pomieszczenia "
                                     f"(x={xm[0]:.2f}, y={xm[1]:.2f}) — pominięta")
                    pm.krawedzie.append({"dl": dl, "sasiad": nb or "?", "sciana": None, "zewn": False, "a": xa, "b": xb,
                                         "wirtualna": True})
                    j = j2 + 1
                    continue
                w = m.sciana(hit[0])
                side = hit[1]
                t_other = (w.t_min - 0.08) if side > 0 else (w.t_max + 0.08)
                s_m, _ = w.st(xm)
                probe = w.pt(s_m, t_other)
                nb = pom_w(kid, probe)
                if nb is None:
                    inside_out = outline[kid].buffer(-0.01).contains(Point(probe))
                    sas = "zewn"
                    if inside_out and w.typ != "sciana_zewn":
                        # ściana WEWNĘTRZNA, za którą (wewnątrz obrysu) nie ma pomieszczenia — styk z korpusem innej ściany lub
                        # pustką klatki w strefie ogrzewanej: przegroda adiabatyczna, nie zewnętrzna (runda 2 — fałszywe „U ściany
                        # zewn.” dla SWG/DZ12/SCZB15 na krótkich odcinkach przy narożach)
                        ostrz.append(f"{pm.id}: odcinek {dl:.2f} m ściany wewn. {w.id} bez pomieszczenia po drugiej stronie "
                                     f"(wnętrze obrysu) — przyjęto przegrodę adiabatyczną")
                        pm.krawedzie.append({"dl": dl, "sasiad": "?", "sciana": w.id, "zewn": False, "a": xa, "b": xb,
                                             "wirtualna": True})
                        j = j2 + 1
                        continue
                    if inside_out:
                        ostrz.append(f"{pm.id}: po drugiej stronie ściany {w.id} brak pomieszczenia w obrysie "
                                     f"kondygnacji — przyjęto powietrze zewnętrzne")
                else:
                    sas = nb
                if sas == "zewn":
                    rola = "sciana_zewn"
                elif not P[nb].ogrzewane:
                    rola = "sciana_nieogrz"
                else:
                    rola = "sciana_wewn"
                sa, _ = w.st(xa)
                sb, _ = w.st(xb)
                s0, s1 = min(sa, sb), max(sa, sb)
                az = _az(nout[0], nout[1], azy) if sas == "zewn" else None
                H_w = H
                if sas == "zewn" and dachy_sp and kid == kond_ids[-1]:
                    # ściana pod dachem spadzistym: do spodu połaci (średnio na odcinku) — także ponad sufitem płaskim
                    hs = [z_dachu(xa + (xb - xa) * f + nout * 0.0) for f in np.linspace(0.02, 0.98, 25)]
                    hs = [h_ for h_ in hs if h_ is not None]
                    if hs:
                        H_w = float(np.mean(hs)) - k.rzedna
                A_wall = dl * H_w
                # otwory
                for o in w.otwory:
                    ov = min(o.s1, s1) - max(o.s0, s0)
                    if ov < 0.5 * (o.s1 - o.s0):
                        continue
                    if o.typ == "otwor":
                        continue
                    Ao = o.szer * o.wys
                    A_wall -= Ao
                    if o.typ in ("okno", "fix", "drzwi_przesuwne_HS") or o.raw.get("przeszklone"):
                        rodz, rol = "okno", "okno"
                    elif o.typ == "brama":
                        rodz, rol = "brama", "brama"
                    else:
                        rodz, rol = "drzwi", "drzwi"
                    if sas != "zewn" and P.get(sas) is not None and P[sas].ogrzewane and pm.ogrzewane:
                        continue                               # drzwi wewnętrzne między pom. ogrzewanymi
                    oid = o.id if sas == "zewn" else f"{o.id}@{pm.id}"   # otwór w ścianie wewn. — element z obu stron
                    el = Element(oid, rodz, rol, pm.id, sas, Ao, az, 90.0, o.symbol or o.typ, None, None, o, w.id,
                                 o.szer, o.wys)
                    if sas == "zewn" and rodz == "okno":
                        el.zacienienie = _zacienienie_okna(m, w, o, plyty + oslony_dachow)
                    elems.append(el)
                    pm.elementy.append(el)
                    if sas == "zewn" or not (P.get(sas) and P[sas].ogrzewane):
                        add_w("oscieze", 2 * (o.szer + o.wys), "ościeża, nadproża i progi/parapety otworów (obwód otworu)")
                if A_wall < -1e-6:
                    ostrz.append(f"{pm.id}/{w.id}: pole otworów większe od pola ściany")
                el = Element(eid("W"), "sciana", rola, pm.id, sas, max(A_wall, 0.0), az, 90.0, w.przegroda_kod,
                             w.przegroda_kod, None, None, w.id, dl, H_w)
                elems.append(el)
                pm.elementy.append(el)
                pm.krawedzie.append({"dl": dl, "sasiad": sas, "sciana": w.id, "zewn": sas == "zewn", "a": xa, "b": xb,
                                     "rola": rola, "grubosc": w.grubosc})
                j = j2 + 1
        # narożniki pionowe (krawędzie zewnętrzne sąsiadujące)
        kz = [kr for kr in pm.krawedzie if kr.get("zewn")]
        for k1 in kz:
            for k2 in kz:
                if k1 is k2 or np.hypot(*(k1["b"] - k2["a"])) > 0.03:
                    continue
                d1 = (k1["b"] - k1["a"]) / max(np.hypot(*(k1["b"] - k1["a"])), 1e-9)
                d2 = (k2["b"] - k2["a"]) / max(np.hypot(*(k2["b"] - k2["a"])), 1e-9)
                cr = d1[0] * d2[1] - d1[1] * d2[0]
                if abs(cr) < 0.05:
                    continue
                if cr > 0:
                    add_w("naroznik_wypukly", H, "narożnik zewnętrzny (wypukły) ścian zewnętrznych")
                else:
                    add_w("naroznik_wklesly", H, "narożnik wewnętrzny (wklęsły) ścian zewnętrznych")
        # --- podłoga ---
        pod = pm.raw.get("podloga") or k.podloga
        _pp = m.pomieszczenie(pm.id).polygon_podlogi
        fpoly = _pp if (_pp is not None and not _pp.is_empty) else pg
        i = kond_ids.index(kid)
        if i == 0:
            pp = m.przegroda(pod) if pod else None
            rola = "podloga_grunt" if (pp is None or pp.typ in ("podloga_na_gruncie", "plyta_fund")) else "strop_zewn"
            el = Element(eid("F"), "podloga", rola, pm.id, "grunt" if rola == "podloga_grunt" else "zewn",
                         fpoly.area, None, 0.0, pod, pod)
            elems.append(el)
            pm.elementy.append(el)
            if pm.ogrzewane:
                add_w("sciana_grunt", sum(kr["dl"] for kr in pm.krawedzie if kr.get("zewn")),
                      "połączenie ściana zewnętrzna – podłoga na gruncie / płyta fundamentowa (cokół)")
        else:
            below = kond_ids[i - 1]
            pozost = fpoly
            for rid, pg2 in polys.items():
                if P[rid].kond != below:
                    continue
                inter = fpoly.intersection(pg2)
                if inter.area < 0.05:
                    continue
                pozost = pozost.difference(pg2)
                og2 = P[rid].ogrzewane
                if og2 and pm.ogrzewane and abs((P[rid].theta or 20) - (pm.theta or 20)) < 0.5:
                    continue
                st = _strop_pod(m, below, inter)
                ws, op = warstwy_stropu(m, st or {"grubosc": 0.2}, kid) if st else (None, "")
                rola = ("strop_nieogrz" if not og2 else "strop_wewn")
                el = Element(eid("F"), "strop", rola, pm.id, rid, inter.area, None, 0.0,
                             st.get("id") if st else None, f"{st.get('id') if st else '?'}|{kid}|dol", ws)
                el.uwagi = op
                elems.append(el)
                pm.elementy.append(el)
            ext = fpoly.difference(outline[below].buffer(0.01))
            if ext.area > 0.05:
                st = _strop_pod(m, below, ext)
                ws, op = warstwy_stropu(m, st or {"grubosc": 0.2}, kid) if st else (None, "")
                el = Element(eid("F"), "strop", "strop_zewn", pm.id, "zewn", ext.area, None, 0.0,
                             st.get("id") if st else None, f"{st.get('id') if st else '?'}|{kid}|zewn", ws)
                el.uwagi = op
                if st is None:
                    ostrz.append(f"{pm.id}: podłoga nad powietrzem zewnętrznym ({ext.area:.2f} m²) bez elementu "
                                 "`stropy` — brak układu warstw")
                elems.append(el)
                pm.elementy.append(el)
                if pm.ogrzewane:
                    add_w("strop_zewn_krawedz", ext.boundary.length * 0.5,
                          "krawędź stropu nad powietrzem zewnętrznym (wspornik bryły) — połączenie ze ścianą")
        # --- strop / dach nad ---
        top = kond_ids[i + 1] if i + 1 < len(kond_ids) else None
        pozost = pg
        if top is not None:
            for rid, pg2 in polys.items():
                if P[rid].kond != top:
                    continue
                inter = pg.intersection(pg2)
                if inter.area < 0.05:
                    continue
                if pm.ogrzewane and not P[rid].ogrzewane:
                    st = _strop_pod(m, kid, inter)
                    ws, op = warstwy_stropu(m, st or {"grubosc": 0.2}, top) if st else (None, "")
                    el = Element(eid("C"), "strop", "strop_nieogrz_gora", pm.id, rid, inter.area, None, 0.0,
                                 st.get("id") if st else None, f"{st.get('id') if st else '?'}|{top}|gora", ws)
                    elems.append(el)
                    pm.elementy.append(el)
                elif pm.ogrzewane is False and P[rid].ogrzewane:
                    pass
                elif abs((P[rid].theta or 20) - (pm.theta or 20)) >= 0.5 and pm.ogrzewane and P[rid].ogrzewane:
                    st = _strop_pod(m, kid, inter)
                    ws, op = warstwy_stropu(m, st or {"grubosc": 0.2}, top) if st else (None, "")
                    el = Element(eid("C"), "strop", "strop_wewn", pm.id, rid, inter.area, None, 0.0,
                                 st.get("id") if st else None, f"{st.get('id') if st else '?'}|{top}|gora", ws)
                    elems.append(el)
                    pm.elementy.append(el)
            pozost = pg.difference(outline[top].buffer(0.01))
        z_top = k.rzedna + 0.5
        dachy_pom = 0.0
        for sl in plyty:
            if sl["typ"] == "strop":
                continue
            raw = sl["raw"]
            prz = raw.get("przegroda")
            pp = m.przegroda(prz) if prz else None
            if sl["typ"] == "wspornik" and (pp is None or pp.typ not in ("taras", "stropodach")):
                continue
            if sl["spod"] < z_top:
                continue
            if top is not None and sl["spod"] > m.kondygnacja(top).rzedna + 1.0:
                continue
            inter = pozost.intersection(sl["poly_full"])
            if inter.area < 0.05:
                continue
            el = Element(eid("R"), "dach", "dach", pm.id, "zewn", inter.area, None, 0.0, prz, prz)
            el.dach = raw if sl["typ"] == "dach" else None
            elems.append(el)
            pm.elementy.append(el)
            dachy_pom += inter.area
            if pm.ogrzewane:
                # attyka / krawędź dachu wzdłuż ścian zewnętrznych pomieszczenia
                for kr in pm.krawedzie:
                    if not kr.get("zewn"):
                        continue
                    seg = LineString([tuple(kr["a"]), tuple(kr["b"])])
                    if sl["poly_full"].buffer(0.3).intersection(seg).length > 0.5 * seg.length:
                        add_w("attyka", kr["dl"], "połączenie stropodachu ze ścianą zewnętrzną (attyka / okap)")
        # dachy spadziste nad kondygnacją najwyższą (izolacja w połaci: przegroda dachu, obrys części ciepłej)
        if top is None and pozost.area - dachy_pom > 0.05:
            reszta = pozost
            for ds in dachy_sp:
                for pol, ppol, kat, n_out in ds["polacie"]:
                    inter = reszta.intersection(ppol)
                    if inter.area < 0.05:
                        continue
                    A = inter.area / math.cos(math.radians(kat))
                    az_p = _az(n_out[0], n_out[1], azy)
                    for o in pol["_okna"]:                       # okna połaciowe — potrącone z pola dachu
                        if not inter.contains(Point(tuple(o.srodek))):
                            continue
                        Ao = o.szer * o.wys
                        A -= Ao
                        ew = Element(eid("OD"), "okno", "okno", pm.id, "zewn", Ao, az_p, kat, o.symbol, otwor=o,
                                     dlugosc=o.szer, wysokosc=o.wys)
                        ew.uwagi = f"okno połaciowe {o.id} w połaci {pol.get('id', '?')} ({kat:.1f}°)"
                        elems.append(ew)
                        pm.elementy.append(ew)
                        if pm.ogrzewane:
                            add_w("okno_polaciowe", 2 * (o.szer + o.wys),
                                  "osadzenie okna połaciowego w dachu (obwód ościeżnicy)")
                    el = Element(eid("R"), "dach", "dach", pm.id, "zewn", A, az_p, kat, ds["przegroda"], ds["przegroda"])
                    el.uwagi = f"dach spadzisty {ds['id']} połać {pol.get('id', '?')} ({kat:.1f}°): rzut " \
                               f"{inter.area:.2f} m² / cos α"
                    elems.append(el)
                    pm.elementy.append(el)
                    dachy_pom += inter.area
                    reszta = reszta.difference(ppol)
            if pm.ogrzewane and dachy_sp:
                # połączenia dach–ściana: okap (krawędź równoległa do okapu połaci) / szczyt (pozostałe)
                okapy = [np.asarray(pol["okap"][1], float) - np.asarray(pol["okap"][0], float)
                         for ds in dachy_sp for pol, _pp, _k, _n in ds["polacie"] if pol.get("okap")]
                for kr in pm.krawedzie:
                    if not kr.get("zewn"):
                        continue
                    dv = np.asarray(kr["b"], float) - np.asarray(kr["a"], float)
                    L_ = float(np.hypot(*dv)) or 1.0
                    rown = any(abs(float(dv @ o)) / (L_ * (float(np.hypot(*o)) or 1.0)) > 0.95 for o in okapy)
                    if rown:
                        add_w("dach_spadzisty_okap", kr["dl"], "połączenie dachu spadzistego ze ścianą zewnętrzną (okap)")
                    else:
                        add_w("dach_spadzisty_szczyt", kr["dl"],
                              "połączenie dachu spadzistego ze ścianą szczytową (krawędź boczna)")
        if pozost.area - dachy_pom > 0.5 and pm.ogrzewane:
            ostrz.append(f"{pm.id}: {pozost.area - dachy_pom:.2f} m² sufitu bez rozpoznanego elementu nad "
                         "(dach/strop) — sprawdzić model (konwencja: odsłonięte stropy jako `dachy`)")
        # strop pośredni (ściana zewn. na wysokości stropu nad pomieszczeniem pod pomieszczeniem ogrzewanym)
        if top is not None and pm.ogrzewane:
            for kr in pm.krawedzie:
                if not kr.get("zewn"):
                    continue
                seg = LineString([tuple(kr["a"]), tuple(kr["b"])])
                cov = outline[top].buffer(0.05).intersection(seg.buffer(0.3)).area / max(seg.length * 0.6, 1e-9)
                if cov > 0.5:
                    add_w("strop_posredni", kr["dl"], "połączenie ściany zewnętrznej ze stropem pośrednim")
    # płyty wspornikowe z łącznikiem termicznym / bez
    for sl in plyty:
        if sl["typ"] != "wspornik":
            continue
        raw = sl["raw"]
        prz = raw.get("przegroda")
        pp = m.przegroda(prz) if prz else None
        if pp is not None and pp.typ in ("taras", "stropodach") and False:
            pass
        dl = 0.0
        for kid in kond_ids:
            o = outline[kid]
            if o.is_empty:
                continue
            dl = max(dl, sl["poly_full"].buffer(0.02).intersection(o.exterior).length)
        if dl > 0.1:
            typ = "plyta_wspornikowa_lacznik" if raw.get("lacznik_termiczny") else "plyta_wspornikowa"
            add_w(typ, dl, "płyta wspornikowa przechodząca przez ścianę zewnętrzną" +
                  (" — łącznik termoizolacyjny" if raw.get("lacznik_termiczny") else " — bez łącznika"))
    # połączenia z garażem (ściana dom–garaż do ścian zewnętrznych) — pionowe
    for pm in P.values():
        if not pm.ogrzewane:
            continue
        for kr in pm.krawedzie:
            if kr.get("rola") == "sciana_nieogrz":
                add_w("polaczenie_nieogrz", 0.0, "połączenia przegród dom–garaż (nieogrzewany)")
    # grunt — strefa ogrzewana i nieogrzewana
    def grunt_dane(og: bool) -> dict:
        A = Pp = 0.0
        ww = []
        przs = set()
        for pm in P.values():
            if pm.ogrzewane != og:
                continue
            for e in pm.elementy:
                if e.rola == "podloga_grunt":
                    A += e.A
                    przs.add(e.przegroda)
            if any(e.rola == "podloga_grunt" for e in pm.elementy):
                for kr in pm.krawedzie:
                    sas = kr["sasiad"]
                    eksp = kr.get("zewn") or (og and sas in P and not P[sas].ogrzewane) or \
                        (not og and sas in P and P[sas].ogrzewane)
                    if eksp and kr.get("sciana"):
                        Pp += kr["dl"]
                        ww.append(kr.get("grubosc", 0.4))
        return {"A": A, "P": Pp, "w": float(np.median(ww)) if ww else 0.4, "przegrody": sorted(x for x in przs if x)}
    wezly_l = [{"typ": t, "dlugosc": round(v, 3), "opis": wezly_opis[t], "zrodlo_geometrii": "auto (bryla.py)"}
               for t, v in wezly.items() if v > 0 or t == "polaczenie_nieogrz"]
    return Bryla(m, P, elems, wezly_l, ostrz, azy, grunt_dane(True), grunt_dane(False))


def _polacie_jako_okapy(m) -> list[dict]:
    """Połacie dachów spadzistych jako elementy zacieniające okna (okap / dach werandy): wielobok połaci i funkcja
    rzędnej spodu w punkcie rzutu: z_okap + odl(okap)·tg α − grubość (przegroda okapu) / cos α."""
    out = []
    lst = m.dachy_spadziste() if hasattr(m, "dachy_spadziste") else []
    for d in lst:
        kod = d.get("przegroda_okapu") or d.get("przegroda")
        pp = m.przegroda(kod) if kod else None
        t = float(getattr(pp, "grubosc", 0.0) or 0.30) if pp is not None else 0.30
        for pol in d.get("polacie") or []:
            ok_ = pol.get("okap")
            if not ok_ or len(ok_) < 2 or pol.get("z_okap") is None:
                continue
            try:
                pg = Polygon(pol["obrys"]).buffer(0)
            except Exception:                                    # noqa: BLE001
                continue
            kat = math.radians(float(pol.get("kat") or 0.0))
            lin = LineString([tuple(ok_[0]), tuple(ok_[1])])
            z0 = float(pol["z_okap"])

            def spod_f(p, lin=lin, z0=z0, kat=kat, t=t):
                return z0 + lin.distance(Point(tuple(p))) * math.tan(kat) - t / max(math.cos(kat), 0.2)
            out.append(dict(id=f"{d.get('id')}:{pol.get('id')}", typ="dach_spadzisty", poly_full=pg, spod=z0,
                            spod_f=spod_f, raw={}))
    return out


def _dachy_spadziste(m, ostrz: list) -> list[dict]:
    """Połacie dachów spadzistych (``dachy_spadziste``) w części ciepłej (``obrys_cieply``): wielobok połaci ∩ obrys
    ciepły, kąt, normalna pozioma w stronę okapu (kierunek spadku → azymut połaci)."""
    out = []
    lst = m.dachy_spadziste() if hasattr(m, "dachy_spadziste") else []
    for d in lst:
        prz = d.get("przegroda")
        oc = d.get("obrys_cieply")
        if prz and not oc:
            ostrz.append(f"dach spadzisty {d.get('id')}: bez `obrys_cieply` — zadaszenie poza strefą ogrzewaną, poza "
                         "bilansem przegród (uwzględniony jako element zacieniający okna)")
            continue
        if not prz or not oc:
            ostrz.append(f"dach spadzisty {d.get('id')}: brak `przegroda` lub `obrys_cieply` — pominięty w bilansie")
            continue
        ocp = Polygon(oc).buffer(0)
        pols = []
        for pol in d.get("polacie") or []:
            try:
                pp = Polygon(pol["obrys"]).buffer(0).intersection(ocp)
            except Exception:                                    # noqa: BLE001
                continue
            if pp.is_empty or pp.area < 0.05:
                continue
            kat = float(pol.get("kat") or 0.0)
            ok_ = pol.get("okap")
            if ok_ and len(ok_) >= 2:
                a, b = np.asarray(ok_[0], float), np.asarray(ok_[1], float)
                dv = b - a
                n = np.array([dv[1], -dv[0]]) / (np.hypot(*dv) or 1.0)
                c = np.asarray(Polygon(pol["obrys"]).centroid.coords[0])
                if float((c - a) @ n) > 0:
                    n = -n
            else:
                n = np.array([0.0, -1.0])
            okna = []
            for ok in pol.get("okna") or []:
                try:
                    rz = rzut_okna(pol["okap"], kat, ok)
                    okna.append(OknoPolaciowe(ok, str(ok["id"]), ok.get("symbol"), str(pol.get("id")), rz,
                                              float(ok["szer"]), float(ok["dl"]), kat, oslona=ok.get("oslona")))
                except Exception:                                # noqa: BLE001 — błędy raportuje walidacja modelu
                    continue
            pols.append((dict(pol, _okna=okna), pp, kat, (float(n[0]), float(n[1]))))
        out.append(dict(id=d.get("id"), przegroda=prz, polacie=pols))
    return out


def _strop_pod(m, kid_below: str, region) -> dict | None:
    """Element `stropy` nad kondygnacją `kid_below` pokrywający region (największe przecięcie)."""
    from lamela.model import make_polygon
    best, ba = None, 0.0
    for st in m.stropy():
        if str(st.get("nad")) != kid_below:
            continue
        try:
            P = make_polygon(st["obrys"])
        except Exception:  # noqa: BLE001
            continue
        a = P.intersection(region).area
        if a > ba:
            best, ba = st, a
    if best is None:
        # wspornik pod pomieszczeniem (płyta wspornikowa jako podłoga)
        for w in m.wsporniki():
            P = make_polygon(w["obrys"])
            a = P.intersection(region).area
            if a > ba:
                best, ba = {"id": w.get("id"), "grubosc": w.get("grubosc"), "mat": w.get("mat"), "sufit": w.get("sufit")}, a
    return best


def _zacienienie_okna(m, w, o, plyty) -> dict | None:
    """Okap (płyta nad oknem wysunięta przed lico) i lamele przed oknem — parametry do `fizyka.okna`."""
    es = w.ext_side
    if es is None:
        return None
    t_face = w.face_t(es, "all")
    t0, t1 = o.rama_t
    t_glass = 0.5 * (t0 + t1)
    sm = 0.5 * (o.s0 + o.s1)
    nvec = es * w.n
    wynik = {}
    best = None
    for sl in plyty:
        spod_f = sl.get("spod_f")
        if spod_f is None and (sl["spod"] < o.z1 - 0.05 or sl["spod"] > o.z1 + 3.5):
            continue
        # promień od lica na zewnątrz; zadaszenie odsunięte od ściany (np. taras — obiekt odrębny) przyjmuje się jako
        # okap o wysięgu do dalszej krawędzi, jeżeli szczelina przy licu ≤ PRZERWA_OKAPU (światło przez szczelinę
        # pomija się — przy wysokim Słońcu zasłania je okap budynku)
        p_face = w.pt(sm, t_face + es * 0.02)
        ray = LineString([tuple(p_face), tuple(p_face + nvec * 20.0)])
        seg = sl["poly_full"].intersection(ray)
        if seg.is_empty:
            continue
        if sl["poly_full"].contains(Point(p_face)):
            dl = seg.length
        else:
            pts_ = [c for g in (getattr(seg, "geoms", None) or [seg]) for c in g.coords]
            d_ = [float(np.hypot(c[0] - p_face[0], c[1] - p_face[1])) for c in pts_]
            if min(d_) > PRZERWA_OKAPU:
                continue
            dl = max(d_)
        if dl < 0.05:
            continue
        spod = sl["spod"]
        if spod_f is not None:          # połać dachu spadzistego: spód na zewnętrznej krawędzi (wysięg)
            spod = float(spod_f(np.asarray(p_face) + nvec * dl))
            if spod < o.z1 - 0.05 or spod > o.z1 + 3.5:
                continue
        P = dl + abs(t_face - t_glass) + 0.02
        G = spod - o.z1
        # przedłużenia boczne wzdłuż ściany (oś s): przecięcie z linią równoległą w połowie wysięgu
        tl = t_face + es * (0.02 + dl / 2)
        line = LineString([tuple(w.pt(-50, tl)), tuple(w.pt(w.L + 50, tl))])
        cut = sl["poly_full"].intersection(line)
        if cut.is_empty:
            continue
        ss = [w.st(c)[0] for g in (getattr(cut, "geoms", None) or [cut]) for c in g.coords]
        sa, sb = min(ss), max(ss)
        # oś x zacienienia: e_x = (cos a, −sin a) względem normalnej zewn. — zgodność z kierunkiem u ściany
        ax = math.atan2(nvec[0], nvec[1])
        ex = np.array([math.cos(ax), -math.sin(ax)])
        zgodny = float(ex @ w.u) > 0
        ext_s0 = max(0.0, o.s0 - sa)
        ext_s1 = max(0.0, sb - o.s1)
        ok_ = Okap(wysieg=P, odstep=max(G, 0.0), ext_lewa=ext_s0 if zgodny else ext_s1,
                   ext_prawa=ext_s1 if zgodny else ext_s0)
        kat_ = math.atan2(P, max(G, 0.0) + 0.5 * (o.z1 - o.z0))      # kąt zasłonięcia z połowy wysokości okna
        if best is None or kat_ > best[0]:
            best = (kat_, ok_, sl.get("id"))
    if best:
        wynik["okap"] = best[1]
        wynik["okap_zrodlo"] = best[2]
    for lm in m.lamele():
        a = np.array(lm["linia"][0], float)
        b = np.array(lm["linia"][1], float)
        d = b - a
        Ld = float(np.hypot(*d))
        if Ld < 0.1:
            continue
        if abs(d[0] * w.u[1] - d[1] * w.u[0]) / Ld > 0.05:
            continue
        sa, ta = w.st(a)
        sb, tb = w.st(b)
        tt = 0.5 * (ta + tb)
        if (tt - t_face) * es < -0.01 or abs(tt - t_face) > 1.5:
            continue
        lo, hi = min(sa, sb), max(sa, sb)
        ov_s = max(0.0, min(hi, o.s1) - max(lo, o.s0)) / max(o.s1 - o.s0, 1e-9)
        ov_z = max(0.0, min(lm["z_do"], o.z1) - max(lm["z_od"], o.z0)) / max(o.z1 - o.z0, 1e-9)
        if ov_s > 0.5 and ov_z > 0.5:
            wynik["lamele"] = Lamele(rozstaw=float(lm["rozstaw"]), b=float(lm["b"]), h=float(lm["h"]),
                                     opis=f"{lm.get('id')} (pokrycie {ov_s * ov_z * 100:.0f} %)")
    return wynik or None
