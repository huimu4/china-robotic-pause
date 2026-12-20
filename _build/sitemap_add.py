#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""sitemap_add.py — 把 Trade / Atlas 新页写入 sitemap.xml（幂等，已存在则跳过）。"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SM = ROOT / "sitemap.xml"
SITE = "https://www.robotichina.com"
TODAY = "2026-12-20"

NEW = [
    # (path, changefreq, priority)
    ("/atlas.html", "weekly", "0.9"),
    ("/trade.html", "weekly", "0.9"),
    ("/trade/harmonic-reducers.html", "weekly", "0.8"),
    ("/trade/planetary-roller-screws.html", "weekly", "0.8"),
    ("/trade/force-torque-sensors.html", "weekly", "0.8"),
    ("/trade/dexterous-hands.html", "weekly", "0.8"),
    ("/trade/integrated-joint-modules.html", "weekly", "0.8"),
    ("/de/atlas.html", "weekly", "0.8"),
    ("/de/trade.html", "weekly", "0.8"),
    ("/ko/atlas.html", "weekly", "0.8"),
    ("/ko/trade.html", "weekly", "0.8"),
]


def main():
    xml = SM.read_text(encoding="utf-8")
    before = len(re.findall(r"<loc>", xml))
    added = []
    for path, freq, prio in NEW:
        url = SITE + path
        if f"<loc>{url}</loc>" in xml:
            continue
        block = (
            "  <url>\n"
            f"    <loc>{url}</loc>\n"
            f"    <lastmod>{TODAY}</lastmod>\n"
            f"    <changefreq>{freq}</changefreq>\n"
            f"    <priority>{prio}</priority>\n"
            "  </url>\n"
        )
        xml = xml.replace("</urlset>", block + "</urlset>", 1)
        added.append(path)

    SM.write_text(xml, encoding="utf-8")
    after = len(re.findall(r"<loc>", xml))
    print(f"sitemap: {before} -> {after} (+{len(added)})")
    for a in added:
        print("  + " + a)


if __name__ == "__main__":
    main()
