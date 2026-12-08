"""Widok „obraz” — wizualizacja lub inny obraz rastrowy na arkuszu (z tabliczką i opisem jak rysunki).

Arkusz (``arkusze.yaml``)::

  - nr: PB-AR-09
    tytul: WIZUALIZACJE
    widoki:
      - {typ: obraz, plik: projekt/x/wizualizacja/wiz_01.jpg, szer: 250, tytul_widoku: "WIDOK OD OGRODU",
         opis: "wrzesień, ok. 16:45"}

Pola widoku: ``plik`` (ścieżka względna wobec katalogu roboczego, pliku modelu lub jego katalogów nadrzędnych),
``szer`` — szerokość obrazu na arkuszu [mm] (wysokość z proporcji pliku), ``tytul_widoku``, ``opis`` (podtytuł pod
tytułem). Obraz nie ma podziałki (tytuł bez skali, w tabliczce „—”). PDF: plik osadzony bez ponownej kompresji,
DXF: encja IMAGE z odnośnikiem do pliku.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from ..draft.core import Viewport
from .common import ViewContext
from .sheets import register_view


@dataclass
class ObrazResult:
    plik: str = ""
    px: tuple = (0, 0)
    bez_skali: bool = True
    notes: list = field(default_factory=list)
    units_note: str | None = None


def znajdz_plik(ctx: ViewContext, plik: str) -> Path:
    p = Path(plik)
    cands = [p]
    if not p.is_absolute() and ctx.src:
        src = Path(ctx.src).resolve()
        cands += [d / p for d in src.parents]
    for c in cands:
        if c.exists():
            return c
    raise FileNotFoundError(f"obraz '{plik}' — brak pliku (szukano względem katalogu roboczego i modelu)")


def view_obraz(ctx: ViewContext, spec: dict, scale: float, opts: dict):
    from PIL import Image
    path = znajdz_plik(ctx, str(spec["plik"]))
    with Image.open(path) as im:
        W, H = im.size
    w_mm = float(spec.get("szer", 180.0))
    h_mm = w_mm * H / W
    title = spec.get("tytul_widoku") or spec.get("tytul") or path.stem
    vp = Viewport(scale, title, subtitle=spec.get("opis") or None)
    k = vp.k
    vp.image(path, 0.0, 0.0, w_mm * k, h_mm * k, layer="A-OBRAZY")
    vp.rect(0.0, 0.0, w_mm * k, h_mm * k, layer="A-OBRAZY", pen="cienka")
    res = ObrazResult(plik=str(path), px=(W, H),
                      units_note="Wizualizacje poglądowe" + ("" if _wydanie() else " wygenerowane z modelu 3D")
                                 + " — nie są rysunkiem wykonawczym; obowiązują wymiary i opisy rysunków.")
    return vp, res, title


register_view("obraz", view_obraz, rodzaj="wizualizacja", qa="WIZUALIZACJA")


def _wydanie() -> bool:
    from ..draft import core
    return core.WYDANIE
