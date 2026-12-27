#!/usr/bin/env python3
"""Wizualizacja fotorealistyczna „Domu w Krzemowej Dolinie” — Blender (moduł ``bpy``), silnik Cycles.

Wejście: model glTF z potoku lamela (``model_3D/krzemowa_dolina.glb`` — budynek + teren z mapy DXF) oraz ``budynek.yaml``
/ ``dzialka.yaml`` / ``wyposazenie.yaml``. Scena dokłada to, czego model rysunkowy nie zawiera: materiały PBR z teksturami
(tekstury.py), krokwie i zastrzały zadaszenia tarasu, rynny i rury spustowe, meble, trawę (instancje źdźbeł),
las sosnowy w tle (jak w otoczeniu działki na mapie topograficznej), opaskę żwirową i ścieżkę z płyt. Niebo fizyczne
(Blender „Multiple Scattering”) ze Słońcem w położeniu z ``lamela.sun`` dla daty/godziny widoku i rzeczywistej orientacji
budynku (``dzialka.yaml: uklad.obrot``).

    pip install bpy                                    # Blender jako moduł Pythona (CPU, bez GPU)
    python3 tools/krzemowa_dolina/wizualizacja.py --out projekt/krzemowa_dolina/wizualizacja [--widoki 123] \\
        [--size 2400x1500] [--samples 256] [--podglad]

Wyniki: ``wiz_NN_*.exr`` (render liniowy), ``wiz_NN_*.png`` + ``.jpg`` (po postprodukcji: ekspozycja automatyczna,
bloom, AgX), ``wizualizacja.json`` (kamery, słońce, parametry, czasy). Samą postprodukcję (jaśniej/ciemniej, inny bloom)
powtarza się bez renderu: ``--tylko-post [--cel 0.22] [--bloom 0.5] [--rozmiar 0.8]``.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

import bpy  # noqa: E402
import bmesh  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402
from mathutils.bvhtree import BVHTree  # noqa: E402
import shapely  # noqa: E402
from shapely.geometry import LineString, Point, Polygon, box  # noqa: E402
from shapely.ops import unary_union  # noqa: E402

import tekstury  # noqa: E402
from lamela.dach_spadzisty import dachy_spadziste, triangulate  # noqa: E402
from lamela.model import load_model  # noqa: E402
from lamela.sun import sun_position  # noqa: E402

LAT, LON = 52.27, 15.43          # Mostki, gm. Lubrza
MODEL = ROOT / "model" / "krzemowa_dolina"
GLB = ROOT / "projekt" / "krzemowa_dolina" / "model_3D" / "krzemowa_dolina.glb"

# --- widoki --------------------------------------------------------------------------------------------------------
# pos/target w układzie budynku [m] (z względem ±0,00; "zt+" = nad terenem w punkcie kamery); słońce: data i godzina
WIDOKI = {
    "1": dict(nazwa="wiz_01_ogrod_SW_wieczor", pos=(-8.6, -12.4, "zt+1.60"), target=(4.4, 1.0, 2.3), lens=29,
              data="2026-09-18 16:45", ekspozycja=0.0, swiatla_wew=True, dwupunktowa=True),
    "2": dict(nazwa="wiz_02_taras", pos=(15.6, -14.2, "zt+3.40"), target=(4.9, -1.0, 1.80), lens=30,
              data="2026-08-20 10:00", ekspozycja=0.0, swiatla_wew=False, dwupunktowa=True),
    "3": dict(nazwa="wiz_03_dron_SE", pos=(20.5, -16.5, 11.0), target=(4.4, 1.6, 0.9), lens=35,
              data="2026-06-21 11:30", ekspozycja=0.0, swiatla_wew=False, dwupunktowa=False),
}


# --- narzędzia węzłów ---------------------------------------------------------------------------------------------
def en(socks):
    return [s for s in socks if s.enabled]


def _set(nt, sock, val):
    if isinstance(val, bpy.types.NodeSocket):
        nt.links.new(val, sock)
    elif val is not None:
        sock.default_value = val


def new_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    return m, nt, out


def bsdf(nt, **kw):
    p = nt.nodes.new("ShaderNodeBsdfPrincipled")
    names = {"base": "Base Color", "rough": "Roughness", "metal": "Metallic", "ior": "IOR", "alpha": "Alpha",
             "normal": "Normal", "trans": "Transmission Weight", "coat": "Coat Weight", "spec": "Specular IOR Level",
             "sss": "Subsurface Weight", "sss_r": "Subsurface Radius", "emis": "Emission Color",
             "emis_s": "Emission Strength", "coat_r": "Coat Roughness"}
    for k, v in kw.items():
        _set(nt, p.inputs[names.get(k, k)], v)
    return p


def mix_col(nt, fac, a, b, blend="MIX"):
    n = nt.nodes.new("ShaderNodeMix")
    n.data_type = "RGBA"
    n.blend_type = blend
    i = en(n.inputs)
    _set(nt, i[0], fac)
    _set(nt, i[1], a)
    _set(nt, i[2], b)
    return en(n.outputs)[0]


def math_n(nt, op, a, b=None, clamp=False):
    n = nt.nodes.new("ShaderNodeMath")
    n.operation = op
    n.use_clamp = clamp
    _set(nt, n.inputs[0], a)
    if b is not None:
        _set(nt, n.inputs[1], b)
    return n.outputs[0]


def maprange(nt, val, a0, a1, b0, b1, interp="LINEAR"):
    n = nt.nodes.new("ShaderNodeMapRange")
    n.interpolation_type = interp
    _set(nt, n.inputs["Value"], val)
    n.inputs["From Min"].default_value = a0
    n.inputs["From Max"].default_value = a1
    n.inputs["To Min"].default_value = b0
    n.inputs["To Max"].default_value = b1
    return n.outputs["Result"]


def noise(nt, vec, scale, detail=4.0, rough=0.55, dim="3D"):
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.noise_dimensions = dim
    _set(nt, n.inputs["Vector"], vec)
    n.inputs["Scale"].default_value = scale
    n.inputs["Detail"].default_value = detail
    n.inputs["Roughness"].default_value = rough
    return n.outputs["Fac"]


def world_pos(nt):
    return nt.nodes.new("ShaderNodeNewGeometry").outputs["Position"]


def hexc(h, a=1.0):
    """hex sRGB → liniowy RGBA."""
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return (*(lin(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5)), a)


# --- materiały -----------------------------------------------------------------------------------------------------
class Lib:
    def __init__(self, texdir: Path, dims: dict):
        self.t = texdir
        self.dims = dims
        self.cache = {}

    def img(self, name, color=True):
        im = bpy.data.images.load(str(self.t / name), check_existing=True)
        if not color:
            im.colorspace_settings.name = "Non-Color"
        return im

    def tex(self, name, key, *, rot90=False, tint=None, var=0.10, rough_add=0.0, nstr=1.0, spec=0.5, coat=0.0):
        """Materiał z tekstur ``key``_albedo/_rough/_normal mapowanych na UV metryczne (UVm)."""
        m, nt, out = new_mat(name)
        uv = nt.nodes.new("ShaderNodeUVMap")
        uv.uv_map = "UVm"
        vec = uv.outputs["UV"]
        if rot90:
            r = nt.nodes.new("ShaderNodeMapping")
            r.inputs["Rotation"].default_value = (0, 0, math.pi / 2)
            nt.links.new(vec, r.inputs["Vector"])
            vec = r.outputs["Vector"]
        w, h = self.dims[key]
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (1 / w, 1 / h, 1)
        nt.links.new(vec, mp.inputs["Vector"])
        nodes = {}
        for suf, col in (("albedo", True), ("rough", False), ("normal", False)):
            n = nt.nodes.new("ShaderNodeTexImage")
            n.image = self.img(f"{key}_{suf}.png", col)
            n.interpolation = "Cubic" if suf == "normal" else "Linear"
            nt.links.new(mp.outputs["Vector"], n.inputs["Vector"])
            nodes[suf] = n
        col = nodes["albedo"].outputs["Color"]
        if tint:
            col = mix_col(nt, 1.0, col, hexc(tint), "MULTIPLY")
        if var:
            nz = noise(nt, world_pos(nt), 0.35, 3.0)
            f = maprange(nt, nz, 0.3, 0.7, 1 - var, 1 + var)
            col = mix_col(nt, 1.0, col, f, "MULTIPLY")
        rough = nodes["rough"].outputs["Color"]
        if rough_add:
            rough = math_n(nt, "ADD", rough, rough_add, clamp=True)
        nm = nt.nodes.new("ShaderNodeNormalMap")
        nm.uv_map = "UVm"
        nm.inputs["Strength"].default_value = nstr
        nt.links.new(nodes["normal"].outputs["Color"], nm.inputs["Color"])
        p = bsdf(nt, base=col, rough=rough, normal=nm.outputs["Normal"], spec=spec, coat=coat)
        nt.links.new(p.outputs[0], out.inputs["Surface"])
        return m

    def plain(self, name, color, rough=0.5, metal=0.0, spec=0.5, bump=0.0, bump_scale=60.0, coat=0.0):
        m, nt, out = new_mat(name)
        nrm = None
        if bump:
            b = nt.nodes.new("ShaderNodeBump")
            b.inputs["Strength"].default_value = bump
            b.inputs["Distance"].default_value = 0.002
            nt.links.new(noise(nt, world_pos(nt), bump_scale, 6.0, 0.6), b.inputs["Height"])
            nrm = b.outputs["Normal"]
        p = bsdf(nt, base=hexc(color) if isinstance(color, str) else color, rough=rough, metal=metal, spec=spec,
                 normal=nrm, coat=coat)
        nt.links.new(p.outputs[0], out.inputs["Surface"])
        return m

    def rabek(self, name, color, rozstaw=0.53):
        """Blacha na rąbek stojący: rąbki co ``rozstaw`` wzdłuż spadku (stałe x układu budynku) — bump z odległości od
        rąbka, lekka zmienność odcienia arkuszy."""
        m, nt, out = new_mat(name)
        pos = world_pos(nt)
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(pos, sep.inputs[0])
        t = math_n(nt, "FRACT", math_n(nt, "DIVIDE", sep.outputs["X"], rozstaw))
        d = math_n(nt, "SUBTRACT", 0.5, math_n(nt, "ABSOLUTE", math_n(nt, "SUBTRACT", t, 0.5)))
        h = maprange(nt, d, 0.0, 0.035, 1.0, 0.0, "SMOOTHSTEP")
        b = nt.nodes.new("ShaderNodeBump")
        b.inputs["Strength"].default_value = 0.9
        b.inputs["Distance"].default_value = 0.02
        nt.links.new(h, b.inputs["Height"])
        arkusz = math_n(nt, "FLOOR", math_n(nt, "DIVIDE", sep.outputs["X"], rozstaw))
        var = maprange(nt, math_n(nt, "FRACT", math_n(nt, "MULTIPLY", math_n(nt, "SINE", arkusz), 43758.5)),
                       0.0, 1.0, 0.92, 1.06)
        base = mix_col(nt, 1.0, hexc(color), var, "MULTIPLY")
        p = bsdf(nt, base=base, rough=0.42, metal=0.35, spec=0.5, normal=b.outputs["Normal"], coat=0.15)
        nt.links.new(p.outputs[0], out.inputs["Surface"])
        return m

    def glass(self, name="SZKLO"):
        m, nt, out = new_mat(name)
        g = bsdf(nt, base=(0.92, 0.96, 0.95, 1), rough=0.0, ior=1.52, trans=1.0)
        tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        tr.inputs["Color"].default_value = (0.86, 0.9, 0.88, 1)
        lp = nt.nodes.new("ShaderNodeLightPath")
        mx = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(lp.outputs["Is Shadow Ray"], mx.inputs[0])
        nt.links.new(g.outputs[0], mx.inputs[1])
        nt.links.new(tr.outputs[0], mx.inputs[2])
        nt.links.new(mx.outputs[0], out.inputs["Surface"])
        return m

    def concrete(self, name, color="#9d9a93"):
        m, nt, out = new_mat(name)
        pos = world_pos(nt)
        n1 = noise(nt, pos, 2.5, 5.0, 0.6)
        n2 = noise(nt, pos, 40.0, 3.0, 0.5)
        c = mix_col(nt, maprange(nt, n1, 0.35, 0.65, 0.0, 1.0), hexc(color), hexc("#86827b"))
        c = mix_col(nt, maprange(nt, n2, 0.4, 0.6, 0.92, 1.05), c, (1, 1, 1, 1), "MULTIPLY")
        b = nt.nodes.new("ShaderNodeBump")
        b.inputs["Strength"].default_value = 0.25
        b.inputs["Distance"].default_value = 0.002
        nt.links.new(n2, b.inputs["Height"])
        p = bsdf(nt, base=c, rough=0.85, normal=b.outputs["Normal"])
        nt.links.new(p.outputs[0], out.inputs["Surface"])
        return m

    def ground(self, name="TEREN"):
        """Łąka/trawnik — podłoże pod źdźbłami i teren dalszy (szum w skali od 0,1 do 30 m)."""
        m, nt, out = new_mat(name)
        pos = world_pos(nt)
        big = noise(nt, pos, 0.035, 3.0)
        mid = noise(nt, pos, 0.3, 5.0)
        fine = noise(nt, pos, 3.0, 8.0, 0.65)
        c1 = mix_col(nt, maprange(nt, big, 0.35, 0.65, 0, 1), hexc("#34461a"), hexc("#4d5822"))
        c2 = mix_col(nt, maprange(nt, mid, 0.62, 0.78, 0, 0.7), c1, hexc("#6a6238"))
        c3 = mix_col(nt, maprange(nt, fine, 0.3, 0.7, 0.85, 1.08), c2, (1, 1, 1, 1), "MULTIPLY")
        b = nt.nodes.new("ShaderNodeBump")
        b.inputs["Strength"].default_value = 0.6
        b.inputs["Distance"].default_value = 0.01
        nt.links.new(fine, b.inputs["Height"])
        p = bsdf(nt, base=c3, rough=0.95, spec=0.3, normal=b.outputs["Normal"])
        nt.links.new(p.outputs[0], out.inputs["Surface"])
        return m

    def gravel(self, name="ZWIR"):
        m, nt, out = new_mat(name)
        pos = world_pos(nt)
        v = nt.nodes.new("ShaderNodeTexVoronoi")
        v.feature = "F1"
        v.inputs["Scale"].default_value = 55.0
        nt.links.new(pos, v.inputs["Vector"])
        e = nt.nodes.new("ShaderNodeTexVoronoi")
        e.feature = "DISTANCE_TO_EDGE"
        e.inputs["Scale"].default_value = 55.0
        nt.links.new(pos, e.inputs["Vector"])
        col = mix_col(nt, v.outputs["Color"], hexc("#8f877a"), hexc("#c9bfae"))
        edge = maprange(nt, e.outputs["Distance"], 0.0, 0.12, 0.35, 1.0)
        col = mix_col(nt, 1.0, col, edge, "MULTIPLY")
        b = nt.nodes.new("ShaderNodeBump")
        b.inputs["Strength"].default_value = 0.9
        b.inputs["Distance"].default_value = 0.008
        nt.links.new(maprange(nt, e.outputs["Distance"], 0.0, 0.25, 0.0, 1.0, "SMOOTHSTEP"), b.inputs["Height"])
        p = bsdf(nt, base=col, rough=0.8, normal=b.outputs["Normal"])
        nt.links.new(p.outputs[0], out.inputs["Surface"])
        return m

    def stone(self, name="KAMIEN_PLYTY"):
        m, nt, out = new_mat(name)
        pos = world_pos(nt)
        n1 = noise(nt, pos, 3.0, 6.0, 0.65)
        n2 = noise(nt, pos, 30.0, 4.0)
        col = mix_col(nt, maprange(nt, n1, 0.3, 0.7, 0, 1), hexc("#6b665d"), hexc("#8a8273"))
        b = nt.nodes.new("ShaderNodeBump")
        b.inputs["Strength"].default_value = 0.4
        b.inputs["Distance"].default_value = 0.004
        nt.links.new(n2, b.inputs["Height"])
        p = bsdf(nt, base=col, rough=0.82, normal=b.outputs["Normal"])
        nt.links.new(p.outputs[0], out.inputs["Surface"])
        return m

    def card(self, name, image, tint=(1, 1, 1, 1), translucent=0.35, var=0.18):
        """Karta roślinna z kanałem alfa (igliwie/liście); zmienność koloru na instancję."""
        m, nt, out = new_mat(name)
        uv = nt.nodes.new("ShaderNodeTexCoord")
        it = nt.nodes.new("ShaderNodeTexImage")
        it.image = self.img(image)
        it.interpolation = "Linear"
        nt.links.new(uv.outputs["UV"], it.inputs["Vector"])
        oi = nt.nodes.new("ShaderNodeObjectInfo")
        hv = nt.nodes.new("ShaderNodeHueSaturation")
        nt.links.new(it.outputs["Color"], hv.inputs["Color"])
        nt.links.new(maprange(nt, oi.outputs["Random"], 0, 1, 0.5 - var * 0.1, 0.5 + var * 0.1), hv.inputs["Hue"])
        nt.links.new(maprange(nt, oi.outputs["Random"], 0, 1, 1 - var, 1 + var), hv.inputs["Value"])
        col = mix_col(nt, 1.0, hv.outputs["Color"], tint, "MULTIPLY")
        p = bsdf(nt, base=col, rough=0.6, spec=0.35)
        tl = nt.nodes.new("ShaderNodeBsdfTranslucent")
        nt.links.new(mix_col(nt, 1.0, col, (1.4, 1.6, 0.8, 1), "MULTIPLY"), tl.inputs["Color"])
        ms = nt.nodes.new("ShaderNodeMixShader")
        ms.inputs[0].default_value = translucent
        nt.links.new(p.outputs[0], ms.inputs[1])
        nt.links.new(tl.outputs[0], ms.inputs[2])
        tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        ma = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(it.outputs["Alpha"], ma.inputs[0])
        nt.links.new(tr.outputs[0], ma.inputs[1])
        nt.links.new(ms.outputs[0], ma.inputs[2])
        nt.links.new(ma.outputs[0], out.inputs["Surface"])
        return m

    def grass_blade(self, name="TRAWA"):
        m, nt, out = new_mat(name)
        tc = nt.nodes.new("ShaderNodeTexCoord")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["UV"], sep.inputs[0])
        v = sep.outputs["Y"]
        oi = nt.nodes.new("ShaderNodeObjectInfo")
        r = oi.outputs["Random"]
        base = mix_col(nt, r, hexc("#2f4314"), hexc("#3f4d1a"))
        tip = mix_col(nt, r, hexc("#6d8a2c"), hexc("#a0a04a"))
        dry = maprange(nt, r, 0.86, 1.0, 0.0, 0.8)
        tip = mix_col(nt, dry, tip, hexc("#b3a466"))
        col = mix_col(nt, maprange(nt, v, 0.0, 1.0, 0.0, 1.0, "SMOOTHSTEP"), base, tip)
        p = bsdf(nt, base=col, rough=0.55, spec=0.4)
        tl = nt.nodes.new("ShaderNodeBsdfTranslucent")
        nt.links.new(mix_col(nt, 1.0, col, (1.2, 1.5, 0.7, 1), "MULTIPLY"), tl.inputs["Color"])
        ms = nt.nodes.new("ShaderNodeMixShader")
        ms.inputs[0].default_value = 0.35
        nt.links.new(p.outputs[0], ms.inputs[1])
        nt.links.new(tl.outputs[0], ms.inputs[2])
        nt.links.new(ms.outputs[0], out.inputs["Surface"])
        return m

    def bark(self, name="KORA_SOSNY"):
        """Kora sosny zwyczajnej: dół szarobrązowy spękany, wyżej (z > ~55% wysokości) cienka rudopomarańczowa."""
        m, nt, out = new_mat(name)
        tc = nt.nodes.new("ShaderNodeTexCoord")
        obj = tc.outputs["Object"]
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(obj, sep.inputs[0])
        z = sep.outputs["Z"]
        sc = nt.nodes.new("ShaderNodeMapping")
        sc.inputs["Scale"].default_value = (6.0, 6.0, 1.8)
        nt.links.new(obj, sc.inputs["Vector"])
        vor = nt.nodes.new("ShaderNodeTexVoronoi")
        vor.feature = "DISTANCE_TO_EDGE"
        vor.inputs["Scale"].default_value = 3.0
        nt.links.new(sc.outputs["Vector"], vor.inputs["Vector"])
        cr = maprange(nt, vor.outputs["Distance"], 0.0, 0.08, 0.25, 1.0)
        low = mix_col(nt, cr, hexc("#2c241e"), hexc("#6b5a4a"))
        high = mix_col(nt, noise(nt, sc.outputs["Vector"], 4.0), hexc("#b0643a"), hexc("#cf8a55"))
        hz = maprange(nt, z, 8.0, 12.0, 0.0, 1.0, "SMOOTHSTEP")
        col = mix_col(nt, hz, low, high)
        b = nt.nodes.new("ShaderNodeBump")
        b.inputs["Strength"].default_value = 0.8
        b.inputs["Distance"].default_value = 0.02
        nt.links.new(vor.outputs["Distance"], b.inputs["Height"])
        p = bsdf(nt, base=col, rough=0.9, normal=b.outputs["Normal"])
        nt.links.new(p.outputs[0], out.inputs["Surface"])
        return m

    def get(self, code: str, elem: str = ""):
        key = code
        if code == "DREWNO_C24":
            key = "DREWNO_SLUP" if elem.startswith("SL") or elem.startswith("ZS") else "DREWNO_BELKA"
        elif code.startswith("DREWNO_GL"):             # płatwie z drewna klejonego — ta sama tekstura belki
            key = "DREWNO_BELKA"
        if key in self.cache:
            return self.cache[key]
        m = self._make(key)
        self.cache[key] = m
        return m

    def _make(self, k):
        T = self.tex
        if k == "DACHOWKA":
            return T(k, "zakladkowa", var=0.06, nstr=1.3)
        if k == "DESKA_ELEW":
            return T(k, "siding", var=0.05, nstr=1.2, spec=0.4)
        if k in ("DESKA_WEW", "SZKIELET5"):
            return T(k, "boazeria", var=0.05, nstr=0.8, coat=0.15)
        if k in ("DESKA_POD",):
            return T(k, "boazeria", var=0.06, tint="#c99a6a", nstr=0.8, coat=0.3)
        if k in ("NAW_DESKA",):
            return T(k, "taras", var=0.10, nstr=1.2)
        if k == "BLACHA_RAB":
            return self.rabek(k, "#6b352b")
        if k == "MATA_STR":
            return self.plain(k, "#2c2e30", rough=0.8)
        if k in ("NAW_PODBUDOWA", "DESKA_CZOLOWA", "KROKWIE_ODK", "KROKWIE_TAR", "DESKOWANIE", "KROKWIE", "LATY", "RUSZT",
                 "MEMBRANA"):
            return T(k, "drewno", var=0.08, tint="#e9d2b8", nstr=0.6)
        if k in ("SZKIELET14", "DWD16", "PUSTKA_WENT", "PAROIZ", "DREWNO_BELKA", "DESKA_ELEW_OBR", "WF160", "WF80",
                 "OSB15", "RUSZT_SC", "WELNA_035", "WYROWNANIE"):
            return T(k, "drewno", var=0.08, tint="#f2dcc3", nstr=0.6)
        if k == "DREWNO_SLUP":
            return T(k, "drewno", rot90=True, var=0.08, tint="#f2dcc3", nstr=0.6)
        if k == "SZKLO":
            return self.glass()
        if k in ("RAMA_ALU", "OBROBKA_BLACH", "DRZWI_ZEWN", "RYNNA"):
            return self.plain(k, "#363a3d", rough=0.38, spec=0.5, coat=0.1)
        if k == "STAL_NIERDZ":
            return self.plain(k, "#b8b8b4", rough=0.25, metal=1.0)
        if k == "STAL_KOMIN":
            return self.plain(k, "#1d1e20", rough=0.45, metal=0.6)
        if k in ("BET_C25", "ZB_C25", "JASTRYCH", "PIASEK", "EPS100", "IZOL_PW", "POSPOLKA", "FOLIA_PE"):
            return self.concrete(k)
        if k == "XPS300":                              # cokół: tynk mozaikowy grafitowy na XPS
            return self.plain(k, "#55565a", rough=0.85, spec=0.35, bump=0.25, bump_scale=900)
        if k == "STAL_OCYNK":
            return self.plain(k, "#a4a7a8", rough=0.42, metal=0.85)
        if k == "PLYTY_BET":
            return self.concrete(k, "#a9a59c")
        if k == "KOSTKA":
            return self.concrete(k, "#8a8680")
        if k == "PC_OBUDOWA":
            return self.plain(k, "#e6e6e3", rough=0.35, spec=0.5, coat=0.1)
        if k in ("PARAPET_WEWN", "MEBEL_BIALY", "CERAMIKA"):
            return self.plain(k, "#ecebe6", rough=0.25 if k == "CERAMIKA" else 0.45, coat=0.3 if k == "CERAMIKA" else 0)
        if k == "DRZWI_WEWN":
            return self.plain(k, "#e8e4dc", rough=0.4)
        if k == "GRES":
            return self.plain(k, "#a7a39b", rough=0.35, bump=0.05)
        if k in ("TEREN_TRAWA", "TEREN_POZA", "TEREN"):
            return self.ground()
        if k == "BLAT_DAB":
            return T(k, "drewno", var=0.05, tint="#e0c09a", nstr=0.4, coat=0.3)
        if k == "TKANINA":
            return self.plain(k, "#7a7f74", rough=0.95, spec=0.2, bump=0.15, bump_scale=300)
        if k == "TKANINA_JASNA":
            return self.plain(k, "#d9d4c8", rough=0.95, spec=0.2, bump=0.1, bump_scale=300)
        if k == "PLED":
            return self.plain(k, "#8c6a4f", rough=0.95, spec=0.2, bump=0.15, bump_scale=200)
        if k == "AGD":
            return self.plain(k, "#d9dad8", rough=0.25, metal=0.2)
        if k == "CZARNE_SZKLO":
            return self.plain(k, "#0c0c0d", rough=0.05, coat=1.0)
        if k == "ZWIR":
            return self.gravel()
        if k == "KAMIEN_PLYTY":
            return self.stone()
        return self.plain(k, "#9a9a9a", rough=0.6)


# --- geometria pomocnicza --------------------------------------------------------------------------------------------
def link(obj, coll=None):
    (coll or bpy.context.scene.collection).objects.link(obj)
    return obj


def mesh_obj(name, verts, faces, mat=None, coll=None, uvs=None, smooth=False):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(map(float, v)) for v in verts], [], [tuple(int(i) for i in f) for f in faces])
    if uvs is not None:
        uvl = me.uv_layers.new(name="UVMap")
        for li, lp in enumerate(me.loops):
            uvl.data[li].uv = uvs[lp.vertex_index]
    me.validate()
    if smooth:
        me.shade_smooth()
    o = bpy.data.objects.new(name, me)
    if mat is not None:
        me.materials.append(mat)
    return link(o, coll)


def box_mesh(c, ex, ey, w, d, z0, z1):
    """Prostopadłościan: środek podstawy ``c`` (xy), osie ``ex`` (szer. w), ``ey`` (gł. d)."""
    c, ex, ey = (np.asarray(q, float)[:2] for q in (c, ex, ey))
    V = []
    for z in (z0, z1):
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            p = c + ex * sx * w / 2 + ey * sy * d / 2
            V.append((p[0], p[1], z))
    F = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    return V, F


def beam_between(a, b, w, h, up=(0, 0, 1)):
    """Belka o przekroju w×h między punktami a i b (3D)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    ax = b - a
    L = np.linalg.norm(ax)
    ax /= L
    upv = np.asarray(up, float)
    s = np.cross(ax, upv)
    if np.linalg.norm(s) < 1e-6:
        s = np.cross(ax, (1, 0, 0))
    s /= np.linalg.norm(s)
    u = np.cross(s, ax)
    V = []
    for t in (0, L):
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            V.append(a + ax * t + s * sx * w / 2 + u * sy * h / 2)
    F = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    return V, F


