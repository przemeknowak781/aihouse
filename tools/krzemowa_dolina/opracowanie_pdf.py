"""Kompletne opracowanie „Dom w Krzemowej Dolinie” w jednym pliku PDF — stan bieżący modelu i wyników.

Zawartość (kolejność w pliku):
  strona tytułowa, spis treści,
  I.   opis opracowania (``projekt/krzemowa_dolina/opracowanie/opis_opracowania.md``),
  II.  rysunki: wykaz, KD-PZT-01…03, KD-AR-01…09 (arkusze w oryginalnych formatach),
  III. fizyka budowli i charakterystyka energetyczna (``energia/*.md``),
  IV.  weryfikacja spójności konstrukcyjnej (``konstrukcja/*.pdf``),
  V.   korekty v0.3 i audyt przed zgłoszeniem (``audyt/``).

Pola bez danych (inwestor, pracownia, projektanci) zostają puste — znaczniki ``[DO UZUPEŁNIENIA…]`` są usuwane
z treści opisowej; arkusze rysunkowe generuje się z ``wspolne.puste_pola: true`` (``buduj_model.py``).
Numery stron w spisie treści = numery stron pliku PDF (arkusze rysunkowe bez nadruku numeru).

    PYTHONPATH=src python3 tools/krzemowa_dolina/opracowanie_pdf.py
"""
from __future__ import annotations

import argparse
import html as H
import re
import subprocess
import tempfile
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
KD = ROOT / "projekt" / "krzemowa_dolina"
OUT = KD / "opracowanie" / "Krzemowa_Dolina_opracowanie_v03.pdf"
OBIEKT = "Dom w Krzemowej Dolinie"
PODTYTUL = "Budynek mieszkalny jednorodzinny parterowy z zagospodarowaniem działki"
LOKALIZACJA = "dz. nr ewid. 412/189, obręb Mostki, gm. Lubrza"
WERSJA, DATA = "0.3", "2026-12-08"
STOPKA = f"{OBIEKT} — opracowanie koncepcyjne, wersja {WERSJA}"
URI_STR = "https://kd.invalid/str/"

ENERGIA = [
    ("00_zestawienie.md", "Zestawienie wyników"),
    ("01_przegrody_U.md", "Współczynniki U przegród"),
    ("02_grunt.md", "Przenikanie przez grunt"),
    ("03_stolarka_g.md", "Stolarka — U i g"),
    ("04_mostki.md", "Mostki cieplne"),
    ("05_wilgotnosc.md", "Wilgotność — kondensacja, f_Rsi"),
    ("06_ciaglosc_warstw.md", "Ciągłość warstw"),
    ("07_wentylacja.md", "Wentylacja"),
    ("08_obciazenie_cieplne.md", "Obciążenie cieplne"),
    ("09_charakterystyka_energetyczna.md", "Charakterystyka energetyczna (EP)"),
    ("10_analiza_alternatyw.md", "Analiza alternatywnych źródeł energii"),
]

CSS = """
body { font-family: 'Liberation Sans', 'DejaVu Sans', Arial, sans-serif; font-size: 9.4pt; line-height: 1.38;
       color: #1d1d1d; margin: 0; }
h1 { font-size: 16pt; margin: 0 0 8pt; } h2 { font-size: 12.5pt; margin: 16pt 0 6pt; border-bottom: 1px solid #999; }
h3 { font-size: 10.5pt; margin: 12pt 0 4pt; } h4 { font-size: 9.6pt; margin: 10pt 0 3pt; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0 9pt; page-break-inside: auto; }
col { width: auto !important; }
th, td { border: 1px solid #bbb; padding: 2.5pt 4pt; vertical-align: top; text-align: left; overflow-wrap: break-word; }
th { background: #eee; } tr { page-break-inside: avoid; } thead { display: table-header-group; }
blockquote { margin: 6pt 0; padding: 4pt 8pt; background: #f6f3e8; border-left: 3px solid #c9a24a; }
code { font-size: 8.6pt; overflow-wrap: anywhere; } strong { color: #000; }
img { max-width: 100%; } figure { margin: 6pt 0; text-align: center; } figcaption { font-size: 8.5pt; color: #555; }
h1, h2, h3 { page-break-after: avoid; }
"""


# ------------------------------------------------------------------------------------------------ treść
def oczysc_md(tekst: str) -> str:
    """Markdown do druku: bez znaczników [DO UZUPEŁNIENIA…] (pole zostaje puste) i bez odnośników do plików
    repozytorium (w PDF prowadziłyby donikąd — zostaje sam tekst)."""
    tekst = re.sub(r"\[DO UZUPEŁNIENIA[^\]]*\](\s*[\w./-]+(?=\s*\|))?", "", tekst)
    tekst = re.sub(r"(?<!!)\[([^\]]+)\]\((?!https?:)[^)]+\)", r"\1", tekst)
    return tekst


