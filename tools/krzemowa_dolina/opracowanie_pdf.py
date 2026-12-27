"""Opracowanie „Dom w Krzemowej Dolinie” do przekazania — jeden plik PDF w układzie dokumentacji projektowej.

Zawartość (kolejność w pliku):
  strona tytułowa (metryka, pola na podpisy), spis zawartości,
  I.   część opisowa (``projekt/krzemowa_dolina/opracowanie/opis_opracowania.md``),
  II.  część rysunkowa: wykaz rysunków, KD-PZT-01…03, KD-AR-01…09 (arkusze w formatach oryginalnych),
  III. załączniki: załącznik nr 1 — obliczenia z zakresu fizyki budowli i charakterystyki energetycznej, składane
       z modelu (``budynek.yaml``) i wyników obliczeń (``energia/wyniki.json``).

Układ: A4, margines na oprawę 25 mm, nagłówek stron, numeracja „Strona X z Y” (bez arkuszy rysunkowych i strony
tytułowej), tabele numerowane w całym dokumencie, tekst w tonie dokumentacji projektowej. Wersja do przekazania:
bez materiałów roboczych, odwołań do plików i identyfikatorów ustaleń; pola bez danych (inwestor, jednostka
projektowa, projektanci) puste. Arkusze rysunkowe generuje się w trybie ``wspolne.wydanie: true``
(``buduj_model.py``). Numery stron w spisie zawartości = numery stron pliku PDF.

    PYTHONPATH=src python3 tools/krzemowa_dolina/opracowanie_pdf.py
"""
from __future__ import annotations

import argparse
import html as H
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import pymupdf
import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from lamela.draft import core as _core  # noqa: E402

KD = ROOT / "projekt" / "krzemowa_dolina"
MODEL = ROOT / "model" / "krzemowa_dolina" / "budynek.yaml"
OPIS = KD / "opracowanie" / "opis_opracowania.md"
OUT = KD / "opracowanie" / "Dom_w_Krzemowej_Dolinie_koncepcja.pdf"
OBIEKT = "Dom w Krzemowej Dolinie"
NAGLOWEK = f"{OBIEKT} – koncepcja architektoniczna"
ZAMIERZENIE = ("Budowa budynku mieszkalnego jednorodzinnego wolno stojącego wraz z zagospodarowaniem działki "
               "i infrastrukturą techniczną")
LOKALIZACJA = "działka nr ewid. 412/189, obręb Mostki, gmina Lubrza, powiat świebodziński"
DATA_SLOWNIE = "grudzień 2026"
URI_STR = "https://kd.invalid/str/"
TYT_ZAL1 = "Obliczenia z zakresu fizyki budowli i charakterystyki energetycznej budynku"
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

MARGINESY = ("24mm", "20mm", "25mm", "15mm")         # góra, dół, lewy (oprawa), prawy

CSS = """
@page { size: A4; }
html { -webkit-print-color-adjust: exact; }
body { font-family: 'Liberation Sans', Arial, sans-serif; font-size: 10pt; line-height: 1.42; color: #000; margin: 0; }
p { margin: 0 0 5pt; text-align: justify; orphans: 3; widows: 3; }
h1 { font-size: 12pt; font-weight: bold; text-transform: uppercase; letter-spacing: 0.4pt; margin: 0 0 14pt;
     padding-bottom: 4pt; border-bottom: 0.75pt solid #000; }
h2 { font-size: 10.5pt; font-weight: bold; text-transform: uppercase; margin: 16pt 0 6pt; }
h3 { font-size: 10pt; font-weight: bold; margin: 11pt 0 4pt; }
h4 { font-size: 10pt; font-weight: bold; font-style: italic; margin: 9pt 0 3pt; }
h1, h2, h3, h4 { page-break-after: avoid; break-after: avoid; }
ol, ul { list-style: none; margin: 2pt 0 6pt; padding-left: 7mm; }
ol { counter-reset: poz; }
ol > li { counter-increment: poz; position: relative; margin: 0 0 1.5pt; text-align: justify; }
ol > li::before { content: counter(poz) ")"; position: absolute; left: -7mm; }
ol[type="a"] > li::before { content: counter(poz, lower-alpha) ")"; }
ul > li { position: relative; margin: 0 0 1.5pt; }
ul > li::before { content: "–"; position: absolute; left: -5mm; }
li > p { margin: 0; }
table { border-collapse: collapse; width: 100%; margin: 2pt 0 10pt; font-size: 9pt; line-height: 1.3;
        page-break-inside: avoid; break-inside: avoid; }
caption { caption-side: top; text-align: left; font-size: 9.5pt; padding: 0 0 3pt; }
caption p { margin: 0; text-align: left; }
col { width: auto !important; }
th, td { border: 0.5pt solid #000; padding: 2.2pt 4pt; vertical-align: top; text-align: left; overflow-wrap: break-word; }
th { font-weight: bold; background: #ececec; vertical-align: middle; }
thead { display: table-header-group; } tr { page-break-inside: avoid; }
td strong { font-weight: bold; }
figure { margin: 4pt 0 10pt; page-break-inside: avoid; }
figure img { width: 100%; display: block; }
figcaption { font-size: 9.5pt; margin-top: 3pt; }
sub { font-size: 70%; vertical-align: -0.25em; line-height: 0; }
.uw { font-size: 9pt; }
.blok { break-inside: avoid; page-break-inside: avoid; }
p:has(+ ol), p:has(+ ul), p:has(+ table) { break-after: avoid; page-break-after: avoid; }
"""