def cylinder(a, b, r, n=16, cap=True):
    a, b = np.asarray(a, float), np.asarray(b, float)
    ax = b - a
    L = np.linalg.norm(ax)
    ax /= L
    s = np.cross(ax, (0, 0, 1)) if abs(ax[2]) < 0.9 else np.cross(ax, (1, 0, 0))
    s /= np.linalg.norm(s)
    u = np.cross(ax, s)
    V, F = [], []
    for t in (0, L):
        for i in range(n):
            ang = 2 * math.pi * i / n
            V.append(a + ax * t + (s * math.cos(ang) + u * math.sin(ang)) * r)
    for i in range(n):
        j = (i + 1) % n
        F.append((i, j, n + j, n + i))
    if cap:
        F.append(tuple(range(n))[::-1])
        F.append(tuple(range(n, 2 * n)))
    return V, F


def merge(parts):
    V, F, off = [], [], 0
    for v, f in parts:
        V += list(v)
        F += [tuple(i + off for i in q) for q in f]
        off += len(v)
    return V, F


def poly_mesh(poly: Polygon, z_fn, thick=0.0):
    """Płaska płyta z wielokąta (triangulacja CDT) na wysokości z_fn(x, y); opcjonalnie z grubością w dół."""
    tris = triangulate(poly)
    V, F, idx = [], [], {}

    def vid(p):
        k = (round(p[0], 5), round(p[1], 5))
        if k not in idx:
            idx[k] = len(V)
            V.append((p[0], p[1], z_fn(p[0], p[1])))
        return idx[k]
    for t in tris:
        pts = list(t.exterior.coords)[:3] if hasattr(t, "exterior") else t
        a, b, c = (vid(p) for p in pts)
        F.append((a, b, c))
    if thick > 0:
        n = len(V)
        V += [(x, y, z - thick) for x, y, z in V]
        F += [(a + n, c + n, b + n) for a, b, c in F]
        ring = list(poly.exterior.coords)[:-1]
        for i in range(len(ring)):
            p, q = vid(ring[i]), vid(ring[(i + 1) % len(ring)])
            F.append((p, q, q + n, p + n))
    return V, F


