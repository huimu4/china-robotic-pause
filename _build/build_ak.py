# -*- coding: utf-8 -*-
"""Build the trilingual page: humanoid factory acceptance KPI."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-humanoid-factory-acceptance-kpi"
IMG = "assets/products/china-humanoid-factory-acceptance-kpi.webp"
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
        "title": "A 98% success rate does not pass factory acceptance. The second order does.",
        "seo_title": "Humanoid factory acceptance: why 98% success still fails",
        "desc": "Public humanoid pilot numbers are mostly targets or single scorecard slices. Factory acceptance needs a named station holding the takt, measured availability, an MTBF that fits the downtime budget, and a repeat paid order. Figure-BMW, Atlas-Hyundai, Agility-GXO and Chinese 3C pilots read against real line KPIs.",
        "h1": "A 98% success rate does not pass factory acceptance. The second order does.",
        "kicker": "Analysis &middot; December 30, 2026",
        "standfirst": "Figure 02 ran 1,250+ hours at BMW Spartanburg, loading 90,000+ parts and helping build 30,000+ X3s, but its 99% success, zero-intervention KPIs were targets, not published results, and the Forbes review found one working machine at a time. Factory acceptance does not run on demo success: it needs a station that holds the beat, measured availability over real shifts, a failure interval inside the downtime budget, and then a second paid order from the same customer.",
        "alt": "A factory acceptance checklist and a robot cell on a neutral studio background, with a station gauge and an order stamp motif",
        "caption": "Illustration. A demo success rate does not equal a passed factory acceptance; the second paid order is the real validation. Image generated with AI.",
        "read": "12 min read",
    },
    "de": {
        "lang": "de",
        "title": "Eine Erfolgsquote von 98 % besteht die Werksabnahme nicht. Die Zweitbestellung schon.",
        "seo_title": "Humanoid-Werksabnahme: 98% Erfolg reicht nicht",
        "desc": "Öffentliche Humanoid-Pilotenzahlen sind meist Ziele oder einzelne Wertkartenschnitte. Die Werksabnahme braucht eine Station, die den Takt hält, gemessene Verfügbarkeit, einen MTBF innerhalb des Ausfallbudgets und einen wiederholten bezahlten Auftrag. Figure-BMW, Atlas-Hyundai, Agility-GXO und chinesische 3C-Piloten gelesen gegen echte Linien-KPIs.",
        "h1": "Eine Erfolgsquote von 98 % besteht die Werksabnahme nicht. Die Zweitbestellung schon.",
        "kicker": "Analyse &middot; 30. Dezember 2026",
        "standfirst": "Figure 02 lief 1.250+ Stunden bei BMW Spartanburg, lud 90.000+ Teile und half, über 30.000 X3 zu bauen, doch die 99%-Erfolgs- und Null-Interventions-KPIs waren Ziele, keine veröffentlichten Ergebnisse, und die Forbes-Nachprüfung fand zeitweise eine Arbeitsmaschine. Die Werksabnahme läuft nicht nach Demo-Erfolg: sie braucht eine Station, die den Beat hält, gemessene Verfügbarkeit über echte Schichten, einen Fehlerabstand im Ausfallbudget und danach einen zweiten bezahlten Auftrag desselben Kunden.",
        "alt": "Werksabnahme-Checkliste und eine Roboterzelle vor neutralem Studiohintergrund, mit Taktskala und Auftragsstempel-Motiv",
        "caption": "Illustration. Eine Demo-Erfolgsquote ist keine bestandene Werksabnahme; die zweite bezahlte Bestellung ist die echte Validierung. Bild mit KI erzeugt.",
        "read": "12 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "98% 성공률로는 공장 수락을 통과하지 못한다. 두 번째 주문이 통과시킨다.",
        "seo_title": "휴머노이드 공장 인증: 98% 성공론 부족",
        "desc": "공개된 휴머노이드 파일럿 숫자는 대부분 목표이거나 생산 스코어카드의 한 조각이다. 공장 수락에는 택트를 지키는 지정 스테이션, 실제 교대에 걸친 측정 가용성, 다운타임 예산 안에 드는 MTBF, 그리고 반복 유료 주문이 필요하다. Figure–BMW, Atlas–현대, Agility–GXO, 중국 3C 파일럿을 실제 라인 KPI로 대조한다.",
        "h1": "98% 성공률로는 공장 수락을 통과하지 못한다. 두 번째 주문이 통과시킨다.",
        "kicker": "분석 &middot; 2026년 12월 30일",
        "standfirst": "Figure 02는 BMW 스파탄버그에서 1,250시간 이상 돌려 9만여 부품을 적재하고 3만여 X3 만든 일을 도왔지만, 99% 성공·제로 개입 KPI는 공개된 결과가 아닌 목표였고, 포브스 점검에선 한 번에 한 대만 일하는 모습이었다. 데모 성공률로 공장 수락이 통과하지 않는다. 택트를 지키는 스테이션, 실제 교대의 측정 가용성, 다운타임 예산 안의 고장 간격, 그리고 같은 고객의 두 번째 유료 주문이 필요하다.",
        "alt": "공장 수락 체크리스트와 로봇 셀을 중립 스튜디오 배경에, 택트 게이지와 주문 도장 모티브",
        "caption": "삽화. 데모 성공률은 통과한 공장 수락이 아니며, 두 번째 유료 주문이 진짜 검증이다. AI로 생성한 이미지.",
        "read": "12분",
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


BODY_FILES = {"en": "ak-en.html", "de": "ak-de.html", "ko": "ak-ko.html"}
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