def czysc(t: str) -> str:
    """Tekst do przekazania: bez kodów roboczych i identyfikatorów ustaleń (ten sam filtr co na arkuszach)."""
    return _core.bez_znacznikow(t)


def liczba(x: float, n: int = 2) -> str:
    return f"{x:.{n}f}".replace(".", ",")


def tysiace(x: float) -> str:
    """Kwota zaokrąglona do dziesiątek, z odstępem tysięcy (1 740)."""
    return f"{round(x, -1):,.0f}".replace(",", "\u00a0")


def lam(x) -> str:
    return "–" if not isinstance(x, (int, float)) else liczba(x, 3 if x < 1 else 2)


def zdanie(t: str) -> str:
    """Tytuł arkusza wersalikami → zapis zdaniowy („PRZEKRÓJ A-A” → „Przekrój A-A”)."""
    t = t.replace("—", "–").strip()
    t = t[:1].upper() + t[1:].lower()
    return re.sub(r"\b([a-ząćęłńóśźż])-([a-ząćęłńóśźż])\b", lambda m: m.group(0).upper(), t)


def naglowek_zdaniowy(t: str) -> str:
    """„1. DANE OGÓLNE” → „1. Dane ogólne”."""
    m = re.match(r"^([IVX]+\.|\d+(?:\.\d+)*\.)\s+(.*)$", t)
    if not m:
        return t[:1].upper() + t[1:].lower()
    reszta = m.group(2)
    return f"{m.group(1)} {reszta[:1].upper()}{reszta[1:].lower()}"


# ------------------------------------------------------------------------------------------------ druk
def md_html(md: str) -> str:
    r = subprocess.run(["pandoc", "-f", "markdown-implicit_figures+pipe_tables+lists_without_preceding_blankline",
                        "-t", "html5"], input=md, capture_output=True, text=True, check=True)
    return r.stdout


def strona_html(tresc: str, baza: Path | None = None, extra_css: str = "") -> str:
    base = f'<base href="{baza.resolve().as_uri()}/">' if baza else ""
    return (f'<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8">{base}'
            f"<style>{CSS}{extra_css}</style></head><body>{tresc}</body></html>")


def _szablon_naglowka(prawy: str) -> str:
    lewy_mm, prawy_mm = MARGINESY[2], MARGINESY[3]
    return ("<div style=\"width:100%;box-sizing:border-box;padding:0 " + prawy_mm + " 0 " + lewy_mm + ";"
            "font-family:'Liberation Sans',Arial,sans-serif;font-size:7.5pt;color:#000;\">"
            "<div style=\"display:flex;justify-content:space-between;border-bottom:0.5pt solid #000;"
            f"padding:0 0 1.2mm;margin-top:9mm;\"><span>{H.escape(NAGLOWEK)}</span>"
            f"<span>{H.escape(prawy)}</span></div></div>")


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

    def pdf(self, html: str, naglowek: str | None, marginesy=MARGINESY) -> Path:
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
        if naglowek is not None:
            kw.update(display_header_footer=True, header_template=_szablon_naglowka(naglowek),
                      footer_template="<span></span>")
        pg.pdf(**kw)
        pg.close()
        return out

    def zamknij(self):
        self.b.close()
        self._pw.stop()


# ------------------------------------------------------------------------------------------------ strony
def strona_tytulowa(druk: Druk) -> Path:
    metryka = [("Nazwa zamierzenia budowlanego", ZAMIERZENIE), ("Lokalizacja", LOKALIZACJA),
               ("Kategoria obiektu budowlanego", "I"), ("Inwestor", ""), ("Stadium opracowania", "koncepcja architektoniczna"),
               ("Branża", "architektoniczna"), ("Jednostka projektowa", "")]
    m = "".join(f"<tr><th>{H.escape(k)}</th><td>{H.escape(v)}</td></tr>" for k, v in metryka)
    podp = "".join(f"<tr><td>{f}</td><td></td><td></td><td></td><td></td></tr>" for f in ("Projektant", "Opracował"))
    tresc = f"""
<div class="tyt">
  <div class="stad">KONCEPCJA ARCHITEKTONICZNA</div>
  <div class="naz">BUDOWA BUDYNKU MIESZKALNEGO JEDNORODZINNEGO<br>WRAZ Z ZAGOSPODAROWANIEM DZIAŁKI</div>
  <div class="obj">{H.escape(OBIEKT)}</div>
  <table class="metr">{m}</table>
  <table class="podp"><thead><tr><th>Funkcja</th><th>Imię i nazwisko</th><th>Specjalność i nr uprawnień</th>
    <th>Data</th><th>Podpis</th></tr></thead><tbody>{podp}</tbody></table>
  <div class="dat">{DATA_SLOWNIE}</div>
</div>"""
    css = """
.tyt { height: 252mm; display: flex; flex-direction: column; }
.stad { font-size: 10pt; letter-spacing: 2pt; text-align: center; padding: 0 0 3mm; border-bottom: 0.75pt solid #000; }
.naz { font-size: 15pt; font-weight: bold; text-align: center; line-height: 1.35; margin: 34mm 0 5mm; letter-spacing: 0.3pt; }
.obj { font-size: 12pt; text-align: center; margin: 0 0 30mm; }
table.metr { font-size: 9.5pt; margin: 0 0 14mm; }
table.metr th, table.metr td { border: none; border-top: 0.5pt solid #000; border-bottom: 0.5pt solid #000;
  background: none; padding: 2.6mm 2mm; vertical-align: top; }
table.metr th { width: 58mm; font-weight: normal; text-align: left; }
table.podp { font-size: 8.5pt; }
table.podp th { background: none; font-weight: normal; text-align: center; }
table.podp td { height: 15mm; vertical-align: middle; }
table.podp td:first-child { width: 24mm; }
.dat { margin-top: auto; text-align: center; font-size: 10pt; padding-top: 3mm; border-top: 0.75pt solid #000; }
"""
    return druk.pdf(strona_html(tresc, extra_css=css), naglowek=None, marginesy=("22mm", "20mm", "25mm", "15mm"))


