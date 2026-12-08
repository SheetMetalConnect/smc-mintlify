---
name: Sheet Metal Connect integration docs
description: >-
  Read-mode documentation surface for docs.sheetmetalconnect.com, built on the
  Mintlify "mint" theme. Brand color comes only from docs.json; type, radius
  and spacing come from the theme defaults as rendered, with no custom CSS in
  this repo. English pages live at the root, Dutch pages mirror them under nl/.
colors:
  # docs.json "colors"
  primary: "#247EAA"
  light: "#47B5E2"
  dark: "#6658A3"
  # images/smc-favicon.svg gradient stops (the favicon docs.json points to)
  mark-gradient-start: "#47B5E2"
  mark-gradient-mid: "#5C7BC8"
  mark-gradient-end: "#6658A3"
typography:
  # Not configured in docs.json ("fonts" is absent). Values below are the mint
  # theme defaults as rendered by `mint dev` (CLI 4.3.146) on 2026-12-08.
  page-title:
    fontFamily: Inter
    fontSize: 36px
    fontWeight: 600
  body:
    fontFamily: Inter
    fontSize: 18px
    lineHeight: 28px
rounded:
  # Rendered radius of mint theme components; nothing overridden in this repo.
  card: 16px
  callout: 16px
  frame: 16px
spacing:
  # Rendered padding of mint theme components; nothing overridden in this repo.
  callout: 16px 20px
  frame: 8px
components:
  card:
    rounded: "{rounded.card}"
    iconColor: "{colors.primary}"
  callout:
    rounded: "{rounded.callout}"
    padding: "{spacing.callout}"
  frame:
    rounded: "{rounded.frame}"
    padding: "{spacing.frame}"
  link:
    lightModeAccent: "{colors.primary}"
    darkModeAccent: "{colors.light}"
---

# Sheet Metal Connect integration docs

## Overview

`docs.sheetmetalconnect.com` is a **Read** surface. People open it to find out what an integration does, follow a daily workflow, check settings or fix a problem. They are shop staff, Odoo users and integrators, often on a laptop beside the system they are working in, sometimes on a phone on the shop floor. Nothing on this site sells. Every design decision serves finding the right page and reading it without friction.

The site is plain Mintlify: theme `mint`, configuration in `docs.json`, MDX pages, no custom CSS, no custom JavaScript and no `snippets/` components. That is the system lock. Look and feel change only through `docs.json` keys and built-in Mintlify components. A request that needs a `.css` or `.js` file, a custom React snippet or a theme switch is a design change and needs Luke's go first.

Two languages ship side by side. English pages sit at the repo root, Dutch pages mirror them one to one under `nl/`. The language switcher in the navbar and the inline language link near the top of each page are the two ways a reader crosses over.

## Colors

All brand color comes from `docs.json`:

| Token | Value | Where Mintlify uses it |
|---|---|---|
| `primary` | `#247EAA` | Accent in light mode: active nav item, links, card icons |
| `light` | `#47B5E2` | Accent in dark mode |
| `dark` | `#6658A3` | Hover and pressed accent states |

The favicon (`images/smc-favicon.svg`) draws a gradient from `#47B5E2` through `#5C7BC8` to `#6658A3`. The navbar logo is loaded from `sheetmetalconnect.com/brand/modern/` (light and dark variants), so its colors are owned by the main site, not by this repo.

Callout colors (Note, Warning, Info) and neutrals are Mintlify defaults. Do not restyle them.

`favicon.svg` and `logo/light.svg` / `logo/dark.svg` at the repo root are leftovers from the Mintlify starter kit (green `#0C8C5E` / `#18E299`). `docs.json` does not reference them. They are not brand tokens and must not be copied into new pages.

## Typography

`docs.json` sets no `fonts` key, so the mint theme default applies: Inter for headings and body. As rendered, the page title is 36px at weight 600 and body text is 18px on a 28px line height. Do not add a `fonts` key or a font file without a design decision.

Inside pages:

