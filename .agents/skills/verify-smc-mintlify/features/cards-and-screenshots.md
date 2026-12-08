# Product cards and screenshots

A reader picks a product from the overview cards and looks at a screenshot of the matching screen in their own language.

## Sub-features

- Product cards on the overview (`Columns` with `Card`), each with title, icon, link and one sentence.
- Situation cards on workflow pages (for example **Customer portal request**, **Revise a quotation**).
- Screenshots in `Frame`, with an English image on English pages and a Dutch image on Dutch pages.

## How to get to it (user POV)

1. Open the overview and click the **QF2Odoo** card.
2. Open **QF2Odoo > Daily workflow** and scroll to the QuotationFactory status screenshot.
3. Do the same on the Dutch pages.

## Driving it with Orca browser

```bash
orca goto --page $P --url "http://localhost:$PORT/index" --json
orca snapshot --page $P --interactive | grep -iE "qf2odoo|odoo uns|qf2oseon|qf2uns|oseon2uns"
orca click --page $P --element <ref of the QF2Odoo card> --json   # effects.url is /qf2odoo/overview
orca goto --page $P --url "http://localhost:$PORT/nl/odoo-uns/external-stock" --json
orca eval --page $P --expression "JSON.stringify([...document.querySelectorAll('#content-area img')].map(i=>({src:i.getAttribute('src'),alt:i.alt,ok:i.complete&&i.naturalWidth>0})))" --json
orca screenshot --page $P
```

Pass: every card link opens its product overview, every image loads (`ok: true`), Dutch pages only use `-nl.png` images and alt text is in the page language.

## Gotchas

- Card grids collapse to one column at 320px; check that no card text is cut off.
- `mint broken-links` checks image paths, not that the language variant is right. Grep `nl/` for `-en.png` to catch a wrong variant: `grep -rn -- '-en\.png' nl/` must print nothing.
- The logo is loaded from `sheetmetalconnect.com`; a network error on it is a main-site problem, not a docs change.
