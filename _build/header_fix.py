#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""header_fix.py — 给缺失 site-header 的页面补上完整头部（含五项导航）。"""
import re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from nav_rebuild import build_nav, target_for, ROOT


def main():
    src = (ROOT / "about.html").read_text(encoding="utf-8")
    header = re.search(r'<header class="site-header">[\s\S]*?</header>', src).group(0)

    fixed = []
    for p in sorted(ROOT.glob("*.html")):
        html = p.read_text(encoding="utf-8", errors="ignore")
        if '<header class="site-header"' in html or 'class="main-nav"' in html:
            continue
        if 'http-equiv="refresh"' in html:
            continue
        if "<body>" not in html:
            continue
        active = target_for([p.name])
        nav = build_nav("", "en", active)
        new_header = re.sub(r'<nav class="main-nav"[\s\S]*?</nav>', nav, header, count=1)
        html = html.replace("<body>", "<body>\n" + new_header, 1)
        p.write_text(html, encoding="utf-8")
        fixed.append(p.name)

    print(f"header added to {len(fixed)} pages")
    for n in fixed:
        print("  " + n)


if __name__ == "__main__":
    main()
