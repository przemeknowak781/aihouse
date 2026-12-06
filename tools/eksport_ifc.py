#!/usr/bin/env python3
"""Eksport modelu budynku (IR lamela) do IFC4 — do dalszej pracy w programach CAD/BIM (ArchiCAD, Revit, BlenderBIM).

Każdy element modelu (ściana, połać, strop, słup, belka, fundament, stolarka…) → encja IFC odpowiedniej klasy z geometrią
IfcTriangulatedFaceSet (warstwy jako osobne bryły z materiałem i kolorem), pomieszczenia → IfcSpace, georeferencja
(IfcMapConversion) z ``dzialka.yaml`` (układ działki + przesunięcie do PL-2000, gdy podane w ``uklad.uwagi``/``--geo0``).

    PYTHONPATH=src python3 tools/eksport_ifc.py --budynek model/krzemowa_dolina/budynek.yaml \\
        --dzialka model/krzemowa_dolina/dzialka.yaml --out projekt/krzemowa_dolina/model_3D/krzemowa_dolina.ifc \\
        --geo0 5526665.31 5791308.94
"""
from __future__ import annotations

import argparse
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import ifcopenshell  # noqa: E402
import ifcopenshell.api  # noqa: E402
import ifcopenshell.guid  # noqa: E402

from lamela.dach_spadzisty import solid_between  # noqa: E402
from lamela.ir import build_ir  # noqa: E402
from lamela.model import load_model  # noqa: E402
from lamela.model3d.materials import pbr_for, hex_rgb  # noqa: E402
from shapely.geometry import Polygon  # noqa: E402

KLASA = {"wall": "IfcWall", "insulation": "IfcWall", "slab": "IfcSlab", "roof": "IfcRoof", "parapet": "IfcWall",
         "column": "IfcColumn", "beam": "IfcBeam", "footing": "IfcFooting", "stair_step": "IfcStair",
         "landing": "IfcSlab", "railing": "IfcRailing", "lamella": "IfcMember", "frame": "IfcWindow",
         "glass": "IfcWindow", "door_leaf": "IfcDoor", "canopy": "IfcSlab", "terrace": "IfcSlab",
         "furniture": "IfcFurniture"}
POMIN = {"vegetation", "context", "vehicle", "road", "fence", "pavement", "terrain"}


