# -*- coding: utf-8 -*-
"""Wire Korean database pages: fix ko internal links, add EN hreflang, update sitemap."""
import os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DB = "ko/database"
slugs = [os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(DB, "*.html"))]
companies = [s for s in slugs if s.startswith("company-")]
products = [s for s in slugs if s.startswith("product-")]
indexed = [s for s in slugs if not s.startswith("product-")]

# 1. ko/*.html: point to Korean database pages where they exist
changed = 0
for p in glob.glob("ko/*.html"):
    t = open(p, encoding="utf-8").read()
    n = t.replace('href="../database/', 'href="database/')
    if n != t:
        open(p, "w", encoding="utf-8", newline="\n").write(n)
        changed += 1
print("ko link rewrite files:", changed)

# 2. English database pages: add reciprocal hreflang ko
added = 0
for s in slugs:
    p = os.path.join("database", s + ".html")
    t = open(p, encoding="utf-8").read()
    if 'hreflang="ko"' in t:
        continue
    en = "https://www.robotichina.com/database/%s.html" % s
    ko = "https://www.robotichina.com/ko/database/%s.html" % s
    block = ('  <link rel="alternate" hreflang="en" href="%s">\n'
             '  <link rel="alternate" hreflang="ko" href="%s">\n'
             '  <link rel="alternate" hreflang="x-default" href="%s">\n' % (en, ko, en))
    m = re.search(r'(<link rel="alternate" type="application/rss\+xml"[^>]*>\n)', t)
    if m:
        t = t[:m.end()] + block + t[m.end():]
    else:
        m2 = re.search(r'(<link rel="canonical"[^>]*>\n)', t)
        t = t[:m2.end()] + block + t[m2.end():]
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    added += 1
print("EN hreflang added:", added)

# 3. sitemap: add 34 Korean database URLs (index, directory, 32 companies)
sm = open("sitemap.xml", encoding="utf-8").read()
new = ""
for s in ["index", "companies-directory"] + companies:
    url = "https://www.robotichina.com/ko/database/%s.html" % s
    if url in sm:
        continue
    new += ('  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-13</lastmod>\n'
            '    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n' % url)
if new:
    sm = sm.replace("</urlset>", new + "</urlset>")
    open("sitemap.xml", "w", encoding="utf-8", newline="\n").write(sm)
print("sitemap urls:", len(re.findall(r"<loc>", sm)))