# --- import i przygotowanie modelu --------------------------------------------------------------------------------
def uv_metric(obj):
    """UV „1 = 1 m” w płaszczyźnie każdej ściany: u poziomo wzdłuż ściany, v w górę spadku (dla poziomych: x, y)."""
    me = obj.data
    bm = bmesh.new()
    bm.from_mesh(me)
    uvl = bm.loops.layers.uv.get("UVm") or bm.loops.layers.uv.new("UVm")
    Z = Vector((0, 0, 1))
    for f in bm.faces:
        n = f.normal
        if n.length < 1e-9:
            continue
        if abs(n.z) > 0.985:
            U, Vv = Vector((1, 0, 0)), Vector((0, 1, 0))
        else:
            U = Z.cross(n).normalized()
            Vv = n.cross(U).normalized()
        for lp in f.loops:
            co = lp.vert.co
            lp[uvl].uv = (co.dot(U), co.dot(Vv))
    bm.to_mesh(me)
    bm.free()
    me.uv_layers["UVm"].active_render = True
    me.uv_layers.active = me.uv_layers["UVm"]


def import_glb(path: Path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(path))
    new = [o for o in bpy.data.objects if o not in before]
    meshes = [o for o in new if o.type == "MESH"]
    for o in meshes:
        if o.data.users > 1:
            o.data = o.data.copy()
        mw = o.matrix_world.copy()
        o.parent = None
        o.data.transform(mw)
        o.matrix_world = Matrix.Identity(4)
    for o in new:
        if o.type != "MESH":
            bpy.data.objects.remove(o, do_unlink=True)
    return meshes


def code_of(o):
    if o.material_slots and o.material_slots[0].material:
        return o.material_slots[0].material.name.split(".")[0]
    return o.name.split("|")[-1].split(".")[0]


def bounds_xy(objs):
    pts = np.array([v.co[:] for o in objs for v in o.data.vertices])
    return pts[:, 0].min(), pts[:, 1].min(), pts[:, 0].max(), pts[:, 1].max(), pts[:, 2].min(), pts[:, 2].max()