def md_html(md: str) -> str:
    r = subprocess.run(["pandoc", "-f", "markdown-implicit_figures+pipe_tables+lists_without_preceding_blankline", "-t", "html5"],
                       input=md, capture_output=True, text=True, check=True)
    return r.stdout


def strona_html(tresc: str, baza: Path | None = None, extra_css: str = "") -> str:
    base = f'<base href="{baza.resolve().as_uri()}/">' if baza else ""
    return (f'<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8">{base}'
            f"<style>{CSS}{extra_css}</style></head><body>{tresc}</body></html>")


class Druk:
    """Jedna instancja Chromium na cały przebieg: HTML → PDF (A4)."""

    def __init__(self, tmp: Path):
        from playwright.sync_api import sync_playwright
        self.tmp = tmp
        self._pw = sync_playwright().start()
        try:
            self.b = self._pw.chromium.launch()
        except Exception:  # noqa: BLE001 — Playwright w innej wersji niż zainstalowana przeglądarka
            self.b = self._pw.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        self.n = 0

    def pdf(self, html: str, stopka: str | None = STOPKA, marginesy=("16mm", "16mm", "20mm", "14mm")) -> Path:
        self.n += 1
        src = self.tmp / f"cz_{self.n:02d}.html"
        out = self.tmp / f"cz_{self.n:02d}.pdf"
        src.write_text(html, encoding="utf-8")
        pg = self.b.new_page()
        pg.goto(src.as_uri())
        pg.wait_for_load_state("networkidle")
        top, bottom, left, right = marginesy
        kw = dict(path=str(out), format="A4", print_background=True,
                  margin=dict(top=top, bottom=bottom, left=left, right=right))
        if stopka:
            kw.update(display_header_footer=True, header_template="<span></span>",
                      footer_template="<div style='font-size:7pt;width:100%;text-align:center;color:#666;"
                                      f"font-family:Liberation Sans,Arial'>{H.escape(stopka)}</div>")
        pg.pdf(**kw)
        pg.close()
        return out

    def zamknij(self):
        self.b.close()
        self._pw.stop()


def md_pdf(druk: Druk, plik: Path, stopka_czesci: str) -> Path:
    tekst = oczysc_md(plik.read_text(encoding="utf-8"))
    return druk.pdf(strona_html(md_html(tekst), baza=plik.parent), stopka=f"{STOPKA} · {stopka_czesci}")


def strona_tytulowa(druk: Druk) -> Path:
    img = (KD / "wizualizacja" / "wiz_01_ogrod_SW_wieczor.jpg").resolve().as_uri()
    pola = [("Obiekt", f"{OBIEKT} — {PODTYTUL.lower()}"), ("Lokalizacja", LOKALIZACJA + " (MPZP: teren MN1)"),
            ("Kategoria obiektu", "I"), ("Stadium", "KONCEPCJA"), ("Wersja", f"{WERSJA} z {DATA}"),
            ("Inwestor", ""), ("Pracownia projektowa", ""), ("Opracował", "")]
    wiersze = "".join(f"<tr><th>{H.escape(k)}</th><td>{H.escape(v)}</td></tr>" for k, v in pola)
    tresc = f"""
<div class="tyt">
  <div class="pas">OPRACOWANIE KONCEPCYJNE · MODEL 3D · RYSUNKI · OBLICZENIA</div>
  <h1>{OBIEKT}</h1>
  <p class="pod">{PODTYTUL}</p>
  <img src="{img}">
  <table class="dane">{wiersze}</table>
  <p class="uw">Opracowanie wygenerowane z modelu 3D budynku i działki. Nie zastępuje projektu budowlanego
  ani projektu technicznego.</p>
</div>"""
    css = """
.tyt { padding-top: 6mm; } .pas { font-size: 8pt; letter-spacing: 1.5pt; color: #8a6d2f; margin-bottom: 8mm; }
.tyt h1 { font-size: 30pt; margin: 0 0 2mm; letter-spacing: -0.3pt; } .pod { font-size: 13pt; color: #444; margin: 0 0 8mm; }
.tyt img { width: 100%; border-radius: 1mm; margin-bottom: 9mm; }
table.dane th { width: 48mm; background: #f3f3f3; font-weight: normal; color: #555; }
table.dane td { height: 7mm; font-size: 10.5pt; } .uw { margin-top: 8mm; font-size: 8.5pt; color: #666; }
"""
    return druk.pdf(strona_html(tresc, extra_css=css), stopka=None, marginesy=("18mm", "18mm", "22mm", "18mm"))


