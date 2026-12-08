---
name: verify-smc-mintlify
description: >-
  Launch the docs.sheetmetalconnect.com Mintlify preview locally, check it, drive
  the changed pages in English and Dutch at desktop and 320px in Orca's browser,
  keep screenshot evidence and stop only the preview you started. Use before
  opening or approving any pull request that touches docs.json, an .mdx page,
  an image, or DESIGN.md in this repo. Triggers: "verify the docs", "check the
  Mintlify preview", "does the nl page work", "test this docs change".
---

# Verify smc-mintlify

Run all five phases in order from the repo root. Each phase lists the command, what counts as a pass, and what to record. Read `DESIGN.md` first: it is the rule set the Drive phase checks against.

Never push to `main`. Mintlify deploys `main` to production on every push.

## 0. Setup

```bash
EV="${EVIDENCE_DIR:-${TMPDIR:-/tmp}/verify-smc-mintlify/$(date +%Y%m%d-%H%M%S)}"
PORT="${PORT:-3333}"
mkdir -p "$EV"
lsof -nP -iTCP:"$PORT" -sTCP:LISTEN   # must print nothing; pick another PORT if it does
```

Keep evidence outside the repo so it never lands in a commit. Use a free port: another agent may already run a preview on 3000.

Requirements: Node 20 or newer and network access for `npx`. No global install and no Mintlify login are needed for preview, validate and broken links. The `mint` package is the current CLI; `mintlify` is the old name.

## 1. Launch

```bash
nohup npx --yes mint@latest dev --no-open --port "$PORT" > "$EV/mint-dev.log" 2>&1 &
echo $! > "$EV/mint-dev.pid"
for i in $(seq 1 90); do
  curl -s -o /dev/null -w '%{http_code}' "http://localhost:$PORT/" | grep -q 200 && break
  sleep 2
done
curl -s -o /dev/null -w 'root=%{http_code}\n' "http://localhost:$PORT/"
```

Pass: `root=200` and the log shows `local → http://localhost:$PORT`. The first run downloads the Mintlify client and can take a minute or two.

## 2. Doctor

```bash
python3 -m json.tool docs.json > /dev/null && echo docs.json-ok
npx --yes mint@latest validate        # exit 0: "build passed", "validation passed"
npx --yes mint@latest broken-links    # exit 0: "no broken links found"
python3 .agents/skills/verify-smc-mintlify/scripts/doctor.py --base "http://localhost:$PORT"
```

`doctor.py` checks that every navigation page has an `.mdx` file, that English and `nl/` navigation match one to one, and that every route returns HTTP 200. All four commands must exit 0.

Console and network errors are checked per page in the Drive phase.

## 3. Drive

Pick the features from `features/README.md` that the change touches. Always run **EN and NL navigation** (`features/en-nl-navigation.md`). Drive the pages in Orca's embedded browser (`orca` CLI, see the `orca-cli` skill, `references/browser`):

```bash
orca tab create --url "http://localhost:$PORT/<changed-page>" --json   # keep result.browserPageId as P
orca capture start --page $P --json
orca reload --page $P --json && orca wait --page $P --load load --json
orca viewport --page $P --width 1440 --height 900 --json
orca screenshot --page $P                      # copy the printed PNG into $EV
orca console --page $P --limit 100 --json > "$EV/console-<page>.json"
orca network --page $P --limit 300 --json > "$EV/network-<page>.json"
```

Then at mobile width:

```bash
orca viewport --page $P --width 320 --height 720 --scale 2 --mobile --json
orca eval --page $P --expression "document.documentElement.scrollWidth > innerWidth" --json   # must be false
orca screenshot --page $P
```

`viewport` resets on every navigation, so set it again after each `goto` or link click.

Pass, per driven page:

- Console has no `error` entries. The `Connected to Socket.io` warning is the dev server's live reload and is expected.
- Network has no status 400 or higher.
- No sideways page scroll at 320px. Tables may scroll inside their own container.
- The page follows `DESIGN.md`: only built-in components, EN and NL images match the page language, no client names.

## 4. Evidence

Keep in `$EV`:

- at least one desktop and one 320px screenshot per driven page, named `<lang>-<page>-<desktop|320>.png`;
- the console and network JSON per page;
- `mint-dev.log`.

Then run the repo-wide gates and record their output:

```bash
python3 -c "import re,sys,yaml; t=open('DESIGN.md').read(); yaml.safe_load(re.match(r'^---\n(.*?)\n---\n', t, re.S).group(1)); print('DESIGN.md frontmatter ok')"
python3 /Users/luke/.orca/bots/reach/scripts/reach-gate.py diff . origin/main
```

Both must exit 0. Without PyYAML, use `npx --yes js-yaml` on the extracted frontmatter instead. The reach gate path exists only on Luke's machine; elsewhere, skip it and say so in the report.

Report the exact commands, their exit codes, and the evidence paths.

## 5. Cleanup

```bash
PID=$(cat "$EV/mint-dev.pid")
pkill -P "$PID" 2>/dev/null; kill "$PID" 2>/dev/null
sleep 2; lsof -nP -iTCP:"$PORT" -sTCP:LISTEN || echo "port $PORT free"
ls "$EV"
```

Stop only the PID you started and its children. Never `pkill -f mint` or kill a process on another port: other agents may run their own preview. Close the Orca tab you opened (`orca tab close --page $P --json`). Leave `$EV` in place; it is the proof.

## Gotchas

- **Search needs a login.** In local preview the search box shows "Run mint login in the cli to activate search". Do not log in for verification; check wayfinding through the sidebar, breadcrumbs and prev/next links instead, and verify search on the Mintlify preview deployment of the pull request.
- **`nl` uses `groups`, `en` uses `pages`.** Both shapes are valid in `docs.json`; `doctor.py` reads both. Do not "fix" one to match the other in a verification run.
- **Starter files.** `favicon.svg` and `logo/` are unused starter-kit files. The live favicon is `images/smc-favicon.svg`; the logo loads from `sheetmetalconnect.com`.
- **`DESIGN.md` is excluded from the site** through `.mintignore`. Keep it there, or Mintlify publishes it as a page.
- **Edits during a run cause 500s.** `mint dev` rebuilds on every file change (the log prints `Rebuilding...`), and routes return HTTP 500 until it prints `preview ready` again. Finish editing, wait for `preview ready`, then run Doctor.
- **Dark mode by default.** Orca's browser renders the dark theme. Check the light theme too when a change touches colors or images, through the theme toggle in the navbar.