class Teren:
    """Wysokość terenu (raycast na siatkach terenu)."""

    def __init__(self, objs):
        V, F, off = [], [], 0
        for o in objs:
            V += [v.co.copy() for v in o.data.vertices]
            F += [[i + off for i in p.vertices] for p in o.data.polygons]
            off += len(o.data.vertices)
        self.bvh = BVHTree.FromPolygons(V, F)
        self.zmed = float(np.median([v.z for v in V]))

    def z(self, x, y, default=None):
        hit = self.bvh.ray_cast(Vector((x, y, 500.0)), Vector((0, 0, -1)))
        if hit[0] is None:
            return self.zmed if default is None else default
        return hit[0].z


# --- elementy dodatkowe -------------------------------------------------------------------------------------------
def slupy_tarasu(bud):
    """wolnostojące słupy tarasu (drewno na stalowych podstawach nad pomostem) — bez słupków w ścianach i stolców."""
    return [s for s in bud.get("slupy", [])
            if s.get("mat") == "DREWNO_C24" and s["xy"][1] < -0.3 and float(s["z_od"]) < 0.5]


def dach_tarasu(m):
    """Dach zadaszenia tarasu — dach spadzisty bez strefy ciepłej (``obrys_cieply``)."""
    return next((D for D in dachy_spadziste(m) if D.obrys_cieply is None and D.polacie), None)


def krokwie_tarasu(lib, m, coll, posts, rozstaw=0.64):
    """Krokwie 8×16 odkryte pod deskowaniem zadaszenia (model: warstwa zastępcza KROKWIE_TAR — tu pojedyncze sztuki);
    nad słupami krokwie podwójne. Zwraca funkcję rzędnej spodu krokwi z(x, y)."""
    D = dach_tarasu(m)
    if D is None:
        return None
    P = D.polacie[0]
    warstwy = D.prz.warstwy if D.prz is not None else []
    t_desk = sum(w.d for w in warstwy if w.mat != "KROKWIE_TAR")
    h = next((w.d for w in warstwy if w.mat == "KROKWIE_TAR"), 0.16)
    x0, y0, x1, y1 = P.obrys.bounds
    n = max(2, int(round((x1 - x0 - 0.08) / rozstaw)) + 1)
    xs = list(np.linspace(x0 + 0.04, x1 - 0.04, n))
    for px in sorted({round(q[0], 3) for q in posts}):
        xs = [x for x in xs if abs(x - px) > 0.16] + [px - 0.045, px + 0.045]
    c = P.cos
    parts = []
    for x in xs:
        za = P.z_top(x, y1) - (t_desk + h / 2) / c
        zb = P.z_top(x, y0) - (t_desk + h / 2) / c
        parts.append(beam_between((x, y1, za), (x, y0, zb), 0.08 if all(abs(x - q[0]) > 0.05 for q in posts) else 0.05,
                                  h, up=(0, 0, 1)))
    V, F = merge(parts)
    o = mesh_obj("KR|krokwie_tarasu", V, F, lib.get("KROKWIE_TAR"), coll)
    uv_metric(o)
    return lambda x, y: float(P.z_top(x, y)) - (t_desk + h) / c


def zastrzaly(lib, bud, coll, z_kr=None):
    """Zastrzały 10×10 cm (wizualizacja inwestora): w płaszczyznach belek B1 (przód) i B7 (tył) przy każdym słupie
    w stronę sąsiednich przęseł oraz poprzecznie — do belki poprzecznej ramy (B2/B3, B8/B9), a gdy jej nie ma — do
    krokwi podwójnej nad słupem."""
    sl = slupy_tarasu(bud)
    if not sl:
        return None
    leg, sec = 0.55, 0.10
    y_f = min(s["xy"][1] for s in sl)
    rzedy = {}
    for s_ in sl:
        rzedy.setdefault(round(s_["xy"][1], 2), []).append(s_)
    xs_sl = {round(q["xy"][0], 2) for q in sl}
    z_pop = {round(b["os"][0][0], 2): float(b["spod"]) for b in bud.get("belki", [])     # belki poprzeczne ram tarasu
             if abs(b["os"][0][0] - b["os"][1][0]) < 1e-3 and round(b["os"][0][0], 2) in xs_sl}
    parts = []
    for y, rz in rzedy.items():
        rz = sorted(rz, key=lambda q: q["xy"][0])
        przod = abs(y - y_f) < 0.05
        for i, s_ in enumerate(rz):
            px, py = s_["xy"]
            zb = float(s_["z_do"])
            for sgn in (-1, 1):                                 # w płaszczyźnie belki podłużnej
                if (i == 0 and sgn < 0) or (i == len(rz) - 1 and sgn > 0):
                    continue
                a = (px + sgn * 0.04, py, zb - leg - 0.03)
                b = (px + sgn * (0.07 + leg + 0.03), py, zb + 0.03)
                parts.append(beam_between(a, b, sec, sec, up=(0, 1, 0)))
            sy = 1 if przod else -1                             # poprzecznie — w stronę drugiego rzędu
            zp = z_pop.get(round(px, 2))
            if zp is not None:
                a = (px, py + sy * 0.04, zp - leg - 0.03)
                b = (px, py + sy * (0.07 + leg + 0.03), zp + 0.03)
            elif z_kr is not None:
                yb = py + sy * (0.07 + leg)
                zt = z_kr(px, yb)
                a = (px, py + sy * 0.04, min(zb, zt) - leg - 0.03)
                b = (px, yb + sy * 0.03, zt + 0.03)
            else:
                continue
            parts.append(beam_between(a, b, sec, sec, up=(1, 0, 0)))
    V, F = merge(parts)
    o = mesh_obj("ZS|zastrzaly", V, F, lib.get("DREWNO_C24", "ZS"), coll)
    uv_metric(o)
    return y_f


def rynny(lib, m, ter: Teren, coll, footprint=None, posts=()):
    """Rynny półokrągłe ∅125 przy okapach połaci i rury spustowe ∅90 (narożniki) — grafit."""
    parts = []
    mat = lib.get("RYNNA")
    for D in dachy_spadziste(m):
        dom = D.obrys_cieply is not None
        for P in D.polacie:
            (x1, y1), (x2, y2) = P.okap[0][:2], P.okap[1][:2]
            d = np.array([x2 - x1, y2 - y1], float)
            L = np.linalg.norm(d)
            d /= L
            n = np.asarray(P.n_in, float)[:2]
            n = -n / (np.linalg.norm(n) or 1)            # na zewnątrz
            z = float(P.z_okap) - 0.11
            off = n * 0.07
            a = (x1 + off[0] - d[0] * 0.03, y1 + off[1] - d[1] * 0.03, z)
            b = (x2 + off[0] + d[0] * 0.03, y2 + off[1] + d[1] * 0.03, z)
            parts.append(cylinder(a, b, 0.0625, 14))
            ends = [(x1, y1), (x2, y2)]
            for ex, ey_ in ends:
                k = 1 if (ex, ey_) == (x2, y2) else -1
                gx, gy = ex + off[0] - k * d[0] * 0.10, ey_ + off[1] - k * d[1] * 0.10   # wylot z rynny
                cand = []
                if footprint is not None and dom:
                    from shapely.ops import nearest_points
                    q = nearest_points(footprint.exterior, shapely.Point(gx, gy))[0]
                    v = np.array([gx - q.x, gy - q.y])
                    v = v / (np.linalg.norm(v) or 1)
                    cand.append(np.array([q.x, q.y]) + v * 0.06)
                for sxy in (() if dom else posts):
                    v = np.array([gx - sxy[0], gy - sxy[1]])
                    v = v / (np.linalg.norm(v) or 1)
                    cand.append(np.asarray(sxy, float) + v * 0.13)
                w = min(cand, key=lambda c: math.hypot(c[0] - gx, c[1] - gy)) if cand else np.array([gx, gy])
                zk = z - 0.45
                if dom and posts and footprint is not None and gy < footprint.bounds[1]:
                    # okap nad zadaszeniem tarasu: rura spustowa za narożnikiem, na ścianie szczytowej (nie przez dach tarasu)
                    fx0, fy0, fx1, _ = footprint.bounds
                    w = np.array([fx0 - 0.06 if gx < (fx0 + fx1) / 2 else fx1 + 0.06, fy0 + 0.22])
                    zk = z - 0.30
                zt = ter.z(w[0], w[1])
                parts.append(cylinder((gx, gy, z), (gx, gy, z - 0.12), 0.04, 12))
                parts.append(cylinder((gx, gy, z - 0.12), (w[0], w[1], zk), 0.045, 12))
                parts.append(cylinder((w[0], w[1], zk), (w[0], w[1], zt + 0.12), 0.045, 12))
                o2 = np.array([w[0] - gx, w[1] - gy])
                o2 = -o2 / (np.linalg.norm(o2) or 1)
                parts.append(cylinder((w[0], w[1], zt + 0.14), (w[0] + o2[0] * 0.2, w[1] + o2[1] * 0.2, zt + 0.06),
                                      0.045, 12))
    if parts:
        V, F = merge(parts)
        o = mesh_obj("RYNNY", V, F, mat, coll)
        o.data.shade_smooth()


