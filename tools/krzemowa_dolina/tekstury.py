"""Tekstury proceduralne (numpy → PNG) do wizualizacji fotorealistycznej: dachówka karpiówka i płaska zakładkowa, deska elewacyjna (siding
zakładkowy), deski tarasowe, drewno strugane, igliwie sosny, liście krzewów.

Każda tekstura: albedo (sRGB), chropowatość (non-color), mapa normalnych (OpenGL, +Y) — kafelkowalne (szwy bez przeskoku),
w skali metrycznej: funkcja zwraca też wymiar kafla w metrach (do mapowania UV „1 jednostka = 1 m”).

    python3 tools/krzemowa_dolina/tekstury.py OUT_DIR      # zapis wszystkich tekstur (podgląd)
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw


# --- szum ------------------------------------------------------------------------------------------------------------
def _smooth(t):
    return t * t * (3 - 2 * t)


def vnoise(h, w, gh, gw, rng):
    """Szum wartości (kafelkowalny) h×w px z siatki gh×gw."""
    g = rng.random((gh, gw))
    ys = np.arange(h) * gh / h
    xs = np.arange(w) * gw / w
    y0 = np.floor(ys).astype(int)
    x0 = np.floor(xs).astype(int)
    fy = _smooth(ys - y0)[:, None]
    fx = _smooth(xs - x0)[None, :]
    y1, x1 = (y0 + 1) % gh, (x0 + 1) % gw
    y0, x0 = y0 % gh, x0 % gw
    a = g[np.ix_(y0, x0)]
    b = g[np.ix_(y0, x1)]
    c = g[np.ix_(y1, x0)]
    d = g[np.ix_(y1, x1)]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def fbm(h, w, gh, gw, rng, octaves=4, gain=0.5):
    out = np.zeros((h, w))
    amp, tot = 1.0, 0.0
    for o in range(octaves):
        out += amp * vnoise(h, w, max(1, gh * 2 ** o), max(1, gw * 2 ** o), rng)
        tot += amp
        amp *= gain
    return out / tot


def normal_map(height, px_m, strength=1.0):
    """Mapa normalnych (OpenGL) z mapy wysokości [m]; px_m — rozmiar piksela [m]."""
    gy = (np.roll(height, -1, 0) - np.roll(height, 1, 0)) / (2 * px_m)
    gx = (np.roll(height, -1, 1) - np.roll(height, 1, 1)) / (2 * px_m)
    # obraz: wiersz 0 = góra (v max) → oś v w dół obrazu; normalna OpenGL: +Y = v rośnie (w górę obrazu)
    nx, ny, nz = -gx * strength, gy * strength, np.ones_like(height)
    n = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2)
    rgb = np.stack([nx / n, ny / n, nz / n], -1) * 0.5 + 0.5
    return (np.clip(rgb, 0, 1) * 255).astype(np.uint8)


def _save(arr, path, mode=None):
    a = np.asarray(arr)
    if a.dtype != np.uint8:
        a = (np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)
    Image.fromarray(a, mode).save(path)


def _hsv_jitter(base, n, rng, dh=0.02, ds=0.10, dv=0.12):
    """n kolorów RGB (0..1) wokół ``base`` (hex) z losową zmianą barwy/nasycenia/jasności."""
    import colorsys
    r, g, b = (int(base[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    out = []
    for _ in range(n):
        out.append(colorsys.hsv_to_rgb((h + rng.normal(0, dh)) % 1, np.clip(s * (1 + rng.normal(0, ds)), 0, 1),
                                       np.clip(v * (1 + rng.normal(0, dv)), 0, 1)))
    return np.array(out)


def _uv_grid(W, H, ppm):
    """Współrzędne (u, v) [m] środków pikseli; v rośnie w górę obrazu (wiersz 0 = v max)."""
    u = (np.arange(W) + 0.5) / ppm
    v = ((H - 1 - np.arange(H)) + 0.5) / ppm
    return np.meshgrid(u, v)


# --- dachówka karpiówka -------------------------------------------------------------------------------------------
def karpiowka(out: Path, seed=7, ppm=800, nx=12, ny=16, w=0.18, r=0.15):
    """Karpiówka (łuk segmentowy), krycie w łuskę; rzędy co ``r`` (wzdłuż v = w górę połaci), szer. ``w``."""
    rng = np.random.default_rng(seed)
    Wm, Hm = nx * w, ny * r
    W, H = int(round(Wm * ppm)), int(round(Hm * ppm))
    U, V = _uv_grid(W, H, ppm)
    a = 0.028                                   # strzałka łuku ogona
    k0 = np.floor(V / r).astype(int)

    def tail(k, u):
        off = (k % 2) * w / 2
        fu = np.mod(u + off, w) / w
        return k * r + a * (2 * fu - 1) ** 2, fu, np.floor((u + off) / w).astype(int)

    y0, fu0, c0 = tail(k0, U)
    below = V < y0
    k = np.where(below, k0 - 1, k0)
    yk, fu, col = tail(k, U)
    yk1, _, _ = tail(k + 1, U)
    d = V - yk                                   # odległość od ogona
    L = yk1 - yk
    kk = np.mod(k, ny)
    cc = np.mod(col, nx)
    tid = kk * nx + cc
    nt = nx * ny
    tilt = 1 + rng.normal(0, 0.15, nt)
    hoff = rng.normal(0, 0.0015, nt)
    T = 0.016
    height = T * (1 - 0.75 * d / (r + a)) * tilt[tid] + hoff[tid]
    edge = np.clip(d / 0.004, 0, 1)              # zaokrąglenie krawędzi ogona
    height *= 0.55 + 0.45 * _smooth(edge)
    jw = np.minimum(fu, 1 - fu) * w              # szczelina między dachówkami w rzędzie
    height -= 0.006 * (1 - _smooth(np.clip(jw / 0.0025, 0, 1)))
    grain = fbm(H, W, int(Hm * 25), int(Wm * 25), rng, 4)
    height += (grain - 0.5) * 0.0008
    # kolor
    pal = np.concatenate([_hsv_jitter("#a4472e", nt // 2, rng, 0.006, 0.05, 0.07),
                          _hsv_jitter("#933d28", nt - nt // 2, rng, 0.008, 0.06, 0.09)])
    rng.shuffle(pal)
    dark = rng.random(nt) < 0.05
    pal[dark] *= 0.82
    col_ = pal[tid]
    big = fbm(H, W, 3, 3, rng, 3)
    col_ = col_ * (0.88 + 0.24 * big)[..., None]
    col_ = col_ * (0.92 + 0.16 * grain)[..., None]
    shadow = 1 - 0.45 * _smooth(np.clip((d - (L - 0.03)) / 0.03, 0, 1))   # cień pod ogonem rzędu wyżej
    col_ = col_ * shadow[..., None]
    col_ = col_ * (0.6 + 0.4 * _smooth(np.clip(jw / 0.004, 0, 1)))[..., None]
    moss = np.clip((fbm(H, W, 6, 6, rng, 4) - 0.62) * 4, 0, 1) * _smooth(np.clip((d - L + 0.05) / 0.05, 0, 1))
    col_ = col_ * (1 - moss[..., None] * 0.5) + np.array([0.28, 0.27, 0.16]) * moss[..., None] * 0.5
    rough = 0.62 + 0.15 * (grain - 0.5) + 0.12 * moss
    _save(col_, out / "karpiowka_albedo.png")
    _save(rough, out / "karpiowka_rough.png")
    _save(normal_map(height, 1 / ppm, 1.0), out / "karpiowka_normal.png")
    return Wm, Hm


# --- deski ---------------------------------------------------------------------------------------------------------
def _wood(H, W, ppm, rng, Wm, Hm, rows_m, ring_freq=45.0):
    """Rysunek słojów (wzdłuż u): wartości 0..1."""
    warp = fbm(H, W, max(2, int(Hm * 6)), max(2, int(Wm * 1.2)), rng, 4)
    fine = fbm(H, W, max(4, int(Hm * 140)), max(2, int(Wm * 3)), rng, 3)
    U, V = _uv_grid(W, H, ppm)
    rings = 0.5 + 0.5 * np.sin((V + 0.06 * warp) * ring_freq * 2 * math.pi + 9 * warp)
    rings = rings ** 2.2
    return 0.55 * rings + 0.45 * fine, fine


def deski(out: Path, name, seed, ppm, Wm, pitch, n, base_hex, *, zakladka=True, gap=0.0, T=0.02,
          dv=0.10, grey=0.0, joints=True):
    """Deski wzdłuż u: ``n`` desek o module ``pitch`` [m] (wysokość kafla n·pitch), długość kafla ``Wm``.

    zakladka=True → siding zakładkowy (grubszy dół deski, cień pod deską wyżej); gap>0 → szczeliny (taras)."""
    rng = np.random.default_rng(seed)
    Hm = n * pitch
    W, H = int(round(Wm * ppm)), int(round(Hm * ppm))
    U, V = _uv_grid(W, H, ppm)
    row = np.floor(V / pitch).astype(int) % n
    fv = np.mod(V, pitch) / pitch
    # styki doczołowe: 0–1 na rząd, przesunięte
    jpos = rng.random(n) * Wm
    seg = np.zeros_like(row)
    if joints:
        seg = (U > jpos[row]).astype(int)
    bid = row * 2 + seg
    nb = 2 * n
    pal = _hsv_jitter(base_hex, nb, rng, 0.012, 0.08, dv)
    grain, fine = _wood(H, W, ppm, rng, Wm, Hm, pitch)
    g2 = np.roll(grain, 0, 1)
    col = pal[bid] * (0.80 + 0.32 * g2)[..., None]
    # sęki
    for _ in range(int(Wm * Hm * 3)):
        cx, cy = rng.random() * Wm, rng.random() * Hm
        rx, ry = 0.008 + rng.random() * 0.012, 0.006 + rng.random() * 0.008
        du = np.minimum(np.abs(U - cx), Wm - np.abs(U - cx))
        dd = (du / rx) ** 2 + ((V - cy) / ry) ** 2
        m = np.exp(-dd * 1.5)
        col *= (1 - 0.55 * m)[..., None]
    if grey > 0:
        gl = col.mean(-1, keepdims=True)
        wmask = (grey * (0.6 + 0.8 * fbm(H, W, 4, 8, rng, 3)))[..., None]
        col = col * (1 - wmask) + (gl * np.array([1.0, 1.0, 1.02]) * 1.05) * wmask
    height = (fine - 0.5) * 0.0004 + (grain - 0.5) * 0.0002
    if zakladka:
        height += T * (1 - fv)                    # grubszy dół deski
        sh = 1 - 0.55 * _smooth(np.clip((fv - 0.86) / 0.14, 0, 1))
        col = col * sh[..., None]
        bot = np.clip(fv / 0.01, 0, 1)
        height *= 0.8 + 0.2 * bot
    if gap > 0:
        dg = np.minimum(fv, 1 - fv) * pitch
        gm = _smooth(np.clip((dg - gap / 2) / 0.0015, 0, 1))
        height += 0.004 * gm
        col = col * (0.12 + 0.88 * gm)[..., None]
        e = _smooth(np.clip((dg - gap / 2) / 0.004, 0, 1))
        height *= 0.85 + 0.15 * e
    if joints:
        dj = np.abs(U - jpos[row])
        jm = _smooth(np.clip((dj - 0.0008) / 0.0015, 0, 1))
        col = col * (0.35 + 0.65 * jm)[..., None]
        height -= 0.002 * (1 - jm)
    rough = 0.58 + 0.18 * (fine - 0.5) + (0.12 if grey else 0)
    _save(col, out / f"{name}_albedo.png")
    _save(rough, out / f"{name}_rough.png")
    _save(normal_map(height, 1 / ppm, 1.0), out / f"{name}_normal.png")
    return Wm, Hm


def drewno(out: Path, name="drewno", seed=21, base="#b88d62"):
    """Drewno strugane (konstrukcja werandy, obróbki): słoje wzdłuż u, bez podziału na deski."""
    rng = np.random.default_rng(seed)
    ppm, Wm, Hm = 700, 2.0, 0.6
    W, H = int(Wm * ppm), int(Hm * ppm)
    grain, fine = _wood(H, W, ppm, rng, Wm, Hm, 0.6, ring_freq=48.0)
    r, g, b = (int(base[i:i + 2], 16) / 255 for i in (1, 3, 5))
    col = np.array([r, g, b])[None, None, :] * (0.86 + 0.20 * grain)[..., None]
    big = fbm(H, W, 2, 4, rng, 3)
    col *= (0.9 + 0.2 * big)[..., None]
    height = (fine - 0.5) * 0.0003 + (grain - 0.5) * 0.0003
    _save(col, out / f"{name}_albedo.png")
    _save(0.55 + 0.15 * (fine - 0.5), out / f"{name}_rough.png")
    _save(normal_map(height, 1 / ppm, 1.0), out / f"{name}_normal.png")
    return Wm, Hm


# --- karty roślin ------------------------------------------------------------------------------------------------
def igliwie(out: Path, seed=3, S=1024):
    """Karta gałązki sosny: rozgałęziony pęd z gęstymi „pędzlami” igieł (pokrycie ~60% karty) — RGBA."""
    rng = np.random.default_rng(seed)
    K = 2
    N = S * K
    img = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    tufts = []

    def twig(x0, y0, ang, length, width, depth):
        pts = []
        x, y = x0, y0
        n = 24
        for i in range(n + 1):
            a = ang + 0.15 * math.sin(i / n * 3 + depth)
            pts.append((x, y))
            x += math.cos(a) * length / n
            y -= math.sin(a) * length / n
        dr.line(pts, fill=(88, 60, 38, 255), width=max(2, int(width)))
        tufts.append((pts, ang))
        if depth < 2:
            for _ in range(2):
                i = int((0.25 + rng.random() * 0.45) * n)
                side = rng.choice([-1, 1])
                twig(pts[i][0], pts[i][1], ang + side * (0.5 + rng.random() * 0.4), length * (0.5 + 0.2 * rng.random()),
                     width * 0.65, depth + 1)

    twig(N * 0.5, N * 0.99, math.pi / 2, N * 0.62, 10 * K, 0)
    # igły: od końców pędów (ostatnie ~55% długości) — gęsto, parami, wygięte
    for pts, ang in tufts:
        n = len(pts)
        for i in range(int(n * 0.35), n):
            px, py = pts[i]
            t = i / (n - 1)
            for _ in range(22):
                side = rng.choice([-1, 1])
                a = ang + side * (0.35 + rng.random() * 0.75) + rng.normal(0, 0.1)
                ln = (0.075 + 0.05 * rng.random()) * N * (1.0 - 0.25 * t)
                c = np.array([46, 62, 28]) * (0.7 + 0.6 * rng.random())
                c[1] += rng.random() * 12
                bend = rng.normal(0, 0.15)
                q = [(px, py)]
                for k in (0.5, 1.0):
                    aa = a + bend * k
                    q.append((px + math.cos(aa) * ln * k, py - math.sin(aa) * ln * k))
                dr.line(q, fill=(*[int(v) for v in np.clip(c, 0, 255)], 255), width=int(K * 3))
        ex, ey = pts[-1]
        dr.ellipse([ex - 6 * K, ey - 10 * K, ex + 6 * K, ey + 10 * K], fill=(126, 88, 54, 255))
    img = img.resize((S, S), Image.LANCZOS)
    img.save(out / "igliwie.png")
    a = np.asarray(img)[..., 3]
    return float((a > 128).mean())


def liscie(out: Path, seed=5, S=1024, base=(70, 98, 38)):
    """Karta gałązki liściastej (krzew/brzoza) — RGBA."""
    rng = np.random.default_rng(seed)
    K = 2
    img = Image.new("RGBA", (S * K, S * K), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    cx = S * K / 2
    dr.line([(cx, S * K), (cx + rng.normal(0, 30), S * K * 0.05)], fill=(80, 60, 40, 255), width=6 * K)
    for _ in range(70):
        x = cx + rng.normal(0, S * K * 0.2)
        y = S * K * (0.08 + 0.8 * rng.random())
        a = rng.random() * math.pi
        L = S * K * (0.07 + 0.05 * rng.random())
        Wd = L * 0.55
        c = np.array(base) * (0.7 + 0.6 * rng.random())
        pts = []
        for t in np.linspace(0, 2 * math.pi, 24):
            px = math.cos(t) * L / 2
            py = math.sin(t) * Wd / 2 * (1 - 0.3 * math.cos(t))
            pts.append((x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a)))
        dr.polygon(pts, fill=(*[int(v) for v in np.clip(c, 0, 255)], 255))
        dr.line([(x - math.cos(a) * L / 2, y - math.sin(a) * L / 2), (x + math.cos(a) * L / 2, y + math.sin(a) * L / 2)],
                fill=tuple(int(v * 0.8) for v in np.clip(c, 0, 255)) + (255,), width=K)
    img = img.resize((S, S), Image.LANCZOS)
    img.save(out / "liscie.png")


def zakladkowa(out: Path, seed=8, ppm=700, nx=8, ny=8, w=0.30, r=0.335):
    """Dachówka ceramiczna płaska zakładkowa (krycie w kolumnach, bez przesunięcia): widoczna szerokość ``w``, rzędy co
    ``r`` (wzdłuż v = w górę połaci); zamek boczny (żeberko), dwa płytkie rowki podłużne, nos z cieniem."""
    rng = np.random.default_rng(seed)
    Wm, Hm = nx * w, ny * r
    W, H = int(round(Wm * ppm)), int(round(Hm * ppm))
    U, V = _uv_grid(W, H, ppm)
    col = np.floor(U / w).astype(int)
    row = np.floor(V / r).astype(int)
    fu = U / w - col
    fv = V / r - row
    tid = np.mod(row, ny) * nx + np.mod(col, nx)
    nt = nx * ny
    tilt = 1 + rng.normal(0, 0.12, nt)
    hoff = rng.normal(0, 0.0012, nt)
    T = 0.014
    d = fv * r
    height = T * (1 - 0.35 * fv) * tilt[tid] + hoff[tid]
    height *= 0.55 + 0.45 * _smooth(np.clip(d / 0.005, 0, 1))          # zaokrąglony nos
    rib = _smooth(np.clip((fu - 0.90) / 0.015, 0, 1)) * (1 - _smooth(np.clip((fu - 0.955) / 0.015, 0, 1)))
    height += 0.0035 * rib                                            # zamek boczny (żeberko)
    for gc in (0.34, 0.62):                                           # rowki podłużne
        height -= 0.0014 * np.exp(-((fu - gc) * w / 0.006) ** 2)
    jw = np.minimum(fu, 1 - fu) * w
    height -= 0.005 * (1 - _smooth(np.clip(jw / 0.002, 0, 1)))       # styk boczny
    grain = fbm(H, W, int(Hm * 25), int(Wm * 25), rng, 4)
    height += (grain - 0.5) * 0.0006
    pal = _hsv_jitter("#9c412c", nt, rng, 0.003, 0.025, 0.035)
    col_ = pal[tid]
    big = fbm(H, W, 3, 3, rng, 3)
    col_ = col_ * (0.93 + 0.14 * big)[..., None]
    col_ = col_ * (0.93 + 0.14 * grain)[..., None]
    shadow = 1 - 0.50 * _smooth(np.clip((d - (r - 0.028)) / 0.028, 0, 1))   # cień pod nosem rzędu wyżej
    col_ = col_ * shadow[..., None]
    col_ = col_ * (0.62 + 0.38 * _smooth(np.clip(jw / 0.003, 0, 1)))[..., None]
    col_ = col_ * (1 + 0.06 * rib)[..., None]
    rough = 0.58 + 0.12 * (grain - 0.5)
    _save(col_, out / "zakladkowa_albedo.png")
    _save(rough, out / "zakladkowa_rough.png")
    _save(normal_map(height, 1 / ppm, 1.0), out / "zakladkowa_normal.png")
    return Wm, Hm


def generuj(out) -> dict:
    """Zapisuje wszystkie tekstury do ``out``; zwraca wymiary kafli [m]."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    dims = {}
    dims["karpiowka"] = karpiowka(out)
    dims["zakladkowa"] = zakladkowa(out)
    dims["siding"] = deski(out, "siding", 11, 700, 4.8, 0.13, 8, "#bb8d5f", zakladka=True, T=0.018, dv=0.045)
    dims["taras"] = deski(out, "taras", 12, 700, 3.6, 0.146, 7, "#9a6c45", zakladka=False, gap=0.006, dv=0.12,
                          grey=0.25)
    dims["boazeria"] = deski(out, "boazeria", 13, 600, 3.0, 0.12, 8, "#d2a66f", zakladka=False, gap=0.0015, dv=0.06,
                             T=0.0)
    dims["drewno"] = drewno(out)
    dims["drewno_ciemne"] = drewno(out, "drewno_ciemne", 22, "#8c5c35")
    igliwie(out)
    liscie(out)
    return dims


if __name__ == "__main__":
    d = generuj(sys.argv[1] if len(sys.argv) > 1 else "tekstury")
    print(d)
