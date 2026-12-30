# -*- coding: utf-8 -*-
"""Build the trilingual page: China robot IPO listing channels, HKEX 18C vs STAR Market fifth set."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-robot-ipo-listing-channel"
IMG = "assets/products/china-robot-ipo-listing-channel.webp"
DATE = "2026-12-31"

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
        "title": "China's unprofitable robot bodies list in Hong Kong, not on the STAR Market — and trade on PS multiples",
        "seo_title": "China robot IPO: HKEX 18C vs STAR Market fifth-set listing",
        "desc": "China's unprofitable humanoid and body makers file through HKEX Chapter 18C; STAR Market fifth-set names are already profitable or near it. Read the two rulebooks against Unitree, UBTech and Dobot, the 39-firm 2026 queue, break-rate and PS multiples.",
        "h1": "China's unprofitable robot bodies list in Hong Kong, not on the STAR Market — and trade on PS multiples",
        "kicker": "Analysis &middot; December 31, 2026",
        "standfirst": "Unitree listed on the STAR Market at an issue market value near RMB 61.0bn and closed 30 December 2026 near RMB 268.5bn; UBTech and Dobot, both unprofitable, listed through HKEX Chapter 18C and trade on PS multiples. This analysis reads the STAR Market's five standards against 18C's market-cap, revenue and R&D tests, then against listed samples, the 2026 queue and the multiples the secondary market pays.",
        "alt": "Two stock exchange gateways side by side, one marked HKEX 18C and one STAR Market fifth set, with listing application folders and PS multiple tags on a neutral studio background",
        "caption": "Illustration. Unprofitable robot bodies take the 18C channel while profitable or near-profitable names reach the STAR Market; the secondary market prices bodies on sales rather than earnings. Image generated with AI.",
        "read": "9 min read",
    },
    "de": {
        "lang": "de",
        "title": "Chinas verlustbehaftete Roboter-Körper listen in Hongkong, nicht an der STAR Market &mdash; und handeln nach PS-Vielfachen",
        "seo_title": "Roboter-IPO China: HKEX 18C vs STAR Market Listing",
        "desc": "Chinas verlustbehaftete Humanoid- und Körperhersteller melden sich über HKEX Kapitel 18C; STAR-Market-Namen des fünften Satzes sind bereits profitabel oder nahe daran. Die beiden Regelwerke gegen Unitree, UBTech und Dobot, die 39-Firmen-Warteschlange 2026, Bruchrate und PS-Vielfache gelesen.",
        "h1": "Chinas verlustbehaftete Roboter-Körper listen in Hongkong, nicht an der STAR Market &mdash; und handeln nach PS-Vielfachen",
        "kicker": "Analyse &middot; 31. Dezember 2026",
        "standfirst": "Unitree ging an die STAR Market mit einem Ausgabewert nahe RMB 61,0 Mrd. und schloss am 30. Dezember 2026 nahe RMB 268,5 Mrd.; UBTech und Dobot, beide verlustbehaftet, listen über HKEX Kapitel 18C und handeln nach PS-Vielfachen. Diese Analyse liest die fünf STAR-Market-Standards gegen die 18C-Marktwert-, Umsatz- und F&E-Tests, dann gegen gelistete Beispiele, die 2026er-Warteschlange und die vom Sekundärmarkt gezahlten Vielfachen.",
        "alt": "Zwei Börsen-Gateways nebeneinander, eines mit HKEX 18C und eines mit STAR Market fünfter Satz, daneben Börsenprojektmappen und PS-Vielfach-Tags vor neutralem Studiohintergrund",
        "caption": "Illustration. Verlustbehaftete Roboter-Körper wählen den 18C-Kanal, profitable oder nahe profitable Namen erreichen die STAR Market; der Sekundärmarkt preist Körper nach Umsatz statt Ergebnis. Bild mit KI erzeugt.",
        "read": "9 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "중국 미수익 로봇 본체는 스타마켓이 아닌 홍콩에 상장되고 PS 배수로 거래됩니다",
        "seo_title": "중국 로봇 IPO: 홍콩 18C vs 스타마켓 상장",
        "desc": "중국 미수익 휴머노이드·본체 업체는 홍콩 18C 특별기술장으로 신청하고, 스타마켓 다섯 번째 세트 이름은 이미 수익을 내거나 가깝습니다. 두 규칙서를 유트리·UBTech·Dobot, 2026년 대기열 39곳, 붙꺾임률, PS 배수와 대조한 분석입니다.",
        "h1": "중국 미수익 로봇 본체는 스타마켓이 아닌 홍콩에 상장되고 PS 배수로 거래됩니다",
        "kicker": "분석 &middot; 2026년 12월 31일",
        "standfirst": "유트리는 발행 시 시총 약 610억위안으로 스타마켓에 상장해 2026년 12월 30일 약 2,685억위안에 마감했습니다. 미수익 UBTech와 Dobot은 홍콩 18C로 상장해 PS 배수로 거래됩니다. 스타마켓 다섯 기준을 18C 시총·매출·R&D 테스트와 대조한 뒤, 상장 표본, 2026 대기열, 이차시장 배수와 읽어냅니다.",
        "alt": "중립 스튜디오 배경에 나란히 놓인 두 증권게이트(홍콩 18C·스타마켓 다섯 번째 세트), 상장 신청 폴더와 PS 배수 태그",
        "caption": "삽화. 미수익 로봇 본체는 18C 통로를 타고 수익 기업이 스타마켓에 도달하며, 이차시장은 본체를 이익이 아닌 매출로 평가합니다. AI로 생성한 이미지.",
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
          <span class="date">Dec 31, 2026</span>
          <span class="sep">&middot;</span>
          <span class="last-upd">Updated Dec 31, 2026</span>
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


BODY_FILES = {"en": "ipo-en.html", "de": "ipo-de.html", "ko": "ipo-ko.html"}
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
