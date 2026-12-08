# EN and NL navigation

A reader lands on an English page and switches to the Dutch version of the same page, or the other way round.

## Sub-features

- Inline language link near the top of every page (`[Nederlands](/nl/...)` on English pages, `[English](/...)` on Dutch pages).
- Language switcher in the navbar (`English` / `Nederlands` dropdown).
- Matching sidebar: `Get started` becomes `Aan de slag`, `Legal` becomes `Juridisch`, product group names stay the same.
- Language-specific footer: Imprint and Privacy on English pages, Colofon and Privacy with `?lang=nl` on Dutch pages.

## How to get to it (user POV)

1. Open any page, for example **QF2Odoo > Daily workflow**.
2. Click **Nederlands** under the page description.
3. The Dutch page opens with the same section in the sidebar selected.

## Driving it with Orca browser

```bash
orca goto --page $P --url "http://localhost:$PORT/qf2odoo/workflow" --json
orca snapshot --page $P --interactive | grep -i nederlands     # note the ref, for example @e150
orca click --page $P --element @e150 --json                    # effects.url must be /nl/qf2odoo/workflow
orca eval --page $P --expression "document.documentElement.lang + ' ' + location.pathname" --json   # "nl /nl/qf2odoo/workflow"
orca screenshot --page $P
orca viewport --page $P --width 320 --height 720 --scale 2 --mobile --json
orca screenshot --page $P
```

Repeat from the Dutch page back to English with the **English** link.

## Gotchas

- An inline language link that points at the wrong twin is the most common break. `mint broken-links` only checks that the target exists, not that it is the twin.
- Check `html[lang]` after the switch: it must read `nl` on Dutch pages and `en` on English pages.
- The Orca viewport resets after the click; set 320px again before the mobile screenshot.
