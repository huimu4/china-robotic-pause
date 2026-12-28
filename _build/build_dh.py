# -*- coding: utf-8 -*-
"""Build the trilingual page: China dexterous hand supply chain."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-dexterous-hand-supply-chain"
IMG = "assets/products/china-dexterous-hand-supply-chain.webp"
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
        "title": "China's robot hands are selling in volume. The hand makers may keep the least of it",
        "seo_title": "China's robot hands sell in volume. Makers keep least",
        "desc": "Unitree's 2026 STAR filing shows 72.8% of shipped humanoids left without a hand even as China's dexterous-hand market more than tripled to 19,200 units. The hand is split between OEM in-house take-back and listed component suppliers; independent integrators may keep the least of the value.",
        "h1": "China's robot hands are selling in volume. The hand makers may keep the least of it",
        "kicker": "Analysis &middot; December 29, 2026",
        "standfirst": "Unitree's March 2026 STAR response: 3,551 humanoids in Jan&ndash;Sep 2026, only 27.2% carrying a hand, and in-house already ahead of external purchases. The market tripled to 19,200 GGII units in 2025, but the value flows to OEM in-house teams and catalogue component makers rather than standalone hand integrators.",
        "alt": "Five-fingered robot hands split between an OEM assembly line and component modules under neutral studio light",
        "caption": "Illustration. China's hand volume tripled in 2025 while profit tracks who owns actuation, tactile arrays and the interface. Image generated with AI.",
        "read": "11 min read",
    },
    "de": {
        "lang": "de",
        "title": "Chinas Roboterhände verkaufen sich in großen Stückzahlen. Die Hersteller behalten am wenigsten davon",
        "seo_title": "Chinas Roboterhände: Volumen, nicht die Marge",
        "desc": "Unitrees Börsenangabe 2026 zeigt, dass 72,8 % der ausgelieferten Humanoiden ohne Hand gingen, während Chinas Hand-Markt auf 19.200 Einheiten mehr als verdreifachte. Die Hand verteilt sich zwischen OEM-Eigenbau und gelisteten Komponentenzulieferern; unabhängige Integratoren behalten womöglich am wenigsten.",
        "h1": "Chinas Roboterhände verkaufen sich in großen Stückzahlen. Die Hersteller behalten am wenigsten davon",
        "kicker": "Analyse &middot; 29. Dezember 2026",
        "standfirst": "Unitrees STAR-Antwort März 2026: 3.551 Humanoide Jan&ndash;Sep 2026, nur 27,2 % mit Hand, Eigenbau bereits vor externem Bezug. Der Markt vervierfachte 2025 auf 19.200 GGII-Einheiten, aber der Wert fließt zu OEM-Eigenbau und Katalog-Komponenten statt an eigenständige Hand-Integratoren.",
        "alt": "Fünffingrige Roboterhände zwischen OEM-Montagelinie und Komponentenmodulen im neutralen Studio",
        "caption": "Illustration. Chinas Hand-Volumen vervierfach 2025, die Marge folgt dem Besitz von Antrieb, Taktilarray und Schnittstelle. Bild mit KI erzeugt.",
        "read": "11 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "중국 로봇 손은 물량으로 팔린다. 만드는 쪽이 가장 적게 남긴다",
        "seo_title": "중국 로봇 손 물량은 커도 마진은 얇다",
        "desc": "유니트리 2026 공시에 따르면 출하 휴머노이드 72.8%가 손 없이 나갔고, 중국 핸드 시장은 1만 9,200只로 세 배 이상 커졌다. 손의 가치는 OEM 자체 개발과 카탈로그 부품사로 흐르고 독립 통합사가 가장 적게 남길 수 있다.",
        "h1": "중국 로봇 손은 물량으로 팔린다. 만드는 쪽이 가장 적게 남긴다",
        "kicker": "분석 &middot; 2026년 12월 29일",
        "standfirst": "유니트리 2026년 3월 STAR 회신: 1~9월 휴머노이드 3,551대 중 손 탑재 27.2%, 자체 개발이 외주를 이미 추월. 2025년 GGII 1만 9,200只로 시장이 세 배 넘게 커졌으나, 가치는 OEM 자체 개발과 부품 카탈로그로 흐르고 독립 핸드 통합사에는 남기 어렵다.",
        "alt": "중립 스튜디오 조명 아래 OEM 조립 라인과 부품 모듈로 나뉜 다섯 손가락 로봇 손",
        "caption": "삽화. 2025년 중국 핸드 물량은 세 배 넘게 커졌고 마진은 구동·촉각 어레이·인터페이스 소유를 따른다. AI로 생성한 이미지.",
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


BODY_FILES = {"en": "dh-en.html", "de": "dh-de.html", "ko": "dh-ko.html"}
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
