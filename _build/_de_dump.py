# -*- coding: utf-8 -*-
"""Dump the German over-long descriptions next to their English counterpart."""
import html
import re
from pathlib import Path

ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")


def desc(p):
    s = p.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r'<meta name="description" content="([^"]*)"', s)
    return html.unescape(m.group(1)).strip() if m else ""


for p in sorted((ROOT / "de").rglob("*.html")):
    if "database" in p.relative_to(ROOT).parts:
        continue
    d = desc(p)
    if len(d) <= 200:
        continue
    en = ROOT / p.name
    print("### %s  [%d]" % (p.name, len(d)))
    print("DE: " + d)
    if en.exists():
        e = desc(en)
        print("EN: " + e)
    print()