def meble(lib, path: Path, coll):
    if not path.exists():
        return
    items = (yaml.safe_load(path.read_text()) or {}).get("wyposazenie") or []
    by_mat = {}

    def add(code, vf):
        by_mat.setdefault(code, []).append(vf)

    for it in items:
        typ = str(it.get("typ"))
        if typ == "blat" and it.get("linia"):
            ln = LineString(it["linia"])
            gl = float(it.get("gl", 0.6)) * float(it.get("strona", 1))
            g = ln.buffer(gl, single_sided=True, cap_style=2)
            add("MEBEL_BIALY", poly_mesh(g.buffer(-0.02, join_style=2), lambda x, y: 0.86, 0.76))
            add("BLAT_DAB", poly_mesh(g, lambda x, y: 0.90, 0.04))
            if it.get("gorne"):
                gu = ln.buffer(0.35 * float(it.get("strona", 1)), single_sided=True, cap_style=2)
                add("MEBEL_BIALY", poly_mesh(gu, lambda x, y: 2.20, 0.72))
            continue
        if not it.get("xy") or not it.get("wym"):
            continue
        w, d = (float(q) for q in it["wym"])
        a = math.radians(float(it.get("obrot", 0)))
        ey = np.array([math.cos(a), math.sin(a)])
        ex = np.array([ey[1], -ey[0]])
        c = np.asarray(it["xy"], float) + (0 if typ in ("stol", "wyspa", "plyta") else ey * d / 2)
        if typ == "lodowka":
            add("AGD", box_mesh(c, ex, ey, w - 0.02, d, 0.0, 1.86))
        elif typ == "plyta":
            add("CZARNE_SZKLO", box_mesh(c, ex, ey, w * 0.95, d * 0.95, 0.90, 0.906))
        elif typ == "zlew":
            add("STAL_NIERDZ", box_mesh(c, ex, ey, w * 0.7, d * 0.7, 0.88, 0.905))
        elif typ == "stol":
            add("BLAT_DAB", box_mesh(c, ex, ey, w, d, 0.72, 0.76))
            for sx in (-1, 1):
                for sy in (-1, 1):
                    p = c + ex * sx * (w / 2 - 0.08) + ey * sy * (d / 2 - 0.08)
                    add("BLAT_DAB", box_mesh(p, ex, ey, 0.06, 0.06, 0.0, 0.72))
            n = int(it.get("krzesla", 4))
            seats = []
            per = max(1, (n - 2) // 2) if n > 4 else n // 2
            for i in range(per):
                t = (i + 0.5) / per - 0.5
                seats += [(c + ex * t * w * 0.9 - ey * (d / 2 + 0.12), ey), (c + ex * t * w * 0.9 + ey * (d / 2 + 0.12), -ey)]
            if n > 4:
                seats += [(c - ex * (w / 2 + 0.12), ex), (c + ex * (w / 2 + 0.12), -ex)]
            for p, f in seats[:n]:
                fx = np.array([f[1], -f[0]])
                add("BLAT_DAB", box_mesh(p, fx, f, 0.44, 0.44, 0.43, 0.47))
                add("BLAT_DAB", box_mesh(p - f * 0.2, fx, f, 0.44, 0.04, 0.47, 0.90))
                for sx in (-1, 1):
                    for sy in (-1, 1):
                        add("BLAT_DAB", box_mesh(p + fx * sx * 0.19 + f * sy * 0.19, fx, f, 0.035, 0.035, 0.0, 0.43))
        elif typ == "sofa":
            add("TKANINA", box_mesh(c, ex, ey, w, d, 0.08, 0.42))
            add("TKANINA", box_mesh(c - ey * (d / 2 - 0.1), ex, ey, w, 0.2, 0.42, 0.82))
            for sx in (-1, 1):
                add("TKANINA", box_mesh(c + ex * sx * (w / 2 - 0.08), ex, ey, 0.16, d, 0.42, 0.62))
            for i in range(3):
                add("TKANINA_JASNA", box_mesh(c + ex * (i - 1) * (w - 0.32) / 3 + ey * 0.05, ex, ey, (w - 0.36) / 3, d - 0.3,
                                              0.42, 0.52))
        elif typ == "lozko":
            add("BLAT_DAB", box_mesh(c, ex, ey, w, d, 0.05, 0.32))
            add("TKANINA_JASNA", box_mesh(c, ex, ey, w - 0.04, d - 0.04, 0.32, 0.52))
            add("PLED", box_mesh(c + ey * 0.25, ex, ey, w + 0.02, d - 0.5, 0.40, 0.545))
            add("BLAT_DAB", box_mesh(c - ey * (d / 2 - 0.03), ex, ey, w + 0.04, 0.06, 0.0, 1.0))
            for sx in ((-1, 1) if w > 1.2 else (0,)):
                add("TKANINA_JASNA", box_mesh(c - ey * (d / 2 - 0.3) + ex * sx * w / 4, ex, ey, w / 2 - 0.1 if w > 1.2 else 0.7,
                                              0.35, 0.52, 0.66))
        elif typ == "szafa":
            add("MEBEL_BIALY", box_mesh(c, ex, ey, w, d, 0.0, 2.2))
        elif typ in ("pralka",):
            add("AGD", box_mesh(c, ex, ey, w, d, 0.0, 0.85))
        elif typ == "umywalka":
            add("BLAT_DAB", box_mesh(c, ex, ey, w, d, 0.30, 0.82))
            add("CERAMIKA", box_mesh(c, ex, ey, w * 0.9, d * 0.9, 0.82, 0.88))
        elif typ == "wc":
            add("CERAMIKA", box_mesh(c + ey * 0.05, ex, ey, w, d - 0.15, 0.0, 0.40))
            add("CERAMIKA", box_mesh(c - ey * (d / 2 - 0.08), ex, ey, w, 0.16, 0.0, 0.85))
        elif typ == "prysznic":
            add("CERAMIKA", box_mesh(c, ex, ey, w, d, 0.0, 0.05))
            add("SZKLO", box_mesh(c + ey * (d / 2 - 0.004), ex, ey, w, 0.008, 0.05, 2.0))
    for code, lst in by_mat.items():
        V, F = merge(lst)
        o = mesh_obj(f"MEBLE|{code}", V, F, lib.get(code), coll)
        uv_metric(o)


def taras_meble(lib, coll, y_slup, grupy=((1.55, 2.6), (6.35, 7.4))):
    """Fotele ogrodowe ze stolikami na tarasie (aranżacja jak na wizualizacji inwestora): dwie grupy po dwa fotele."""
    fot = [(c, ang) for g in grupy for c, ang in zip(g, (-0.35, 0.30))]
    stoliki = [sum(g) / 2 for g in grupy]
    parts = []
    for cx, ang in fot:
        f = np.array([math.sin(ang), -math.cos(ang)])      # przód fotela (na ogród)
        fx = np.array([-f[1], f[0]])
        c = np.array([cx, y_slup + 1.05])
        for sx in (-1, 1):
            parts.append(box_mesh(c + fx * sx * 0.32, fx, f, 0.06, 0.75, 0.0, 0.62))   # boki/podłokietniki
        for i in range(6):
            parts.append(box_mesh(c + f * (0.30 - i * 0.11), fx, f, 0.62, 0.09, 0.36 - i * 0.012, 0.385 - i * 0.012))
        for i in range(5):
            z0 = 0.42 + i * 0.12
            parts.append(box_mesh(c - f * (0.36 + i * 0.03), fx, f, 0.62, 0.025, z0, z0 + 0.10))
    for tx in stoliki:
        parts.append(box_mesh((tx, y_slup + 0.55), (1, 0, 0), (0, 1, 0), 0.5, 0.5, 0.40, 0.44))
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(box_mesh((tx + sx * 0.21, y_slup + 0.55 + sy * 0.21), (1, 0, 0), (0, 1, 0), 0.04, 0.04, 0,
                                      0.40))
    V, F = merge(parts)
    z0 = -0.02
    V = [(x, y, z + z0) for x, y, z in V]
    o = mesh_obj("MEBLE|taras", V, F, lib.get("NAW_DESKA"), coll)
    uv_metric(o)
    poduszki = []
    for cx, ang in fot:
        f = np.array([math.sin(ang), -math.cos(ang)])
        fx = np.array([-f[1], f[0]])
        c = np.array([cx, y_slup + 1.05])
        poduszki.append(box_mesh(c + f * 0.02, fx, f, 0.56, 0.62, 0.385, 0.45))
        poduszki.append(box_mesh(c - f * 0.33, fx, f, 0.56, 0.10, 0.45, 0.95))
    V, F = merge(poduszki)
    V = [(x, y, z + z0) for x, y, z in V]
    mesh_obj("MEBLE|poduszki", V, F, lib.get("TKANINA_JASNA"), coll)


def _kafle(pg: Polygon, a: float, b: float, fuga: float, losowo=None):
    """Podział wieloboku na kafle a×b (osie budynku) z fugą — lista wieloboków (przycięte do obrysu)."""
    x0, y0, x1, y1 = pg.bounds
    out = []
    for j, y in enumerate(np.arange(y0, y1, b)):
        off = (a / 2 if (j % 2 and losowo == "cegla") else 0.0)
        for x in np.arange(x0 - off, x1, a):
            t = box(x + fuga / 2, y + fuga / 2, x + a - fuga / 2, y + b - fuga / 2).intersection(pg)
            if not t.is_empty and t.area > 1e-4:
                out += [g for g in getattr(t, "geoms", [t]) if g.geom_type == "Polygon"]
    return out


def otoczenie_domu(lib, ter: Teren, footprint: Polygon, deck: Polygon, coll, rng, m=None):
    """Opaska żwirowa 50 cm wokół ścian (poza tarasem) i nawierzchnie z PZT (dzialka.yaml: utwardzenia): kostka
    betonowa (zjazd i miejsce postojowe), płyty betonowe 50×50 (dojścia), płyty w trawie, żwir pod pomostem; jednostka
    zewnętrzna pompy ciepła, osłona pojemników na odpady, właz szczelnego zbiornika."""
    opaska = footprint.buffer(0.5, join_style=2).difference(footprint).difference(deck.buffer(0.02))
    opaska = shapely.segmentize(opaska, 0.4)
    geoms = getattr(opaska, "geoms", [opaska])
    parts = [poly_mesh(g, lambda x, y: ter.z(x, y) + 0.02) for g in geoms if g.area > 0.01]
    V, F = merge(parts)
    mesh_obj("OPASKA_ZWIR", V, F, lib.get("ZWIR"), coll)
    zaj = [opaska]
    dz = m.dz if m is not None else None
    if dz is None:
        return unary_union(zaj)
    raw = dz.raw
    zc = lambda dzz: (lambda x, y: ter.z(x, y) + dzz)      # noqa: E731
    grupy = {}
    for u in raw.get("utwardzenia") or []:
        pg = Polygon(dz.do_budynku(np.asarray(u["obrys"], float))).buffer(0)
        if pg.is_empty:
            continue
        naw = str(u.get("nawierzchnia", "")).lower()
        if "fundament" in naw:
            continue                                     # cokół PC — razem z jednostką
        if "żwir" in naw:
            grupy.setdefault("ZWIR", []).append((pg, 0.012, 0.0))
            zaj.append(pg)
            continue
        if "kostk" in naw:
            for t in _kafle(pg, 0.20, 0.10, 0.004, "cegla"):
                grupy.setdefault("KOSTKA", []).append((t, 0.02 + rng.normal(0, 0.0015), 0.06))
        elif "w trawie" in naw or "ażur" in naw:
            for t in _kafle(pg, 1.0, 0.65, 0.25):
                grupy.setdefault("PLYTY_BET", []).append((t, 0.015, 0.05))
        else:
            for t in _kafle(pg, 0.50, 0.50, 0.008):
                grupy.setdefault("PLYTY_BET", []).append((t, 0.02 + rng.normal(0, 0.001), 0.05))
        zaj.append(pg)
    for mat, lst in grupy.items():
        parts = [poly_mesh(t, zc(dzz), th) for t, dzz, th in lst]
        V, F = merge(parts)
        o = mesh_obj(f"NAW_{mat}", V, F, lib.get(mat), coll)
        uv_metric(o)
    uz = raw.get("uzbrojenie") or {}
    for ob in uz.get("obiekty") or []:
        xy = dz.do_budynku(np.asarray([ob["xy"]], float))[0]
        oid = str(ob.get("id", ""))
        z0 = ter.z(float(xy[0]), float(xy[1]), default=-0.45)
        if oid.startswith("PC"):                         # jednostka zewn. PC na cokole betonowym
            w_, d_ = (ob.get("wym") or [1.0, 0.45])[:2]
            parts = [box_mesh((xy[0], xy[1]), (1, 0, 0), (0, 1, 0), w_ + 0.1, d_ + 0.1, z0, z0 + 0.15)]
            V, F = merge(parts)
            mesh_obj("PC_COKOL", V, F, lib.get("BET_C25"), coll)
            V, F = merge([box_mesh((xy[0], xy[1]), (1, 0, 0), (0, 1, 0), w_, d_ * 0.85, z0 + 0.15, z0 + 0.95)])
            mesh_obj("PC_JEDNOSTKA", V, F, lib.get("PC_OBUDOWA"), coll)
            zaj.append(Point(xy).buffer(0.7))
        elif oid == "SZ":                                # właz zbiornika
            V, F = merge([cylinder((xy[0], xy[1], z0 - 0.02), (xy[0], xy[1], z0 + 0.05), 0.33, 24)])
            mesh_obj("SZ_WLAZ", V, F, lib.get("BET_C25"), coll)
    od = raw.get("odpady")
    if isinstance(od, dict) and od.get("obrys"):
        pg = Polygon(dz.do_budynku(np.asarray(od["obrys"], float))).buffer(-0.08)
        if not pg.is_empty:
            cx, cy = pg.centroid.x, pg.centroid.y
            x0, y0, x1, y1 = pg.bounds
            z0 = ter.z(cx, cy, default=-0.45)
            parts = []
            for (ax, ay, bx, by) in ((x0, y1, x1, y1), (x0, y0, x0, y1), (x1, y0, x1, y1)):   # ścianki z desek
                parts.append(beam_between((ax, ay, z0 + 0.62), (bx, by, z0 + 0.62), 0.025, 1.24, up=(0, 0, 1)))
            parts.append(box_mesh((cx, cy), (1, 0, 0), (0, 1, 0), x1 - x0 + 0.06, y1 - y0 + 0.06, z0 + 1.24, z0 + 1.27))
            V, F = merge(parts)
            o = mesh_obj("OSLONA_ODPADOW", V, F, lib.get("DESKA_ELEW"), coll)
            uv_metric(o)
    return unary_union(zaj)


def teren_dalszy(lib, ter_objs, c0, coll):
    """Przedłużenie terenu z mapy (±48 m) pierścieniami do horyzontu (wysokość → mediana krawędzi)."""
    bm = bmesh.new()
    for o in ter_objs:
        tmp = o.data.copy()
        bm.from_mesh(tmp)
        bpy.data.meshes.remove(tmp)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.02)
    bm.edges.ensure_lookup_table()
    bedges = [e for e in bm.edges if e.is_boundary]
    adj = {}
    for e in bedges:
        a, b = e.verts
        adj.setdefault(a.index, []).append(b.index)
        adj.setdefault(b.index, []).append(a.index)
    bm.verts.ensure_lookup_table()
    co = {v.index: v.co.copy() for v in bm.verts}
    # pętle krawędzi brzegowych
    seen, loops = set(), []
    for s in adj:
        if s in seen:
            continue
        loop, prev, cur = [s], None, s
        seen.add(s)
        while True:
            nxt = [q for q in adj[cur] if q != prev and q not in seen]
            if not nxt:
                break
            prev, cur = cur, nxt[0]
            seen.add(cur)
            loop.append(cur)
        loops.append(loop)
    def pole(lp):
        q = np.array([co[i][:2] for i in lp])
        return abs(np.sum(q[:, 0] * np.roll(q[:, 1], -1) - q[:, 1] * np.roll(q[:, 0], -1))) / 2
    loop = max(loops, key=pole)                  # obrys zewnętrzny (największe pole), nie krawędź działki ani budynku
    bm.free()
    P = np.array([co[i][:] for i in loop])
    c = np.asarray(c0, float)
    ang = np.arctan2(P[:, 1] - c[1], P[:, 0] - c[0])
    if np.sum(np.diff(np.unwrap(ang))) < 0:
        P = P[::-1]
    zfar = float(np.median(P[:, 2])) - 0.4
    rings = [0.0, 6.0, 20.0, 60.0, 180.0, 600.0, 2500.0]
    V, F = [], []
    n = len(P)
    for k, dr in enumerate(rings):
        for p in P:
            v = p[:2] - c
            r = np.linalg.norm(v)
            q = c + v / r * (r + dr)
            z = zfar + (p[2] - zfar) * math.exp(-dr / 25.0)
            V.append((q[0], q[1], z if k else p[2] - 0.005))
    for k in range(len(rings) - 1):
        for i in range(n):
            j = (i + 1) % n
            F.append((k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i))
    o = mesh_obj("TEREN_DALSZY", V, F, lib.get("TEREN"), coll)
    return o, zfar


