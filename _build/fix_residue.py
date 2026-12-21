# -*- coding: utf-8 -*-
"""Clean artifacts left by the profile generator.

1. "Beijing, China, China" / "in China, China" -> one China
2. "Northern Precision (北特科技) (北特科技)" -> single Chinese name
3. og:title follows <title> (older pages still say "Name — Company Profile")

Applies to every company profile in the English tree, including the five
0-second redirect stubs, because the same text sits in their FAQ blocks.
"""
import re
from pathlib import Path

ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")
DB = ROOT / "database"

n1 = n2 = n3 = 0
for p in sorted(DB.glob("company-*.html")):
    s = p.read_bytes().decode("utf-8")
    o = s
    s, k1 = re.subn(r"China,\s*China", "China", s)
    s, k2 = re.subn(r"\(([^()<>]{2,24})\) \(\1\)", r"(\1)", s)
    tm = re.search(r"<title>([\s\S]*?)</title>", s)
    if tm:
        title = tm.group(1).strip()
        s, k3 = re.subn(r'(<meta property="og:title" content=")[^"]*(")',
                        lambda m: m.group(1) + title.replace("&", "&amp;").replace('"', "&quot;") + m.group(2),
                        s, count=1)
    if s != o:
        p.write_bytes(s.encode("utf-8"))
    n1 += k1
    n2 += k2
    n3 += k3 if tm else 0

print("China,China fixed:", n1, "| duplicated cn name fixed:", n2, "| og:title synced:", n3)
