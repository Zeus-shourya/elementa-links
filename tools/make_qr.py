"""Elementa links page: QR codes + printable cards.

  py -P tools/make_qr.py           -> docs/data/tables.json, docs/qr/links.svg/.png (plain QR, no table)
                                      and docs/qr/table-N.svg/.png (links page for table N, opens that table's menu)
  py -P tools/make_qr.py --print   -> also Elementa_Scan_QR_Cards.pdf (A4: 1 poster + 4 table cards per page),
                                      Elementa_General_QR.pdf (general QR only, for anywhere: poster + 4 small
                                      cards, no table numbers; cards.html?general) and cards/*.png, via Playwright

Tables and their secret keys are read from the ordering app (../elementa-order/docs/js/core.js), so both stay in step.
"""
import json, re, sys, threading, functools, shutil
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import segno

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
CORE = ROOT.parent / "elementa-order" / "docs" / "js" / "core.js"
BASE = "https://links.elementafarms.com/"
INK = "#211A16"


def tables():
    src = CORE.read_text(encoding="utf-8")
    rows = re.findall(r"\{ id: (\d+), name: '([^']+)', area: '([^']+)', key: '([a-z0-9]+)' \}", src)
    if not rows:
        sys.exit(f"no tables found in {CORE}")
    return [{"id": int(i), "name": n, "area": a, "key": k} for i, n, a, k in rows]


def save(q, name):
    q.save(DOCS / "qr" / f"{name}.svg", scale=10, border=2, dark=INK, light="#ffffff")
    q.save(DOCS / "qr" / f"{name}.png", scale=24, border=3, dark=INK, light="#ffffff")


def make_codes():
    (DOCS / "qr").mkdir(exist_ok=True)
    (DOCS / "data").mkdir(exist_ok=True)
    tb = tables()
    (DOCS / "data" / "tables.json").write_text(json.dumps(tb, indent=1), encoding="utf-8")
    q = segno.make(BASE, error="q", micro=False)
    save(q, "links")
    print(f"{'Plain':9} {BASE}  (version {q.version})")
    for t in tb:
        url = f"{BASE}?t={t['id']}&k={t['key']}"
        q = segno.make(url, error="q", micro=False)
        save(q, f"table-{t['id']}")
        print(f"{t['name']:9} {t['area']:11} {url}  (version {q.version})")
    return tb


def print_cards(tb):
    from playwright.sync_api import sync_playwright
    class Quiet(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=str(DOCS))
    srv = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}/cards.html"
    out = ROOT / "cards"
    out.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page(viewport={"width": 1240, "height": 1754}, device_scale_factor=2)
        pg.goto(url, wait_until="networkidle")
        pg.wait_for_function("document.body.dataset.ready === '1'")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(800)
        pdf = ROOT / "Elementa_Scan_QR_Cards.pdf"
        pg.pdf(path=str(pdf), format="A4", print_background=True, margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
        pg.query_selector(".poster").screenshot(path=str(out / "Scan-Poster.png"))
        for el in pg.query_selector_all(".tcard"):
            el.screenshot(path=str(out / f"Scan-Table-{el.get_attribute('data-t')}.png"))
        # general QR only (no tables): poster + small cards
        pg.goto(url + "?general", wait_until="networkidle")
        pg.wait_for_function("document.body.dataset.ready === '1'")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(800)
        gen = ROOT / "Elementa_General_QR.pdf"
        pg.pdf(path=str(gen), format="A4", print_background=True, margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
        pg.query_selector(".gcard").screenshot(path=str(out / "General-Card.png"))
        pg.query_selector(".poster").screenshot(path=str(out / "General-Poster.png"))
        b.close()
    srv.shutdown()
    # download copies on the live site: links.elementafarms.com/print/...
    dl = DOCS / "print"
    dl.mkdir(exist_ok=True)
    shutil.copyfile(pdf, dl / "Elementa_Table_QR_Cards.pdf")
    shutil.copyfile(gen, dl / "Elementa_General_QR.pdf")
    print(f"cards -> {pdf}, {gen} and {out}; download copies in {dl}")


if __name__ == "__main__":
    tb = make_codes()
    if "--print" in sys.argv:
        print_cards(tb)