# --- roślinność --------------------------------------------------------------------------------------------------
def kepa_trawy(name, rng, n=16, hmin=0.07, hmax=0.17, coll=None, mat=None):
    V, F, UV = [], [], []
    for _ in range(n):
        bx, by = rng.normal(0, 0.035, 2)
        h = hmin + (hmax - hmin) * rng.random() ** 1.3
        az = rng.random() * 2 * math.pi
        dvec = np.array([math.cos(az), math.sin(az), 0])
        side = np.array([-dvec[1], dvec[0], 0])
        lean = (0.15 + 0.45 * rng.random()) * h
        w = 0.0035 + 0.0025 * rng.random()
        seg = 4
        base = len(V)
        for i in range(seg + 1):
            t = i / seg
            p = np.array([bx, by, 0]) + dvec * lean * t * t + np.array([0, 0, h * t * (1 - 0.18 * t * t)])
            ww = w * (1 - t) ** 0.8 + 0.0003
            V += [tuple(p - side * ww), tuple(p + side * ww)]
            UV += [(0, t), (1, t)]
        for i in range(seg):
            a = base + 2 * i
            F.append((a, a + 1, a + 3, a + 2))
    return mesh_obj(name, V, F, mat, coll, uvs=UV)


def sosna(name, rng, H, card_mat, bark_mat, coll, korona=None):
    """Sosna zwyczajna: pień (stożek), konary w górnych ~40% wysokości, igliwie z kart z alfą."""
    parts_trunk = []
    r0 = 0.012 * H
    lean = rng.normal(0, 0.012, 2) * H
    nseg = 8
    pts = []
    for i in range(nseg + 1):
        t = i / nseg
        pts.append(np.array([lean[0] * t * t + rng.normal(0, 0.03), lean[1] * t * t + rng.normal(0, 0.03), H * t]))
    for i in range(nseg):
        ra = r0 * (1 - 0.85 * i / nseg)
        rb = r0 * (1 - 0.85 * (i + 1) / nseg)
        v, f = cylinder(pts[i], pts[i + 1], ra, 10, cap=False)
        v = [q + (q - pts[i]) * 0 for q in v]
        # zwężenie górnego pierścienia
        for k in range(10, 20):
            dv = np.asarray(v[k]) - pts[i + 1]
            v[k] = pts[i + 1] + dv * (rb / ra)
        parts_trunk.append((v, f))

    def trunk_at(z):
        t = min(max(z / H, 0), 1) * nseg
        i = min(int(t), nseg - 1)
        return pts[i] + (pts[i + 1] - pts[i]) * (t - i)

    cards_V, cards_F, cards_UV = [], [], []

    def card(p, vdir, size):
        vdir = vdir / np.linalg.norm(vdir)
        nrm = rng.normal(0, 1, 3) + np.array([0, 0, 1.4])
        nrm -= vdir * nrm.dot(vdir)
        nrm /= np.linalg.norm(nrm)
        s = np.cross(vdir, nrm)
        b = len(cards_V)
        for (uu, vv) in ((0, 0), (1, 0), (1, 1), (0, 1)):
            q = p + s * (uu - 0.5) * size + vdir * vv * size - vdir * 0.1 * size
            cards_V.append(tuple(q))
            cards_UV.append((uu, vv))
        cards_F.append((b, b + 1, b + 2, b + 3))

    nbr = rng.integers(14, 22) if not korona else rng.integers(18, 26)
    zc0 = H * ((korona if korona is not None else 0.52) + 0.08 * rng.random())
    for i in range(nbr):
        t = i / (nbr - 1)
        z = zc0 + (H * 0.97 - zc0) * t + rng.normal(0, 0.2)
        az = i * 2.39996 + rng.normal(0, 0.3)
        prof = math.sin(math.pi * (0.25 + 0.75 * (1 - t)))       # najdłuższe w środku korony
        L = (1.3 + 2.6 * prof) * max(H, 12) / 18 * (0.75 + 0.5 * rng.random()) * (0.6 if korona else 1.0)
        el = math.radians(4 + 30 * t + rng.normal(0, 8))
        d = np.array([math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el)])
        a = trunk_at(z)
        b = a + d * L
        parts_trunk.append(cylinder(a, b, 0.05 * H / 18, 6, cap=False))
        nc = int(34 + 40 * prof)
        for _ in range(nc):
            tt = 0.3 + 0.8 * rng.random()
            p = a + d * L * tt + rng.normal(0, 1, 3) * np.array([0.38, 0.38, 0.2]) * (0.6 + prof)
            vd = d * np.array([1, 1, 0.3]) + rng.normal(0, 0.45, 3) + np.array([0, 0, 0.25])
            card(p, vd, 0.9 + 0.5 * rng.random())
    top = trunk_at(H)
    for _ in range(60):
        p = top + rng.normal(0, 1, 3) * np.array([0.5, 0.5, 0.45]) - np.array([0, 0, 0.6])
        vd = rng.normal(0, 0.5, 3) + np.array([0, 0, 0.8])
        card(p, vd, 0.8 + 0.4 * rng.random())
    V, F = merge(parts_trunk)
    t = mesh_obj(name + "_pien", V, F, bark_mat, coll)
    t.data.shade_smooth()
    c = mesh_obj(name + "_igly", cards_V, cards_F, card_mat, coll, uvs=cards_UV)
    # jeden obiekt (pień + igły) — do instancjonowania kolekcją
    bpy.ops.object.select_all(action="DESELECT")
    t.select_set(True)
    c.select_set(True)
    t.data.uv_layers.new(name="UVMap")
    bpy.context.view_layer.objects.active = c
    bpy.ops.object.join()
    c.name = name
    return c


