# -*- coding: utf-8 -*-
"""Add any ko/*.html page missing from sitemap.xml, using its declared datePublished."""
import glob, json, os, re

SITE = "https://www.robotichina.com"
SKIP = {"china-agibot-vs-unitree.html"}  # noindex redirect stub
p = "sitemap.xml"
c = open(p, encoding="utf-8").read()
have = set(re.findall(r"<loc>([^<]+)</loc>", c))
add = []
for f in sorted(glob.glob("ko/*.html")):
    name = os.path.basename(f)
    if name in SKIP:
        continue
    url = SITE + "/ko/" + name
    if url in have:
        continue
    html = open(f, encoding="utf-8").read()
    m = re.search(r'"datePublished":\s*"(\d{4}-\d{2}-\d{2})"', html)
    date = m.group(1) if m else "2026-12-13"
    add.append("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n"
               "    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>" % (url, date))
if add:
    c = c.replace("</urlset>", "\n".join(add) + "\n</urlset>")
    open(p, "w", encoding="utf-8", newline="\n").write(c)
print("added", len(add), "total", len(re.findall(r"<loc>", c)))