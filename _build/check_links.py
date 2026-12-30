# -*- coding: utf-8 -*-
import os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slug = "china-robot-ipo-listing-channel"
pages = {"en": slug + ".html", "de": os.path.join("de", slug + ".html"), "ko": os.path.join("ko", slug + ".html")}
bad = []
for lg, p in pages.items():
    t = open(os.path.join(ROOT, p), encoding="utf-8-sig").read()
    for m in re.findall(r'href="([^"]+)"', t):
        if m.startswith("http") or m.startswith("#") or m.startswith("mailto"):
            continue
        rel = html.unescape(m).split("#")[0]
        if rel.endswith(".html"):
            target = os.path.normpath(os.path.join(os.path.dirname(os.path.join(ROOT, p)), rel))
            if not os.path.exists(target):
                bad.append((lg, rel))
print("dead links:", bad if bad else "none")
