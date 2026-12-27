"""Dachy spadziste — geometria połaci (SCHEMAT_MODELU §11).

Połać = płaski fragment dachu: rzut ``obrys`` (CCW), linia ``okap`` (krawędź najniższa), ``z_okap`` — rzędna WIERZCHU
pokrycia na linii okapu, ``kat`` — nachylenie [°]. Wierzch połaci: z(x, y) = z_okap + tg(kat)·odl(okap → punkt), gdzie odl
mierzona prostopadle do okapu w stronę wnętrza obrysu. Warstwy przegrody (typ ``dach_spadzisty``, od GÓRY do DOŁU, grubości
mierzone prostopadle do połaci) leżą pod wierzchem: przesunięcie pionowe warstwy = d / cos(kat).

Strefa ciepła (``obrys_cieply``) — rzut części dachu nad przestrzenią ogrzewaną: przegroda ``przegroda``; poza nią (okapy,
zadaszenie werandy) — ``przegroda_okapu`` (gdy podana; inaczej ``przegroda``). Szczyty (``szczyty``) — pionowe wypełnienia
pod połaciami (np. deskowanie szczytu werandy) od ``z_od`` do spodu dachu.

    from lamela.dach_spadzisty import dachy_spadziste
    for d in dachy_spadziste(model):
        d.z_top(x, y), d.z_spod(x, y), d.kalenice(), d.polacie[0].strefy
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np
import shapely
from shapely.geometry import LineString, Point, Polygon
from shapely.geometry.polygon import orient

TOL = 1e-6


def _polys(g):
    if g is None or g.is_empty:
        return []
    if isinstance(g, Polygon):
        return [g]
    out = []
    for q in getattr(g, "geoms", []):
        out.extend(_polys(q))
    return out


def rzut_okna(okap, kat: float, okno: dict) -> Polygon:
    """Rzut poziomy okna połaciowego: szerokość wzdłuż okapu, długość wzdłuż połaci × cos(kat)."""
    a, b = np.asarray(okap[0][:2], float), np.asarray(okap[1][:2], float)
    u = (b - a) / max(np.hypot(*(b - a)), TOL)
    n = np.array([-u[1], u[0]])
    c = np.asarray(okno["srodek"][:2], float)
    ds, dn = float(okno["szer"]) / 2, float(okno["dl"]) * math.cos(math.radians(kat)) / 2
    return orient(Polygon([tuple(c + u * s * ds + n * t * dn) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]), 1.0)


@dataclass
class OknoPolaciowe:
    """Okno w połaci dachu; ``rzut`` — rzut poziomy otworu, ``szer`` × ``wys`` — wymiary w płaszczyźnie połaci."""
    raw: dict
    id: str
    symbol: str | None
    polac: str
    rzut: Polygon
    szer: float
    wys: float
    kat: float
    typ: str = "okno_polaciowe"
    oslona: str | None = None

    @property
    def srodek(self) -> np.ndarray:
        return np.asarray(self.rzut.centroid.coords[0])


@dataclass
class Polac:
    id: str
    obrys: Polygon
    okap: tuple                 # ((x1, y1), (x2, y2))
    z_okap: float
    kat: float                  # [°]
    dach: str = ""
    n_in: np.ndarray = None     # wersor poziomy prostopadły do okapu, w stronę wnętrza (w górę połaci)
    p0: np.ndarray = None
    strefy: list = field(default_factory=list)   # [(Polygon, Przegroda|None, 'ciepla'|'okap')]
    okna: list = field(default_factory=list)     # [OknoPolaciowe]

    def __post_init__(self):
        a = np.asarray(self.okap[0], float)
        b = np.asarray(self.okap[1], float)
        u = (b - a) / max(np.hypot(*(b - a)), TOL)
        n = np.array([-u[1], u[0]])
        c = np.asarray(self.obrys.representative_point().coords[0])
        if (c - a) @ n < 0:
            n = -n
        self.n_in, self.p0 = n, a

    @property
    def tg(self) -> float:
        return math.tan(math.radians(self.kat))

    @property
    def cos(self) -> float:
        return math.cos(math.radians(self.kat))

    def z_top(self, x, y):
        """Rzędna wierzchu pokrycia (skalarnie lub wektorowo)."""
        d = (np.asarray(x, float) - self.p0[0]) * self.n_in[0] + (np.asarray(y, float) - self.p0[1]) * self.n_in[1]
        return self.z_okap + self.tg * d

    def normal(self) -> np.ndarray:
        """Wersor normalnej zewnętrznej (w górę) płaszczyzny połaci."""
        s, c = math.sin(math.radians(self.kat)), math.cos(math.radians(self.kat))
        return np.array([-self.n_in[0] * s, -self.n_in[1] * s, c])

    def grubosc_pion(self, prz) -> float:
        return (sum(w.d for w in prz.warstwy) if prz is not None else 0.0) / self.cos

    def warstwy_pion(self, prz):
        """[(mat, przesunięcie górne, przesunięcie dolne, Warstwa)] — przesunięcia pionowe poniżej wierzchu pokrycia."""
        out = []
        o = 0.0
        for w in (prz.warstwy if prz is not None else []):
            dv = w.d / self.cos
            out.append((w.mat, o, o + dv, w))
            o += dv
        return out


class DachSpadzisty:
    def __init__(self, raw: dict, model):
        self.raw = raw
        self.id = str(raw.get("id"))
        self.nazwa = str(raw.get("nazwa") or "")
        self.prz = model.przegroda(str(raw.get("przegroda"))) if raw.get("przegroda") else None
        po = raw.get("przegroda_okapu")
        self.prz_okap = model.przegroda(str(po)) if po else self.prz
        oc = raw.get("obrys_cieply")
        self.obrys_cieply = orient(Polygon([tuple(q[:2]) for q in oc]), 1.0) if oc else None
        self.polacie: list[Polac] = []
        for j, pc in enumerate(raw.get("polacie") or []):
            try:
                pg = orient(Polygon([tuple(q[:2]) for q in pc["obrys"]]), 1.0)
                if not pg.is_valid:
                    pg = pg.buffer(0)
                P = Polac(id=str(pc.get("id", j + 1)), obrys=pg, okap=tuple(tuple(map(float, q)) for q in pc["okap"]),
                          z_okap=float(pc["z_okap"]), kat=float(pc["kat"]), dach=self.id)
            except Exception:  # noqa: BLE001 — błędy raportuje walidacja modelu
                continue
            if self.obrys_cieply is not None and self.prz_okap is not self.prz:
                warm = P.obrys.intersection(self.obrys_cieply)
                cold = P.obrys.difference(self.obrys_cieply)
                P.strefy = [(g, self.prz, "ciepla") for g in _polys(warm) if g.area > 1e-6] + \
                           [(g, self.prz_okap, "okap") for g in _polys(cold) if g.area > 1e-6]
            else:
                P.strefy = [(P.obrys, self.prz, "ciepla")]
            for ok in pc.get("okna") or []:
                try:
                    P.okna.append(OknoPolaciowe(ok, str(ok["id"]), ok.get("symbol"), P.id, rzut_okna(P.okap, P.kat, ok),
                                                float(ok["szer"]), float(ok["dl"]), P.kat, oslona=ok.get("oslona")))
                except Exception:  # noqa: BLE001 — jw.
                    continue
            self.polacie.append(P)
        self.szczyty = [s for s in (raw.get("szczyty") or []) if isinstance(s, dict)]

    # ------------------------------------------------------------------ zapytania punktowe
    def polac_w(self, x, y, tol=1e-4):
        pt = Point(float(x), float(y))
        best = None
        for P in self.polacie:
            dd = P.obrys.distance(pt)
            if dd <= tol and (best is None or dd < best[0]):
                best = (dd, P)
        return best[1] if best else None

    def strefa_w(self, x, y):
        P = self.polac_w(x, y)
        if P is None:
            return None, None
        pt = Point(float(x), float(y))
        best = None
        for g, prz, nm in P.strefy:
            dd = g.distance(pt)
            if best is None or dd < best[0]:
                best = (dd, prz)
        return P, (best[1] if best else self.prz)

    def z_top(self, x, y):
        P = self.polac_w(x, y)
        return None if P is None else float(P.z_top(x, y))

    def z_spod(self, x, y):
        """Rzędna spodu dachu (wszystkie warstwy przegrody strefy) w punkcie rzutu."""
        P, prz = self.strefa_w(x, y)
        if P is None:
            return None
        return float(P.z_top(x, y) - P.grubosc_pion(prz))

    def z_max(self) -> float:
        return max((float(np.max(P.z_top(*np.asarray(P.obrys.exterior.coords).T))) for P in self.polacie), default=0.0)

    def rzut(self) -> Polygon:
        return shapely.unary_union([P.obrys for P in self.polacie])

    # ------------------------------------------------------------------ krawędzie
    def krawedzie(self, tol=2e-3) -> list[dict]:
        """Krawędzie wspólne połaci: kalenice (obie połacie opadają od krawędzi), kosze (wklęsłe), naroża (wypukłe)."""
        out = []
        for i, A in enumerate(self.polacie):
            for B in self.polacie[i + 1:]:
                g = A.obrys.boundary.intersection(B.obrys.boundary.buffer(tol))
                for ln in getattr(g, "geoms", [g]):
                    if not isinstance(ln, LineString) or ln.length < 0.05:
                        continue
                    c = np.asarray(ln.coords)
                    p, q = c[0], c[-1]
                    mid = (p + q) / 2
                    # kierunek krawędzi; nachylenie krawędzi i położenie środków połaci względem niej
                    za, zb = float(A.z_top(*p)), float(A.z_top(*q))
                    dz = abs(za - zb)
                    ca = np.asarray(A.obrys.representative_point().coords[0])
                    cb = np.asarray(B.obrys.representative_point().coords[0])
                    zA, zB = float(A.z_top(*ca)), float(B.z_top(*cb))
                    zm = float(A.z_top(*mid))
                    if dz < 0.01:
                        typ = "kalenica"
                    else:
                        # krawędź pochyła: kosz, gdy połacie wznoszą się od niej (środki wyżej niż krawędź w ich rzucie)
                        e = (q - p) / max(np.hypot(*(q - p)), TOL)
                        nrm = np.array([-e[1], e[0]])
                        # punkt próbny po obu stronach krawędzi
                        h = 0.3
                        sa = mid + nrm * h if A.obrys.contains(Point(mid + nrm * h)) else mid - nrm * h
                        sb = mid - nrm * h if B.obrys.contains(Point(mid - nrm * h)) else mid + nrm * h
                        conv = float(A.z_top(*sa)) < float(B.z_top(*sa)) and float(B.z_top(*sb)) < float(A.z_top(*sb))
                        typ = "naroze" if conv else "kosz"
                        _ = (zA, zB, zm)
                    out.append({"typ": typ, "a": tuple(map(float, p)), "b": tuple(map(float, q)),
                                "za": float(A.z_top(*p)), "zb": float(A.z_top(*q)), "polacie": (A.id, B.id)})
        return out


def dachy_spadziste(model) -> list[DachSpadzisty]:
    if not hasattr(model, "dachy_spadziste"):
        return []
    cache = getattr(model, "_cache_dachy_spadziste", None)
    if cache is None:
        cache = [DachSpadzisty(d, model) for d in model.dachy_spadziste()]
        try:
            model._cache_dachy_spadziste = cache
        except Exception:  # noqa: BLE001
            pass
    return cache


def z_spod_dachu(model, x, y):
    """Najniższy spód dachu spadzistego nad punktem (None — brak dachu)."""
    vals = [d.z_spod(x, y) for d in dachy_spadziste(model)]
    vals = [v for v in vals if v is not None]
    return min(vals) if vals else None


# ------------------------------------------------------------------------------------------------ siatki
def triangulate(poly: Polygon):
    """Triangulacja wieloboku (z otworami) — lista trójkątów [(x, y)×3] CCW."""
    try:   # triangulacja z ograniczeniami (shapely ≥ 2.1) — wieloboki wklęsłe i z otworami
        tris = [t for t in shapely.constrained_delaunay_triangles(poly).geoms if t.area > 1e-10]
    except Exception:  # noqa: BLE001
        tris = []
    if not tris or abs(sum(t.area for t in tris) - poly.area) > 1e-4 * max(poly.area, 1.0):
        tris = _ear_clip(poly)
    out = []
    for t in tris:
        c = list(orient(t, 1.0).exterior.coords)[:3]
        out.append(c)
    return out


def _ear_clip(poly: Polygon):
    pts = [tuple(p) for p in list(orient(poly, 1.0).exterior.coords)[:-1]]
    tris = []
    guard = 0
    while len(pts) > 3 and guard < 10000:
        guard += 1
        n = len(pts)
        for i in range(n):
            a, b, c = pts[i - 1], pts[i], pts[(i + 1) % n]
            cr = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
            if cr <= 1e-12:
                continue
            T = Polygon([a, b, c])
            if any(T.contains(Point(p)) for p in pts if p not in (a, b, c)):
                continue
            tris.append(T)
            del pts[i]
            break
        else:
            break
    if len(pts) == 3:
        tris.append(Polygon(pts))
    return tris


def solid_between(poly: Polygon, f_top, f_bot):
    """Bryła nad rzutem ``poly`` między powierzchniami z = f_bot(x, y) i z = f_top(x, y) (funkcje liniowe w obrębie
    rzutu) — ściany boczne pionowe. Zwraca (V, F) — trójkąty CCW patrząc z zewnątrz."""
    V, F = [], []
    tris = triangulate(poly)
    for t in tris:
        i0 = len(V)
        for (x, y) in t:
            V.append((x, y, float(f_top(x, y))))
        F.append((i0, i0 + 1, i0 + 2))
        i1 = len(V)
        for (x, y) in t:
            V.append((x, y, float(f_bot(x, y))))
        F.append((i1, i1 + 2, i1 + 1))
    rings = [poly.exterior] + list(poly.interiors)
    for i_r, r in enumerate(rings):          # obwód zewnętrzny CCW, otwory CW — bryła po lewej stronie krawędzi
        c = list(r.coords)
        ccw = r.is_ccw if i_r == 0 else not r.is_ccw
        for (x1, y1), (x2, y2) in zip(c[:-1], c[1:]):
            if math.hypot(x2 - x1, y2 - y1) < 1e-9:
                continue
            if not ccw:
                (x1, y1), (x2, y2) = (x2, y2), (x1, y1)
            i = len(V)
            V += [(x1, y1, float(f_bot(x1, y1))), (x2, y2, float(f_bot(x2, y2))),
                  (x2, y2, float(f_top(x2, y2))), (x1, y1, float(f_top(x1, y1)))]
            F += [(i, i + 1, i + 2), (i, i + 2, i + 3)]
    return np.asarray(V, float), np.asarray(F, int)


def split_by_lines(poly: Polygon, lines) -> list[Polygon]:
    """Podział wieloboku liniami (np. prostopadłymi do osi ściany w punktach załamania profilu)."""
    from shapely.ops import split
    parts = [poly]
    for ln in lines:
        nxt = []
        for p in parts:
            try:
                g = split(p, ln)
                nxt.extend([q for q in g.geoms if isinstance(q, Polygon) and q.area > 1e-9])
            except Exception:  # noqa: BLE001
                nxt.append(p)
        parts = nxt
    return parts
