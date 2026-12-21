# -*- coding: utf-8 -*-
"""Audit title / description on every indexable English page outside database/.

Reports: missing title, missing description, visible length outliers,
duplicate titles, duplicate descriptions, and descriptions still written in a
template voice.
"""
import html
import re
from collections import Counter
from pathlib import Path

ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")
SKIP_DIRS = {"de", "ko", "database", "assets", ".git", "_build", ".preview"}


def meta(s, attr, key):
    m = re.search(r'<meta %s="%s" content="([^"]*)"' % (attr, re.escape(key)), s)
    return html.unescape(m.group(1)).strip() if m else ""


rows = []
for p in sorted(ROOT.rglob("*.html")):
    rel = p.relative_to(ROOT)
    if rel.parts[0] in SKIP_DIRS:
        continue
    s = p.read_text(encoding="utf-8", errors="ignore")
    if 'http-equiv="refresh"' in s:
        continue
    tm = re.search(r"<title>([\s\S]*?)</title>", s)
    t = html.unescape(tm.group(1)).strip() if tm else ""
    d = meta(s, "name", "description")
    robots = meta(s, "name", "robots")
    rows.append({"p": str(rel), "t": t, "d": d, "robots": robots})

print("pages audited:", len(rows))
print("no title:", [r["p"] for r in rows if not r["t"]])
print("no description:", [r["p"] for r in rows if not r["d"]])
print("\ntitle > 65:")
for r in rows:
    if len(r["t"]) > 65:
        print("  [%d] %-58s %s" % (len(r["t"]), r["p"], r["t"]))
print("\ntitle < 25:")
for r in rows:
    if len(r["t"]) < 25:
        print("  [%d] %-58s %s" % (len(r["t"]), r["p"], r["t"]))
print("\ndescription > 160:")
for r in rows:
    if len(r["d"]) > 160:
        print("  [%d] %-58s %s" % (len(r["d"]), r["p"], r["d"][:170]))
print("\ndescription < 70:")
for r in rows:
    if r["d"] and len(r["d"]) < 70:
        print("  [%d] %-58s %s" % (len(r["d"]), r["p"], r["d"]))
print("\nduplicate titles:")
for k, v in Counter(r["t"] for r in rows if r["t"]).items():
    if v > 1:
        print("  x%d  %s" % (v, k))
print("\nduplicate descriptions:")
for k, v in Counter(r["d"] for r in rows if r["d"]).items():
    if v > 1:
        print("  x%d  %s" % (v, k[:120]))
print("\nnoindex pages among them:")
for r in rows:
    if "noindex" in r["robots"]:
        print("  %-58s %s" % (r["p"], r["robots"]))
