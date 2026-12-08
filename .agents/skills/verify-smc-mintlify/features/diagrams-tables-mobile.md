# Diagrams, tables and tabs on mobile

A reader on a phone follows a process diagram and reads a field mapping table.

## Sub-features

- Mermaid flow diagrams (every fenced code block in this repo is a Mermaid block) with zoom and pan controls.
- Markdown tables for field mappings and settings.
- `Tabs` for alternatives, for example single part versus assembly on **QF2Odoo > Imported data**.
- `Steps` for procedures.

## How to get to it (user POV)

1. On a phone, open **QF2Odoo > Daily workflow** and scroll to the flow diagram.
2. Open **QF2Odoo > Imported data** and read the mapping tables.

## Driving it with Orca browser

```bash
orca goto --page $P --url "http://localhost:$PORT/nl/qf2odoo/workflow" --json
orca wait --page $P --load load --json
orca viewport --page $P --width 320 --height 720 --scale 2 --mobile --json
orca eval --page $P --expression "(()=>{const s=[...document.querySelectorAll('#content-area svg[id^=mermaid]')];s[0]&&s[0].scrollIntoView();return JSON.stringify({diagrams:s.map(x=>Math.round(x.getBoundingClientRect().width)),pageOverflow:document.documentElement.scrollWidth>innerWidth})})()" --json
orca screenshot --page $P

orca goto --page $P --url "http://localhost:$PORT/qf2odoo/imported-data" --json
orca viewport --page $P --width 320 --height 720 --scale 2 --mobile --json
orca eval --page $P --expression "document.documentElement.scrollWidth > innerWidth" --json   # false
orca scroll --page $P --direction down --amount 900 --json
orca screenshot --page $P
```

Pass: diagrams fit the column (about 280px wide at 320px), `pageOverflow` is false, node labels are readable in the screenshot.

## Gotchas

- Wide tables (three columns or more) render wider than the viewport but scroll inside Mintlify's own scroll container, so the page does not scroll sideways. The third column is then off-screen; keep tables to two or three short columns.
- Long Mermaid labels wrap into tall nodes at 320px. Keep labels short.
- Diagrams render client-side; wait for load before measuring or the `svg` list is empty.
