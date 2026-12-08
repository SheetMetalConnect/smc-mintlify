# Sidebar and page-to-page wayfinding

A reader finds a product's troubleshooting page without search: through the sidebar, the breadcrumb menu on mobile, and the prev/next links at the bottom of each page.

## Sub-features

- Left sidebar with one group per product, in the order set in `docs.json`.
- Active page highlighted in the sidebar.
- Breadcrumb bar with menu button at 320px (sidebar hidden).
- Prev/next links at the end of each page (for example **Next: Imported data**).
- "On this page" table of contents on desktop.

## How to get to it (user POV)

1. Open the overview.
2. In the sidebar, open **QF2Odoo > Overview**, then follow **Next** to the end of the group.
3. On a phone, tap the menu icon in the breadcrumb bar and pick **Troubleshooting**.

## Driving it with Orca browser

```bash
orca goto --page $P --url "http://localhost:$PORT/qf2odoo/overview" --json
orca snapshot --page $P --interactive | grep -iE "next:|previous|daily workflow"
orca click --page $P --element <ref of "Next: ..."> --json    # effects.url moves one page down the group
orca viewport --page $P --width 320 --height 720 --scale 2 --mobile --json
orca snapshot --page $P --interactive | head -40             # breadcrumb menu button and page title
orca screenshot --page $P
```

Check that the prev/next order matches the order in `docs.json` for both languages.

## Gotchas

- Local search is disabled until `mint login`; it shows "Run mint login in the cli to activate search". Do not log in to verify; test search on the pull request's Mintlify preview deployment.
- A page added to the English group but not to the Dutch group breaks prev/next order only in one language. `doctor.py` catches the missing twin.
- `sidebarTitle` overrides `title` in the sidebar. Check both when a title changes.
