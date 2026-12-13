# -*- coding: utf-8 -*-
import os, re, sys, glob
sys.path.insert(0, os.path.dirname(__file__))
from ko_site import head, FOOT, NAV, LOGO, KO

SKIP = {"index.html", "news.html", "articles.html", "about.html", "privacy.html",
        "terms.html", "contact.html", "history.html",
        "products.html", "companies.html", "people.html", "search.html"}

rows = []
for path in glob.glob(os.path.join(KO, "*.html")):
    name = os.path.basename(path)
    if name in SKIP or name.startswith("person-"):
        continue
    t = open(path, encoding="utf-8").read()
    title = re.search(r"<title>(.*?)</title>", t, re.S).group(1).strip()
    title = re.sub(r"\s*\|\s*China Robotics Insider\s*$", "", title)
    desc = re.search(r'<meta name="description" content="(.*?)">', t, re.S)
    desc = re.sub(r"\s+", " ", desc.group(1)).strip() if desc else ""
    pub = re.search(r'property="article:published_time" content="([\d-]+)"', t)
    pub = pub.group(1) if pub else "2026-01-01"
    kick = re.search(r'<span class="kicker">(.*?)</span>', t, re.S)
    kick = kick.group(1).strip() if kick else "분석"
    rows.append({"name": name, "title": title, "desc": desc, "pub": pub, "kick": kick})

rows.sort(key=lambda r: (r["pub"], r["name"]), reverse=True)

cards = []
for r in rows:
    d = r["pub"].replace("-", ".")
    cards.append(f"""<article class="card">
          <h3><a href="{r['name']}">{r['title']}</a></h3>
          <p>{r['desc']}</p>
          <div class="tag-row"><span class="tag blue">{r['kick']}</span> <span class="tag amber">{d}</span></div>
        </article>""")

body = f"""<main>
  <section class="page-hero">
    <div class="container ph-inner">
      <span class="kicker">심층 분석</span>
      <h1>중국 로봇 산업 분석</h1>
      <p>휴머노이드와 공급망, 기업과 제품, 그리고 시장을 움직이는 숫자까지. 중국어 원문 현장에서 정리한 {len(rows)}편의 글.</p>
    </div>
  </section>
  <section class="section">
    <div class="container">
      <div class="card-grid">
{chr(10).join(cards)}
      </div>
    </div>
  </section>
"""

html = head("articles.html", "중국 로봇 산업 심층 분석 — 차이나 로보틱스 인사이드",
            "휴머노이드, 부품 공급망, 기업과 시장에 관한 중국 로봇 산업 분석 모음.",
            "2026-12-13", og_type="website", schema="CollectionPage") + f"""
<body>
<header class="site-header">
  <div class="container nav-wrap">
    <a class="brand" href="index.html" aria-label="China Robotics Insider 홈">{LOGO}<span>China Robotics <b>Insider</b></span></a>
    <button class="nav-toggle" aria-label="네비게이션 전환" aria-expanded="false"><span></span><span></span><span></span></button>
    {NAV}
  </div>
</header>
{body}""" + FOOT

open(os.path.join(KO, "articles.html"), "w", encoding="utf-8", newline="\n").write(html)
print("articles.html:", len(rows), "cards")