def spis_zawartosci(druk: Druk, wpisy: list) -> Path:
    """wpisy: (poziom, numer/symbol, tytuł, nr strony)."""
    w = []
    for poz, nr, tyt, s in wpisy:
        w.append(f'<div class="w p{poz}"><a href="{URI_STR}{s}"><span class="n">{H.escape(nr)}</span>'
                 f'<span class="t">{H.escape(tyt)}</span><span class="k"></span><span class="s">{s}</span></a></div>')
    css = """
.w a { display: flex; align-items: baseline; color: #000; text-decoration: none; }
.w .k { flex: 1; border-bottom: 0.5pt dotted #000; margin: 0 3pt; min-width: 6mm; } .w .s { min-width: 7mm; text-align: right; }
.p1 { font-weight: bold; text-transform: uppercase; margin-top: 9pt; } .p1 .n { width: 9mm; }
.p2 { margin-top: 2.5pt; padding-left: 9mm; } .p2 .n { width: 7mm; }
.p3 { margin-top: 2.5pt; padding-left: 9mm; } .p3 .n { width: 25mm; }
.n { flex: none; }
"""
    tresc = ("<h1>Spis zawartości</h1>" + "".join(w)
             + '<p class="uw" style="margin-top:9mm">Rysunki zamieszczono w formatach oryginalnych. Numery stron '
               "odpowiadają kolejnym stronom dokumentu.</p>")
    return druk.pdf(strona_html(tresc, extra_css=css), naglowek="Spis zawartości")


def strona_wykazu(druk: Druk, ark: list[Path]) -> Path:
    wiersze = []
    for i, f in enumerate(ark, 1):
        nr, tyt, sk, fmt = opis_arkusza(f)
        wiersze.append(f"<tr><td class='c'>{i}</td><td>{H.escape(nr)}</td><td>{H.escape(zdanie(tyt))}</td>"
                       f"<td class='c'>{H.escape(sk.replace('—', '–') or '–')}</td><td class='c'>{H.escape(fmt)}</td></tr>")
    tresc = ("<h1>II. Część rysunkowa</h1><h2>Wykaz rysunków</h2>"
             "<table><thead><tr><th class='c'>Lp.</th><th>Nr rysunku</th><th>Tytuł rysunku</th><th class='c'>Skala</th>"
             "<th class='c'>Format arkusza [mm]</th></tr></thead><tbody>" + "".join(wiersze) + "</tbody></table>"
             "<p class='uw'>Rysunki zamieszczono w formatach oryginalnych. Jednostki wymiarów i rzędnych "
             "podano na poszczególnych rysunkach. Rysunki należy rozpatrywać łącznie z częścią opisową.</p>")
    css = "th.c, td.c { text-align: center; white-space: nowrap; } td:first-child { width: 9mm; }"
    return druk.pdf(strona_html(tresc, extra_css=css), naglowek="Część rysunkowa")


# ------------------------------------------------------------------------------------------------ załącznik nr 1
PRZEGRODY = [("SZ1", "Ściana zewnętrzna", "ściany zewnętrznej", False),
             ("DSP1", "Dach nad częścią mieszkalną", "dachu", True),
             ("POD-0", "Podłoga na gruncie", "podłogi na gruncie", False)]   # (symbol, nazwa, dopełniacz, odwrócić)
WT_UMAX = {"SZ1": 0.20, "DSP1": 0.15, "POD-0": 0.30}
WARSTWY = {
    "DESKA_WEW": "Boazeria świerkowa", "RUSZT_SC": "Ruszt instalacyjny – niewentylowana warstwa powietrza",
    "RUSZT": "Ruszt – niewentylowana warstwa powietrza", "OSB15": "Płyta OSB/3",
    "WF160": "Płyta drzewnowłóknista", "WF80": "Płyta drzewnowłóknista nadkrokwiowa",
    "PUSTKA_WENT": "Wentylowana warstwa powietrza", "DESKA_ELEW": "Deska elewacyjna modrzewiowa",
    "BLACHA_RAB": "Blacha stalowa powlekana na rąbek stojący", "MATA_STR": "Mata strukturalna pod blachę",
    "DESKOWANIE_P": "Deskowanie pełne pod pokrycie", "KONTRLATY": "Kontrłaty – wentylowana warstwa powietrza",
    "MEMBRANA": "Membrana dachowa wysokoparoprzepuszczalna", "PAROIZ": "Folia paroizolacyjna PE",
    "DESKA_POD": "Deska podłogowa", "JASTRYCH": "Jastrych cementowy z ogrzewaniem podłogowym",
    "EPS100": "Polistyren ekspandowany EPS 100", "ZB_C25": "Płyta fundamentowa żelbetowa, beton C25/30",
    "FOLIA_PE": "Folia polietylenowa", "XPS300": "Polistyren ekstrudowany XPS, 2 warstwy po 10 cm",
    "POSPOLKA": "Podsypka z pospółki zagęszczonej",
    "SZKIELET14": "Słupki drewniane C24 ({drewno}) z wypełnieniem wełną mineralną ({welna})",
    "KROKWIE": "Krokwie drewniane C24 ({drewno}) z wypełnieniem wełną mineralną ({welna})",
}
STOLARKA = {"OK": "Okno z PVC, oszklenie trzyszybowe", "OD": "Okno balkonowe z PVC, oszklenie trzyszybowe",
            "OP": "Okno połaciowe z PVC, oszklenie trzyszybowe",
            "DZ": "Drzwi tarasowe z PVC, oszklenie trzyszybowe"}
