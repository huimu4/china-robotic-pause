# -*- coding: utf-8 -*-
"""Sync German nav + language switcher + footer links across de/*.html."""
import os, re, io
import de_site as S

DE = S.DE
NAV_RE = re.compile(r'(?s)<nav class="main-nav".*?</nav>\s*(?:<div style="margin-left:12px;font-size:12px;[^"]*">.*?</div>)?')
FOOT_MAP = {
    "../history.html": "history.html",
    "../people.html": "people.html",
    "../companies.html": "companies.html",
    "../products.html": "products.html",
    "../articles.html": "articles.html",
    "../news.html": "news.html",
    "../about.html": "about.html",
    "../privacy.html": "privacy.html",
    "../terms.html": "terms.html",
    "../contact.html": "contact.html",
    "../database/index.html": "database/index.html",
    "../database/companies-directory.html": "database/companies-directory.html",
}

count = 0
for name in sorted(os.listdir(DE)):
    if not name.endswith(".html"):
        continue
    p = os.path.join(DE, name)
    s = io.open(p, encoding="utf-8").read()
    orig = s
    s = NAV_RE.sub(S.NAV_HTML, s, count=1)
    # footer + in-page links to German equivalents (only outside article bodies is hard; do globally for these paths)
    for a, b in FOOT_MAP.items():
        s = s.replace(f'href="{a}"', f'href="{b}"')
    # canonical active state: mark current page in nav
    if name != "index.html":
        s = s.replace(f'<li><a href="{name}">', f'<li><a href="{name}" class="active">', 1)
    if s != orig:
        io.open(p, "w", encoding="utf-8", newline="\n").write(s)
        count += 1
print("updated", count, "pages")