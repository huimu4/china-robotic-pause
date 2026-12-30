# -*- coding: utf-8 -*-
"""Build the trilingual page: 2027 trade-in rebate for robot vacuums & window cleaners."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-robot-vacuum-window-cleaner-subsidy-2027"
IMG = "assets/products/china-robot-vacuum-window-cleaner-subsidy-2027.webp"
DATE = "2026-12-30"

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
        "title": "The 2027 subsidy backs cheap robot vacuums, not the premium window-cleaner",
        "seo_title": "China 2027 subsidy: robot vacuums, window cleaners at 15%",
        "desc": "China's 2027 trade-in rebate covers robot vacuums and window cleaners at 15%, capped RMB 500/unit (about USD 70), one per category per person, no efficiency gate. Read the NDRC/MoF notice against AVC, RUNTO, IDC data: domestic vacuums consolidate after a 2026 pull-forward, window cleaners grow fast, and the RMB 500 ceiling lifts entry machines more than flagships.",
        "h1": "The 2027 subsidy backs cheap robot vacuums, not the premium window-cleaner",
        "kicker": "Analysis &middot; December 30, 2026",
        "standfirst": "China's 2027 trade-in rebate lists robot vacuums and window cleaners at 15%, capped at RMB 500 (about USD 70) per unit, one per category per person, with no efficiency-grade gate. The ceiling bites hardest on the RMB 800-2,000 entry and mid-range machines; on a flagship it is a rounding concession. The domestic vacuum market is consolidating after a 2026 pull-forward, while window cleaners are the fast-growing, low-penetration side. This analysis reads the NDRC/MoF notice against AVC, RUNTO and IDC market data.",
        "alt": "A price-tag comparison of a robot vacuum and a window-cleaning robot with a 15% rebate badge on a neutral studio background",
        "caption": "Illustration. The RMB 500 rebate lifts entry and mid-range cleaning robots more than premium flagships. Image generated with AI.",
        "read": "9 min read",
    },
    "de": {
        "lang": "de",
        "title": "Die Förderung 2027 begünstigt günstige Sauger, nicht den Premium-Fensterroboter",
        "seo_title": "Roboter-Sauger & Fensterroboter: 15% Förderung 2027",
        "desc": "Chinas 2027 Austausch-Rabatt deckt Saug- und Fensterroboter mit 15%, gedeckelt RMB 500/Gerät (ca. 70 USD), ein je Kategorie und Person, ohne Effizienzschwelle. NDRC-/Finanzministerium-Beschluss gegen AVC-, RUNTO-, IDC-Daten: Inlands-Sauger konsolidieren nach Vorziehen 2026, Fensterroboter wachsen schnell, die RMB-500-Decke hebt Einstiegsgeräte stärker als Flaggschiffe.",
        "h1": "Die Förderung 2027 begünstigt günstige Sauger, nicht den Premium-Fensterroboter",
        "kicker": "Analyse &middot; 30. Dezember 2026",
        "standfirst": "Chinas 2027er Austausch-Rabatt führt Saug- und Fensterroboter zu 15% auf, gedeckelt bei RMB 500 (ca. 70 USD) je Gerät, ein je Kategorie und Person, ohne Effizienzschwelle. Die Decke wirkt am stärksten auf Einstiegs- und Mittelklassegeräte zwischen 800 und 2.000 RMB; auf einem Flaggschiff ist sie eine Rundung. Der Inlands-Saugrobotermarkt konsolidiert nach einem Vorziehen 2026, Fensterroboter sind die schnell wachsende Niedrig-Penetrations-Seite. Diese Analyse liest den NDRC-/Finanzministerium-Beschluss gegen AVC-, RUNTO- und IDC-Daten.",
        "alt": "Preisschild-Vergleich eines Saugroboters und eines Fensterroboters mit 15%-Rabatt-Abzeichen vor neutralem Studiohintergrund",
        "caption": "Illustration. Der RMB-500-Rabatt hebt Einstiegs- und Mittelklasse-Reinigungsroboter stärker als Premium-Flaggschiffe. Bild mit KI erzeugt.",
        "read": "9 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "2027 보조금은 저가 로봇 청소기를 뒷받침하고, 고가 창문 로봇은 아니다",
        "seo_title": "중국 2027 보조금: 로봇 청소기·창문 로봇 15%",
        "desc": "중국 2027 이신환 리베이트는 로봇 청소기·창문 로봇 15%, 1대당 500위안(약 70달러) 상한, 인당·카테고리당 1대, 효율 등급 문턱 없습니다. NDRC·재정부 문건을 AVC·RUNTO·IDC와 대조: 내수 청소기는 2026 앞당김 뒤 집중, 창문 로봇은 고성장, 500위안 상한은 플래그십보다 입문기를 더 올립니다.",
        "h1": "2027 보조금은 저가 로봇 청소기를 뒷받침하고, 고가 창문 로봇은 아니다",
        "kicker": "분석 &middot; 2026년 12월 30일",
        "standfirst": "중국의 2027 이신환 리베이트는 로봇 청소기와 창문 로봇을 15%로 목록에 올리고, 1대당 500위안(약 70달러) 상한, 인당·카테고리당 1대, 효율 등급 문턱 없습니다. 상한은 800~2,000위안 입문·중급 기기에 가장 세게 물리고, 플래그십에서는 단수 조정에 불과합니다. 내수 청소기 시장은 2026 앞당김 뒤 집중되고, 창문 로봇은 저보급 고성장 쪽입니다. NDRC·재정부 문건을 AVC·RUNTO·IDC 집계와 대조한 분석입니다.",
        "alt": "중립 스튜디오 배경에 로봇 청소기와 창문 로봇의 가격표 비교, 15% 리베이트 배지",
        "caption": "삽화. 500위안 리베이트는 프리미엄 플래그십보다 입문·중급 청소 로봇을 더 올립니다. AI로 생성한 이미지.",
        "read": "7분",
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
          <span class="date">Dec 30, 2026</span>
          <span class="sep">&middot;</span>
          <span class="last-upd">Updated Dec 30, 2026</span>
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


BODY_FILES = {"en": "sv-en.html", "de": "sv-de.html", "ko": "sv-ko.html"}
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

    body = BODIES[lang]
    if lang != "en":
        def _fix(m, _lang=lang):
            fn = m.group(1)
            if not os.path.exists(os.path.join(ROOT, _lang, fn)):
                return f'href="../{fn}"'
            return m.group(0)
        body = re.sub(r'href="([^":/][^":/]*\.html)"', _fix, body)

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
        + body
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