def gn_scatter(name, points, coll_src, scale_rng=(0.8, 1.2), rot_z=True, coll=None, seed=0):
    """Obiekt z chmurą punktów + Geometry Nodes: losowa instancja z kolekcji, obrót Z, skala."""
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(map(float, p)) for p in points], [], [])
    o = bpy.data.objects.new(name, me)
    link(o, coll)
    ng = bpy.data.node_groups.new(name + "_GN", "GeometryNodeTree")
    ng.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N = ng.nodes
    gi, go = N.new("NodeGroupInput"), N.new("NodeGroupOutput")
    iop = N.new("GeometryNodeInstanceOnPoints")
    ci = N.new("GeometryNodeCollectionInfo")
    ci.inputs["Collection"].default_value = coll_src
    ci.inputs["Separate Children"].default_value = True
    ci.inputs["Reset Children"].default_value = True
    ng.links.new(gi.outputs[0], iop.inputs["Points"])
    ng.links.new(ci.outputs[0], iop.inputs["Instance"])
    iop.inputs["Pick Instance"].default_value = True
    ri = N.new("FunctionNodeRandomValue")
    ri.data_type = "INT"
    en_ri = en(ri.inputs)
    en_ri[0].default_value = 0
    en_ri[1].default_value = 100000
    en_ri[-1].default_value = seed
    ng.links.new(en(ri.outputs)[0], iop.inputs["Instance Index"])
    rr = N.new("FunctionNodeRandomValue")
    rr.data_type = "FLOAT_VECTOR"
    e = en(rr.inputs)
    e[0].default_value = (0, 0, 0)
    e[1].default_value = (0, 0, 2 * math.pi if rot_z else 0)
    e[-1].default_value = seed + 1
    try:
        conv = N.new("FunctionNodeEulerToRotation")
        ng.links.new(en(rr.outputs)[0], conv.inputs[0])
        ng.links.new(conv.outputs[0], iop.inputs["Rotation"])
    except RuntimeError:
        ng.links.new(en(rr.outputs)[0], iop.inputs["Rotation"])
    rs = N.new("FunctionNodeRandomValue")
    rs.data_type = "FLOAT"
    e = en(rs.inputs)
    e[0].default_value = scale_rng[0]
    e[1].default_value = scale_rng[1]
    e[-1].default_value = seed + 2
    ng.links.new(en(rs.outputs)[0], iop.inputs["Scale"])
    ng.links.new(iop.outputs[0], go.inputs[0])
    mod = o.modifiers.new("scatter", "NODES")
    mod.node_group = ng
    return o


# --- świat i kamery ----------------------------------------------------------------------------------------------
def swiat():
    sc = bpy.context.scene
    w = bpy.data.worlds.new("Niebo")
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    sky = nt.nodes.new("ShaderNodeTexSky")
    sky.sky_type = "MULTIPLE_SCATTERING"
    sky.sun_disc = True
    sky.air_density = 1.0
    sky.aerosol_density = 1.6
    sky.ozone_density = 1.0
    # chmury (cumulus/altocumulus przy horyzoncie): szum w rzucie kierunku na płaszczyznę z = 1, z wyłączeniem tarczy Słońca
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    dz = math_n(nt, "MAXIMUM", sep.outputs["Z"], 0.02)
    cx = math_n(nt, "DIVIDE", sep.outputs["X"], dz)
    cyy = math_n(nt, "DIVIDE", sep.outputs["Y"], dz)
    comb = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(cx, comb.inputs[0])
    nt.links.new(cyy, comb.inputs[1])
    comb.inputs[2].default_value = 0.37
    n1 = noise(nt, comb.outputs[0], 0.55, 8.0, 0.6)
    n2 = noise(nt, comb.outputs[0], 2.2, 6.0, 0.55)
    dens = math_n(nt, "ADD", math_n(nt, "MULTIPLY", n1, 0.75), math_n(nt, "MULTIPLY", n2, 0.25))
    mask = maprange(nt, dens, 0.56, 0.72, 0.0, 1.0, "SMOOTHSTEP")
    hor = maprange(nt, sep.outputs["Z"], 0.015, 0.09, 0.0, 1.0, "SMOOTHSTEP")
    hi = maprange(nt, sep.outputs["Z"], 0.30, 0.65, 1.0, 0.25, "SMOOTHSTEP")
    sdot = nt.nodes.new("ShaderNodeVectorMath")
    sdot.operation = "DOT_PRODUCT"
    nt.links.new(tc.outputs["Generated"], sdot.inputs[0])
    sdot.name = "sun_dot"
    sunx = maprange(nt, sdot.outputs["Value"], 0.975, 0.995, 1.0, 0.0)
    m = math_n(nt, "MULTIPLY", math_n(nt, "MULTIPLY", mask, hor), math_n(nt, "MULTIPLY", hi, sunx))
    m = math_n(nt, "MULTIPLY", m, 0.92)
    bw = nt.nodes.new("ShaderNodeRGBToBW")
    nt.links.new(sky.outputs[0], bw.inputs[0])
    cl = math_n(nt, "MULTIPLY", bw.outputs[0], 1.55)
    shade = maprange(nt, n2, 0.4, 0.8, 0.72, 1.08)
    cl = math_n(nt, "MULTIPLY", cl, shade)
    cc = nt.nodes.new("ShaderNodeCombineColor")
    for i in range(3):
        nt.links.new(cl, cc.inputs[i])
    tint = mix_col(nt, 1.0, cc.outputs[0], (1.0, 0.97, 0.93, 1), "MULTIPLY")
    out = mix_col(nt, m, sky.outputs[0], tint)
    nt.links.new(out, nt.nodes["Background"].inputs[0])
    return sky


def ustaw_slonce(sky, kiedy, obrot):
    az, el = sun_position(kiedy, LAT, LON)
    sky.sun_elevation = math.radians(max(el, 0.5))
    sky.sun_rotation = math.radians((az + obrot) % 360)    # kompas od +y budynku (spr. kalibracja nieba)
    nd = sky.id_data.nodes.get("sun_dot")
    if nd is not None:
        r, e = sky.sun_rotation, sky.sun_elevation
        nd.inputs[1].default_value = (math.sin(r) * math.cos(e), math.cos(r) * math.cos(e), math.sin(e))
    return az, el


def kamera(v, ter: Teren, W, H):
    sc = bpy.context.scene
    cam = bpy.data.cameras.new("cam")
    cam.lens = v["lens"]
    cam.sensor_width = 36
    cam.sensor_fit = "HORIZONTAL"
    cam.clip_start = 0.05
    cam.clip_end = 5000
    o = bpy.data.objects.new("cam", cam)
    link(o)
    x, y, z = v["pos"]
    if isinstance(z, str):
        z = ter.z(x, y) + float(z.split("+")[1])
    pos = Vector((x, y, z))
    tgt = Vector(v["target"])
    o.location = pos
    if v.get("dwupunktowa"):
        d = tgt - pos
        phi = math.atan2(d.y, d.x)
        o.rotation_euler = (math.pi / 2, 0, phi - math.pi / 2)
        D = math.hypot(d.x, d.y)
        cam.shift_y = (tgt.z - pos.z) / D * cam.lens / 36 * (1 if W >= H else W / H)
    else:
        o.rotation_euler = (tgt - pos).to_track_quat("-Z", "Y").to_euler()
    sc.camera = o
    return o, pos


def swiatla_wnetrza(m, coll):
    out = []
    for r in m.pomieszczenia():
        if r.polygon is None or r.polygon.is_empty:
            continue
        c = r.polygon.representative_point()
        L = bpy.data.lights.new(f"L_{r.id}", "POINT")
        L.energy = 90.0 if r.polygon.area > 6 else 45.0
        L.color = (1.0, 0.72, 0.45)
        L.shadow_soft_size = 0.15
        o = bpy.data.objects.new(f"L_{r.id}", L)
        o.location = (c.x, c.y, 2.25)
        link(o, coll)
        out.append(o)
    return out


# --- postprodukcja -----------------------------------------------------------------------------------------------
POST = {"cel": 0.19, "bloom": 0.50, "rozmiar": 0.80, "prog": 0.9, "look": "AgX - High Contrast"}


def postprodukcja(exr: Path, png: Path, ev_bias=0.0, **kw):
    """EXR (scena liniowa) → PNG + JPG: ekspozycja automatyczna (średnia logarytmiczna luminancji → ``cel``) + korekta
    widoku, bloom (Glare/Bloom kompozytora, próg w wartościach po ekspozycji), tone mapping AgX. Zwraca EV."""
    P = dict(POST, **{k: v for k, v in kw.items() if v is not None})
    img = bpy.data.images.load(str(exr), check_existing=False)
    w, h = img.size
    px = np.empty(w * h * 4, np.float32)
    img.pixels.foreach_get(px)
    px = px.reshape(h, w, 4)
    L = 0.2126 * px[..., 0] + 0.7152 * px[..., 1] + 0.0722 * px[..., 2]
    lavg = float(np.exp(np.mean(np.log(np.maximum(L, 1e-9) + 1e-4 * np.median(L)))))
    ev = math.log2(P["cel"] / max(lavg, 1e-9)) + ev_bias
    ps = bpy.data.scenes.get("POST") or bpy.data.scenes.new("POST")
    ps.render.engine = "CYCLES"
    ps.render.resolution_x, ps.render.resolution_y, ps.render.resolution_percentage = w, h, 100
    ps.render.use_compositing = True
    try:
        ps.render.compositor_device = "CPU"
    except (TypeError, AttributeError):
        pass
    ps.view_settings.view_transform = "AgX"
    try:
        ps.view_settings.look = P["look"]
    except TypeError:
        pass
    ps.view_settings.exposure = 0.0
    ng = bpy.data.node_groups.get("POST_comp")
    if ng is None:
        ng = bpy.data.node_groups.new("POST_comp", "CompositorNodeTree")
        ng.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        n = ng.nodes
        im, ex, gl, go = (n.new(t) for t in ("CompositorNodeImage", "CompositorNodeExposure", "CompositorNodeGlare",
                                             "NodeGroupOutput"))
        im.name, ex.name, gl.name = "img", "exp", "glare"
        ng.links.new(im.outputs["Image"], ex.inputs["Image"])
        ng.links.new(ex.outputs["Image"], gl.inputs["Image"])
        ng.links.new(gl.outputs["Image"], go.inputs[0])
    ng.nodes["img"].image = img
    ng.nodes["exp"].inputs["Exposure"].default_value = ev
    gl = ng.nodes["glare"]
    gl.inputs["Type"].default_value = "Bloom"
    gl.inputs["Quality"].default_value = "High"
    gl.inputs["Threshold"].default_value = P["prog"]
    gl.inputs["Smoothness"].default_value = 0.3
    gl.inputs["Strength"].default_value = P["bloom"]
    gl.inputs["Size"].default_value = P["rozmiar"]
    ps.compositing_node_group = ng
    ps.render.image_settings.file_format = "PNG"
    ps.render.image_settings.color_depth = "8"
    ps.render.filepath = str(png)
    bpy.ops.render.render(write_still=True, scene=ps.name)
    bpy.data.images.remove(img)
    try:
        from PIL import Image
        Image.open(png).convert("RGB").save(png.with_suffix(".jpg"), quality=92)
    except Exception as ex_:  # noqa: BLE001
        print("jpg:", ex_)
    return ev


