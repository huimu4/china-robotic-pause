# -*- coding: utf-8 -*-
"""Build the trilingual page: China embodied data cost curve."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-embodied-data-cost-curve"
IMG = "assets/products/china-embodied-data-cost-curve.webp"
DATE = "2026-12-29"

TPL = {
    "en": "deepseek-embodied-ai-bet.html",
    "de": os.path.join("de", "deepseek-embodied-ai-bet.html"),
    "ko": os.path.join("ko", "deepseek-embodied-ai-bet.html"),
}
OUT = {
    "en": SLUG + ".html",
    "de": os.path.join("de", SLUG + ".html"),
    "ko": os.path.join("ko", SLUG + ".html"),
}

META = {
    "en": {
        "lang": "en",
        "title": "China's data factories raised billions to scale. The data sold most easily is one-off raw material",
        "seo_title": "China robot data: cheap to sell, hard to reuse",
        "desc": "Lightwheel crossed RMB 15bn ($2.11bn) in June 2026 as Chinese embodied-data funding hit RMB 46.07bn. The listing-to-collector price gap runs a hundredfold, high-quality real robots are under 1%, and simulation costs a hundredth of real data but misses a 77-point sim-to-real gap; the most valuable closed-loop return layer remains empty.",
        "h1": "China's data factories raised billions to scale. The data sold most easily is one-off raw material",
        "kicker": "Analysis &middot; December 29, 2026",
        "standfirst": "Lightwheel Intelligence crossed RMB 15bn ($2.11bn) in June 2026, with 1.5m hours of human video and RMB 550m Q1 orders. Across 2026, 78 Chinese data entities raised RMB 46.07bn. The easy-to-sell product is one-off raw material; the scarce reusable layer is closed-loop return data tied to real deployment, and its value is unproven.",
        "alt": "A cost ladder of robot data sources &mdash; teleoperation room, body-worn capture, simulation grid and web video clips &mdash; split under neutral studio light",
        "caption": "Illustration. China's embodied-data capacity expands on capital, while resale value tracks whether a trajectory returns to real deployment. Image generated with AI.",
        "read": "11 min read",
    },
    "de": {
        "lang": "de",
        "title": "Chinas Datenfabriken sammelten Milliarden für die Skalierung. Die am leichtesten verkauften Daten sind Einmal-Rohmaterial",
        "seo_title": "China-Roboterdaten: leicht verkauflich, schwer wiederverwendbar",
        "desc": "Lightwheel überschritt im Juni 2026 15 Mrd. Yuan (2,11 Mrd. Dollar), während die chinesische Embodied-Data-Finanzierung auf 46,07 Mrd. Yuan stieg. Die Preisschere von Listung zu Sammler reicht hundertfach, hochwertige Echtroboter liegen unter 1 %, Simulation kostet ein Hundertstel, trifft aber eine 77-Punkte-Sim-to-Real-Lücke; die wertvollste Closed-Loop-Rückschleife bleibt leer.",
        "h1": "Chinas Datenfabriken sammelten Milliarden für die Skalierung. Die am leichtesten verkauften Daten sind Einmal-Rohmaterial",
        "kicker": "Analyse &middot; 29. Dezember 2026",
        "standfirst": "Lightwheel Intelligence überschritt Juni 2026 15 Mrd. Yuan (2,11 Mrd. Dollar), 1,5 Mio. Stunden Menschenvideo, 550 Mio. Yuan Q1-Aufträge. 78 chinesische Datenfirmen sammelten 2026 46,07 Mrd. Yuan. Das leicht verkäufliche Produkt ist Einmal-Rohmaterial; die knappe wiederverwendbare Schicht ist Closed-Loop-Rückflussdaten an reale Deployment, deren Wert unbewiesen ist.",
        "alt": "Eine Kostenleiter von Datenquellen: Teleoperationsraum, Körpererfassung, Simulationsgitter und Webvideoclips, neutrales Studio",
        "caption": "Illustration. Chinas Datenkapazität wächst mit Kapital, der Weiterverkaufswert folgt der Rückkehr zur realen Deployment. Bild mit KI erzeugt.",
        "read": "11 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "중국 데이터 공장은 규모에 수십억을 모았다. 가장 팔리기 쉬운 데이터는 일회성 원료다",
        "seo_title": "중국 로봇 데이터: 팔기 쉽고 재사용은 어렵다",
        "desc": "2026년 6월 라이트휠이 150억 위안(21.1억 달러)을 넘었고 중국 embodied 데이터 조달은 460.69억 위안에 달했다. 호가-수집자 가격 차는 100배, 고품질 실제 로봇은 1% 미만, 시뮬은 실제의 1/100 비용이지만 77포인트 심투리얼 격차를 못 넘고, 가장 가치 있는 폐루프 회수 층은 비어 있다.",
        "h1": "중국 데이터 공장은 규모에 수십억을 모았다. 가장 팔리기 쉬운 데이터는 일회성 원료다",
        "kicker": "분석 &middot; 2026년 12월 29일",
        "standfirst": "2026년 6월 라이트휠 인텔리전스는 150억 위안(21.1억 달러)을 돌파, 인간 영상 150만 시간, Q1 주문 5.5억 위안. 2026년 중국 데이터기업 78곳이 460.69억 위안을 조달했다. 팔리기 쉬운 상품은 일회성 원료이고, 희소한 재사용 층은 실제 배포에 묶인 폐루프 회수 데이터이며 그 가치는 입증되지 않았다.",
        "alt": "텔레오퍼레이션 실, 착용형 수집, 시뮬레이션 그리드, 웹 영상 클립으로 이뤄진 로봇 데이터 비용 계단, 중립 스튜디오",
        "caption": "삽화. 중국 embodied 데이터 용량은 자금으로 확장하고 재판매 가치는 실제 배포 회귀를 따른다. AI로 생성한 이미지.",
        "read": "11분",
    },
}


def head_block(m, url, img_url):
    sub = "" if m["lang"] == "en" else (m["lang"] + "/")
    seo = m.get("seo_title") or m["title"]
    return f"""<!DOCTYPE html>
