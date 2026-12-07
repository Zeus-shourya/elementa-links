"""One organised A4 sheet of every Elementa Farms link, each with its own QR code.

  py -P tools/make_links_sheet.py   -> Elementa_All_Links.pdf (+ cards/all-links.html, cards/All-Links-p*.png)

Sections: the general QR (anywhere, no ordering) / guest links / the 12 table QR codes (ordering) / staff & owner.
Tables and keys come from docs/data/tables.json (run make_qr.py first if tables change). No passwords are printed.
"""
import html, json
from datetime import date
from pathlib import Path
import segno

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cards"
INK = "#211A16"
PLACE = "ChIJb-w7JFqxDTkRboRWhQrH7JY"

GENERAL = ("General QR · Elementa links page", "https://links.elementafarms.com/",
           "One scan: See our menu, Rate us on Google, Follow on Instagram, Book with us, plus Call / WhatsApp / Directions. "
           "Use it anywhere: reception, entrance, walls, rooms, Instagram bio, flyers. It cannot place orders.")
GUESTS = [
    ("Menu (view only)", "https://order.elementafarms.com/menu.html", "All 360 dishes with photos and prices. No ordering."),
    ("Website", "https://elementafarms.com/", "Home page of Elementa Farms."),
    ("Book with us", "https://elementafarms.com/book/", "Booking for rooms, dining and celebrations (goes to WhatsApp)."),
    ("Stay · rooms", "https://elementafarms.com/stay/", "Super Deluxe and Deluxe rooms."),
    ("Dining", "https://elementafarms.com/dining/", "Dine In restaurant and terrace."),
    ("Celebrations", "https://elementafarms.com/celebrations/", "Weddings, parties and events."),
    ("Experiences", "https://elementafarms.com/experiences/", "Things to do at Elementa."),
    ("Gallery", "https://elementafarms.com/gallery/", "Photos of the property."),
    ("Contact", "https://elementafarms.com/contact/", "Address, phone and map."),
    ("Rate us on Google", f"https://search.google.com/local/writereview?placeid={PLACE}", "Opens the Google review box directly."),
    ("Instagram", "https://www.instagram.com/elementafarms/", "@elementafarms"),
    ("WhatsApp", "https://wa.me/919138740110", "Chat on +91 91387 40110."),
    ("Directions", f"https://www.google.com/maps/search/?api=1&query=Elementa%20farms&query_place_id={PLACE}", "Google Maps route to Elementa Farms."),
    ("Leaf Club (loyalty card)", "https://order.elementafarms.com/loyalty.html", "Guests collect leaves per visit and unlock a surprise."),
]
STAFF = [
    ("Staff home", "https://order.elementafarms.com/staff.html", "Start page for all staff screens. Staff PIN 2026."),
    ("Manager screen", "https://order.elementafarms.com/admin.html", "Live tables, bills, take order, menu control, report, QR codes."),
    ("Kitchen screen", "https://order.elementafarms.com/kitchen.html", "Kitchen tablet: new orders appear here."),
    ("Take order (waiter phone)", "https://order.elementafarms.com/take.html", "For guests who order by talking to staff. Staff PIN."),
    ("Owner login", "https://order.elementafarms.com/owner.html", "Sales, expenses, Leaf Club, Excel. Owner's own password (not printed here)."),
    ("Print: general QR", "https://links.elementafarms.com/cards.html?general", "A4 poster + 4 small cards, general QR only."),
    ("Print: table cards", "https://links.elementafarms.com/cards.html", "Poster + the 12 table cards (4 per A4)."),
    ("Print: table tents", "https://order.elementafarms.com/tables.html", "Fold-up tents for the 12 tables (same QR codes)."),
    ("Print: Leaf Club poster", "https://order.elementafarms.com/loyalty-qr.html", "Leaf Club poster and table cards."),
]


def qr(url):
    # omitsize -> viewBox, so the code scales to its box instead of being clipped; white 2-module quiet zone
    return segno.make(url, error="m", micro=False).svg_inline(scale=1, border=2, dark=INK, light="#ffffff", omitsize=True)


def card(name, url, note, cls=""):
    e = html.escape
    return f"""<div class="it {cls}"><div class="q">{qr(url)}</div><div class="tx"><b>{e(name)}</b><span class="n">{e(note)}</span>
      <a class="u" href="{e(url)}">{e(url)}</a></div></div>"""


