"""Oznaczenia graficzne materiałów w przekrojach (PN-B-01030:2000 + uzupełnienia wg praktyki biur).

Kreskowania są generowane jako GEOMETRIA (odcinki, łuki, wypełnienia) przycięta biblioteką shapely do wieloboku.
Rozstawy i rozmiary motywów są podawane w mm NA ARKUSZU i przeliczane przez ``c.k`` — wygląd kreskowania nie
zależy więc od podziałki rzutni (1:20, 1:50, 1:100 wyglądają tak samo "gęsto").

Kody wzorów odpowiadają polu ``kreskowanie`` materiałów w ``model/budynek.yaml`` (np. MUR_SILIKAT).

Źródło oznaczeń:
* PN-B-01030:2000 (tabl. 1): powierzchnia gruntu, podsypka/tynk/zaprawa (kropki), beton niezbrojony i kamień
  (kreski przerywane 45°), beton zbrojony (gęste kreski przerywane 45°), beton lekki (+ kółka), cegły i pustaki
  (linie 45°), drewno (poprzecznie / wzdłuż włókien), sklejka, płyty drewnopochodne, metale (zaczernienie),
  izolacja termiczna i akustyczna (wężyk / zygzak), izolacja wodochronna (pas czarno-biały), szkło, tworzywa.
* Praktyka (materiały nieujęte w normie — oznaczenie przyjęte i objaśniane w legendzie): mur silikatowy,
  rozróżnienie izolacji miękkiej/twardej (wężyk = wełna, zygzak = EPS/XPS/PIR), paroizolacja, grunty
  (nasyp, piasek, żwir, pospółka, ziemia urodzajna), jastrych, płytki.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable

import numpy as np
import shapely
from shapely.geometry import LineString, MultiLineString, Polygon
from shapely.geometry.base import BaseGeometry

from .geom import (arr, circle_pts, dir_deg, lines_of, perp, polygons_of, rect_pts, stable_seed, strip_frame,
                   to_polygon, unit)

HATCH_LAYER = "A-KRESKOWANIE"


@dataclass
class Pattern:
    code: str
    name: str
    source: str
    fn: Callable
    kind: str = "area"   # area | strip (warstwa kierunkowa) | membrane (warstwa cienka / linia)


PATTERNS: dict[str, Pattern] = {}

ALIASES = {
    "ZELBET": "ZELBET", "ŻELBET": "ZELBET", "BETON_ZBROJONY": "ZELBET", "ZB": "ZELBET",
    "BETON": "BETON", "KAMIEN": "BETON", "BETON_NIEZBROJONY": "BETON",
    "SILIKAT": "MUR_SILIKAT", "MUR_SILIKAT": "MUR_SILIKAT", "CERAMIKA": "MUR_CERAMIKA", "CEGLA": "MUR_CERAMIKA",
    "PUSTAK": "MUR_CERAMIKA", "MUR": "MUR_CERAMIKA",
    "BETON_KOMORKOWY": "BETON_KOMORKOWY", "GAZOBETON": "BETON_KOMORKOWY", "BETON_LEKKI": "BETON_LEKKI",
    "WELNA": "IZOL_MIEKKA", "WEŁNA": "IZOL_MIEKKA", "IZOLACJA_MIEKKA": "IZOL_MIEKKA", "MW": "IZOL_MIEKKA",
    "EPS": "IZOL_TWARDA", "STYROPIAN": "IZOL_TWARDA", "IZOLACJA_TWARDA": "IZOL_TWARDA",
    "XPS": "IZOL_XPS", "PIR": "IZOL_PIR",
    "HYDRO": "IZOL_PRZECIWWODNA", "PAPA": "IZOL_PRZECIWWODNA", "MEMBRANA_PVC": "IZOL_PRZECIWWODNA",
    "FOLIA_PE": "PAROIZOLACJA",
    "STAL": "STAL", "METAL": "STAL", "ALUMINIUM": "STAL",
    "DREWNO": "DREWNO_POPRZ", "SZKLO": "SZKLO", "SZKŁO": "SZKLO",
    "TYNK": "TYNK", "ZAPRAWA": "TYNK", "PODSYPKA": "PIASEK", "GK": "PLYTA_GK",
    "JASTRYCH": "JASTRYCH", "WYLEWKA": "JASTRYCH", "PLYTKI": "PLYTKI", "GRES": "PLYTKI",
    "GRUNT": "GRUNT_RODZIMY", "ZASYPKA": "NASYP", "ZWIR": "ZWIR", "ŻWIR": "ZWIR",
}


def resolve(code: str) -> str:
    c = code.upper().strip()
    if c in PATTERNS:
        return c
    if c in ALIASES:
        return ALIASES[c]
    raise KeyError(f"Nieznane oznaczenie materiału {code!r}. Dostępne: {sorted(PATTERNS)}")


def register(code, name, source, kind="area"):
    def deco(fn):
        PATTERNS[code] = Pattern(code, name, source, fn, kind)
        return fn
    return deco


# ================================================================================================ narzędzia
def _parallel(poly: BaseGeometry, angle: float, spacing: float, phase: float = 0.0):
    """Linie równoległe (kąt [°], rozstaw w jednostkach płótna) przycięte do wieloboku.

    Położenie linii zakotwiczone w początku układu — sąsiednie wieloboki mają ciągłe kreskowanie."""
    d = dir_deg(angle)
    n = perp(d)
    x0, y0, x1, y1 = poly.bounds
    corners = np.array([[x0, y0], [x1, y0], [x1, y1], [x0, y1]])
    s = corners @ n
    t = corners @ d
    smin, smax = s.min(), s.max()
    tmin, tmax = t.min() - spacing, t.max() + spacing
    k0 = math.floor((smin - phase) / spacing)
    k1 = math.ceil((smax - phase) / spacing)
    segs = []
    for k in range(k0, k1 + 1):
        ss = phase + k * spacing
        segs.append([n * ss + d * tmin, n * ss + d * tmax])
    if not segs:
        return []
    ml = MultiLineString(segs)
    return lines_of(ml.intersection(poly))


def _parallel_dashed(poly, angle, spacing, dash, gap, stagger=0.5):
    """Linie przerywane równoległe (beton). ``stagger`` — przesunięcie wzoru w kolejnych liniach (ułamek okresu)."""
    d = dir_deg(angle)
    n = perp(d)
    x0, y0, x1, y1 = poly.bounds
    corners = np.array([[x0, y0], [x1, y0], [x1, y1], [x0, y1]])
    s = corners @ n
    t = corners @ d
    per = dash + gap
    k0 = math.floor(s.min() / spacing)
    k1 = math.ceil(s.max() / spacing)
    segs = []
    for k in range(k0, k1 + 1):
        ss = k * spacing
        off = (k * stagger * per) % per
        j0 = math.floor((t.min() - off) / per) - 1
        j1 = math.ceil((t.max() - off) / per) + 1
        for j in range(j0, j1 + 1):
            ta = off + j * per
            segs.append([n * ss + d * ta, n * ss + d * (ta + dash)])
    return lines_of(MultiLineString(segs).intersection(poly))


def _rng(poly, seed=None):
    return np.random.default_rng(seed if seed is not None else stable_seed(poly.bounds, poly.area))


def _random_points(poly, density_per_mm2: float, k: float, rng, min_dist_mm: float = 0.0, inset: float = 0.0):
    """Punkty losowe (rozkład "jittered grid" — równomierny, bez skupisk) wewnątrz wieloboku."""
    x0, y0, x1, y1 = poly.bounds
    step = 1.0 / math.sqrt(density_per_mm2) * k  # jednostki płótna
    if step <= 0:
        return np.zeros((0, 2))
    xs = np.arange(x0, x1 + step, step)
    ys = np.arange(y0, y1 + step, step)
    if len(xs) * len(ys) > 400000:
        step *= math.sqrt(len(xs) * len(ys) / 400000)
        xs = np.arange(x0, x1 + step, step)
        ys = np.arange(y0, y1 + step, step)
    gx, gy = np.meshgrid(xs, ys)
    pts = np.column_stack([gx.ravel(), gy.ravel()])
    pts = pts + (rng.random(pts.shape) - 0.5) * step * 0.9
    target = poly.buffer(-inset) if inset > 0 else poly
    if target.is_empty:
        return np.zeros((0, 2))
    inside = shapely.contains_xy(target, pts[:, 0], pts[:, 1])
    return pts[inside]


def _dots(c, poly, density, rng, layer, dot_mm=0.14, pen=0.25):
    pts = _random_points(poly, density, c.k, rng, inset=0.15 * c.k)
    L = dot_mm * c.k
    ang = rng.random(len(pts)) * math.pi
    for p, a in zip(pts, ang):
        c.prims.append(_seg(layer, pen, p, p + np.array([math.cos(a), math.sin(a)]) * L))


def _seg(layer, pen, a, b):
    from .core import PLine
    return PLine(layer, pen, None, None, None, np.array([a, b]), False, 1.0)


def _emit_lines(c, lines, layer, pen=None, lt=None):
    from .core import PLine
    for ln in lines:
        if len(ln) >= 2:
            c.prims.append(PLine(layer, pen, lt, None, None, np.asarray(ln), False, 1.0))


def _local(ctr, u, v):
    """Funkcja: współrzędne lokalne paska (x wzdłuż u, y wzdłuż v) -> płótno."""
    def f(xy):
        xy = arr(xy)
        return ctr + np.outer(xy[:, 0], u) + np.outer(xy[:, 1], v)
    return f


def _strip(poly, axis=None):
    """Oś paska: z parametru ``axis`` (p1, p2) albo z minimalnego prostokąta opisanego."""
    if axis is not None:
        p1, p2 = np.asarray(axis[0], float), np.asarray(axis[1], float)
        u = unit(p2 - p1)
        if u[0] < -1e-9 or (abs(u[0]) < 1e-9 and u[1] < 0):
            u = -u
        v = perp(u)
        pts = np.asarray(poly.exterior.coords)
        su, sv = pts @ u, pts @ v
        ctr = u * (su.min() + su.max()) / 2 + v * (sv.min() + sv.max()) / 2
        return ctr, u, v, su.max() - su.min(), sv.max() - sv.min()
    return strip_frame(poly)


# ================================================================================================ wzory — PN-B-01030
# Parametry (mm na arkuszu) wg R4 pkt 3.8 [przyjęcia R4 w granicach rysunku normy].
def _parallel_alt(poly, angle, spacing, dash, gap):
    """Linie 45° na przemian ciągłe i przerywane (żelbet wg PN-B-01030 poz. 4)."""
    d = dir_deg(angle)
    n = perp(d)
    x0, y0, x1, y1 = poly.bounds
    corners = np.array([[x0, y0], [x1, y0], [x1, y1], [x0, y1]])
    s_, t = corners @ n, corners @ d
    per = dash + gap
    segs = []
    for k in range(math.floor(s_.min() / spacing), math.ceil(s_.max() / spacing) + 1):
        ss = k * spacing
        if k % 2 == 0:
            segs.append([n * ss + d * (t.min() - spacing), n * ss + d * (t.max() + spacing)])
        else:
            j0 = math.floor(t.min() / per) - 1
            j1 = math.ceil(t.max() / per) + 1
            for j in range(j0, j1 + 1):
                ta = j * per + (k % 4 == 1) * per / 2
                segs.append([n * ss + d * ta, n * ss + d * (ta + dash)])
    return lines_of(MultiLineString(segs).intersection(poly))


def _circle_groups(c, poly, layer, rng, every_mm=8.0, d_mm=0.8):
    """Grupy 2–3 małych kółek (kruszywo lekkie) co ok. ``every_mm``."""
    k = c.k
    centers = _random_points(poly, 1.0 / every_mm ** 2, k, rng, inset=1.2 * k)
    for p in centers:
        n = 2 + int(rng.random() * 2)
        for i in range(n):
            a = rng.random() * 2 * math.pi
            q = p + np.array([math.cos(a), math.sin(a)]) * (0.55 * k if i else 0.0)
            r = (0.5 + 0.5 * rng.random()) * d_mm / 2 * k
            c.circle(q, r, layer, pen="b_cienka")


@register("ZELBET", "Beton zbrojony (żelbet) — 45° na przemian ciągłe i przerywane", "PN-B-01030:2000 poz. 4")
def _zelbet(c, poly, layer, angle=45.0, spacing=1.5, **kw):
    k = c.k
    _emit_lines(c, _parallel_alt(poly, angle, spacing * k, 3.0 * k, 1.0 * k), layer)


@register("BETON", "Beton niezbrojony, kamień — 45° przerywane", "PN-B-01030:2000 poz. 3")
def _beton(c, poly, layer, angle=45.0, spacing=2.0, **kw):
    k = c.k
    _emit_lines(c, _parallel_dashed(poly, angle, spacing * k, 3.0 * k, 1.0 * k, stagger=1.5 / 4.0), layer)


@register("BETON_LEKKI", "Beton lekki — jak beton + grupy kółek", "PN-B-01030:2000 poz. 5")
def _beton_lekki(c, poly, layer, angle=45.0, spacing=2.0, seed=None, **kw):
    k = c.k
    _emit_lines(c, _parallel_dashed(poly, angle, spacing * k, 3.0 * k, 1.0 * k, stagger=1.5 / 4.0), layer)
    _circle_groups(c, poly, layer, _rng(poly, seed))


@register("BETON_LEKKI_ZBROJONY", "Beton lekki zbrojony — jak żelbet + grupy kółek", "PN-B-01030:2000 poz. 6")
def _beton_lekki_zb(c, poly, layer, angle=45.0, spacing=1.5, seed=None, **kw):
    k = c.k
    _emit_lines(c, _parallel_alt(poly, angle, spacing * k, 3.0 * k, 1.0 * k), layer)
    _circle_groups(c, poly, layer, _rng(poly, seed))


@register("BETON_KOMORKOWY", "Beton komórkowy — jak beton lekki (45° przerywane + grupy kółek Ø0,8)",
          "oznaczenie przyjęte (PN-B-01030 poz. 5)")
def _beton_kom(c, poly, layer, angle=45.0, spacing=2.0, seed=None, **kw):
    _beton_lekki(c, poly, layer, angle, spacing, seed)


@register("MUR_CERAMIKA", "Mur z cegieł i pustaków ceramicznych — 45° ciągłe", "PN-B-01030:2000 poz. 7")
def _ceramika(c, poly, layer, angle=45.0, spacing=1.5, **kw):
    _emit_lines(c, _parallel(poly, angle, spacing * c.k), layer)


@register("MUR_SILIKAT", "Mur z bloczków wapienno-piaskowych (silikatowych) — kratka ukośna 45°/135°",
          "oznaczenie przyjęte (brak w PN-B-01030; R4 pkt 3.8)")
def _silikat(c, poly, layer, angle=45.0, spacing=2.0, **kw):
    k = c.k
    _emit_lines(c, _parallel(poly, angle, spacing * k), layer)
    _emit_lines(c, _parallel(poly, angle + 90.0, spacing * k), layer)


@register("DREWNO_POPRZ", "Drewno — przekrój prostopadły do włókien", "PN-B-01030:2000 poz. 8a")
def _drewno_poprz(c, poly, layer, **kw):
    mrr = poly.minimum_rotated_rectangle
    if poly.area < 0.85 * mrr.area and not kw.get("_czesc"):
        # wielobok scalony (np. belka + przylegająca cienka okładzina): części grubsze niż 1 mm na papierze osobno
        d = 0.5 * c.k
        parts = [p for p in polygons_of(poly.buffer(-d, join_style=2).buffer(d, join_style=2).intersection(poly))
                 if p.area > 1.0 * c.k ** 2]
        if parts:
            for p in parts:
                _drewno_poprz(c, p, layer, _czesc=True)
            return
    q = np.asarray(mrr.exterior.coords)[:4]
    _emit_lines(c, lines_of(MultiLineString([[q[0], q[2]], [q[1], q[3]]]).intersection(poly)), layer)
    ctr = q.mean(axis=0)
    r_max = 0.5 * min(np.linalg.norm(q[1] - q[0]), np.linalg.norm(q[2] - q[1]))
    for f in (0.3, 0.55, 0.8):
        ring = LineString(np.vstack([circle_pts(ctr, r_max * f, 48), circle_pts(ctr, r_max * f, 48)[:1]]))
        _emit_lines(c, lines_of(ring.intersection(poly)), layer)


@register("DREWNO_WZDL", "Drewno — przekrój wzdłuż włókien", "PN-B-01030:2000 poz. 8b", kind="strip")
def _drewno_wzdl(c, poly, layer, axis=None, spacing=1.1, **kw):
    k = c.k
    ctr, u, v, L, t = _strip(poly, axis)
    f = _local(ctr, u, v)
    n = max(1, int(t / (spacing * k)))
    lines = []
    xs = np.linspace(-L / 2, L / 2, max(8, int(L / (0.8 * k))))
    for i in range(n):
        y = -t / 2 + (i + 0.5) * t / n
        ph = i * 1.7
        amp = 0.18 * k
        wl = 18.0 * k
        ys = y + amp * np.sin(2 * math.pi * xs / wl + ph)
        lines.append(f(np.column_stack([xs, ys])))
    ml = MultiLineString([ln.tolist() for ln in lines])
    _emit_lines(c, lines_of(ml.intersection(poly)), layer)


@register("SKLEJKA", "Sklejka", "PN-B-01030:2000 poz. 9", kind="strip")
def _sklejka(c, poly, layer, axis=None, spacing=0.4, **kw):
    ctr, u, v, L, t = _strip(poly, axis)
    _emit_lines(c, _parallel(poly, math.degrees(math.atan2(u[1], u[0])), spacing * c.k,
                             phase=float(ctr @ v)), layer)


@register("PLYTA_DREWNOPOCHODNA", "Płyty drewnopochodne (OSB, MFP, wiórowe)", "PN-B-01030:2000 poz. 10",
          kind="strip")
def _osb(c, poly, layer, axis=None, spacing=1.5, **kw):
    ctr, u, v, L, t = _strip(poly, axis)
    _emit_lines(c, _parallel(poly, math.degrees(math.atan2(u[1], u[0])) + 90.0, spacing * c.k,
                             phase=float(ctr @ u)), layer)


@register("STAL", "Metale (stal, aluminium) — zaczernienie", "PN-B-01030:2000 poz. 11")
def _stal(c, poly, layer, **kw):
    ctr, u, v, L, t = strip_frame(poly)
    if t / c.k <= 3.0:
        c.fill(poly, "A-WYPELNIENIA", "#000000")
    else:  # duże przekroje: kreskowanie 45° gęste 0,7 mm (ISO 128-3 7.5, R4 pkt 3.8)
        _emit_lines(c, _parallel(poly, 45.0, 0.7 * c.k), layer)


def _meander(c, poly, layer, axis, pitch_rel, pitch_min, pitch_max, gap_mm=0.15):
    k = c.k
    ctr, u, v, L, t = _strip(poly, axis)
    f = _local(ctr, u, v)
    g = gap_mm * k
    tt = t - 2 * g
    if tt <= 0:
        return
    p = min(max(pitch_rel * t / k, pitch_min), pitch_max) * k   # rozstaw nóżek
    r = p / 2.0
    y0, y1 = -tt / 2, tt / 2
    if tt < 2 * r + 0.05 * k:  # za cienko na nóżki — sinusoida
        xs = np.linspace(-L / 2, L / 2, max(16, int(L / (0.2 * k))))
        ys = (tt / 2) * np.sin(2 * math.pi * xs / (2 * p))
        pts = [np.column_stack([xs, ys])]
    else:
        n = int(math.ceil(L / p)) + 2
        x = -L / 2 - p
        pts_list = []
        up = True
        for i in range(n):
            if up:
                pts_list.append([x, y0 + r if i else y0])
                pts_list.append([x, y1 - r])
                a = np.linspace(math.pi, 0.0, 10)
                pts_list.extend(np.column_stack([x + r + r * np.cos(a), y1 - r + r * np.sin(a)]).tolist())
            else:
                pts_list.append([x, y1 - r])
                pts_list.append([x, y0 + r])
                a = np.linspace(math.pi, 2 * math.pi, 10)
                pts_list.extend(np.column_stack([x + r + r * np.cos(a), y0 + r + r * np.sin(a)]).tolist())
            x += p
            up = not up
        pts = [np.array(pts_list)]
    ls = LineString(f(pts[0]).tolist())
    _emit_lines(c, lines_of(ls.intersection(poly)), layer)


def _zigzag(c, poly, layer, axis, per_rel, per_min, per_max, gap_mm=0.15, double=False):
    k = c.k
    ctr, u, v, L, t = _strip(poly, axis)
    f = _local(ctr, u, v)
    g = gap_mm * k
    tt = t - 2 * g
    if tt <= 0:
        return
    per = min(max(per_rel * t / k, per_min), per_max) * k
    n = int(math.ceil(L / per)) + 2
    xs = -L / 2 - per + np.arange(2 * n + 1) * per / 2.0
    ys = np.where(np.arange(len(xs)) % 2 == 0, -tt / 2, tt / 2)
    ls = LineString(f(np.column_stack([xs, ys])).tolist())
    _emit_lines(c, lines_of(ls.intersection(poly)), layer)
    if double:
        ls2 = LineString(f(np.column_stack([xs + per / 2.0, ys])).tolist())
        _emit_lines(c, lines_of(ls2.intersection(poly)), layer)


@register("IZOL_MIEKKA", "Izolacja termiczna miękka (wełna mineralna) — meander „UUU”",
          "PN-B-01030:2000 poz. 12 (przypisanie do wełny — konwencja projektu)", kind="strip")
def _welna(c, poly, layer, axis=None, pitch=2.0, **kw):
    _meander(c, poly, layer, axis, 0.0, pitch, pitch)


@register("IZOL_TWARDA", "Izolacja termiczna twarda (EPS) — zygzak „VVV”",
          "PN-B-01030:2000 poz. 12 (przypisanie do EPS — konwencja projektu)", kind="strip")
def _eps(c, poly, layer, axis=None, pitch=2.0, **kw):
    _zigzag(c, poly, layer, axis, 0.0, pitch, pitch)


@register("IZOL_XPS", "Izolacja termiczna twarda (XPS) — zygzak podwójny", "oznaczenie przyjęte (odmiana poz. 12)",
          kind="strip")
def _xps(c, poly, layer, axis=None, pitch=2.8, **kw):
    _zigzag(c, poly, layer, axis, 0.0, pitch, pitch, double=True)


@register("IZOL_PIR", "Izolacja termiczna twarda (PIR/PUR) — zygzak z okładzinami",
          "oznaczenie przyjęte (odmiana poz. 12)", kind="strip")
def _pir(c, poly, layer, axis=None, **kw):
    k = c.k
    ctr, u, v, L, t = _strip(poly, axis)
    f = _local(ctr, u, v)
    g = 0.35 * k
    if t > 3 * g:
        for y in (-t / 2 + g, t / 2 - g):
            ls = LineString(f([[-L, y], [L, y]]).tolist())
            _emit_lines(c, lines_of(ls.intersection(poly)), layer)
    _zigzag(c, poly, layer, axis, 0.0, 2.0, 2.0, gap_mm=0.5)


def _membrane_center(poly, axis):
    ctr, u, v, L, t = _strip(poly, axis)
    return ctr - u * L / 2, ctr + u * L / 2, t


@register("IZOL_PRZECIWWODNA", "Izolacja przeciwwodna (papa, membrana) — pas czarno-biały",
          "PN-B-01030:2000 poz. 13", kind="membrane")
def _hydro(c, poly, layer, axis=None, **kw):
    a, b, t = _membrane_center(poly, axis)
    membrane(c, [a, b], "przeciwwodna", width_mm=max(1.0, min(t / c.k, 1.4)))


@register("IZOL_PRZECIWWILGOCIOWA", "Izolacja przeciwwilgociowa (cienka warstwa) — linia bardzo gruba",
          "PN-B-01030 poz. 13 / R4 pkt 3.8", kind="membrane")
def _hydro2(c, poly, layer, axis=None, **kw):
    a, b, t = _membrane_center(poly, axis)
    membrane(c, [a, b], "przeciwwilgociowa")


@register("PAROIZOLACJA", "Paroizolacja (folia PE) — linia kreskowa cienka 3/1 po ciepłej stronie",
          "oznaczenie przyjęte (R4 pkt 3.8)", kind="membrane")
def _paro(c, poly, layer, axis=None, **kw):
    a, b, t = _membrane_center(poly, axis)
    membrane(c, [a, b], "paroizolacja")


@register("MEMBRANA_PAROPRZEP", "Membrana paroprzepuszczalna / wiatroizolacja", "oznaczenie przyjęte",
          kind="membrane")
def _wiatro(c, poly, layer, axis=None, **kw):
    a, b, t = _membrane_center(poly, axis)
    membrane(c, [a, b], "paroprzepuszczalna")


@register("SZKLO", "Szkło i inne materiały przezroczyste", "PN-B-01030:2000 poz. 14", kind="strip")
def _szklo(c, poly, layer, axis=None, **kw):
    k = c.k
    ctr, u, v, L, t = _strip(poly, axis)
    f = _local(ctr, u, v)
    step = 7.0 * k
    segs = []
    n = int(L / step)
    for i in range(n + 1):
        x0 = -L / 2 + (i + 0.5) * step - 0.5 * k
        for j in range(3):
            xa = x0 + j * 0.45 * k
            segs.append(f([[xa - 0.3 * t, -0.42 * t], [xa + 0.3 * t, 0.42 * t]]).tolist())
    if segs:
        _emit_lines(c, lines_of(MultiLineString(segs).intersection(poly)), layer)


@register("TWORZYWO", "Tworzywa sztuczne", "PN-B-01030:2000 poz. 15")
def _tworzywo(c, poly, layer, angle=45.0, **kw):
    _emit_lines(c, _parallel(poly, angle, 0.35 * c.k), layer)


DOTS_PER_MM2 = 0.25   # kropki: 25/cm² [przyjęcie silnika; R4 pkt 3.8 proponuje ok. 8/cm² — tu gęściej, wg reprodukcji PN]


@register("TYNK", "Tynk, zaprawa — kropki nieregularne", "PN-B-01030:2000 poz. 2")
def _tynk(c, poly, layer, seed=None, density=None, **kw):
    ctr, u, v, L, t = strip_frame(poly)
    if t / c.k < 0.5:
        return
    _dots(c, poly, density or DOTS_PER_MM2 * 1.4, _rng(poly, seed), layer, 0.12)


@register("PLYTA_GK", "Płyta gipsowo-kartonowa", "oznaczenie przyjęte (odmiana poz. 2)")
def _gk(c, poly, layer, seed=None, **kw):
    ctr, u, v, L, t = strip_frame(poly)
    if t / c.k < 0.5:
        return
    _dots(c, poly, DOTS_PER_MM2 * 2.5, _rng(poly, seed), layer, 0.08)


@register("JASTRYCH", "Jastrych (wylewka) cementowy/anhydrytowy — kropki", "PN-B-01030:2000 poz. 2 (zaprawa)")
def _jastrych(c, poly, layer, seed=None, density=None, **kw):
    ctr, u, v, L, t = strip_frame(poly)
    if t / c.k < 0.5:
        return
    _dots(c, poly, density or DOTS_PER_MM2, _rng(poly, seed), layer, 0.14)


@register("PLYTKI", "Płytki ceramiczne / gres (okładzina)", "oznaczenie przyjęte")
def _plytki(c, poly, layer, **kw):
    ctr, u, v, L, t = strip_frame(poly)
    if t / c.k < 0.5:
        return
    _emit_lines(c, _parallel(poly, 45.0, 0.45 * c.k), layer)
    _emit_lines(c, _parallel(poly, math.degrees(math.atan2(u[1], u[0])) + 90.0, 8.0 * c.k), layer, pen="cienka")


# ------------------------------------------------------------------------------------------------ grunty
def _circles(c, poly, density, r_mm, layer, rng):
    pts = _random_points(poly, density, c.k, rng, inset=r_mm[1] * c.k * 1.2)
    rs = (r_mm[0] + (r_mm[1] - r_mm[0]) * rng.random(len(pts))) * c.k
    placed = []
    for p, r in zip(pts, rs):
        ok = True
        for q, rq in placed[-40:]:
            if (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 < (r + rq + 0.2 * c.k) ** 2:
                ok = False
                break
        if ok:
            placed.append((p, r))
            c.circle(p, r, layer, pen="b_cienka")


@register("GRUNT_RODZIMY", "Grunt rodzimy (powierzchnia gruntu w przekroju)", "PN-B-01030:2000 poz. 1")
def _grunt(c, poly, layer, depth_mm=2.0, **kw):
    """Pas oznaczenia przy krawędziach "górnych" wieloboku (normalna zewn. skierowana w górę)."""
    k = c.k
    ext = np.asarray(poly.exterior.coords)
    if poly.exterior.is_ccw is False:
        ext = ext[::-1]
    for a, b in zip(ext[:-1], ext[1:]):
        d = b - a
        L = np.hypot(*d)
        if L < 1e-9:
            continue
        uu = d / L
        nout = np.array([uu[1], -uu[0]])  # dla CCW normalna zewnętrzna = obrót o -90°
        if nout[1] < 0.5:
            continue
        ground_band(c, [a, b], layer=layer, depth_mm=depth_mm, below=-nout, clip=poly)


def ground_band(c, pts, layer=HATCH_LAYER, depth_mm=2.0, period_mm=2.0, below=None, clip=None):
    """Symbol powierzchni gruntu wg PN-B-01030 poz. 1 (R4-I02): pod linią terenu krótkie ukośne kreski
    (dł. ok. 2 mm, co 2 mm) na przemian „/” i „\\”."""
    k = c.k
    pts = arr(pts)
    D = depth_mm * k
    per = period_mm * k
    segs = []
    for a, b in zip(pts[:-1], pts[1:]):
        d = b - a
        L = float(np.hypot(*d))
        if L < 1e-9:
            continue
        uu = d / L
        nb = below if below is not None else np.array([uu[1], -uu[0]])
        nb = np.asarray(nb) / np.hypot(*nb)
        n = max(1, int(L // per))
        off = (L - (n - 1) * per) / 2.0
        h = D * 0.7071
        for i in range(n):
            x = off + i * per
            P = a + uu * x
            if i % 2 == 0:   # "/"
                segs.append([P - uu * h / 2 + nb * h, P + uu * h / 2])
            else:            # "\\"
                segs.append([P - uu * h / 2, P + uu * h / 2 + nb * h])
    if not segs:
        return
    geo = MultiLineString([np.asarray(s_).tolist() for s_ in segs])
    if clip is not None:
        geo = geo.intersection(clip)
    _emit_lines(c, lines_of(geo), layer)


@register("NASYP", "Nasyp, zasypka (grunt nasypowy)", "oznaczenie przyjęte")
def _nasyp(c, poly, layer, seed=None, **kw):
    rng = _rng(poly, seed)
    k = c.k
    pts = _random_points(poly, 0.25, k, rng, inset=0.6 * k)
    for p in pts:
        a = rng.random() * math.pi
        L = (0.5 + 0.6 * rng.random()) * k
        dvec = np.array([math.cos(a), math.sin(a)]) * L / 2
        c.prims.append(_seg(layer, None, p - dvec, p + dvec))
    _dots(c, poly, DOTS_PER_MM2 * 1.2, rng, layer, 0.12)


@register("PIASEK", "Piasek, podsypka piaskowa", "PN-B-01030:2000 poz. 2 (podsypka)")
def _piasek(c, poly, layer, seed=None, **kw):
    _dots(c, poly, DOTS_PER_MM2 * 2.0, _rng(poly, seed), layer, 0.12)


@register("ZWIR", "Żwir, tłuczeń", "oznaczenie przyjęte")
def _zwir(c, poly, layer, seed=None, **kw):
    _circles(c, poly, 0.45, (0.25, 0.55), layer, _rng(poly, seed))


@register("POSPOLKA", "Pospółka (mieszanka piaskowo-żwirowa)", "oznaczenie przyjęte")
def _pospolka(c, poly, layer, seed=None, **kw):
    rng = _rng(poly, seed)
    _circles(c, poly, 0.22, (0.25, 0.5), layer, rng)
    _dots(c, poly, DOTS_PER_MM2 * 1.5, rng, layer, 0.12)


@register("HUMUS", "Ziemia urodzajna (humus)", "oznaczenie przyjęte")
def _humus(c, poly, layer, seed=None, **kw):
    rng = _rng(poly, seed)
    k = c.k
    pts = _random_points(poly, 0.22, k, rng, inset=0.8 * k)
    for p in pts:
        for dx in (-0.35, 0.0, 0.35):
            a = p + np.array([dx * k, 0])
            c.prims.append(_seg(layer, None, a, a + np.array([dx * 0.6 * k, 0.6 * k])))
    _dots(c, poly, DOTS_PER_MM2, rng, layer, 0.12)


# ================================================================================================ API
def hatch(c, shape, material: str, layer: str = HATCH_LAYER, outline: bool = False, outline_layer: str | None = None,
          outline_pen=None, **params):
    """Kreskuje wielobok(i) ``shape`` (shapely lub lista punktów) wzorem materiału ``material``.

    Parametry wzorów (opcjonalne): ``angle`` [°] (kreskowania liniowe; sąsiednie elementy kreskować w różnych
    kierunkach), ``spacing`` [mm papieru], ``axis`` ((p1, p2) — kierunek warstwy dla wzorów kierunkowych: wężyk,
    zygzak, drewno wzdłużne), ``seed`` (wzory losowe).
    """
    code = resolve(material)
    g = to_polygon(shape)
    band = params.pop("band_mm", "auto")
    for poly in polygons_of(g):
        if poly.area <= 0:
            continue
        target = poly
        if PATTERNS[code].kind == "area" and code not in ("GRUNT_RODZIMY", "STAL") and band:
            # duże pola kreskuje się pasem przy brzegu (PN-EN ISO 128-3 / R4 pkt 3.8: pas 5 mm)
            bw = 5.0 if band == "auto" else float(band)
            _c, _u, _v, _L, t = strip_frame(poly)
            if band != "auto" or t / c.k > 30.0:
                inner = poly.buffer(-bw * c.k)
                if not inner.is_empty:
                    target = poly.difference(inner)
        for part in polygons_of(target):
            PATTERNS[code].fn(c, part, layer, **params)
        if outline:
            c.geom(poly, outline_layer or layer, pen=outline_pen)


def membrane(c, pts, kind: str = "przeciwwodna", layer: str = "A-IZOL-WODNA", width_mm: float | None = None):
    """Warstwa cienka rysowana wzdłuż łamanej ``pts``:

    * ``przeciwwodna`` — pas czarno-biały (PN-B-01030 poz. 13): gruba czarna linia z białymi przerwami,
    * ``przeciwwilgociowa`` — linia pogrubiona,
    * ``paroizolacja`` — linia kreskowa drobna średniej grubości,
    * ``paroprzepuszczalna`` — linia punktowa krótka cienka.
    """
    pts = arr(pts)
    if kind == "przeciwwodna":
        # pas czarny z białymi prostokątami: czarny 3 mm / biały 1,5 mm (R4 pkt 3.8), szer. pasa ≥ 0,7 mm
        w = min((0.7, 1.0, 1.4), key=lambda x: abs(x - max(0.7, width_mm or 1.0)))  # szereg ISO 128-2
        c.polyline(pts, layer, pen=w, color="#000000")
        from .core import PLine
        c.add(PLine(layer, {0.7: 0.35, 1.0: 0.5, 1.4: 0.7}[w], "HYDRO_OKNA", "#ffffff", 23.5, pts, False, 1.0))
    elif kind == "przeciwwilgociowa":
        c.polyline(pts, layer, pen=width_mm or "b_gruba")
    elif kind == "paroizolacja":
        c.polyline(pts, layer, pen=width_mm or "cienka", lt="KRESKOWA_3_1")
    elif kind == "paroprzepuszczalna":
        c.polyline(pts, layer, pen=width_mm or "cienka", lt="PUNKTOWA_KROTKA", lt_scale=0.6)
    else:
        raise ValueError(kind)


def ground_line(c, pts, layer: str = "A-TEREN", band: bool = True, depth_mm: float = 2.0):
    """Linia terenu w przekroju/elewacji: linia gruba + (opcjonalnie) pas oznaczenia gruntu pod nią."""
    c.polyline(pts, layer, pen="b_gruba")
    if band:
        ground_band(c, pts, HATCH_LAYER, depth_mm)


# ------------------------------------------------------------------------------------------------ legenda
def legend(c, x: float, y_top: float, codes, cols: int = 1, col_w: float = 88.0, sw: tuple = (14.0, 7.0),
           h: float = 1.8, title: str | None = "OZNACZENIA MATERIAŁÓW (PN-B-01030)", row_gap: float = 2.0,
           show_source: bool = True, layer: str = "R-LEGENDA"):
    """Legenda materiałów: próbka (kreskowanie w ramce) + nazwa (+ źródło oznaczenia, kursywą). Rysowana na płótnie
    ``c`` (zwykle arkusz, mm). Opisy zawijane do szerokości kolumny, wysokość wiersza dopasowana do treści.
    Zwraca prostokąt (x0, y0, x1, y1)."""
    from .sheet import wrap
    k = c.k
    y = y_top
    if title:
        c.text((x, y - 3.5 * k), title, 3.5, style="bold", layer=layer)
        y -= 7.0 * k
    rows = []
    for code in codes:
        cd = resolve(code) if not isinstance(code, tuple) else resolve(code[0])
        label = PATTERNS[cd].name if not isinstance(code, tuple) else code[1]
        rows.append((cd, label))
    n = len(rows)
    per_col = int(math.ceil(n / cols))
    avail = col_w - sw[0] - 4.5
    hs = 1.8
    ymin = y
    for col in range(cols):
        yy = y
        for cd, label in rows[col * per_col:(col + 1) * per_col]:
            x0 = x + col * col_w * k
            lab_ls = wrap(label, avail, h)
            src_ls = wrap(PATTERNS[cd].source, avail, hs, "italic") if show_source else []
            block = len(lab_ls) * h * 1.5 + len(src_ls) * hs * 1.45
            rh = max(sw[1], block) + row_gap
            y0 = yy - row_gap - max(sw[1], block) / 2.0 - sw[1] / 2.0   # dół próbki (wyśrodkowanej w wierszu)
            box = Polygon(rect_pts(x0, y0, x0 + sw[0] * k, y0 + sw[1] * k))
            pat = PATTERNS[cd]
            if pat.kind == "membrane":
                pat.fn(c, box, HATCH_LAYER, axis=[(x0, y0 + sw[1] * k / 2), (x0 + sw[0] * k, y0 + sw[1] * k / 2)])
                c.rect(x0, y0, x0 + sw[0] * k, y0 + sw[1] * k, layer=layer, pen="b_cienka", lt="KROPKOWA")
            elif cd == "GRUNT_RODZIMY":
                ground_line(c, [(x0, y0 + sw[1] * k * 0.8), (x0 + sw[0] * k, y0 + sw[1] * k * 0.8)], layer=layer)
            elif cd == "STAL":   # w legendzie: zaczernienie (przekroje cienkie)
                c.fill(box, "A-WYPELNIENIA", "#000000")
            else:
                hatch(c, box, cd, HATCH_LAYER, band_mm=None)
                c.rect(x0, y0, x0 + sw[0] * k, y0 + sw[1] * k, layer=layer, pen="srednia")
            tx = x0 + (sw[0] + 2.5) * k
            ty = y0 + sw[1] * k / 2 + block * k / 2 - h * k       # linia bazowa pierwszego wiersza opisu
            for j, s_ in enumerate(lab_ls):
                c.text((tx, ty - j * h * 1.5 * k), s_, h, layer=layer)
            ty2 = ty - len(lab_ls) * h * 1.5 * k + (h - hs) * k
            for j, s_ in enumerate(src_ls):
                c.text((tx, ty2 - j * hs * 1.45 * k), s_, hs, layer=layer, style="italic", color="#505050")
            yy -= rh * k
        ymin = min(ymin, yy)
    return (x, ymin, x + cols * col_w * k, y_top)
