# Feature map

Real reader journeys on docs.sheetmetalconnect.com. Each file says what the reader does, how to get there, how to drive it in Orca's browser, and what tends to break.

| Feature | File | Drive it when the change touches |
|---|---|---|
| EN and NL navigation | `en-nl-navigation.md` | Always |
| Sidebar and page-to-page wayfinding | `sidebar-wayfinding.md` | `docs.json` navigation, page titles, `sidebarTitle`, new or moved pages |
| Diagrams, tables and tabs on mobile | `diagrams-tables-mobile.md` | Mermaid blocks, Markdown tables, `Tabs`, `Steps` |
| Product cards and screenshots | `cards-and-screenshots.md` | `Card`, `Columns`, `CardGroup`, `Frame`, anything in `images/` |

Every journey runs at desktop (1440 x 900) and at 320px mobile, in English and in Dutch.
