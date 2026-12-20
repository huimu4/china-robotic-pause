#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
nav_rebuild.py — 把全站一级导航换成五项结构（Home / Atlas / Insights / Trade / About）。
只改 <nav class="main-nav"> 块，不动 URL、不动正文。幂等：重复执行结果一致。

用法：
  python _build/nav_rebuild.py            # 英文站
  python _build/nav_rebuild.py de ko      # 德/韩站
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

LABELS = {
    "en": {"Home": "Home", "Atlas": "Atlas", "Insights": "Insights", "Trade": "Trade", "About": "About"},
    "de": {"Home": "Start", "Atlas": "Atlas", "Insights": "Analysen", "Trade": "Handel", "About": "Über uns"},
    "ko": {"Home": "홈", "Atlas": "아틀라스", "Insights": "인사이트", "Trade": "트레이드", "About": "소개"},
}

ABOUT_PAGES = {"about.html", "history.html", "contact.html", "privacy.html", "terms.html"}
ATLAS_PAGES = {"atlas.html", "companies.html", "people.html", "products.html"}
TRADE_PAGES = {"trade.html"}


def target_for(rel_parts):
    name = rel_parts[-1]
    if name in ("index.html",) and len(rel_parts) == 1:
        return "Home"
    if name in ATLAS_PAGES:
        return "Atlas"
    if name in TRADE_PAGES or rel_parts[0] == "trade":
        return "Trade"
    if name in ABOUT_PAGES:
        return "About"
    if name in ("search.html", "404.html"):
        return ""
    if rel_parts[0] == "database":
        return "Atlas"
    return "Insights"


def build_nav(prefix, lang, active):
    L = LABELS[lang]
    items = [
        ("Home", f"{prefix}index.html"),
        ("Atlas", f"{prefix}atlas.html"),
        ("Insights", f"{prefix}articles.html"),
        ("Trade", f"{prefix}trade.html"),
        ("About", f"{prefix}about.html"),
    ]
    lis = []
    for key, href in items:
        cls = ' class="active"' if key == active else ""
        lis.append(f'        <li><a href="{href}"{cls}>{L[key]}</a></li>')
    return (
        '<nav class="main-nav" aria-label="Primary">\n'
        "      <ul>\n"
        + "\n".join(lis) + "\n"
        '        <li class="nav-search">\n'
        f'          <form class="search-form" action="{prefix}search.html" method="get" role="search">\n'
        '            <input type="search" name="q" placeholder="Search…" aria-label="Search this site">\n'
        "          </form>\n"
        "        </li>\n"
        "      </ul>\n"
        "    </nav>"
    )


def iter_pages(base, lang):
    """只遍历本语言自己的页面，绝不跨语言目录。"""
    if lang == "en":
        for p in sorted(base.glob("*.html")):
            yield p, base, p.relative_to(base)
        for sub in ("database", "trade"):
            d = base / sub
            if d.exists():
                for p in sorted(d.rglob("*.html")):
                    yield p, base, p.relative_to(base)
    else:
        for p in sorted(base.rglob("*.html")):
            yield p, base, p.relative_to(base)


NAV_RE = re.compile(r'<nav[^>]*>[\s\S]*?</nav>')


def replace_nav(html, new_nav):
    """替换主菜单：以块内含 nav-search 为判据，兼容早期无 class 的 <nav>。"""
    done = [False]

    def repl(m):
        if not done[0] and "nav-search" in m.group(0):
            done[0] = True
            return new_nav
        return m.group(0)

    return NAV_RE.sub(repl, html)


def process_tree(base, lang):
    changed = skipped = 0
    for p, root, rel in iter_pages(base, lang):
        parts = rel.as_posix().split("/")
        depth = len(parts) - 1
        prefix = "../" * depth
        active = target_for(parts)
        html = p.read_text(encoding="utf-8", errors="ignore")
        if "nav-search" not in html:
            skipped += 1
            continue
        new_nav = build_nav(prefix, lang, active)
        new_html = replace_nav(html, new_nav)
        if new_html != html:
            p.write_text(new_html, encoding="utf-8")
            changed += 1
    return changed, skipped


def main():
    langs = sys.argv[1:] or ["en"]
    for lang in langs:
        base = ROOT if lang == "en" else ROOT / lang
        if not base.exists():
            print(f"skip {lang}: no dir"); continue
        c, s = process_tree(base, lang)
        print(f"[{lang}] updated {c} pages, skipped {s}")


if __name__ == "__main__":
    main()
