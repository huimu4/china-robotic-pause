# -*- coding: utf-8 -*-
import re, os, urllib.parse

ROOT = r"D:\ObsidianVault\机器人精英圈\china-robotic-pause"
SLUG = "china-robot-vacuum-window-cleaner-subsidy-2027"
pages = {"en": SLUG + ".html", "de": "de/" + SLUG + ".html", "ko": "ko/" + SLUG + ".html"}

def read(rel):
    with open(os.path.join(ROOT, rel), "rb") as f:
        return f.read().decode("utf-8-sig")

issues = []
for lg, rel in pages.items():
    t = read(rel)
    title = re.search(r"<title>(.*?)</title>", t).group(1)
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', t).group(1)
    alt = re.findall(r'<link rel="alternate" hreflang="([^"]+)"', t)
    hreflang_urls = re.findall(r'<link rel="alternate" hreflang="[^"]+" href="([^"]+)"', t)
    print(f"[{lg}] title={title}")
    print(f"[{lg}] canon={canon}")
    print(f"[{lg}] hreflang={alt}")
    if len(alt) != 4:
        issues.append(f"{lg}: hreflang count {len(alt)}")
    # local link check
    base = os.path.dirname(rel)
    for attr in ("href", "src"):
        for m in re.finditer(rf'{attr}="([^"]+)"', t):
            u = m.group(1)
            if u.startswith(("http://", "https://", "mailto:", "#", "javascript:", "data:")):
                continue
            u = u.split("#")[0].split("?")[0]
            if not u:
                continue
            target = os.path.normpath(os.path.join(ROOT, base, urllib.parse.unquote(u)))
            if not os.path.exists(target):
                issues.append(f"{lg}: broken {attr}={u}")

# sitemap
sm = read("sitemap.xml")
n = sm.count(SLUG)
print(f"[sitemap] slug occurrences = {n}")
if n != 3:
    issues.append(f"sitemap slug count {n}")

# feed
feed = read("feed.xml")
first = feed.index("<item>")
head = feed[first:first + 400]
print("[feed] first item has slug:", SLUG in head)
if SLUG not in head:
    issues.append("feed slug not first")
lbd = re.search(r"<lastBuildDate>([^<]*)</lastBuildDate>", feed).group(1)
print("[feed] lastBuildDate:", lbd)

# home cards
for lg, rel in {"en": "index.html", "de": "de/index.html", "ko": "ko/index.html"}.items():
    t = read(rel)
    cards = re.findall(r'<article class="insight-card">', t)
    print(f"[home {lg}] insight-cards = {len(cards)}; slug present = {SLUG in t}")
    if len(cards) != 2:
        issues.append(f"home {lg} cards {len(cards)}")

# listings
for lg, rel in {"en": "articles.html", "de": "de/articles.html", "ko": "ko/articles.html",
                "en2": "news.html", "de2": "de/news.html", "ko2": "ko/news.html"}.items():
    t = read(rel)
    if SLUG not in t:
        issues.append(f"{lg} listing missing slug")
    print(f"[listing {lg}] slug present = {SLUG in t}")

de = read("de/articles.html")
ko = read("ko/articles.html")
print("[de] 63 Artikel:", "63 Artikel auf Deutsch" in de, "| 62 still present:", "62 Artikel auf Deutsch" in de)
print("[ko] 130편:", "130편의 글" in ko, "| 129 still present:", "129편의 글" in ko)

print("\n=== ISSUES ===")
print("\n".join(issues) if issues else "none")