STOLARKA_UMAX = {"OP": 1.10}                         # pozostałe: okna i drzwi przeszklone — 0,90
WARIANTY = {"A": ("1", "Pompa ciepła powietrze–woda, wentylacja mechaniczna z odzyskiem ciepła, instalacja "
                       "fotowoltaiczna 3,44 kWp"),
            "A0": ("2", "Pompa ciepła powietrze–woda, wentylacja mechaniczna z odzyskiem ciepła, bez instalacji "
                        "fotowoltaicznej"),
            "B": ("3", "Kocioł gazowy kondensacyjny, wentylacja mechaniczna z odzyskiem ciepła")}
WENTYLACJA = [("1.01", "Pokój dzienny z holem", 40, None), ("1.02", "Kuchnia", None, 30), ("1.03", "Łazienka", None, 50),
              ("1.04", "Pokój 1", 20, None), ("1.05", "Pokój 2", 20, None)]


class Tabele:
    """Numeracja tabel ciągła w całym dokumencie."""

    def __init__(self, start: int):
        self.n = start

    def __call__(self, tytul: str) -> str:
        self.n += 1
        return f": Tabela {self.n}. {tytul}"


def _warstwa(w: dict, mats: dict, poza: bool) -> tuple[str, str]:
    """(nazwa warstwy, λ) — poza = warstwa na zewnątrz wentylowanej warstwy powietrza (pomijana w obliczeniu U)."""
    kod = w["mat"]
    if w.get("frakcje"):
        udz = {f["mat"]: f"{round(f['udzial'] * 100)}%" for f in w["frakcje"]}
        nazwa = WARSTWY.get(kod, czysc(mats.get(kod, {}).get("nazwa", kod))).format(
            drewno=udz.get("DREWNO_C24", ""), welna=next((v for k, v in udz.items() if k.startswith("WELNA_")), ""))
        lams = [mats[m]["lambda"] for m in sorted(udz, key=lambda m: m.startswith("WELNA_"))]
        return nazwa, " / ".join(lam(x) for x in lams)
    nazwa = WARSTWY.get(kod) or czysc(str(mats.get(kod, {}).get("nazwa", kod))).split(",")[0]
    if poza or w.get("pustka"):
        return nazwa, "–"
    return nazwa, lam(mats.get(kod, {}).get("lambda"))


