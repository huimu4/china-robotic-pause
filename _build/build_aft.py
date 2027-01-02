# -*- coding: utf-8 -*-
"""Build the trilingual page: robot aftermarket spare parts and service margin."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "robot-aftermarket-spare-parts-margin"
IMG = "assets/products/robot-aftermarket-spare-parts-margin.webp"
DATE = "2027-01-02"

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
        "title": "Spare Parts and Repair Out-earn New Robot Arms: Why Chinese OEMs Still Hide the Aftermarket Inside Project Margins",
        "seo_title": "Aftermarket robot spare parts & service margin: UR joints",
        "desc": "A line-by-line catalog of 96 UR cobot parts lists a UR5e at US$39,083, with a controller plus pendant at US$13,327 (30.6-34.1% of the arm) and a median SKU of US$4,380. Aftermarket parts and service carry 30-50% gross margin against 10-20% on new equipment; services earn about 2.5x the operating margin of new machines. This analysis splits the robot aftermarket into contract and pricing tiers (spot response, inspection, full maintenance; markup 2.5x to 30x), the installed base that pays for it (China 2.03m operational robots), and the cost and reporting layer where Chinese OEMs still book service inside project-system margin.",
        "h1": "Spare Parts and Repair Out-earn New Robot Arms: Why Chinese OEMs Still Hide the Aftermarket Inside Project Margins",
        "kicker": "Analysis &middot; January 2, 2027",
        "standfirst": "A line-by-line catalog of 96 UR cobot parts lists a UR5e at US$39,083, with a controller plus pendant at US$13,327 and a median SKU of US$4,380. Spare parts and service carry 30-50% gross margin against 10-20% on new equipment; services earn about 2.5x the operating margin of new machines. This analysis splits the robot aftermarket into contract and pricing tiers, the installed base that pays for it, and the reporting layer where Chinese OEMs still hide service inside project margin.",
        "alt": "Robot aftermarket split: a robotic arm on one side, a tray of spare joints, controller and teach pendant on the other, service-contract and margin nodes between them, neutral flat editorial illustration, deep blue and off-white",
        "caption": "Illustration. The installed base of already-deployed robots pays the parts and repair bills; the high-margin service layer stays hidden inside project margin for most Chinese OEMs. Image generated with AI.",
        "read": "10 min read",
    },
    "de": {
        "lang": "de",
        "title": "Ersatzteile und Wartung verdienen mehr als neue Roboterarme: Warum chinesische Hersteller das Aftermarket noch verstecken",
        "seo_title": "Roboter Aftermarket: Ersatzteile und Wartung, Service-Marge",
        "desc": "Eine zeilenweise Katalogisierung von 96 UR-Cobot-Teilen listet eine UR5e mit US$39.083, Controller plus Pendant US$13.327 (30,6-34,1% des Armes), mittleres SKU US$4.380. Ersatzteile und Service tragen 30-50% Bruttomarge gegen 10-20% auf Neugeräten; Services erzielen etwa die 2,5-fache Betriebsmarge neuer Maschinen. Diese Analyse teilt das Roboter-Aftermarket in Vertrags- und Preisstufen (Störungseinsatz, Inspektion, Vollwartung; Aufschlag 2,5x bis 30x), den Bestand, der sie bezahlt (China 2,03 Mio. betriebene Roboter) sowie die Kosten- und Ausweis-Ebene, auf der chinesische OEMs Service noch in der Projektmarge buchen.",
        "h1": "Ersatzteile und Wartung verdienen mehr als neue Roboterarme: Warum chinesische Hersteller das Aftermarket noch verstecken",
        "kicker": "Analyse &middot; 2. Januar 2027",
        "standfirst": "Eine zeilenweise Katalogisierung von 96 UR-Cobot-Teilen listet eine UR5e mit US$39.083, Controller plus Pendant US$13.327, mittleres SKU US$4.380. Ersatzteile und Service tragen 30-50% Bruttomarge gegen 10-20% auf Neugeräten; Services erzielen etwa die 2,5-fache Betriebsmarge neuer Maschinen. Diese Analyse teilt das Aftermarket in Vertrags- und Preisstufen, den Bestand, der sie bezahlt, sowie die Ausweis-Ebene, auf der chinesische OEMs Service noch in der Projektmarge verstecken.",
        "alt": "Roboter-Aftermarket aufgeteilt: Roboterarm auf der einen, Tray mit Gelenken, Controller und Pendant auf der anderen Seite, Servicevertrag- und Margin-Knoten dazwischen, neutrale flache Editorial-Illustration, tiefblau und off-White",
        "caption": "Illustration. Der bereits eingesetzte Roboter-Bestand bezahlt die Teile- und Reparaturrechnung; die hochmargige Service-Ebene bleibt bei den meisten chinesischen OEMs in der Projektmarge verborgen. Bild mit KI erzeugt.",
        "read": "10 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "부품과 수리가 신규 로봇 암보다 이익이 크다: 중국 OEM이 애프터마켓을 아직 숨기는 이유",
        "seo_title": "로봇 애프터마켓: 부품·정비·서비스 마진",
        "desc": "UR 협동로봇 부품 96개를 한 줄씩 가격 매긴 목록은 UR5e를 US$39,083, 컨트롤러+펜던트 US$13,327(암의 30.6~34.1%), 중간 SKU US$4,380으로 냅니다. 부품과 서비스는 신규 장비 10~20% 총마진에 견줘 30~50% 총마진을 올리고, 서비스 영업마진은 신규 장비 약 2.5배입니다. 이 글은 로봇 애프터마켓을 계약·가격 등급(호출 대응, 점검, 종합 정비; 마크업 2.5배~30배), 그 비용을 대는 설치 기반(중국 운영 로봇 203만 대), 그리고 중국 OEM이 아직 서비스를 프로젝트 시스템 마진 안에 묻어두는 비용·공시 층위로 나눕니다.",
        "h1": "부품과 수리가 신규 로봇 암보다 이익이 크다: 중국 OEM이 애프터마켓을 아직 숨기는 이유",
        "kicker": "분석 &middot; 2027년 1월 2일",
        "standfirst": "UR 협동로봇 부품 96개 목록은 UR5e를 US$39,083, 컨트롤러+펜던트 US$13,327, 중간 SKU US$4,380으로 냅니다. 부품과 서비스는 신규 장비 10~20%에 견줘 30~50% 총마진을 올리고, 서비스 영업마진은 신규 장비 약 2.5배입니다. 이 글은 애프터마켓을 계약·가격 등급, 그 비용을 대는 설치 기반, 그리고 중국 OEM이 서비스를 아직 프로젝트 마진에 숨기는 공시 층위로 나눕니다.",
        "alt": "로봇 애프터마켓 분할: 한쪽 로봇 암, 다른쪽 조인트·컨트롤러·펜던트 트레이, 사이 서비스 계약·마진 노드, 중립 플랫 편집 삽화, 짙은 파랑·미색",
        "caption": "삽화. 이미 배치된 로봇 설치 기반이 부품·수리 비용을 대고, 고마진 서비스 층위는 대부분 중국 OEM의 프로젝트 마진 안에 숨겨져 있습니다. AI로 생성한 이미지.",
        "read": "8분",
    },
}

for _m in META.values():
    assert len(_m["seo_title"]) <= 60, f"seo_title too long: {len(_m['seo_title'])} {_m['seo_title']}"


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
          <span class="date">Jan 2, 2027</span>
          <span class="sep">&middot;</span>
          <span class="last-upd">Updated Jan 2, 2027</span>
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


BODY_FILES = {"en": "aft-en.html", "de": "aft-de.html", "ko": "aft-ko.html"}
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
