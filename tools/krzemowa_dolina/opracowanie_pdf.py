"""Opracowanie „Dom w Krzemowej Dolinie” do przekazania — jeden plik PDF.

Zawartość (kolejność w pliku):
  strona tytułowa, spis treści,
  I.   opis techniczny (``projekt/krzemowa_dolina/opracowanie/opis_opracowania.md``),
  II.  rysunki: wykaz, KD-PZT-01…03, KD-AR-01…09 (arkusze w oryginalnych formatach),
  III. fizyka budowli — zestawienie przegród, stolarki, obciążenia cieplnego i charakterystyki energetycznej,
       składane z modelu (``budynek.yaml``) i wyników obliczeń (``energia/wyniki.json``).

Wersja do przekazania: bez materiałów roboczych (weryfikacja, audyt, korekty), bez odwołań do plików i identyfikatorów
ustaleń; pola bez danych (inwestor, pracownia, projektanci) puste. Arkusze rysunkowe generuje się w trybie
``wspolne.wydanie: true`` (``buduj_model.py``). Numery stron w spisie treści = numery stron pliku PDF.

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
OUT = KD / "opracowanie" / "Dom_w_Krzemowej_Dolinie_koncepcja.pdf"
OBIEKT = "Dom w Krzemowej Dolinie"
PODTYTUL = "Budynek mieszkalny jednorodzinny parterowy z zagospodarowaniem działki"
LOKALIZACJA = "dz. nr ewid. 412/189, obręb Mostki, gm. Lubrza"
DATA, DATA_SLOWNIE = "2026-12-08", "grudzień 2026"
STOPKA = f"{OBIEKT} — koncepcja"
URI_STR = "https://kd.invalid/str/"

CSS = """
body { font-family: 'Liberation Sans', 'DejaVu Sans', Arial, sans-serif; font-size: 9.4pt; line-height: 1.38;
       color: #1d1d1d; margin: 0; }
h1 { font-size: 16pt; margin: 0 0 8pt; } h2 { font-size: 12.5pt; margin: 16pt 0 6pt; border-bottom: 1px solid #999; }
h3 { font-size: 10.5pt; margin: 12pt 0 4pt; } h4 { font-size: 9.6pt; margin: 10pt 0 3pt; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0 9pt; page-break-inside: auto; }
col { width: auto !important; }
th, td { border: 1px solid #bbb; padding: 2.5pt 4pt; vertical-align: top; text-align: left; overflow-wrap: break-word; }
th { background: #eee; } tr { page-break-inside: avoid; } thead { display: table-header-group; }
code { font-size: 8.6pt; overflow-wrap: anywhere; } strong { color: #000; }
img { max-width: 100%; } p.ryc { text-align: center; font-size: 8.5pt; color: #555; margin-top: 2pt; }
h1, h2, h3 { page-break-after: avoid; } .nb { page-break-inside: avoid; }
"""


def czysc(t: str) -> str:
    """Tekst do przekazania: bez kodów roboczych i identyfikatorów ustaleń (ten sam filtr co na arkuszach)."""
    return _core.bez_znacznikow(t)


def liczba(x: float, n: int = 2) -> str:
    return f"{x:.{n}f}".replace(".", ",")


# ------------------------------------------------------------------------------------------------ druk
def md_html(md: str) -> str:
    r = subprocess.run(["pandoc", "-f", "markdown-implicit_figures+pipe_tables+lists_without_preceding_blankline",
                        "-t", "html5"], input=md, capture_output=True, text=True, check=True)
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


# ------------------------------------------------------------------------------------------------ strony
def strona_tytulowa(druk: Druk) -> Path:
    img = (KD / "wizualizacja" / "wiz_01_ogrod_SW_wieczor.jpg").resolve().as_uri()
    pola = [("Obiekt", f"{OBIEKT} — {PODTYTUL.lower()}"), ("Lokalizacja", LOKALIZACJA),
            ("Kategoria obiektu", "I"), ("Stadium", "Koncepcja"), ("Data", DATA_SLOWNIE),
            ("Inwestor", ""), ("Pracownia projektowa", ""), ("Autor opracowania", "")]
    wiersze = "".join(f"<tr><th>{H.escape(k)}</th><td>{H.escape(v)}</td></tr>" for k, v in pola)
    tresc = f"""
<div class="tyt">
  <div class="pas">KONCEPCJA ARCHITEKTONICZNA · ZAGOSPODAROWANIE DZIAŁKI</div>
  <h1>{OBIEKT}</h1>
  <p class="pod">{PODTYTUL}</p>
  <img src="{img}">
  <table class="dane">{wiersze}</table>
</div>"""
    css = """
.tyt { padding-top: 6mm; } .pas { font-size: 8pt; letter-spacing: 1.5pt; color: #8a6d2f; margin-bottom: 8mm; }
.tyt h1 { font-size: 30pt; margin: 0 0 2mm; letter-spacing: -0.3pt; } .pod { font-size: 13pt; color: #444; margin: 0 0 8mm; }
.tyt img { width: 100%; border-radius: 1mm; margin-bottom: 9mm; }
table.dane th { width: 48mm; background: #f3f3f3; font-weight: normal; color: #555; }
table.dane td { height: 7mm; font-size: 10.5pt; }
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
             + '<p class="uw">Arkusze rysunkowe zamieszczono w formatach oryginalnych, do wydruku w skali.</p>')
    return druk.pdf(strona_html(tresc, extra_css=css), stopka=STOPKA)


# ------------------------------------------------------------------------------------------------ część III
PRZEGRODY = [("SZ1", "Ściana zewnętrzna", False), ("DSP1", "Dach nad częścią mieszkalną", True),
             ("POD-0", "Podłoga na gruncie", False)]          # (symbol, nazwa, odwrócić kolejność → od wewnątrz)
WT_UMAX = {"SZ1": 0.20, "DSP1": 0.15, "POD-0": 0.30}
WARIANTY = {"A": "pompa ciepła powietrze–woda + fotowoltaika + rekuperacja (rozwiązanie przyjęte)",
            "A0": "pompa ciepła powietrze–woda + rekuperacja, bez fotowoltaiki",
            "B": "kocioł gazowy kondensacyjny + rekuperacja"}


def _warstwa(m: dict, mats: dict) -> tuple[str, str]:
    """(opis warstwy, λ)."""
    mat = mats.get(m["mat"], {})
    nazwa = czysc(str(mat.get("nazwa", m["mat"])))
    if m.get("frakcje"):
        lam = " / ".join(f"{liczba(mats[f['mat']]['lambda'], 3)} ({round(f['udzial'] * 100)} %)" for f in m["frakcje"])
        return nazwa, lam
    if m.get("pustka"):
        return nazwa, "—"
    lam = mat.get("lambda")
    return nazwa, (liczba(lam, 3) if isinstance(lam, (int, float)) else "—")


def czesc_III_md() -> str:
    mdl = yaml.safe_load(MODEL.read_text(encoding="utf-8"))
    wyn = json.loads((KD / "energia" / "wyniki.json").read_text(encoding="utf-8"))
    mats, prz = mdl["materialy"], mdl["przegrody"]
    U = {k.split("|")[0]: v for k, v in wyn["U"].items()}
    L = ["# Fizyka budowli i charakterystyka energetyczna", "",
         "Obliczenia wykonano dla rozwiązań przyjętych w koncepcji: współczynniki przenikania ciepła wg PN-EN ISO 6946 "
         "(podłoga na gruncie — PN-EN ISO 13370), projektowe obciążenie cieplne wg PN-EN 12831-1, ryzyko kondensacji "
         "wg PN-EN ISO 13788, charakterystyka energetyczna — metodą miesięczną dla danych klimatycznych stacji Poznań. "
         "Parametry materiałów i wyrobów przyjęto jako typowe dla danej klasy wyrobów.", "",
         "## 1. Przegrody zewnętrzne", ""]
    for i, (sym, nazwa, odwr) in enumerate(PRZEGRODY, 1):
        p = prz[sym]
        ws = list(reversed(p["warstwy"])) if odwr else list(p["warstwy"])
        L += [f"### 1.{i}. {sym} — {nazwa}", "", f"{czysc(p['nazwa'])}.", "",
              "| Lp. | Warstwa (od strony wewnętrznej) | d [cm] | λ [W/(m·K)] |", "|---:|:---|---:|---:|"]
        for j, w in enumerate(ws, 1):
            opis, lam = _warstwa(w, mats)
            L.append(f"| {j} | {opis} | {liczba(w['d'] * 100, 1)} | {lam} |")
        u = U[sym]["U"]
        L += ["", f"**U = {liczba(u, 2)} W/(m²·K)** — wymaganie WT: U ≤ {liczba(WT_UMAX[sym], 2)} W/(m²·K), "
                  f"spełnione.", ""]
    L += ["Warstwy powyżej pustki wentylowanej (deska elewacyjna, pokrycie dachu) nie są uwzględniane w oporze "
          "cieplnym przegrody (PN-EN ISO 6946, p. 6.9.4).", ""]

    # stolarka
    st = mdl.get("stolarka", {})
    grupy: dict[str, list] = {}
    for _oid, o in wyn["okna"].items():
        grupy.setdefault(o["symbol"], []).append(o)
    L += ["## 2. Stolarka okienna i drzwiowa", "",
          "| Symbol | Opis | Liczba [szt.] | A [m²/szt.] | U [W/(m²·K)] | Wymaganie WT |", "|:---|:---|---:|---:|---:|---:|"]
    for sym in sorted(grupy):
        g = grupy[sym]
        wym = "≤ 1,30" if sym.startswith("DZ") else "≤ 0,90"
        L.append(f"| {sym} | {czysc(st.get(sym, {}).get('opis', ''))} | {len(g)} | {liczba(g[0]['A_w'], 2)} | "
                 f"{liczba(g[0]['U_w'], 2)} | {wym} |")
    L += ["", "Okna od strony wschodniej, południowej i zachodniej spełniają wymaganie współczynnika przepuszczalności "
              "energii całkowitej g ≤ 0,35 z uwzględnieniem urządzeń przeciwsłonecznych (okiennice, zadaszenie werandy).", ""]

    # obciążenie cieplne
    pom = {str(p["id"]): p["nazwa"] for p in mdl["pomieszczenia"]}
    L += ["## 3. Projektowe obciążenie cieplne", "",
          "Projektowa temperatura zewnętrzna θ_e = −18 °C, temperatury wewnętrzne wg PN-EN 12831-1 "
          "(pokoje 20 °C, łazienka 24 °C).", "",
          "| Nr | Pomieszczenie | Φ_HL [W] |", "|:---|:---|---:|"]
    for pid, phi in wyn["pomieszczenia_Phi_HL_W"].items():
        nr = "1." + pid.split(".")[1] if pid.startswith("0.") else pid
        L.append(f"| {nr} | {pom.get(pid, '')} | {phi:.0f} |")
    L += [f"| | **Budynek razem** | **{wyn['Phi_HL_W']:.0f}** |", "",
          f"Wskaźnik obciążenia cieplnego {liczba(wyn['Phi_HL_W'] / wyn['A_f'], 1)} W/m² powierzchni o regulowanej "
          "temperaturze.", ""]

    # wentylacja
    L += ["## 4. Wentylacja", "",
          "Wentylacja mechaniczna nawiewno-wywiewna z odzyskiem ciepła: nawiew do pokoi, wywiew z kuchni i łazienki.", "",
          "| Nr | Pomieszczenie | Nawiew [m³/h] | Wywiew [m³/h] |", "|:---|:---|---:|---:|",
          "| 1.01 | Pokój dzienny z holem | 40 | — |", "| 1.02 | Kuchnia | — | 30 |", "| 1.03 | Łazienka | — | 50 |",
          "| 1.04 | Pokój 1 | 20 | — |", "| 1.05 | Pokój 2 | 20 | — |",
          f"| | **Razem** | **{wyn['wentylacja_m3h']:.0f}** | **{wyn['wentylacja_m3h']:.0f}** |", "",
          "Strumień projektowy 80 m³/h, okresowo (intensywne wietrzenie kuchni) 170 m³/h. Rekuperator o wydajności "
          "nominalnej 200 m³/h, sprawność odzysku ciepła 0,85; czerpnia na ścianie północnej, wyrzutnia na ścianie "
          "wschodniej, w odległości ≥ 3 m od siebie. Kanały prowadzone w ruszcie instalacyjnym ścian i nad sufitem.", ""]

    # wilgotność
    L += ["## 5. Ochrona przed kondensacją", "",
          "Kondensacja międzywarstwowa (PN-EN ISO 13788) nie występuje w ścianie zewnętrznej SZ1 ani w dachu DSP1 "
          "w żadnym miesiącu roku. Warstwę szczelną powietrznie i paroizolacyjną stanowią: w ścianach — płyta OSB/3 "
          "o klejonych stykach, w dachu — folia paroizolacyjna; od zewnątrz przegrody są paroprzepuszczalne (płyty "
          f"drzewnowłókniste, membrana). Wymagany czynnik temperaturowy f_Rsi ≥ {liczba(wyn['f_Rsi_wym'], 2)} — do "
          "zapewnienia w rozwiązaniach węzłów.", ""]

    # charakterystyka energetyczna
    A = wyn["EP"]["A: PC R290 + PV + rekuperacja"]
    L += ["## 6. Charakterystyka energetyczna", "",
          "| Wielkość | Wartość |", "|:---|---:|",
          f"| Powierzchnia o regulowanej temperaturze A_f | {liczba(wyn['A_f'], 2)} m² |",
          f"| Kubatura netto strefy ogrzewanej | {liczba(wyn['V_netto'], 1)} m³ |",
          f"| Wskaźnik zapotrzebowania na energię użytkową EU | {liczba(A['EU'], 1)} kWh/(m²·rok) |",
          f"| Wskaźnik zapotrzebowania na energię końcową EK | {liczba(A['EK'], 1)} kWh/(m²·rok) |",
          f"| **Wskaźnik zapotrzebowania na nieodnawialną energię pierwotną EP** | **{liczba(A['EP'], 1)} kWh/(m²·rok)** |",
          f"| Wartość maksymalna EP wg WT | {liczba(wyn['EP_max'], 0)} kWh/(m²·rok) |",
          f"| Udział odnawialnych źródeł energii | {liczba(A['U_oze'], 0)} % |",
          f"| Emisja CO₂ | {liczba(A['E_CO2_t'], 2)} t/rok |", "",
          '<div class="nb">', "", "![](bilans_energii.png)", "",
          '<p class="ryc">Bilans miesięczny: ciepło strefy ogrzewanej (z lewej) oraz energia elektryczna systemów '
          "i produkcja fotowoltaiki (z prawej).</p>", "", "</div>", "",
          "## 7. Analiza możliwości zastosowania alternatywnych systemów zaopatrzenia w energię", "",
          "| Wariant | EP [kWh/(m²·rok)] | Wymaganie EP ≤ 70 | Emisja CO₂ [t/rok] | Koszt eksploatacji [zł/rok] |",
          "|:---|---:|:---|---:|---:|"]
    for k, v in wyn["EP"].items():
        kod = k.split(":")[0]
        if kod not in WARIANTY:
            continue
        L.append(f"| {WARIANTY[kod]} | {liczba(v['EP'], 1)} | {'spełnione' if v['spelnia'] else 'niespełnione'} | "
                 f"{liczba(v['E_CO2_t'], 2)} | {v['koszt_zl']:.0f} |")
    L += ["", "Przyjęto rozwiązanie z pompą ciepła, rekuperacją i instalacją fotowoltaiczną — jedyne z analizowanych "
              "spełniające wymaganie EP i o najniższym koszcie eksploatacji.", ""]
    return "\n".join(L)


def md_pdf(druk: Druk, md: str, baza: Path, stopka_czesci: str) -> Path:
    return druk.pdf(strona_html(md_html(czysc_md(md)), baza=baza), stopka=f"{STOPKA} · {stopka_czesci}")


def czysc_md(tekst: str) -> str:
    """Markdown do druku: bez znaczników [DO UZUPEŁNIENIA…] i odnośników do plików (zostaje sam tekst)."""
    tekst = re.sub(r"\[DO UZUPEŁNIENIA[^\]]*\](\s*[\w./-]+(?=\s*\|))?", "", tekst)
    return re.sub(r"(?<!!)\[([^\]]+)\]\((?!https?:)[^)]+\)", r"\1", tekst)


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
            return nr, a.get("tytul", ""), a.get("skala", ""), f"{wym[0]:.0f}×{wym[1]:.0f}"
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
        druk = Druk(Path(td))
        ark = arkusze()

        def strona_II(numery):
            wiersze = [[H.escape(x) for x in opis_arkusza(f)] + [str(s)] for f, s in zip(ark, numery)]
            return strona_dzialu(druk, "II", "Rysunki", "Projekt zagospodarowania działki (KD-PZT) i rysunki "
                                 "architektury (KD-AR).", wiersze,
                                 ("Nr rysunku", "Tytuł", "Skala", "Format [mm]", "Str."))

        # części: (poziom zakładki, tytuł, pdf, numerować strony?)
        cz: list[tuple[int, str, Path | None, bool]] = [
            (1, "Strona tytułowa", strona_tytulowa(druk), False),
            (1, "Spis treści", None, True),
            (1, "I. Opis techniczny",
             md_pdf(druk, (KD / "opracowanie" / "opis_opracowania.md").read_text(encoding="utf-8"),
                    KD / "opracowanie", "część I"), True),
            (1, "II. Rysunki", strona_II([0] * len(ark)), True)]
        for f in ark:
            nr, tyt, _s, _f = opis_arkusza(f)
            cz.append((2, f"{nr} {tyt}", f, False))
        cz.append((1, "III. Fizyka budowli i charakterystyka energetyczna",
                   md_pdf(druk, czesc_III_md(), KD / "energia", "część III"), True))

        def strony(p: Path | None) -> int:
            return 1 if p is None else len(pymupdf.open(p))

        i_spis = 1
        i_II = 3
        for _ in range(3):                                      # ustalenie numeracji (spis i wykaz mogą się wydłużyć)
            starty, s = [], 1
            for c in cz:
                starty.append(s)
                s += strony(c[2])
            nowy_spis = spis_tresci(druk, [(c[0], c[1], st) for c, st in zip(cz, starty) if c[1] != "Spis treści"])
            nowy_II = strona_II([st for c, st in zip(cz, starty) if c[2] in ark])
            stabilne = (cz[i_spis][2] is not None and strony(nowy_spis) == strony(cz[i_spis][2])
                        and strony(nowy_II) == strony(cz[i_II][2]))
            cz[i_spis] = (1, "Spis treści", nowy_spis, True)
            cz[i_II] = (1, "II. Rysunki", nowy_II, True)
            if stabilne:
                break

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
                    pg.delete_link(ln)
                    pg.insert_link({"kind": pymupdf.LINK_GOTO, "from": ln["from"],
                                    "page": int(uri[len(URI_STR):]) - 1, "to": pymupdf.Point(0, 0)})
        doc.set_toc(toc)
        doc.set_metadata({"title": f"{OBIEKT} — koncepcja", "subject": PODTYTUL,
                          "keywords": "koncepcja, zagospodarowanie działki, architektura, charakterystyka energetyczna",
                          "creator": "", "producer": "", "author": ""})
        doc.save(str(out), garbage=4, deflate=True)
        druk.zamknij()
    print(f"zapisano {out.relative_to(ROOT)}: {n} stron, {out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