def strona_dzialu(druk: Druk, nr: str, tytul: str, opis: str = "", tabela: list | None = None,
                  naglowki: tuple = ()) -> Path:
    t = ""
    if tabela:
        t = ("<table><thead><tr>" + "".join(f"<th>{H.escape(h)}</th>" for h in naglowki) + "</tr></thead><tbody>"
             + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in w) + "</tr>" for w in tabela) + "</tbody></table>")
    tresc = (f'<div class="dz"><div class="nr">CZĘŚĆ {nr}</div><h1>{H.escape(tytul)}</h1>'
             f'<p class="op">{opis}</p>{t}</div>')
    css = """.dz { padding-top: 40mm; } .dz .nr { font-size: 11pt; letter-spacing: 2pt; color: #8a6d2f; }
.dz h1 { font-size: 24pt; margin: 2mm 0 6mm; } .dz .op { font-size: 10pt; color: #444; margin-bottom: 8mm; }
td:last-child, th:last-child { text-align: right; white-space: nowrap; }"""
    return druk.pdf(strona_html(tresc, extra_css=css), stopka=f"{STOPKA} · część {nr}")


def spis_tresci(druk: Druk, wpisy: list) -> Path:
    """wpisy: (poziom, tytuł, nr strony)."""
    w = []
    for poz, tyt, s in wpisy:
        w.append(f'<div class="w p{poz}"><a href="{URI_STR}{s}"><span class="t">{H.escape(tyt)}</span>'
                 f'<span class="k"></span><span class="s">{s}</span></a></div>')
    css = """
.w a { display: flex; align-items: baseline; color: #1d1d1d; text-decoration: none; }
.w .k { flex: 1; border-bottom: 1px dotted #999; margin: 0 4pt; } .w .s { min-width: 8mm; text-align: right; }
.p1 { font-weight: bold; margin-top: 7pt; font-size: 10.2pt; } .p2 { margin-left: 7mm; margin-top: 2pt; font-size: 9.2pt; }
.uw { margin-top: 10mm; font-size: 8.3pt; color: #666; }"""
    tresc = ("<h1>Spis treści</h1>" + "".join(w)
             + '<p class="uw">Numery stron odpowiadają stronom pliku PDF. Arkusze rysunkowe są w formatach '
               "oryginalnych (do wydruku w skali) i identyfikuje je numer rysunku w tabliczce.</p>")
    return druk.pdf(strona_html(tresc, extra_css=css), stopka=STOPKA)


# ------------------------------------------------------------------------------------------------ rysunki
def arkusze() -> list[tuple[str, str, Path]]:
    """(nr, tytuł, plik) — PZT, potem AR; tytuł i skala z tabliczki (nazwa pliku jako zapas)."""
    out = []
    for kat, pref in (("rysunki_pzt", "KD-PZT"), ("rysunki", "KD-AR")):
        for f in sorted((KD / kat).glob(f"{pref}-[0-9][0-9]_*.pdf")):
            nr = f.name.split("_")[0]
            out.append((nr, f.stem[len(nr) + 1:].replace("_", " "), f))
    return out


def opis_arkusza(f: Path) -> tuple[str, str, str]:
    """(tytuł, skala, format) z raportu widoków."""
    import json
    rap = json.loads((f.parent / "raport_widokow.json").read_text(encoding="utf-8"))
    nr = f.name.split("_")[0]
    for a in rap.get("arkusze", []):
        if a.get("nr") == nr:
            wym = a.get("wymiary_mm") or [0, 0]
            return a.get("tytul", ""), a.get("skala", ""), f"{wym[0]:.0f}×{wym[1]:.0f}"
    return "", "", ""