<html lang="{m['lang']}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
  <title>{seo}</title>
  <meta name="description" content="{m['desc']}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" type="application/rss+xml" title="China Robotics Insider — Insights" href="https://www.robotichina.com/feed.xml">
  <link rel="alternate" hreflang="en" href="https://www.robotichina.com/{SLUG}.html">
  <link rel="alternate" hreflang="de" href="https://www.robotichina.com/de/{SLUG}.html">
  <link rel="alternate" hreflang="ko" href="https://www.robotichina.com/ko/{SLUG}.html">
  <link rel="alternate" hreflang="x-default" href="https://www.robotichina.com/{SLUG}.html">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="China Robotics Insider">
  <meta property="og:title" content="{m['title']}">
  <meta property="og:description" content="{m['desc']}">
  <meta property="og:url" content="{url}">
  <meta property="article:published_time" content="{DATE}">
  <meta property="og:image" content="{img_url}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{seo}">
  <meta name="twitter:description" content="{m['desc']}">
  <meta name="twitter:image" content="{img_url}">
  <link rel="stylesheet" href="{'css/style.css' if m['lang']=='en' else '../css/style.css'}">
  <script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "NewsArticle",
  "headline": "{m['h1']}",
  "description": "{m['desc']}",
  "inLanguage": "{m['lang']}",
  "datePublished": "{DATE}",
  "dateModified": "{DATE}",
  "image": "{img_url}",
  "author": {{
    "@type": "Organization",
    "name": "China Robotics Insider"
  }},
  "publisher": {{
    "@type": "Organization",
    "name": "China Robotics Insider"
  }},
  "mainEntityOfPage": {{
    "@type": "WebPage",
    "@id": "{url}"
  }}
}}
  </script>
  <script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {{
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://www.robotichina.com/{sub}index.html"
    }},
    {{
      "@type": "ListItem",
      "position": 2,
      "name": "News",
      "item": "https://www.robotichina.com/{sub}news.html"
    }},
    {{
      "@type": "ListItem",
      "position": 3,
      "name": "{m['h1']}",
      "item": "{url}"
    }}
  ]
}}
  </script>
