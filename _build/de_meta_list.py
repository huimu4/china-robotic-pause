# -*- coding: utf-8 -*-
"""German pages whose description or title runs past the SERP window."""
import html
import re
from pathlib import Path

ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")

d200, t75 = [], []
for p in sorted((ROOT / "de").rglob("*.html")):
    rel = p.relative_to(ROOT)
    if "database" in rel.parts:
        continue
    s = p.read_text(encoding="utf-8", errors="ignore")
    if 'http-equiv="refresh"' in s:
        continue
    t = re.search(r"<title>([^<]*)</title>", s)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    tv = html.unescape(t.group(1)).strip() if t else ""
    dv = html.unescape(d.group(1)).strip() if d else ""
    n = str(rel).replace("\\", "/")
    if len(dv) > 200:
        d200.append((len(dv), n, dv))
    if len(tv) > 75:
        t75.append((len(tv), n, tv))

print("desc >200:", len(d200))
for L, n, d in sorted(d200, reverse=True):
    print("%3d  %-52s %s" % (L, n, d[:80]))
print("\ntitle >75:", len(t75))
for L, n, t in sorted(t75, reverse=True):
    print("%3d  %-52s %s" % (L, n, t))
