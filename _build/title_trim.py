# -*- coding: utf-8 -*-
"""Trim the site-name suffix from profile titles that run past the SERP cut.

Only the 60 hand-written titles ending in " | China Robotics Insider" are
touched, and only when the visible title is longer than 62 characters.
"""
import html
import re
from pathlib import Path

DB = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause\database")
SUFFIX = " | China Robotics Insider"

n = 0
for p in sorted(DB.glob("company-*.html")):
    s = p.read_bytes().decode("utf-8")
    m = re.search(r"<title>([\s\S]*?)</title>", s)
    if not m:
        continue
    raw = m.group(1)
    vis = html.unescape(raw).strip()
    if len(vis) <= 62 or not vis.endswith(SUFFIX):
        continue
    new = vis[: -len(SUFFIX)].strip()
    if len(new) > 70:
        continue
    s = s[:m.start(1)] + new.replace("&", "&amp;") + s[m.end(1):]
    s = re.sub(r'(<meta property="og:title" content=")[^"]*(")',
               lambda mm: mm.group(1) + new.replace("&", "&amp;").replace('"', "&quot;") + mm.group(2),
               s, count=1)
    p.write_bytes(s.encode("utf-8"))
    n += 1

print("titles trimmed:", n)
