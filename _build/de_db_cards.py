# -*- coding: utf-8 -*-
"""Render German database cards from data modules."""
import os, io, re, importlib, json
import de_site as S

META = json.load(open(os.path.join(os.path.dirname(__file__), "de_db_rest.json"), encoding="utf-8"))

NAV_FILES = ["index.html", "history.html", "people.html", "companies.html", "products.html",
             "articles.html", "news.html", "about.html", "search.html", "privacy.html",
             "terms.html", "contact.html"]

def fix(html):
    for f in NAV_FILES:
        html = html.replace(f'href="{f}"', f'href="../{f}"')
        html = html.replace(f'href="{f}#', f'href="../{f}#')
    html = html.replace('href="database/index.html"', 'href="index.html"')
    html = html.replace('href="database/companies-directory.html"', 'href="companies-directory.html"')
    html = html.replace('action="search.html"', 'action="../search.html"')
    html = html.replace('href="../ko/', 'href="../../ko/')
    html = html.replace('href="../sitemap.xml"', 'href="../../sitemap.xml"')
    for d in ("css", "js", "assets"):
        html = html.replace(f'href="../{d}/', f'href="../../{d}/')
        html = html.replace(f'src="../{d}/', f'src="../../{d}/')
    # any remaining plain root-level page referenced from the subdirectory
    def pref(m):
        attr, name = m.group(1), m.group(2)
        if "/" in name or name.startswith(".."):
            return m.group(0)
        return f'{attr}="../{name}"' if os.path.exists(os.path.join(S.DE, name)) else m.group(0)
    html = re.sub(r'(href|src)="([^"]+\.(?:html|xml))"', pref, html)
    return html

def render(items):
    n = 0
    for slug, name, cn, city, founded, sector, paras, prods, site in items:
        body = "\n".join(f"<p>{p}</p>" for p in paras)
        facts = [("Chinesischer Name", cn), ("Hauptsitz", city), ("Gegründet", founded)]
        rows = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in facts if v)
        site_html = f'<p><a class="btn-primary" target="_blank" rel="noopener noreferrer" href="{site}">Offizielle Website ↗</a></p>' if site else ""
        img = META.get(slug, {}).get("img", "")
        fig = ""
        if img:
            src = img.lstrip("./").replace("assets/", "../../assets/", 1)
            fig = f'<figure class="p-figure"><img src="{src}" alt="{name}" loading="lazy"><figcaption>{name} — Profil bei China Robotics Insider</figcaption></figure>'
        content = f"""{fig}
{body}
<h2>Kurzprofil</h2>
<table class="spec-table">{rows}</table>
{site_html}
<h2>Kernprodukte</h2>
{S.ul(prods)}
<p><a href="../../database/{slug}.html">Vollständiges Profil mit Finanzdaten und Lieferkette (EN) →</a></p>"""
        p = S.render(f"database/{slug}.html", f"{name} — Profil | China Robotics Insider",
                     paras[0][:150], f"Datenbank · {sector}", name, cn, content,
                     published="2026-12-13", modified="2026-12-13", schema="Organization", bc_name="companies")
        html = io.open(p, encoding="utf-8").read()
        io.open(p, "w", encoding="utf-8", newline="\n").write(fix(html))
        n += 1
    print("cards written", n)

if __name__ == "__main__":
    import sys
    mods = sys.argv[1:] or ["de_db_cards_a"]
    allitems = []
    for m in mods:
        allitems += importlib.import_module(m).ITEMS
    render(allitems)