def prism_mesh(p):
    poly = Polygon(p.polygon, p.holes)
    if not poly.is_valid:
        poly = poly.buffer(0)
    return solid_between(poly, lambda x, y: p.z1, lambda x, y: p.z0)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--budynek", required=True)
    ap.add_argument("--dzialka")
    ap.add_argument("--out", required=True)
    ap.add_argument("--geo0", nargs=2, type=float, default=None, help="E N początku układu działki (PL-2000)")
    ap.add_argument("--epsg", default="EPSG:2176", help="układ odniesienia (domyślnie PL-2000 strefa 5)")
    a = ap.parse_args(argv)

    m = load_model(a.budynek, a.dzialka, strict=False)
    ir = build_ir(m, otoczenie=False, auta=False)
    meta = m.meta or {}

    f = ifcopenshell.api.run("project.create_file", version="IFC4")
    proj = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcProject", name=str(meta.get("nazwa", "Budynek")))
    ifcopenshell.api.run("unit.assign_unit", f, length={"is_metric": True, "raw": "METERS"})
    ctx = ifcopenshell.api.run("context.add_context", f, context_type="Model")
    body = ifcopenshell.api.run("context.add_context", f, context_type="Model", context_identifier="Body",
                                target_view="MODEL_VIEW", parent=ctx)
    site = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcSite",
                                name=str((m.dz.raw.get("dzialka") or {}).get("nr", "Działka")) if m.dz else "Działka")
    bld = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuilding", name=str(meta.get("nazwa", "Budynek")))
    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=proj, products=[site])
    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=site, products=[bld])
    storeys = {}
    for k in m.kondygnacje:
        st = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuildingStorey", name=k.nazwa)
        st.Elevation = float(k.rzedna)
        ifcopenshell.api.run("aggregate.assign_object", f, relating_object=bld, products=[st])
        storeys[k.id] = st
    st_dach = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuildingStorey", name="Dach")
    st_dach.Elevation = float(max(k.rzedna + k.wys_kondygnacji for k in m.kondygnacje))
    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=bld, products=[st_dach])
    first = storeys[m.kondygnacje[0].id]

    # georeferencja: budynek → układ działki (obrót, przesunięcie) → PL-2000 (geo0)
    if m.dz is not None:
        try:
            crs = f.createIfcProjectedCRS(Name=a.epsg, Description="PL-2000 / PL-EVRF2007-NH")
            E0, N0 = (a.geo0 or (0.0, 0.0))
            t = m.dz.przes
            ang = math.radians(m.dz.obrot + 0.0)
            f.createIfcMapConversion(SourceCRS=ctx, TargetCRS=crs, Eastings=float(E0 + t[0]),
                                     Northings=float(N0 + t[1]), OrthogonalHeight=float(m.zero_abs),
                                     XAxisAbscissa=math.cos(ang), XAxisOrdinate=math.sin(ang), Scale=1.0)
        except Exception as ex:  # noqa: BLE001
            print("georeferencja pominięta:", ex)

    # materiały i style
    mats, styles = {}, {}

    def material(code):
        if code in mats:
            return mats[code], styles[code]
        mm = m.material(code)
        mat = ifcopenshell.api.run("material.add_material", f, name=code,
                                   category=(getattr(mm, "nazwa", "") or code)[:120])
        pb = pbr_for(code, m)
        r, g, b = hex_rgb(pb.color)
        sty = ifcopenshell.api.run("style.add_style", f, name=code)
        ifcopenshell.api.run("style.add_surface_style", f, style=sty, ifc_class="IfcSurfaceStyleShading",
                             attributes={"SurfaceColour": {"Name": None, "Red": r, "Green": g, "Blue": b},
                                         "Transparency": float(1.0 - pb.alpha)})
        mats[code], styles[code] = mat, sty
        return mat, sty

    # grupowanie brył: element × materiał
    groups = defaultdict(list)
    for p in ir.prisms:
        if p.kind in POMIN or p.meta.get("group") == "otoczenie":
            continue
        groups[(p.element, p.kind, p.level, p.meta.get("group"))].append(("p", p))
    for q in ir.meshes:
        if q.kind in POMIN or q.meta.get("group") == "otoczenie":
            continue
        groups[(q.element, q.kind, q.level, q.meta.get("group"))].append(("m", q))

    n = 0
    for (elem, kind, level, group), items in groups.items():
        cls = KLASA.get(kind, "IfcBuildingElementProxy")
        if cls == "IfcRoof":
            cls = "IfcSlab"
        prod = ifcopenshell.api.run("root.create_entity", f, ifc_class=cls, name=str(elem))
        if cls == "IfcSlab" and kind == "roof":
            prod.PredefinedType = "ROOF"
        reps = []
        used = []
        by_mat = defaultdict(list)
        for typ, o in items:
            by_mat[o.material].append((typ, o))
        for code, lst in by_mat.items():
            Vs, Fs, off = [], [], 0
            for typ, o in lst:
                V, F = prism_mesh(o) if typ == "p" else (np.asarray(o.vertices), np.asarray(o.faces))
                if not len(F):
                    continue
                Vs.append(V)
                Fs.append(F + off)
                off += len(V)
            if not Vs:
                continue
            V = np.vstack(Vs)
            F = np.vstack(Fs)
            pts = f.createIfcCartesianPointList3D([tuple(map(float, v)) for v in V])
            fs = f.createIfcTriangulatedFaceSet(Coordinates=pts, Closed=False,
                                                CoordIndex=[tuple(int(i) + 1 for i in tri) for tri in F])
            mat, sty = material(code)
            ifcopenshell.api.run("style.assign_item_style", f, item=fs, style=sty)
            reps.append(fs)
            used.append(mat)
        if not reps:
            ifcopenshell.api.run("root.remove_product", f, product=prod)
            continue
        shape = f.createIfcShapeRepresentation(ContextOfItems=body, RepresentationIdentifier="Body",
                                               RepresentationType="Tessellation", Items=reps)
        ifcopenshell.api.run("geometry.assign_representation", f, product=prod, representation=shape)
        if len(used) == 1:
            ifcopenshell.api.run("material.assign_material", f, products=[prod], material=used[0])
        else:
            ml = ifcopenshell.api.run("material.add_material_set", f, name=f"{elem}", set_type="IfcMaterialList")
            for mt in used:
                ifcopenshell.api.run("material.add_list_item", f, material_list=ml, material=mt)
            ifcopenshell.api.run("material.assign_material", f, products=[prod], material=ml)
        cont = storeys.get(level) or (st_dach if group == "dach" else first)
        ifcopenshell.api.run("spatial.assign_container", f, relating_structure=cont, products=[prod])
        n += 1

    # pomieszczenia
    for r in m.pomieszczenia():
        if r.polygon is None or r.polygon.is_empty:
            continue
        k = m.kondygnacja(r.kond)
        h = float(r.wysokosc or 2.5)
        V, F = solid_between(r.polygon, lambda x, y: k.rzedna + h, lambda x, y: k.rzedna)
        sp = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcSpace", name=r.id)
        sp.LongName = r.nazwa
        pts = f.createIfcCartesianPointList3D([tuple(map(float, v)) for v in V])
        fs = f.createIfcTriangulatedFaceSet(Coordinates=pts, Closed=True,
                                            CoordIndex=[tuple(int(i) + 1 for i in tri) for tri in F])
        shape = f.createIfcShapeRepresentation(ContextOfItems=body, RepresentationIdentifier="Body",
                                               RepresentationType="Tessellation", Items=[fs])
        ifcopenshell.api.run("geometry.assign_representation", f, product=sp, representation=shape)
        ifcopenshell.api.run("aggregate.assign_object", f, relating_object=storeys[r.kond], products=[sp])
        pset = ifcopenshell.api.run("pset.add_pset", f, product=sp, name="Pset_SpaceCommon")
        ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties={"Reference": r.id, "NetPlannedArea": round(r.pow_netto, 2)})
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    f.write(str(out))
    print(f"IFC4: {out} — {n} elementów, {len(m.pomieszczenia())} pomieszczeń, {len(mats)} materiałów, "
          f"{out.stat().st_size / 1e6:.2f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
