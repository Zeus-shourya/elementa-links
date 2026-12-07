# Elementa Farms · links page

One page, one scan, four choices: **See our menu / Order food**, **Rate us on Google**, **Follow on Instagram**, **Book with us**.

Two kinds of QR code open it:
- **General QR** (`https://links.elementafarms.com/`, poster for reception, walls, Instagram bio; can be placed anywhere):
  the first card is **See our menu**, the view-only menu at `https://order.elementafarms.com/menu.html` (photos, prices,
  search, veg filter, live sold-out; nothing can be ordered).
- **Table QR** (`?t=N&k=KEY`, one per table, 12 tables): the first card becomes **Order food** and opens that table's
  ordering menu. These replaced the old table QR codes that pointed straight at the ordering app (2026-12-07).
Built by Navera Marketing in the Elementa website's look (cream / gold / leaf, Bodoni Moda + Jost).

Live: https://links.elementafarms.com/ (repo Zeus-shourya/elementa-links, GitHub Pages from main:/docs, custom domain
via docs/CNAME, Cloudflare DNS CNAME `links` -> zeus-shourya.github.io, DNS only). Local preview: launch.json
`elementa-links`, port 4501.

## Links
| Option | Goes to |
|---|---|
| See our menu / Order food | general QR: `https://order.elementafarms.com/menu.html` (view only); table QR: `https://order.elementafarms.com/?t=N&k=KEY` (that table's ordering menu) |
| Rate us on Google | `https://search.google.com/local/writereview?placeid=ChIJb-w7JFqxDTkRboRWhQrH7JY` (opens "Write a review" for the "Elementa farms" listing, Murthal Rd) |
| Follow on Instagram | `https://www.instagram.com/elementafarms/` |
| Book with us | `https://elementafarms.com/book/` |

Also Call / WhatsApp +91 91387 40110 and Google Maps directions.

## QR codes and print cards
`py -P tools/make_qr.py --print` reads the tables and their secret keys from `../elementa-order/docs/js/core.js`, writes
`docs/data/tables.json`, `docs/qr/links.*` (plain QR) and `docs/qr/table-N.*`, then renders `docs/cards.html` into
`Elementa_Scan_QR_Cards.pdf` (page 1: A4 "Scan me" poster; then 4 table cards per A4) and `cards/*.png`.
Re-run it whenever tables change in the ordering app.

It also renders `docs/cards.html?general` into `Elementa_General_QR.pdf`: the general QR only, for anywhere (A4 poster +
4 small A6 cards with the same code), with no table numbers and no ordering wording; `cards/General-*.png`.

## Files
`docs/index.html` page · `docs/css/links.css` · `docs/js/links.js` (table detection, menu vs order card, ticks + thank-you) ·
`docs/cards.html` print sheet · `docs/img/` photos from the Elementa website (resized).

## All links sheet
`py -P tools/make_links_sheet.py` -> `Elementa_All_Links.pdf`: every Elementa link with its own QR code, in 4 groups
(general QR / guest links / 12 table QRs / staff & owner). No passwords printed. Every code was decoded and matched to
its printed link on 2026-12-07.
