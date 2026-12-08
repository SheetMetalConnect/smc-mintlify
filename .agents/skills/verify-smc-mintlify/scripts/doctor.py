#!/usr/bin/env python3
"""Doctor checks for the smc-mintlify docs preview.

Reads docs.json, then checks that:
  1. docs.json parses as JSON;
  2. every English page has a Dutch twin under nl/ and the other way round;
  3. every page listed in navigation has an .mdx file;
  4. every navigation route returns HTTP 200 from the running preview.

Usage:
  python3 .agents/skills/verify-smc-mintlify/scripts/doctor.py [--base http://localhost:3333] [--repo .]

Exit 0 when every check passes, 1 when any fails, 2 on usage errors.
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path


def collect_pages(node, out: list[str]) -> None:
    if isinstance(node, str):
        out.append(node)
    elif isinstance(node, list):
        for item in node:
            collect_pages(item, out)
    elif isinstance(node, dict):
        for key in ("pages", "groups", "tabs", "anchors"):
            if key in node:
                collect_pages(node[key], out)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", default="http://localhost:3333")
    parser.add_argument("--repo", default=".")
    parser.add_argument("--skip-http", action="store_true", help="Only run the static checks")
    args = parser.parse_args()

    repo = Path(args.repo)
    docs_json = repo / "docs.json"
    if not docs_json.is_file():
        print(f"ERROR: {docs_json} not found", file=sys.stderr)
        return 2

    fails: list[str] = []
    try:
        config = json.loads(docs_json.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"FAIL docs.json does not parse: {exc}")
        return 1
    print("ok   docs.json parses")

    languages = config.get("navigation", {}).get("languages", [])
    pages: list[str] = []
    for lang in languages:
        collect_pages(lang, pages)
    print(f"ok   {len(pages)} navigation pages across {len(languages)} languages")

    en = {p for p in pages if not p.startswith("nl/")}
    nl = {p[3:] for p in pages if p.startswith("nl/")}
    for page in sorted(en - nl):
        fails.append(f"parity: English page '{page}' has no nl/{page}")
    for page in sorted(nl - en):
        fails.append(f"parity: Dutch page 'nl/{page}' has no English twin")
    if en == nl:
        print("ok   EN and nl/ navigation are one-to-one")

    for page in pages:
        if not (repo / f"{page}.mdx").is_file() and not (repo / f"{page}.md").is_file():
            fails.append(f"missing-file: navigation lists '{page}' but {page}.mdx does not exist")

    if not args.skip_http:
        bad: list[str] = []
        for page in pages:
            url = f"{args.base.rstrip('/')}/{page}"
            try:
                with urllib.request.urlopen(url, timeout=60) as resp:
                    status = resp.status
            except urllib.error.HTTPError as exc:
                status = exc.code
            except (urllib.error.URLError, TimeoutError) as exc:
                status = f"unreachable ({exc})"
            if status != 200:
                bad.append(f"http: {url} returned {status}")
        fails.extend(bad)
        if not bad:
            print(f"ok   {len(pages)} routes return HTTP 200 from {args.base}")

    if fails:
        print(f"FAIL ({len(fails)})")
        for item in fails:
            print(f"  - {item}")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
