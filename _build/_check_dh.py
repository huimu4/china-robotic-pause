# -*- coding: utf-8 -*-
import re, os
ROOT = r"D:\ObsidianVault\机器人精英圈\china-robotic-pause"
os.chdir(ROOT)
SLUG = "china-dexterous-hand-supply-chain"
pages = {"en": SLUG + ".html",
         "de": "de/" + SLUG + ".html",
         "ko": "ko/" + SLUG + ".html"}
for lg, p in pages.items():
    t = open(p, encoding="utf-8").read()
    base = os.path.dirname(p)
    miss = []
    for h in re.findall(r'(?:href|src)="([^"#?]+)"', t):
        if h.startswith("http") or h.startswith("mailto"):
            continue
        f = os.path.normpath(os.path.join(base, h))
        if not os.path.exists(f):
            miss.append(h)
    words = len(re.sub(r"<[^>]+>", " ", t).split())
    title = re.search(r"<title>([^<]+)</title>", t).group(1)
    print(lg, "| missing:", sorted(set(miss)), "| tables:", t.count("spec-table") // 2,
          "| h2:", len(re.findall(r"<h2>", t)), "| hreflang:", t.count("hreflang"),
          "| words:", words, "| title:", title)
print("sitemap has slug:", len(re.findall(SLUG, open("sitemap.xml", encoding="utf-8").read())))
print("feed has slug:", len(re.findall(SLUG, open("feed.xml", encoding="utf-8").read())))
for f in ("articles.html", "news.html", "index.html", "de/articles.html", "de/news.html", "de/index.html",
          "ko/articles.html", "ko/news.html", "ko/index.html"):
    c = open(f, encoding="utf-8").read().count(SLUG)
    print(f, c)
