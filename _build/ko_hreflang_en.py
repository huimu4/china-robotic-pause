# -*- coding: utf-8 -*-
"""Add reciprocal hreflang (en / ko / de-if-exists / x-default) to root English pages."""
import os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

BASE = "https://www.robotichina.com/"
changed, skipped, noidx = [], [], []

for path in sorted(glob.glob("*.html")):
    name = os.path.basename(path)
    if name == "search.html":
        continue
    ko_path = os.path.join("ko", name)
    if not os.path.exists(ko_path):
        continue
    with open(path, encoding="utf-8") as f:
        html = f.read()
    if 'hreflang="ko"' in html:
        skipped.append(name)
        continue
    if re.search(r'<meta[^>]+name="robots"[^>]+noindex', html, re.I):
        noidx.append(name)
        continue

    lines = ['<link rel="alternate" hreflang="en" href="%s%s">' % (BASE, name),
             '<link rel="alternate" hreflang="ko" href="%s%s%s">' % (BASE, "ko/", name)]
    if os.path.exists(os.path.join("de", name)):
        lines.append('<link rel="alternate" hreflang="de" href="%s%s%s">' % (BASE, "de/", name))
    lines.append('<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE, name))
    block = "\n".join(lines) + "\n"

    m = re.search(r'^.*application/rss\+xml.*$', html, re.M)
    if m:
        pos = m.end() + 1
    else:
        m2 = re.search(r'^.*rel="canonical".*$', html, re.M)
        if not m2:
            print("NO ANCHOR:", name)
            continue
        pos = m2.end() + 1
    html = html[:pos] + block + html[pos:]
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(html)
    changed.append(name)

print("updated %d" % len(changed))
print("already had ko hreflang: %d" % len(skipped))
print("noindex skipped: %s" % (noidx or "-"))