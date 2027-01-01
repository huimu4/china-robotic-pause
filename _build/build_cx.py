# -*- coding: utf-8 -*-
"""Build the trilingual page: China robot export customs caliber breakdown."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-robot-export-customs-breakdown"
IMG = "assets/products/china-robot-export-customs-breakdown.webp"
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
        "title": "China Robot Exports Have No Single Customs Number: Cleaning, Bionic and Arms Are Separate Baskets",
        "seo_title": "Robot customs exports: HS codes, destinations, parts split",
        "desc": "China's customs ledger splits robot exports across separate HS headings: industrial arms under 8479.50, smart bionic humanoids and quadrupeds under the new 8479.8970 line, cleaning machines under 8508, and parts scattered under 8483, 8501 and 8537. The wide RMB24.85bn H1 2026 basket (+359%) is more than 70% cleaning robots; industrial robots were about US$0.89bn. China became a net exporter of industrial robots in 2025, but the surplus is thin (US$296.5m) and 72.1% of imports still come from Japan; ordinary trade is 79.9% of exports, processing trade under 10%. The three baskets are not additive.",
        "h1": "China Robot Exports Have No Single Customs Number: Cleaning Machines, Bionic Units and Arms Are Separate Baskets",
        "kicker": "Analysis &middot; January 2, 2027",
        "standfirst": "Two Chinese robot-export numbers sit a world apart: the industrial-robot customs line reached US$1.654bn in exports for January&ndash;October 2026 (+22.8%), while a wide all-robots basket was reported at RMB24.85bn (about US$3.50bn) in the first half, up 359%. The gap is not demand but customs caliber: the wide basket lumps cleaning machines, bionic machines and arms together, and over 70% of its value is cleaning robots, while industrial arms earned about US$0.89bn. This analysis reads the tariff headings, declarant, final destination and where parts sit; vendor shipment shares are covered in a separate piece.",
        "alt": "Customs tariff-barrel breakdown: industrial arms, humanoid and quadruped bionic machines and cleaning robots split across HS codes, export destination map and unit-average chart, neutral flat editorial illustration",
        "caption": "Illustration. Robot exports are split across several HS headings; the wide headline basket is dominated by cleaning machines, not industrial arms. Image generated with AI.",
        "read": "9 min read",
    },
    "de": {
        "lang": "de",
        "title": "Chinas Roboter-Exporte haben keine Zollnummer: Reiniger, bionische Einheiten und Arme in getrennten Körben",
        "seo_title": "Roboter-Export: Zolltarif, Destinationen und Teile",
        "desc": "Das chinesische Zollbuch teilt Roboter-Exporte auf separate HS-Positionen auf: Industriearme unter 8479.50, intelligente bionische Humanoide und Vierbeiner unter der neuen Linie 8479.8970, Reinigungsmaschinen unter 8508, Bauteile verteilt unter 8483, 8501 und 8537. Der breite Korb RMB24,85 Mrd. im H1 2026 (+359%) ist über 70% Reinigungsroboter; Industrieroboter etwa US$0,89 Mrd. China wurde 2025 Nettoexporteur, doch der Überschuss ist dünn (US$296,5 Mio.), 72,1% der Importe kommen noch aus Japan; Standardhandel 79,9% der Exporte, Verarbeitung unter 10%. Die drei Körbe sind nicht addierbar.",
        "h1": "Chinas Roboter-Exporte haben keine einzige Zollnummer: Reiniger, bionische Einheiten und Arme sind getrennte Körbe",
        "kicker": "Analyse &middot; 2. Januar 2027",
        "standfirst": "Zwei chinesische Roboter-Exportzahlen liegen weit auseinander: die Industrieroboter-Zolllinie erreichte US$1,654 Mrd. Exporte Jan&ndash;Okt 2026 (+22,8%), während ein breiter All-Roboter-Korb im Halbjahr mit RMB24,85 Mrd. (etwa US$3,50 Mrd.), plus 359%, berichtet wurde. Der Unterschied ist nicht die Nachfrage, sondern das Zoll-Kaliber: der breite Korb fasst Reiniger, bionische Maschinen und Arme zusammen, über 70% seines Werts sind Reinigungsroboter, Industriearme erwarben etwa US$0,89 Mrd. Diese Analyse liest Tarifpositionen, Anmelder, Endbestimmungsland und Bauteile; Anbieter-Auslieferungsanteile sind ein separater Beitrag.",
        "alt": "Zolltarif-Korbaufteilung: Industriearme, humanoide und vierbeinige bionische Maschinen und Reinigungsroboter auf HS-Codes aufgeteilt, Export-Zielkarte und Stückdurchschnitts-Diagramm, neutrale flache Editorial-Illustration",
        "caption": "Illustration. Roboter-Exporte verteilen sich auf mehrere HS-Positionen; der breite Schlagzeilen-Korb wird von Reinigungsmaschinen dominiert, nicht von Industriearmen. Bild mit KI erzeugt.",
        "read": "9 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "중국 로봇 수출에 단일 세관번호 없다: 청소기·생체모방·암은 별개 바구니",
        "seo_title": "로봇 수출: HS코드·목적지·부품 세관 구분",
        "desc": "중국 세관 장부는 로봇 수출을 별도 HS 호번으로 나눕니다. 산업용 암은 8479.50, 지능형 생체모방 휴머노이드·사족은 신설 8479.8970호, 청소기는 8508호, 부품은 8483·8501·8537에 흩어져 잡힙니다. RMB248.5억(2026 상반기, +359%) 폭넓은 바구니의 70% 이상은 청소 로봇이고, 산업용 로봇은 약 US$8.9억입니다. 중국은 2025년 산업용 로봇 순수출국이 됐지만 흑자는 얇고(US$2.965억), 수입의 72.1%는 여전히 일본산이며, 일반무역이 79.9%, 가공무역은 10% 미만입니다. 세 바구니는 가산 불가입니다.",
        "h1": "중국 로봇 수출에 단일 세관번호는 없다: 청소기·생체모방·산업용 암은 별개 바구니",
        "kicker": "분석 &middot; 2027년 1월 2일",
        "standfirst": "중국 로봇 수출 숫자는 두 갈래로 벌어져 있습니다. 산업용 로봇 세관 라인은 2026년 1~10월 US$16.543억 수출(+22.8%)을 기록했고, 폭넓은 모든 로봇 바구니는 상반기 RMB248.5억(약 US$35.0억), +359%로 보도됩니다. 차이는 수요가 아니라 세관 칼리버입니다. 폭넓은 바구니는 청소기·생체모방·암을 한데 묶고, 가치의 70% 이상이 청소 로봇이며 산업용 암은 약 US$8.9억입니다. 이 글은 관세호번·신고자·최종 목적지·부품 위치를 읽습니다. 벤더 출하 점유율은 별도 글에서 다룹니다.",
        "alt": "세관 관세호번 바구니 분할: 산업용 암, 휴머노이드·사족 생체모방, 청소 로봇이 HS코드로 쪼개진 모습, 수출 목적지 지도와 단가 평균 차트, 중립 플랫 편집 삽화",
        "caption": "삽화. 로봇 수출은 여러 HS 호번으로 나뉘며, 폭넓은 헤드라인 바구니는 산업용 암이 아니라 청소기로 지배됩니다. AI로 생성한 이미지.",
        "read": "7분",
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


BODY_FILES = {"en": "cx-en.html", "de": "cx-de.html", "ko": "cx-ko.html"}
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