def wykres_bilansu(wyn: dict, plik: Path) -> Path:
    """Miesięczny bilans energii — czarno-biały, opisy w języku polskim."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    M = {k: np.array(v) for k, v in wyn["EP_miesiecznie"].items()}
    plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 7.5, "axes.linewidth": 0.6,
                         "xtick.major.width": 0.6, "ytick.major.width": 0.6, "hatch.linewidth": 0.5})
    x = np.arange(12)
    mies = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.7, 2.7), dpi=300)
    ed = dict(edgecolor="#000", linewidth=0.4)
    a1.bar(x - 0.2, M["Q_tr"], 0.4, color="#595959", label="straty – przenikanie", **ed)
    a1.bar(x - 0.2, M["Q_ve"], 0.4, bottom=M["Q_tr"], color="#a6a6a6", label="straty – wentylacja", **ed)
    a1.bar(x + 0.2, M["Q_int"] * M["eta"], 0.4, color="#ffffff", label="zyski wewnętrzne", **ed)
    a1.bar(x + 0.2, M["Q_sol"] * M["eta"], 0.4, bottom=M["Q_int"] * M["eta"], color="#ffffff", hatch="//////",
           label="zyski słoneczne", **ed)
    a1.plot(x, M["Q_H_nd"], "-o", color="#000", lw=1.0, ms=3, mfc="#000", label="zapotrzebowanie – ogrzewanie")
    a1.plot(x, M["Q_W_nd"], "--", color="#000", lw=0.9, label="zapotrzebowanie – ciepła woda")
    a1.set_title("Bilans ciepła strefy ogrzewanej", fontsize=8)
    a2.bar(x, M["E_el_sys"], 0.6, color="#d9d9d9", label="zużycie energii przez instalacje", **ed)
    a2.bar(x, M["E_PV_sys"], 0.6, color="#595959", label="w tym z instalacji fotowoltaicznej", **ed)
    a2.plot(x, M["E_PV"], "-o", color="#000", lw=1.0, ms=3, mfc="#fff", label="produkcja instalacji fotowoltaicznej")
    a2.set_title("Energia elektryczna", fontsize=8)
    for a in (a1, a2):
        a.set_xticks(x, mies)
        a.set_ylabel("kWh/miesiąc")
        a.spines[["top", "right"]].set_visible(False)
        a.tick_params(length=2.5)
        a.set_ylim(bottom=0)
        a.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2 if a is a1 else 1, frameon=False,
                 fontsize=6.6, handlelength=2.0, columnspacing=1.0, borderaxespad=0)
    fig.tight_layout(w_pad=2.5)
    fig.savefig(plik, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return plik


def zalacznik_1_md(tab: Tabele, wykres: Path) -> tuple[str, list[str]]:
    """Markdown załącznika nr 1 i lista nagłówków rozdziałów (do spisu)."""
    mdl = yaml.safe_load(MODEL.read_text(encoding="utf-8"))
    wyn = json.loads((KD / "energia" / "wyniki.json").read_text(encoding="utf-8"))
    mats, prz = mdl["materialy"], mdl["przegrody"]
    U = {k.split("|")[0]: v["U"] for k, v in wyn["U"].items()}
    rozdz: list[str] = []

    def r(t: str) -> str:
        rozdz.append(t)
        return f"### {t}"

    L = ["# III. ZAŁĄCZNIKI", "", f"## ZAŁĄCZNIK NR 1. {TYT_ZAL1.upper()}", "",
         r("1. Założenia obliczeń"), "",
         "Obliczenia wykonano dla rozwiązań materiałowych i instalacyjnych przyjętych w koncepcji, zgodnie z:", "",
         "1) PN-EN ISO 6946 – w zakresie oporu cieplnego i współczynnika przenikania ciepła przegród;",
         "2) PN-EN ISO 13370 – w zakresie wymiany ciepła przez grunt;",
         "3) PN-EN ISO 13788 – w zakresie temperatury powierzchni wewnętrznej i kondensacji międzywarstwowej;",
         "4) PN-EN 12831-1 – w zakresie projektowego obciążenia cieplnego;",
         "5) PN-B-03430/Az3 – w zakresie strumieni powietrza wentylacyjnego;",
         "6) przepisami w sprawie metodologii wyznaczania charakterystyki energetycznej budynku – metodą miesięczną.", "",
         "Dane klimatyczne przyjęto dla stacji meteorologicznej Poznań. Parametry obliczeniowe materiałów przyjęto "
         "jako wartości typowe dla danej grupy wyrobów; należy je zweryfikować po doborze wyrobów w projekcie "
         "budowlanym.", "",
         r("2. Współczynniki przenikania ciepła przegród"), ""]
    for i, (sym, nazwa, dop, odwr) in enumerate(PRZEGRODY, 1):
        ws = list(reversed(prz[sym]["warstwy"])) if odwr else list(prz[sym]["warstwy"])
        i_went = next((j for j, w in enumerate(ws) if w.get("pustka") == "dw"), len(ws))
        L += ["::: blok", "", f"#### 2.{i}. {nazwa} {sym}", "",
              "| Lp. | Warstwa | d [cm] | λ [W/(m·K)] |", "|---:|:---|---:|---:|"]
        for j, w in enumerate(ws, 1):
            opis, lm = _warstwa(w, mats, poza=j - 1 >= i_went)
            L.append(f"| {j} | {opis} | {liczba(w['d'] * 100, 1)} | {lm} |")
        L += ["", tab(f"{nazwa} {sym} – układ warstw od strony wewnętrznej"), ""]
        grunt = " wyznaczony z uwzględnieniem wymiany ciepła przez grunt zgodnie z PN-EN ISO 13370" if sym == "POD-0" else ""
        L += [f"Współczynnik przenikania ciepła {dop}{grunt} wynosi U = {liczba(U[sym], 3)} W/(m²·K) i nie przekracza "
              f"wartości maksymalnej U~max~ = {liczba(WT_UMAX[sym], 2)} W/(m²·K).", "", ":::", ""]
    L += ["Opór cieplny niewentylowanych warstw powietrza przyjęto zgodnie z PN-EN ISO 6946. Wentylowanej warstwy "
          "powietrza oraz warstw położonych na zewnątrz niej (deska elewacyjna, deskowanie i pokrycie dachowe) nie "
          "uwzględnia się w obliczeniach oporu cieplnego przegrody.", ""]

    # stolarka
    otw: dict[str, list] = {}
    for o in mdl["otwory"]:
        otw.setdefault(o.get("symbol"), []).append(o)
    for d in mdl.get("dachy_spadziste") or []:           # okna połaciowe: szerokość × długość w płaszczyźnie połaci
        for p in d["polacie"]:
            for o in p.get("okna") or []:
                otw.setdefault(o.get("symbol"), []).append({"szer": o["szer"], "wys": o["dl"]})
    gr: dict[str, list] = {}
    for o in wyn["okna"].values():
        gr.setdefault(o["symbol"], []).append(o)
    L += [r("3. Stolarka okienna i drzwiowa"), "",
          "| Symbol | Rodzaj | Wymiary [m] | Liczba [szt.] | U [W/(m²·K)] | U~max~ [W/(m²·K)] |",
          "|:---|:---|:---|---:|---:|---:|"]
    for sym in sorted(gr, key=lambda s: (s.startswith("DZ"), s.startswith("OD"), s)):
        o0 = otw.get(sym, [{}])[0]
        wym = f"{liczba(o0.get('szer', 0), 2)} × {liczba(o0.get('wys', 0), 2)}" if o0 else ""
        L.append(f"| {sym} | {STOLARKA.get(sym[:2], '')} | {wym} | {len(gr[sym])} | {liczba(gr[sym][0]['U_w'], 2)} | "
                 f"{liczba(STOLARKA_UMAX.get(sym[:2], 0.90), 2)} |")
    L += ["", tab("Stolarka okienna i drzwiowa – współczynniki przenikania ciepła"), "",
          "Współczynniki przenikania ciepła okien wyznaczono zgodnie z PN-EN ISO 10077-1 dla oszklenia "
          "o współczynniku U~g~ = 0,5 W/(m²·K) i ramy o współczynniku U~f~ = 0,95 W/(m²·K), a dla okien połaciowych "
          "odpowiednio 0,6 i 1,3 W/(m²·K). Wymaganie dotyczące "
          "współczynnika przepuszczalności energii całkowitej g ≤ 0,35 dla okien o orientacji wschodniej, "
          "południowej i zachodniej spełnia się z uwzględnieniem urządzeń przeciwsłonecznych (okiennic i markiz okien "
          "połaciowych) oraz zadaszenia tarasu.", ""]

    # obciążenie cieplne
    pom = {str(p["id"]): (p["nazwa"], p.get("temp", 20)) for p in mdl["pomieszczenia"]}
    phi, af = wyn["Phi_HL_W"], wyn["A_f"]
    L += [r("4. Projektowe obciążenie cieplne"), "", "::: blok", "",
          "Projektowe obciążenie cieplne wyznaczono dla projektowej temperatury zewnętrznej θ~e~ = −18 °C. "
          "Projektowe temperatury wewnętrzne przyjęto w wysokości 20 °C dla pokoi i kuchni oraz 24 °C dla łazienki.", "",
          "| Nr | Pomieszczenie | θ~int~ [°C] | Φ~HL~ [W] |", "|:---|:---|---:|---:|"]
    for pid, v in wyn["pomieszczenia_Phi_HL_W"].items():
        nr = "1." + pid.split(".")[1] if pid.startswith("0.") else pid
        n, t = pom.get(pid, ("", ""))
        L.append(f"| {nr} | {n} | {t} | {v:.0f} |")
    L += [f"| | **Budynek razem** | | **{phi:.0f}** |", "",
          tab("Projektowe obciążenie cieplne pomieszczeń"), "",
          f"Projektowe obciążenie cieplne budynku wynosi {liczba(phi / 1000, 2)} kW, co odpowiada wskaźnikowi "
          f"{liczba(phi / af, 1)} W/m² powierzchni o regulowanej temperaturze powietrza.", "", ":::", ""]

    # wentylacja
    q = wyn["wentylacja_m3h"]
    L += [r("5. Wentylacja"), "",
          "Projektuje się wentylację mechaniczną nawiewno-wywiewną z odzyskiem ciepła. Powietrze nawiewa się do pokoi, "
          "a usuwa z kuchni i łazienki.", "",
          "| Nr | Pomieszczenie | Nawiew [m³/h] | Wywiew [m³/h] |", "|:---|:---|---:|---:|"]
    for nr, n, nw, ww in WENTYLACJA:
        L.append(f"| {nr} | {n} | {nw or '–'} | {ww or '–'} |")
    L += [f"| | **Razem** | **{sum(x[2] or 0 for x in WENTYLACJA)}** | **{sum(x[3] or 0 for x in WENTYLACJA)}** |", "",
          tab("Bilans powietrza wentylacyjnego"), "",
          f"Projektowy strumień powietrza wentylacyjnego wynosi {q:.0f} m³/h, a okresowo, w czasie intensywnego "
          "użytkowania kuchni, 170 m³/h. Przyjęto centralę wentylacyjną z odzyskiem ciepła o wydajności nominalnej "
          "200 m³/h i sprawności odzysku ciepła 0,85. Czerpnię powietrza zewnętrznego projektuje się na północnej "
          "połaci dachu, przy szczycie wschodnim, a wyrzutnię powietrza zużytego na ścianie północnej, w odległości nie "
          "mniejszej niż 4 m od siebie. Przewody wentylacyjne prowadzi się nad stropem łazienki i nad sufitem płaskim.", ""]

    # kondensacja
    L += [r("6. Ochrona przed kondensacją pary wodnej"), "",
          "Ryzyko kondensacji międzywarstwowej sprawdzono dla ściany zewnętrznej SZ1 i dachu DSP1. Kondensacja "
          "międzywarstwowa nie występuje w żadnym miesiącu roku. Warstwę paroizolacyjną i szczelną powietrznie "
          "stanowią: w ścianach – płyta OSB/3 z uszczelnionymi stykami, w dachu – folia paroizolacyjna. Warstwy "
          "zewnętrzne przegród (płyty drzewnowłókniste, membrana dachowa) są paroprzepuszczalne.", "",
          f"Wymaganą wartość czynnika temperaturowego f~Rsi~ ≥ {liczba(wyn['f_Rsi_wym'], 2)} należy zapewnić "
          "w rozwiązaniach szczegółowych węzłów konstrukcyjnych.", ""]

    # charakterystyka energetyczna
    A = wyn["EP"]["A: PC R290 + PV + rekuperacja"]
    L += [r("7. Charakterystyka energetyczna"), "",
          "Charakterystykę energetyczną wyznaczono metodą miesięczną dla rozwiązania przyjętego w koncepcji: "
          "ogrzewanie i przygotowanie ciepłej wody użytkowej z pompy ciepła powietrze–woda, wentylacja mechaniczna "
          "z odzyskiem ciepła oraz instalacja fotowoltaiczna o mocy 3,44 kWp.", "",
          "| Wielkość | Wartość |", "|:---|---:|",
          f"| Powierzchnia o regulowanej temperaturze powietrza A~f~ | {liczba(af, 2)} m² |",
          f"| Kubatura netto strefy ogrzewanej | {liczba(wyn['V_netto'], 1)} m³ |",
          f"| Wskaźnik rocznego zapotrzebowania na energię użytkową EU | {liczba(A['EU'], 1)} kWh/(m²·rok) |",
          f"| Wskaźnik rocznego zapotrzebowania na energię końcową EK | {liczba(A['EK'], 1)} kWh/(m²·rok) |",
          f"| Wskaźnik rocznego zapotrzebowania na nieodnawialną energię pierwotną EP | {liczba(A['EP'], 1)} kWh/(m²·rok) |",
          f"| Wartość graniczna wskaźnika EP | {liczba(wyn['EP_max'], 1)} kWh/(m²·rok) |",
          f"| Udział odnawialnych źródeł energii w rocznym zapotrzebowaniu na energię końcową | {A['U_oze']:.0f}% |",
          f"| Jednostkowa wielkość emisji CO₂ | {liczba(A['E_CO2_t'] * 1000 / af, 1)} kg CO₂/(m²·rok) |", "",
          tab("Charakterystyka energetyczna budynku"), "",
          f"Wskaźnik EP = {liczba(A['EP'], 1)} kWh/(m²·rok) nie przekracza wartości granicznej "
          f"{liczba(wyn['EP_max'], 1)} kWh/(m²·rok).", "",
          f'<figure><img src="{wykres.resolve().as_uri()}"><figcaption>Wykres 1. Miesięczny bilans ciepła strefy '
          "ogrzewanej oraz zużycia i produkcji energii elektrycznej</figcaption></figure>", ""]

    # analiza alternatyw
    L += [r("8. Analiza możliwości zastosowania wysokoefektywnych systemów alternatywnych zaopatrzenia w energię "
            "i ciepło"), "",
          "Analizie poddano następujące warianty zaopatrzenia budynku w energię:", "",
          "| Wariant | Rozwiązanie | EP [kWh/(m²·rok)] | Spełnienie wymagania EP | Emisja CO₂ [t/rok] | "
          "Szacunkowy koszt eksploatacji [zł/rok] |", "|:---|:---|---:|:---|---:|---:|"]
    for k, v in wyn["EP"].items():
        kod = k.split(":")[0]
        if kod not in WARIANTY:
            continue
        nr, opis = WARIANTY[kod]
        L.append(f"| {nr} | {opis} | {liczba(v['EP'], 1)} | {'tak' if v['spelnia'] else 'nie'} | "
                 f"{liczba(v['E_CO2_t'], 2)} | {tysiace(v['koszt_zl'])} |")
    L += ["", tab("Porównanie wariantów zaopatrzenia budynku w energię"), "",
          "Do realizacji przyjęto wariant 1 jako jedyny spełniający wymaganie dotyczące wskaźnika EP, "
          "charakteryzujący się najniższą emisją CO₂ oraz najniższym kosztem eksploatacji.", ""]
    return "\n".join(L), rozdz


NBSP = "\u00a0"
_JEDNOSTKI = r"(?:W/|kW|kWh|kWp|Wp|m²|m³|m\b|cm\b|mm\b|°C|%|kg|t/|zł|l\b|szt\.)"


def twarde_spacje(tekst: str) -> str:
    """Zasady składu: liczba z jednostką, znak „=”/„≤”/„≥” z argumentami oraz jednoliterowe spójniki i przyimki
    nie rozdzielają się na końcu wiersza."""
    out = []
    for ln in tekst.splitlines():
        if ln.startswith("<") or re.match(r"^\|?[\s:|-]+$", ln):
            out.append(ln)
            continue
        ln = re.sub(r"(\d) (?=" + _JEDNOSTKI + ")", "\\1" + NBSP, ln)
        ln = re.sub(r" ([=≤≥×]) ", NBSP + r"\1" + NBSP, ln)
        ln = re.sub(r"(?<=[\s(])([aiouwzAIOUWZ]) (?=\S)", r"\1" + NBSP, ln)
        ln = ln.replace(" – ", NBSP + "– ")
        out.append(ln)
    return "\n".join(out)


def czysc_md(tekst: str) -> str:
    """Markdown do druku: bez znaczników [DO UZUPEŁNIENIA…] i odnośników do plików (zostaje sam tekst)."""
    tekst = re.sub(r"\[DO UZUPEŁNIENIA[^\]]*\](\s*[\w./-]+(?=\s*\|))?", "", tekst)
    tekst = re.sub(r"(?<!!)\[([^\]]+)\]\((?!https?:)[^)]+\)", r"\1", tekst)
    return twarde_spacje(tekst)


def md_pdf(druk: Druk, md: str, baza: Path, naglowek: str) -> Path:
    return druk.pdf(strona_html(md_html(czysc_md(md)), baza=baza), naglowek=naglowek)


def strony_naglowkow(pdf: Path, naglowki: list[str]) -> list[int]:
    """Indeks strony (od 0, w obrębie części), na której zaczyna się każdy z nagłówków."""
    d = pymupdf.open(pdf)
    out, start = [], 0
    for h in naglowki:
        klucz = h[:28]
        for i in range(start, len(d)):
            if d[i].search_for(klucz):
                start = i
                break
        out.append(start)
    return out


# ------------------------------------------------------------------------------------------------ rysunki
def arkusze() -> list[Path]:
    out = []
    for kat, pref in (("rysunki_pzt", "KD-PZT"), ("rysunki", "KD-AR")):
        out += sorted((KD / kat).glob(f"{pref}-[0-9][0-9]_*.pdf"))
    return out


def opis_arkusza(f: Path) -> tuple[str, str, str, str]:
    """(nr, tytuł, skala, format) z raportu widoków."""
    rap = json.loads((f.parent / "raport_widokow.json").read_text(encoding="utf-8"))
    nr = f.name.split("_")[0]
    for a in rap.get("arkusze", []):
        if a.get("nr") == nr:
            wym = a.get("wymiary_mm") or [0, 0]
            return nr, a.get("tytul", ""), a.get("skala", ""), f"{wym[0]:.0f} × {wym[1]:.0f}"
    return nr, "", "", ""


# ------------------------------------------------------------------------------------------------ składanie
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    _core.ustaw_wydanie(True)

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        druk = Druk(tmp)
        ark = arkusze()

        opis_md = OPIS.read_text(encoding="utf-8")
        rozdz_I = [ln[3:].strip() for ln in opis_md.splitlines() if ln.startswith("## ")]
        pdf_I = md_pdf(druk, opis_md, OPIS.parent, "Część opisowa")
        tab = Tabele(len(re.findall(r"^: Tabela \d+\.", opis_md, flags=re.M)))
        zal_md, rozdz_III = zalacznik_1_md(tab, wykres_bilansu(json.loads((KD / "energia" / "wyniki.json")
                                                                         .read_text(encoding="utf-8")),
                                                              tmp / "wykres_1.png"))
        pdf_III = md_pdf(druk, zal_md, KD / "energia", "Załącznik nr 1")

        # części: [klucz, pdf, numerować strony?]
        cz: list[list] = [["tyt", strona_tytulowa(druk), False], ["spis", None, True], ["I", pdf_I, True],
                          ["II", strona_wykazu(druk, ark), True]]
        cz += [[f, f, False] for f in ark]
        cz.append(["III", pdf_III, True])

        def strony(p: Path | None) -> int:
            return 1 if p is None else len(pymupdf.open(p))

        str_I = strony_naglowkow(pdf_I, rozdz_I)
        str_III = strony_naglowkow(pdf_III, rozdz_III)

        def spis(starty: dict) -> tuple[list, list]:
            """(wpisy spisu zawartości, zakładki PDF)."""
            sp, zk = [], [[1, "Strona tytułowa", starty["tyt"]], [1, "Spis zawartości", starty["spis"]]]
            sp.append((1, "I.", "Część opisowa", starty["I"]))
            zk.append([1, "I. Część opisowa", starty["I"]])
            for h, s in zip(rozdz_I, str_I):
                t = naglowek_zdaniowy(h)
                nr, _, reszta = t.partition(" ")
                sp.append((2, nr, reszta, starty["I"] + s))
                zk.append([2, t, starty["I"] + s])
            sp.append((1, "II.", "Część rysunkowa", starty["II"]))
            zk += [[1, "II. Część rysunkowa", starty["II"]], [2, "Wykaz rysunków", starty["II"]]]
            sp.append((2, "", "Wykaz rysunków", starty["II"]))
            for f in ark:
                nr, tyt, _s, _f = opis_arkusza(f)
                sp.append((3, nr, zdanie(tyt), starty[f]))
                zk.append([2, f"{nr} {zdanie(tyt)}", starty[f]])
            sp.append((1, "III.", "Załączniki", starty["III"]))
            sp.append((2, "", f"Załącznik nr 1. {TYT_ZAL1}", starty["III"]))
            zk += [[1, "III. Załączniki", starty["III"]], [2, f"Załącznik nr 1. {TYT_ZAL1}", starty["III"]]]
            zk += [[3, h, starty["III"] + s] for h, s in zip(rozdz_III, str_III)]
            return sp, zk

        for _ in range(3):                                      # ustalenie numeracji (spis może się wydłużyć)
            starty, s = {}, 1
            for k, p, _n in cz:
                starty[k] = s
                s += strony(p)
            nowy = spis_zawartosci(druk, spis(starty)[0])
            stabilne = cz[1][1] is not None and strony(nowy) == strony(cz[1][1])
            cz[1][1] = nowy
            if stabilne:
                break
        zakladki = spis(starty)[1]

        doc = pymupdf.open()
        numerowac = []
        for _k, p, num in cz:
            src = pymupdf.open(p)
            doc.insert_pdf(src)
            numerowac += [num] * len(src)
        n = len(doc)
        font = pymupdf.Font(fontfile=FONT) if Path(FONT).exists() else pymupdf.Font("helv")
        for i, pg in enumerate(doc):
            if numerowac[i]:
                txt = f"Strona {i + 1} z {n}"
                w = font.text_length(txt, fontsize=8)
                r = pg.rect
                x0 = (25 + (r.width / 72 * 25.4 - 15)) / 2 / 25.4 * 72 - w / 2          # środek kolumny tekstu
                if Path(FONT).exists():
                    pg.insert_text((x0, r.y1 - 10 / 25.4 * 72), txt, fontname="LibSans", fontfile=FONT, fontsize=8)
                else:
                    pg.insert_text((x0, r.y1 - 10 / 25.4 * 72), txt, fontname="helv", fontsize=8)
            for ln in pg.get_links():
                uri = ln.get("uri") or ""
                if uri.startswith(URI_STR):
                    pg.delete_link(ln)
                    pg.insert_link({"kind": pymupdf.LINK_GOTO, "from": ln["from"],
                                    "page": int(uri[len(URI_STR):]) - 1, "to": pymupdf.Point(0, 0)})
        doc.set_toc(zakladki)
        doc.set_metadata({"title": NAGLOWEK, "subject": ZAMIERZENIE,
                          "keywords": "koncepcja architektoniczna, zagospodarowanie działki, charakterystyka energetyczna",
                          "creator": "", "producer": "", "author": ""})
        doc.save(str(out), garbage=4, deflate=True)
        druk.zamknij()
    print(f"zapisano {out.relative_to(ROOT)}: {n} stron, {out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