# ------------------------------------------------------------------------------------------------ składanie
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as td:
        druk = Druk(Path(td))
        # części: (poziom zakładki, tytuł, pdf, numerować strony?)
        cz: list[tuple[int, str, Path, bool]] = []
        cz.append((1, "Strona tytułowa", strona_tytulowa(druk), False))
        cz.append((1, "Spis treści", None, True))                          # miejsce na spis (drugi przebieg)
        cz.append((1, "I. Opis opracowania", md_pdf(druk, KD / "opracowanie" / "opis_opracowania.md", "część I"), True))

        ark = arkusze()
        cz.append((1, "II. Rysunki", None, True))                          # strona działu z wykazem (drugi przebieg)
        for nr, _t, f in ark:
            tyt, _s, _f = opis_arkusza(f)
            cz.append((2, f"{nr} {tyt}", f, False))

        cz.append((1, "III. Fizyka budowli i charakterystyka energetyczna",
                   strona_dzialu(druk, "III", "Fizyka budowli i charakterystyka energetyczna",
                                 "Współczynniki przenikania ciepła, mostki, wilgotność, wentylacja, obciążenie "
                                 "cieplne i charakterystyka energetyczna — obliczenia z modelu v0.3."), True))
        for plik, tyt in ENERGIA:
            cz.append((2, f"III.{ENERGIA.index((plik, tyt)) + 1}. {tyt}",
                       md_pdf(druk, KD / "energia" / plik, f"część III · {tyt}"), True))

        cz.append((1, "IV. Weryfikacja spójności konstrukcyjnej",
                   KD / "konstrukcja" / "weryfikacja_spojnosci_konstrukcyjnej.pdf", True))

        cz.append((1, "V. Audyt przed zgłoszeniem i korekty",
                   strona_dzialu(druk, "V", "Audyt przed zgłoszeniem i korekty",
                                 "V.1 — korekty wprowadzone w wersji 0.3 (stan aktualny). V.2 i V.3 — audyt "
                                 "wykonany dla wersji 0.2; ustalenia usunięte w v0.3 wymienia V.1."), True))
        cz.append((2, "V.1. Korekty v0.3 po audycie", md_pdf(druk, KD / "audyt" / "korekty_v03.md", "część V.1"), True))
        cz.append((2, "V.2. Audyt — raport zbiorczy (stan v0.2)", KD / "audyt" / "audyt_zgloszenie.pdf", True))
        cz.append((2, "V.3. Audyt — części A–D (stan v0.2)", KD / "audyt" / "audyt_czesci_A-D.pdf", True))

        # strona działu II z wykazem rysunków i spis treści: liczba stron ustalona → numery stron
        def strona_II(numery):
            wiersze = []
            for (nr, _t, f), s in zip(ark, numery):
                tyt, sk, fmt = opis_arkusza(f)
                wiersze.append([nr, H.escape(tyt), H.escape(sk), fmt, str(s)])
            return strona_dzialu(druk, "II", "Rysunki", "Projekt zagospodarowania działki (KD-PZT) i rysunki "
                                 "architektury (KD-AR) — arkusze w formatach oryginalnych, rewizje wg tabliczek.",
                                 wiersze, ("Nr rysunku", "Tytuł", "Skala", "Format [mm]", "Str."))

        def strony(p: Path | None) -> int:
            return 1 if p is None else len(pymupdf.open(p))

        idx_spis = 1
        idx_II = next(i for i, c in enumerate(cz) if c[1] == "II. Rysunki")
        cz[idx_II] = (1, "II. Rysunki", strona_II([0] * len(ark)), True)
        for _ in range(3):                                      # ustalenie numeracji (spis i wykaz mogą się wydłużyć)
            starty, s = [], 1
            for c in cz:
                starty.append(s)
                s += strony(c[2])
            wpisy = [(c[0], c[1], st) for c, st in zip(cz, starty) if c[1] != "Spis treści"]
            nowy_spis = spis_tresci(druk, wpisy)
            nr_ark = [st for c, st in zip(cz, starty) if c[0] == 2 and Path(str(c[2])).parent.name.startswith("rysunki")]
            nowy_II = strona_II(nr_ark)
            stabilne = (cz[idx_spis][2] is not None and strony(nowy_spis) == strony(cz[idx_spis][2])
                        and strony(nowy_II) == strony(cz[idx_II][2]))
            cz[idx_spis] = (1, "Spis treści", nowy_spis, True)
            cz[idx_II] = (1, "II. Rysunki", nowy_II, True)
            if stabilne:
                break

        # scalenie, zakładki, numeracja, odnośniki spisu
        doc = pymupdf.open()
        toc, numerowac = [], []
        for poz, tyt, p, num in cz:
            src = pymupdf.open(p)
            toc.append([poz, tyt, len(doc) + 1])
            doc.insert_pdf(src)
            numerowac += [num] * len(src)
        n = len(doc)
        for i, pg in enumerate(doc):
            if numerowac[i]:
                r = pg.rect
                txt = f"str. {i + 1} / {n}"
                w = pymupdf.get_text_length(txt, fontname="helv", fontsize=7)
                pg.insert_text((r.x1 - 34 - w, r.y1 - 19), txt, fontname="helv", fontsize=7, color=(0.4, 0.4, 0.4))
            for ln in pg.get_links():
                uri = ln.get("uri") or ""
                if uri.startswith(URI_STR):
                    cel = int(uri[len(URI_STR):]) - 1
                    pg.delete_link(ln)
                    pg.insert_link({"kind": pymupdf.LINK_GOTO, "from": ln["from"], "page": cel,
                                    "to": pymupdf.Point(0, 0)})
        doc.set_toc(toc)
        doc.set_metadata({"title": f"{OBIEKT} — opracowanie koncepcyjne v{WERSJA}", "subject": PODTYTUL,
                          "keywords": "koncepcja, PZT, architektura, energia, konstrukcja, audyt",
                          "creator": "lamela — tools/krzemowa_dolina/opracowanie_pdf.py", "author": ""})
        doc.save(str(out), garbage=4, deflate=True)
        druk.zamknij()
    print(f"zapisano {out.relative_to(ROOT)}: {n} stron, {out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
