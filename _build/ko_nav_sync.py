# -*- coding: utf-8 -*-
"""Sync the Korean site nav across every ko/ page."""
import os, re, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ko_site import NAV_HTML, KO

pat = re.compile(r'<nav class="main-nav">.*?</nav>', re.S)
total = 0
changed = 0
for p in sorted(glob.glob(os.path.join(KO, "*.html"))):
    t = open(p, encoding="utf-8").read()
    total += 1
    new, n = pat.subn(NAV_HTML, t)
    if n != 1:
        print("WARN", os.path.basename(p), "nav blocks:", n)
        continue
    if new != t:
        open(p, "w", encoding="utf-8", newline="\n").write(new)
        changed += 1
print(f"{total} pages scanned, {changed} rewritten")