def build():
    tables = json.loads((ROOT / "docs" / "data" / "tables.json").read_text(encoding="utf-8"))
    tcards = "".join(f"""<div class="tb"><div class="q">{qr(u)}</div><b>{html.escape(t['name'])}</b><span class="ar">{html.escape(t['area'])}</span>
        <span class="u">{html.escape(u)}</span></div>""" for t in tables for u in [f"https://links.elementafarms.com/?t={t['id']}&k={t['key']}"])
    today = date.today().strftime("%d %b %Y").lstrip("0")
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Elementa Farms · all links and QR codes</title>
<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..700;1,6..96,400..700&family=Jost:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
  @page {{ size: A4; margin: 11mm 11mm 12mm; }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: Jost, sans-serif; color: {INK}; font-size: 9.4pt; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
  header {{ display: flex; align-items: center; justify-content: space-between; gap: 8mm; padding: 2mm 0 4mm; border-bottom: 1.2px solid #E6D7BF; }}
  header img {{ width: 52mm; }}
  header h1 {{ font-family: 'Bodoni Moda', serif; font-weight: 500; font-size: 20pt; margin: 0; text-align: right; line-height: 1.05; }}
  header h1 em {{ color: #BC8C43; }}
  header p {{ margin: 1.5mm 0 0; text-align: right; color: #887C73; font-size: 8.6pt; }}
  h2 {{ font-family: 'Bodoni Moda', serif; font-weight: 500; font-size: 14pt; margin: 6mm 0 1mm; display: flex; align-items: baseline; gap: 3mm; break-after: avoid; }}
  h2 .k {{ font-family: Jost, sans-serif; font-size: 7.4pt; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; padding: .8mm 2.6mm; border-radius: 99px; }}
  .k.g {{ background: #E6EFDD; color: #3C6526; }} .k.o {{ background: #F4E5C6; color: #8A6224; }} .k.r {{ background: #F6E1DC; color: #9A3A28; }}
  .lead {{ margin: 0 0 3mm; color: #5b5047; }}
  .grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 3mm; }}
  .it {{ display: grid; grid-template-columns: 25mm 1fr; gap: 3.5mm; align-items: center; padding: 3mm; border: 1px solid #EEE2CF; border-radius: 3.5mm; background: #FFFCF7; break-inside: avoid; }}
  .it .q svg, .tb .q svg {{ width: 100%; height: auto; display: block; border-radius: 1.5mm; shape-rendering: crispEdges; }}
  .it b {{ display: block; font-size: 10.6pt; font-weight: 600; }}
  .it .n {{ display: block; color: #5b5047; margin: .6mm 0 1mm; line-height: 1.3; }}
  .u {{ display: block; color: #8A6224; font-size: 7.4pt; word-break: break-all; text-decoration: none; line-height: 1.25; }}
  .it.big {{ grid-template-columns: 44mm 1fr; padding: 4.5mm; border: 1.6px solid #D8B26D; background: linear-gradient(120deg, #FBF0DA, #FFFCF7 60%, #EEF4E8); }}
  .it.big b {{ font-family: 'Bodoni Moda', serif; font-weight: 500; font-size: 16pt; }}
  .it.big .n {{ font-size: 10pt; }} .it.big .u {{ font-size: 9pt; font-weight: 600; }}
  .tgrid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 3mm; }}
  .tb {{ text-align: center; padding: 3mm 3mm 2.5mm; border: 1px solid #EEE2CF; border-radius: 3.5mm; background: #FFFCF7; break-inside: avoid; }}
  .tb .q {{ width: 27mm; margin: 0 auto 1.8mm; }}
  .tb b {{ display: block; font-family: 'Bodoni Moda', serif; font-weight: 500; font-size: 12pt; }}
  .tb .ar {{ display: block; font-size: 7pt; letter-spacing: .18em; text-transform: uppercase; color: #887C73; font-weight: 600; margin-bottom: 1mm; }}
  .tb .u {{ font-size: 6.4pt; }}
  .pb {{ break-before: page; }}
  footer {{ margin-top: 6mm; color: #887C73; font-size: 8pt; text-align: center; }}
</style></head><body>
<header><img src="../docs/img/elementa-logo.png" alt="Elementa Farms"><div><h1>All links &amp; <em>QR codes</em></h1>
  <p>Murthal Road, Sonipat · +91 91387 40110 · updated {today}, every link checked live</p></div></header>

<h2>1 · General QR <span class="k g">Use anywhere · no ordering</span></h2>
<p class="lead">The main code to print and share. It never shows a table number and cannot place orders.</p>
{card(*GENERAL, cls="big")}

<h2>2 · Guest links <span class="k g">Share freely</span></h2>
<p class="lead">Each link on its own, for WhatsApp, Instagram, Google profile, flyers or signs.</p>
<div class="grid">{"".join(card(*x) for x in GUESTS)}</div>

<h2 class="pb">3 · Table QR codes <span class="k o">Ordering · 1 per table</span></h2>
<p class="lead">Only for the matching table. Scan → Elementa page for that table → <b>Order food</b> opens that table's menu
  (plus review, Instagram, booking). Don't share these online: anyone with a table's code can order to that table.</p>
<div class="tgrid">{tcards}</div>

<h2 class="pb">4 · Staff &amp; owner <span class="k r">Keep private</span></h2>
<p class="lead">For the team only. Staff PIN: 2026. The owner password is not printed here.</p>
<div class="grid">{"".join(card(*x) for x in STAFF)}</div>
<footer>Elementa Farms · elementafarms.com · links.elementafarms.com · order.elementafarms.com · made by Navera Marketing</footer>
</body></html>"""


def main():
    from playwright.sync_api import sync_playwright
    OUT.mkdir(exist_ok=True)
    page = OUT / "all-links.html"
    page.write_text(build(), encoding="utf-8")
    pdf = ROOT / "Elementa_All_Links.pdf"
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page()
        pg.goto(page.as_uri(), wait_until="networkidle")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(600)
        pg.pdf(path=str(pdf), format="A4", print_background=True, prefer_css_page_size=True)
        b.close()
    print("->", pdf)


if __name__ == "__main__":
    main()
