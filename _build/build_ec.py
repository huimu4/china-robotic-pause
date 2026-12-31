# -*- coding: utf-8 -*-
"""Build the trilingual page: China eldercare robot purchase finance / who pays."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-eldercare-robot-purchase-finance"
IMG = "assets/products/china-eldercare-robot-purchase-finance.webp"
DATE = "2027-01-01"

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
        "title": "China's eldercare robots: institutions and government buy them; households still do not pay",
        "seo_title": "China eldercare robots: who pays, subsidies and insurance",
        "desc": "China's 323m people aged 60+ and a 5m&ndash;5.5m care-worker shortage back a ~RMB9.1bn 2025 eldercare robot market, but deployments split roughly institutions 50%, community 30%, home 20%. Subsidies cap at RMB1,500&ndash;2,000 per hardware unit; LTC insurance reimburses care services, not robot hardware, and many purchased units sit idle.",
        "h1": "China's eldercare robots: institutions and government buy them; households still do not pay",
        "kicker": "Analysis &middot; January 1, 2027",
        "standfirst": "In June 2025 a Fujian civil-affairs bureau bought four delivery robots at RMB178,000 each and three guide robots at RMB120,000 each; a Shanxi bureau added three incontinence-care robots at RMB39,000 each. These are institutional and government contracts, not household choices. Against 323.38m Chinese aged 60+ and a care-worker shortage of 5m&ndash;5.5m, the 2025 smart eldercare robot market is about RMB9.1bn, yet deployment splits roughly institutions 50%, community 30%, home 20%. Subsidies cap at RMB1,500&ndash;2,000 per hardware unit, and long-term care insurance reimburses care services rather than robot hardware; the bottleneck is a durable payment line between the government or institution that buys the machine and the older resident it serves.",
        "alt": "A government procurement ledger and an institutional care floor on one side, a household wallet on the other, care robots and nursing beds in the background, neutral flat editorial illustration",
        "caption": "Illustration. The payer is a nursing home, civil-affairs bureau or subsidized community program; the household budget is the weakest segment. Image generated with AI.",
        "read": "9 min read",
    },
    "de": {
        "lang": "de",
        "title": "Chinas Pflegeroboter: Träger und Behörden kaufen, Haushalte zahlen noch nicht",
        "seo_title": "Pflegeroboter China: Käufer, Förderung, Pflegeversicherung",
        "desc": "Über 323 Mio. Menschen ab 60 und ein Pflegekräftemangel von 5&ndash;5,5 Mio. stützen 2025 einen Markt von rund RMB9,1 Mrd.; die Einsätze verteilen sich grob auf Einrichtungen 50%, Gemeinde 30%, Haushalt 20%. Förderung ist auf RMB1.500&ndash;2.000 je Gerät gedeckelt, die Pflegeversicherung vergütet Dienstleistungen, keine Roboterhardware; viele gekaufte Geräte stehen untätig.",
        "h1": "Chinas Pflegeroboter: Träger und Behörden kaufen, Haushalte zahlen noch nicht",
        "kicker": "Analyse &middot; 1. Januar 2027",
        "standfirst": "Im Juni 2025 kaufte eine fujianische Behörde vier Lieferroboter für je RMB178.000 und drei Führungsroboter für je RMB120.000; eine Behörde in Shanxi ergänzte drei Inkontinenzpflege-Roboter für je RMB39.000. Es handelt sich um institutionelle und Regierungsaufträge, nicht um Haushaltsentscheidungen. Bei 323,38 Mio. Menschen ab 60 und einem Pflegekräftemangel von 5&ndash;5,5 Mio. liegt der Markt 2025 bei rund RMB9,1 Mrd., doch die Einsätze verteilen sich grob auf Einrichtungen 50%, Gemeinde 30%, Haushalt 20%. Die Förderung ist auf RMB1.500&ndash;2.000 je Gerät gedeckelt, die Pflegeversicherung vergütet Pflegedienstleistungen statt Roboterhardware; der Engpass ist eine tragfähige Zahlungslinie zwischen kaufender Behörde oder Einrichtung und dem älteren Bewohner.",
        "alt": "Ein Beschaffungsbuch und ein Pflegesaal auf der einen Seite, eine Haushaltsbörse auf der anderen, Pflegeroboter und Pflegebetten im Hintergrund, neutrale flache Editorial-Illustration",
        "caption": "Illustration. Zahler ist ein Pflegeheim, eine Zivilbehörde oder ein gefördertes Gemeindeangebot; das Haushaltsbudget ist das schwächste Segment. Bild mit KI erzeugt.",
        "read": "9 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "중국 요양로봇: 기관·정부가 사들이고, 가정 지갑은 아직 약합니다",
        "seo_title": "중국 요양로봇: 구매 주체, 보조금, 장기요양보험",
        "desc": "60세 이상 3억 2,338만 명, 요양보호사 부족 500만~550만 명이 받치는 2025년 시장 약 91억 위안. 배치는 기관 약 50%, 지역사회 30%, 가정 20%로 나뉩니다. 보조금은 하드웨어 대당 1,500~2,000위안 상한, 장기요양보험은 로봇 하드웨어가 아닌 돌봄 서비스를 급여하며, 구매된 기기 중 상당수가 유휴 상태입니다.",
        "h1": "중국 요양로봇: 기관·정부가 사들이고, 가정 지갑은 아직 약합니다",
        "kicker": "분석 &middot; 2027년 1월 1일",
        "standfirst": "2025년 6월 푸젠성 한 민정국이 배송 로봇 4대를 대당 17.8만 위안, 안내 로봇 3대를 대당 12만 위안에 샀고, 산시성 한 기관이 배변케어 로봇 3대를 대당 3.9만 위안을 추가했습니다. 이는 가정 선택이 아니라 기관·정부 계약입니다. 60세 이상 3억 2,338만 명, 요양보호사 부족 500만~550만 명을 배경으로 2025년 지능형 요양로봇 시장은 약 91억 위안이지만, 배치는 기관 약 50%, 지역사회 30%, 가정 20%입니다. 보조금은 하드웨어 대당 1,500~2,000위안 상한, 장기요양보험은 로봇 하드웨어가 아닌 돌봄 서비스를 급여하며, 병목은 기기를 사는 정부·기관과 돌봄을 받는 노인 사이의 지속 가능한 지급선입니다.",
        "alt": "한쪽에는 정부 조달 장부와 기관 요양 공간, 다른 쪽에는 가정 지갑, 배경에 요양로봇과 요양 침대, 중립 플랫 편집 삽화",
        "caption": "삽화. 지급자는 요양원·민정국·보조금 커뮤니티 프로그램이며, 가정 예산이 가장 약한 구간입니다. AI로 생성한 이미지.",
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
          <span class="date">Jan 1, 2027</span>
          <span class="sep">&middot;</span>
          <span class="last-upd">Updated Jan 1, 2027</span>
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


BODY_FILES = {"en": "ec-en.html", "de": "ec-de.html", "ko": "ec-ko.html"}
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
