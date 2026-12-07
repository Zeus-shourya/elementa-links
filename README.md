# Elementa Farms · links page

One page, one scan, four choices: **Order food**, **Rate us on Google**, **Follow on Instagram**, **Book with us**.
Built by Navera Marketing in the Elementa website's look (cream / gold / leaf, Bodoni Moda + Jost).

Live: https://links.elementafarms.com/ (repo Zeus-shourya/elementa-links, GitHub Pages from main:/docs, custom domain
via docs/CNAME, Cloudflare DNS CNAME `links` -> zeus-shourya.github.io, DNS only). Local preview: launch.json
`elementa-links`, port 4501.

## Links
| Option | Goes to |
|---|---|
| Order food | table QR: `https://order.elementafarms.com/?t=N&k=KEY` (that table's menu); plain QR: a sheet asking the guest to scan the QR on their table (+ menu link) |
| Rate us on Google | `https://search.google.com/local/writereview?placeid=ChIJb-w7JFqxDTkRboRWhQrH7JY` (opens "Write a review" for the "Elementa farms" listing, Murthal Rd) |
| Follow on Instagram | `https://www.instagram.com/elementafarms/` |
| Book with us | `https://elementafarms.com/book/` |

Also Call / WhatsApp +91 91387 40110 and Google Maps directions.

## QR codes and print cards
`py -P tools/make_qr.py --print` reads the tables and their secret keys from `../elementa-order/docs/js/core.js`, writes
`docs/data/tables.json`, `docs/qr/links.*` (plain QR) and `docs/qr/table-N.*`, then renders `docs/cards.html` into
`Elementa_Scan_QR_Cards.pdf` (page 1: A4 "Scan me" poster; then 4 table cards per A4) and `cards/*.png`.
Re-run it whenever tables change in the ordering app.

## Files
`docs/index.html` page · `docs/css/links.css` · `docs/js/links.js` (table detection, order sheet, ticks + thank-you) ·
`docs/cards.html` print sheet · `docs/img/` photos from the Elementa website (resized).
