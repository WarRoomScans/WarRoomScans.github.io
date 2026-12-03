#!/usr/bin/env python3
"""Add a tape to the site.

Usage: python3 tools/publish.py daily|sunday YYYY-MM-DD path/to/tape.html "Title" "One-line description"

Copies the page to <kind>/<date>/index.html, adds the noindex, title and
description tags the Discord post uses, and records it in tapes.json for the
archive page. Commit and push afterwards; the GitHub Action posts the link.
"""
import html, json, pathlib, re, sys

kind, date, src, title, desc = sys.argv[1:6]
assert kind in ("daily", "sunday"), "kind must be daily or sunday"
assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", date), "date must be YYYY-MM-DD"
root = pathlib.Path(__file__).resolve().parent.parent
page = pathlib.Path(src).read_text(encoding="utf-8")

tags = (
    '<meta name="robots" content="noindex,nofollow">'
    f'<meta name="tape:title" content="{html.escape(title, quote=True)}">'
    f'<meta name="description" content="{html.escape(desc, quote=True)}">'
)
page = re.sub(r'<meta name="(robots|tape:title|description)"[^>]*>', "", page)
if "<head>" in page:
    page = page.replace("<head>", "<head>" + tags, 1)
else:
    page = tags + page

out = root / kind / date / "index.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(page, encoding="utf-8")

mf = root / "tapes.json"
items = json.loads(mf.read_text()) if mf.exists() else []
items = [i for i in items if not (i["kind"] == kind and i["date"] == date)]
items.append({"kind": kind, "date": date, "title": title, "desc": desc, "path": f"{kind}/{date}/"})
items.sort(key=lambda i: i["date"], reverse=True)
mf.write_text(json.dumps(items, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {out.relative_to(root)} and tapes.json ({len(items)} tapes)")