- Sentence case for every heading (`AGENTS.md`).
- One `#`-level title per page comes from the frontmatter `title`; start body headings at `##`.
- **Bold** for UI labels the reader clicks (`Click **Settings**`), `code` for file names, paths, commands, model names and field technical names.
- No headings that only say "Overview" or "Introduction" in the body. The frontmatter `sidebarTitle` handles short sidebar labels.

## Layout

Mintlify owns the layout: navbar, left sidebar, content column, right "On this page" table of contents, prev/next footer. The repo does not override any of it.

Navigation is defined once per language in `docs.json` under `navigation.languages`. Each product has the same group in both languages:

- `Get started` / `Aan de slag`
- `QF2Odoo`, `Odoo UNS Connector`, `QF2Oseon`, `QF2UNS`, `Oseon2UNS` (product names stay untranslated)
- `Legal` / `Juridisch`

Page order inside a group follows the reader's path: overview, then workflow, then reference (imported data, settings, external stock), then troubleshooting last.

At 320px the sidebar collapses behind the breadcrumb menu, tables scroll inside their own container, and Mermaid diagrams scale to the column width. The page itself must never scroll sideways.

## Elevation & Depth

Flat. Cards, callouts and frames separate themselves with a hairline border and a light tint, not with shadows. Do not add shadows, glows or gradients to content.

## Shapes

Rounded corners come from the theme: cards, callouts and frames render at 16px. Mermaid diagram nodes are square. Do not mix in other radii.

## Components

Only Mintlify built-ins, in this order of use across the current pages:

| Component | Use it for |
|---|---|
| `Steps` / `Step` | Any procedure the reader performs in order. One action per step. |
| `Card` inside `Columns` or `CardGroup` | Choosing between products or between starting situations. Every card has `title`, `icon` and `href`, and one short sentence. |
| Mermaid fenced block | Data flow and process flow between systems. Short node labels, top-down. |
| `Note` | Context the reader should know but can skip. |
| `Frame` | Screenshots from QuotationFactory, Odoo or a UNS view. Always with a caption or surrounding text that names what is shown. |
| `Tabs` / `Tab` | Alternatives the reader picks one of (for example single part versus assembly). |
| `Warning` | Something that loses data or breaks an integration if ignored. Rare. |
| `Info` | Neutral side facts. Rare. |
| Markdown table | Field mappings and settings references. |

Craft rules:

- Every screenshot exists in an EN and an NL variant (`images/*-en.png`, `images/*-nl.png`) and the Dutch page uses the Dutch one.
- Screenshots are an `<img src="..." alt="..." />` inside `Frame`, and every image has meaningful alt text in the page's own language.
- Icons are Font Awesome names as Mintlify accepts them. Product cards use the same icon in both languages: `file-invoice` for QF2Odoo, `industry` for the Odoo UNS Connector and QF2Oseon, `diagram-project` for QF2UNS and Oseon2UNS.
- Tables stay narrow: two or three columns, short cells. Long explanations go in prose below the table.
- No HTML beyond `<img>` inside `Frame`, no inline `style`, no custom `className` on content.

## Do's and Don'ts

**Do**

- Change colors, navigation, footer and SEO only in `docs.json`, then run `mint validate`.
- Add or change an English page and its `nl/` twin in the same pull request, and add both to `docs.json` in the same position.
- Keep the inline language link (`[Nederlands](/nl/...)` / `[English](/...)`) pointing at the twin page.
- Use the same filename and folder under `nl/` as the English page. Translate titles and body, not slugs.
- Check every changed page at desktop and at 320px before merging (see `.agents/skills/verify-smc-mintlify/SKILL.md`).
- Write infrastructure references as `${VAR}` placeholders, never a real host, IP or port.

**Don't**

- Don't add `.css`, `.js` or `snippets/` files, or change `theme`, without Luke's go.
- Don't publish an English page without its Dutch twin, or the other way round.
- Don't name a client, a client's system or a client's data anywhere on this site.
- Don't push to `main`. Mintlify deploys `main` to production on every push; all changes go through a pull request.
- Don't use the starter-kit green from `favicon.svg` or `logo/`.
- Don't put marketing copy, pricing or calls to action on a docs page. Link to `sheetmetalconnect.com` instead.
