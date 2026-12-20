# -*- coding: utf-8 -*-
"""sitemap_trade_i18n.py — add the ten German/Korean category URLs, refresh the five English ones."""
import re

PATH = "sitemap.xml"
SLUGS = ["harmonic-reducers", "planetary-roller-screws", "force-torque-sensors",
         "dexterous-hands", "integrated-joint-modules"]
TODAY = "2026-12-20"

url = "<url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>0.8</priority>\n  </url>"

with open(PATH, encoding="utf-8") as f:
    s = f.read()

before = s.count("<loc>")

for lang in ("de", "ko"):
    anchor = url % ("https://www.robotichina.com/%s/trade.html" % lang, TODAY)
    # anchor may carry a different lastmod; match the block by loc only
    m = re.search(r'<url>\s*<loc>https://www\.robotichina\.com/%s/trade\.html</loc>.*?</url>' % lang, s, re.S)
    if not m:
        print("anchor missing for", lang)
        continue
    if any(("https://www.robotichina.com/%s/trade/%s.html" % (lang, sl)) in s for sl in SLUGS):
        print("already present:", lang)
        continue
    add = "\n  " + "\n  ".join(url % ("https://www.robotichina.com/%s/trade/%s.html" % (lang, sl), TODAY) for sl in SLUGS)
    s = s[:m.end()] + add + s[m.end():]
    print("added 5 for", lang)

# refresh lastmod on the English category pages
for sl in SLUGS:
    pat = re.compile(r'(<loc>https://www\.robotichina\.com/trade/%s\.html</loc>\s*<lastmod>)[^<]*(</lastmod>)' % sl)
    s, n = pat.subn(r"\g<1>%s\g<2>" % TODAY, s)
    if n != 1:
        print("warn: lastmod not refreshed for", sl, n)

with open(PATH, "w", encoding="utf-8", newline="\n") as f:
    f.write(s)

print("loc: %d -> %d" % (before, s.count("<loc>")))