"""


def hero_block(m, lang):
    sub = "." if lang == "en" else ".."
    if lang == "en":
        share = f"""
      <div class="article-meta">
        <div class="byline">
          <span class="author">By <a href="about.html" style="color:var(--ink-800);text-decoration:underline;text-underline-offset:2px;">China Robotics Insider</a></span>
          <span class="sep">&middot;</span>
          <span class="date">Dec 29, 2026</span>
          <span class="sep">&middot;</span>
          <span class="last-upd">Updated Dec 29, 2026</span>
          <span class="sep">&middot;</span>
          <span class="read">{m['read']}</span>
        </div>
        <div class="interact-row">
          <a class="interact-btn" href="https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2Fwww.robotichina.com%2F{SLUG}.html" target="_blank" rel="noopener">LinkedIn</a>
          <a class="interact-btn" href="https://twitter.com/intent/tweet?url=https%3A%2F%2Fwww.robotichina.com%2F{SLUG}.html" target="_blank" rel="noopener">Share on X</a>
          <button class="interact-btn copy-btn" data-url="https://www.robotichina.com/{SLUG}.html" type="button">Copy link</button>
        </div>
      </div>"""
    else:
        share = ""
    return f"""<section class="page-hero">
    <div class="container ph-inner">
      <span class="kicker">{m['kicker']}</span>
      <h1>{m['h1']}</h1>
      <p>{m['standfirst']}</p>{share}
    </div>
    <div class="container">
      <figure class="p-figure">
        <img src="{sub}/{IMG}" alt="{m['alt']}" loading="lazy">
        <figcaption>{m['caption']}</figcaption>
      </figure>
    </div>
  </section>"""


BODY_FILES = {"en": "ed-en.html", "de": "ed-de.html", "ko": "ed-ko.html"}
BODIES = {}
for lg, fn in BODY_FILES.items():
    with open(os.path.join(ROOT, "_build", "bodies", fn), "rb") as f:
        BODIES[lg] = f.read().decode("utf-8").replace("\r\n", "\n").strip()


def build(lang):
    tpl_path = os.path.join(ROOT, TPL[lang])
    with open(tpl_path, "rb") as f:
        raw = f.read()
    crlf = b"\r\n" in raw
    t = raw.decode("utf-8-sig").replace("\r\n", "\n")

    url = f"https://www.robotichina.com/{'' if lang=='en' else lang + '/'}{SLUG}.html"
    img_url = f"https://www.robotichina.com/{IMG}"

    i_icon = t.index('<link rel="icon"')
    i_headend = t.index("</head>")
    head_tail = t[i_icon:i_headend]

    i_hero = t.index('<section class="page-hero">')
    body_open = t[i_headend + len("</head>"):i_hero]

    i_main_end = t.index("</main>")
    tail = t[i_main_end:]

    out = (
        head_block(META[lang], url, img_url)
        + head_tail
        + "</head>"
        + body_open
        + hero_block(META[lang], lang)
        + '\n  <section class="section">\n    <div class="container">\n      <div class="prose" style="max-width:860px;">\n'
        + BODIES[lang]
        + "\n      </div>\n    </div>\n  </section>\n"
        + tail
    )

    data = out.encode("utf-8")
    if crlf:
        data = data.replace(b"\n", b"\r\n")
    with open(os.path.join(ROOT, OUT[lang]), "wb") as f:
        f.write(data)
    print(lang, OUT[lang], len(data), "crlf" if crlf else "lf")


for lg in ("en", "de", "ko"):
    build(lg)