# --- główna ------------------------------------------------------------------------------------------------------
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--glb", default=str(GLB))
    ap.add_argument("--model", default=str(MODEL))
    ap.add_argument("--out", required=True)
    ap.add_argument("--widoki", default="123")
    ap.add_argument("--size", default="2400x1500")
    ap.add_argument("--samples", type=int, default=256)
    ap.add_argument("--podglad", action="store_true", help="szybki podgląd: mała rozdzielczość, mało próbek i trawy")
    ap.add_argument("--blend", action="store_true", help="zapisz też scenę .blend")
    ap.add_argument("--tylko-post", action="store_true",
                    help="bez renderu: tylko postprodukcja istniejących EXR (ekspozycja, bloom, AgX)")
    ap.add_argument("--cel", type=float, help=f"jasność docelowa (średnia log. luminancji), domyślnie {POST['cel']}")
    ap.add_argument("--bloom", type=float, help=f"siła bloomu, domyślnie {POST['bloom']}")
    ap.add_argument("--rozmiar", type=float, help=f"zasięg bloomu 0–1, domyślnie {POST['rozmiar']}")
    ap.add_argument("--look", help=f"wygląd AgX, domyślnie '{POST['look']}'")
    a = ap.parse_args(argv)
    t0 = time.time()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pkw = {"cel": a.cel, "bloom": a.bloom, "rozmiar": a.rozmiar, "look": a.look}
    suf = "_podglad" if a.podglad else ""
    if a.tylko_post:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        for key in a.widoki:
            v = WIDOKI[key]
            exr = out / (v["nazwa"] + suf + ".exr")
            if not exr.exists():
                print("brak", exr)
                continue
            ev = postprodukcja(exr, exr.with_suffix(".png"), v.get("ekspozycja", 0.0), **pkw)
            print(f"  {exr.stem}: EV {ev:+.2f}")
        return 0
    W, H = (int(q) for q in a.size.lower().split("x"))
    if a.podglad:
        W, H = W // 3, H // 3
    rng = np.random.default_rng(42)

    md = Path(a.model)
    m = load_model(str(md / "budynek.yaml"), str(md / "dzialka.yaml"), strict=False)
    bud = yaml.safe_load((md / "budynek.yaml").read_text())
    obrot = float(m.dz.obrot) if m.dz is not None else 0.0

    texdir = out / "_tekstury"
    dims_f = texdir / "wymiary.json"
    if not dims_f.exists():
        print("tekstury…")
        dims = tekstury.generuj(texdir)
        dims_f.write_text(json.dumps(dims))
    dims = {k: tuple(v) for k, v in json.loads(dims_f.read_text()).items()}

    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    lib = Lib(texdir, dims)

    # model
    objs = import_glb(Path(a.glb))
    ter_objs, bud_objs = [], []
    for o in objs:
        code = code_of(o)
        elem = o.name.split("|")[0]
        if code.startswith("TEREN"):
            ter_objs.append(o)
        else:
            bud_objs.append(o)
        o.data.materials.clear()
        o.data.materials.append(lib.get(code, elem))
        if code == "DREWNO_C24" and elem.startswith("SL"):
            for v in o.data.vertices:           # słup stoi na deskach tarasu (bez nakładania na czoło podbudowy)
                if v.co.z < -0.015:
                    v.co.z = -0.015
        if code == "STAL_KOMIN":
            o.data.shade_smooth()
        elif code.startswith("TEREN"):
            o.data.shade_smooth()
        else:
            for p in o.data.polygons:
                p.use_smooth = False
        uv_metric(o)
    ter = Teren(ter_objs)
    print(f"model: {len(bud_objs)} obiektów budynku, {len(ter_objs)} terenu ({time.time() - t0:.0f} s)")

    sciany = [o for o in bud_objs if code_of(o) == "DESKA_ELEW" and o.name.startswith("S0-0")]
    bx0, by0, bx1, by1, _, _ = bounds_xy(sciany)
    footprint = box(bx0, by0, bx1, by1)
    tar = [o for o in bud_objs if code_of(o) in ("NAW_DESKA", "NAW_PODBUDOWA", "DESKA_CZOLOWA")]
    deck = unary_union([box(*bounds_xy([o])[:4]) for o in tar]) if tar else box(0, 0, 0, 0)
    c0 = ((bx0 + bx1) / 2, (by0 + by1) / 2)

    dod = bpy.data.collections.new("DODATKI")
    sc.collection.children.link(dod)
    posts = [tuple(q["xy"]) for q in slupy_tarasu(bud)]
    for o in [o for o in bud_objs if code_of(o) == "KROKWIE_TAR"]:      # warstwa zastępcza → pojedyncze krokwie
        bud_objs.remove(o)
        bpy.data.objects.remove(o, do_unlink=True)
    z_kr = krokwie_tarasu(lib, m, dod, posts)
    y_slup = zastrzaly(lib, bud, dod, z_kr)
    rynny(lib, m, ter, dod, footprint, posts)
    meble(lib, md / "wyposazenie.yaml", dod)
    if y_slup is not None:
        taras_meble(lib, dod, y_slup)
    zajete = otoczenie_domu(lib, ter, footprint, deck, dod, rng, m)
    dal, zfar = teren_dalszy(lib, ter_objs, c0, dod)
    ter_all = Teren(ter_objs + [dal])

    # trawa
    wz = bpy.data.collections.new("WZORY")
    sc.collection.children.link(wz)
    gmat = lib.grass_blade()
    for i in range(6):
        kepa_trawy(f"kepa{i}", rng, n=14 + 3 * i % 7, coll=wz, mat=gmat)
    R1, R2 = 30.0, 44.0
    dens = 22 if a.podglad else 150
    area = math.pi * R2 ** 2
    nn = int(area * dens)
    pts = np.column_stack([rng.uniform(-R2, R2, nn), rng.uniform(-R2, R2, nn)]) + np.asarray(c0)
    r = np.hypot(pts[:, 0] - c0[0], pts[:, 1] - c0[1])
    keep = (r < R1) | ((r < R2) & (rng.random(nn) < np.clip((R2 - r) / (R2 - R1), 0, 1) ** 1.5))
    excl = unary_union([footprint, deck, zajete]).buffer(0.02)
    keep &= ~shapely.contains_xy(excl, pts[:, 0], pts[:, 1])
    pts = pts[keep]
    zs = np.array([ter.z(x, y, default=np.nan) for x, y in pts])
    ok = ~np.isnan(zs)
    P = np.column_stack([pts[ok], zs[ok] - 0.01])
    gn_scatter("TRAWA", P, wz, (0.7, 1.35), coll=dod, seed=1)
    print(f"trawa: {len(P)} kęp ({time.time() - t0:.0f} s)")

    # drzewa
    wd = bpy.data.collections.new("SOSNY")
    sc.collection.children.link(wd)
    cmat = lib.card("IGLIWIE", "igliwie.png", tint=(0.82, 0.95, 0.88, 1))
    kmat = lib.bark()
    for i in range(5):
        sosna(f"sosna{i}", rng, 16 + 3 * i % 7 + rng.random() * 3, cmat, kmat, wd)
    for i in range(3):
        sosna(f"mloda{i}", rng, 6 + 2.5 * i + rng.random() * 2, cmat, kmat, wd, korona=0.22)
    T = []
    # pierścień lasu (polany wg szumu), 65–240 m
    for _ in range(9000 if not a.podglad else 2500):
        ang = rng.random() * 2 * math.pi
        rr = 65 + 175 * math.sqrt(rng.random())
        x, y = c0[0] + rr * math.cos(ang), c0[1] + rr * math.sin(ang)
        f = 0.5 + 0.5 * math.sin(ang * 3 + 1.3) * math.cos(ang * 5 - 0.4)
        if rng.random() < 0.25 + 0.75 * f:
            T.append((x, y, ter_all.z(x, y) - 0.1))
    # pojedyncze sosny bliżej
    for x, y in ((-10.8, -1.8), (-17.0, 3.0), (-21.0, 13.0), (-12.5, 24.0), (19.0, 17.0), (27.0, 6.0), (-26.0, -8.0), (31.0, -14.0)):
        if not excl.buffer(1.5).contains(Point(x, y)):
            T.append((x, y, ter_all.z(x, y) - 0.1))
    gn_scatter("LAS", np.array(T), wd, (0.8, 1.25), coll=dod, seed=7)
    for c in (wz, wd):
        c.hide_render = True
        c.hide_viewport = True
        lc = bpy.context.view_layer.layer_collection.children.get(c.name)
        if lc:
            lc.exclude = False
    print(f"las: {len(T)} drzew ({time.time() - t0:.0f} s)")

    sky = swiat()
    sw = bpy.data.collections.new("SWIATLA")
    sc.collection.children.link(sw)
    lampy = swiatla_wnetrza(m, sw)

    # render
    sc.render.engine = "CYCLES"
    cy = sc.cycles
    cy.device = "CPU"
    cy.samples = 24 if a.podglad else a.samples
    cy.use_adaptive_sampling = True
    cy.adaptive_threshold = 0.03 if a.podglad else 0.015
    cy.use_denoising = True
    try:
        cy.denoiser = "OPENIMAGEDENOISE"
    except TypeError:
        pass
    cy.max_bounces = 12
    cy.diffuse_bounces = 4
    cy.glossy_bounces = 4
    cy.transmission_bounces = 8
    cy.transparent_max_bounces = 48
    cy.caustics_reflective = False
    cy.caustics_refractive = False
    cy.blur_glossy = 1.0
    sc.render.use_persistent_data = True
    sc.render.resolution_x, sc.render.resolution_y = W, H
    sc.render.resolution_percentage = 100
    sc.render.film_transparent = False
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.exposure = 0.0
    sc.render.use_compositing = False
    sc.render.image_settings.file_format = "OPEN_EXR"      # scena liniowa → postprodukcja() bez ponownego renderu
    sc.render.image_settings.color_depth = "16"
    sc.render.image_settings.exr_codec = "ZIP"
    if a.blend:
        bpy.ops.wm.save_as_mainfile(filepath=str(out / "scena.blend"))

    raport = {"widoki": []}
    for key in a.widoki:
        v = WIDOKI[key]
        t1 = time.time()
        az, el = ustaw_slonce(sky, v["data"], obrot)
        for L in lampy:
            L.hide_render = not v.get("swiatla_wew")
        cam, pos = kamera(v, ter, W, H)
        exr = out / (v["nazwa"] + suf + ".exr")
        sc.render.filepath = str(exr)
        bpy.ops.render.render(write_still=True)
        bpy.data.objects.remove(cam, do_unlink=True)
        f = exr.with_suffix(".png")
        ev = postprodukcja(exr, f, v.get("ekspozycja", 0.0), **pkw)
        dt = time.time() - t1
        print(f"  {f.name}: słońce az {az:.1f}° h {el:.1f}°, EV {ev:+.2f}, {dt:.0f} s")
        raport["widoki"].append({"plik": f.name, "kamera": {"pos": list(pos), "target": list(v["target"]),
                                                             "obiektyw_mm": v["lens"]},
                                 "slonce": {"data": v["data"], "azymut": round(az, 2), "wysokosc": round(el, 2)},
                                 "postprodukcja": dict(POST, **{k: q for k, q in pkw.items() if q is not None},
                                                       ekspozycja_EV=round(ev, 2)),
                                 "czas_s": round(dt, 1)})
    raport.update({"rozdzielczosc": [W, H], "probki": cy.samples, "czas_s": round(time.time() - t0, 1),
                   "silnik": f"Blender {bpy.app.version_string} / Cycles CPU"})
    (out / ("wizualizacja_podglad.json" if a.podglad else "wizualizacja.json")).write_text(
        json.dumps(raport, ensure_ascii=False, indent=1))
    print(f"gotowe: {time.time() - t0:.0f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
