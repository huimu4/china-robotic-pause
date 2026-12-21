# -*- coding: utf-8 -*-
"""Length distribution of title/description on the de/ and ko/ site pages."""
import html
import re
from pathlib import Path

ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")

for lang in ("de", "ko"):
    base = ROOT / lang
    rows = []
    for p in sorted(base.rglob("*.html")):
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
        rows.append((str(rel).replace("\\", "/"), len(tv), len(dv)))
    over_d = [r for r in rows if r[2] > 175]
    no_d = [r for r in rows if r[2] < 40]
    over_t = [r for r in rows if r[1] > 70]
    print("%s: pages %d | desc>175 %d | desc<40 %d | title>70 %d"
          % (lang, len(rows), len(over_d), len(no_d), len(over_t)))
    for f, lt, ld in sorted(rows, key=lambda x: -x[2])[:6]:
        print("   %-46s T%d D%d" % (f, lt, ld))
