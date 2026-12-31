# -*- coding: utf-8 -*-
"""Build the trilingual page: China industrial robot replacement cycle / retirement window."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-industrial-robot-replacement-cycle"
IMG = "assets/products/china-industrial-robot-replacement-cycle.webp"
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
        "title": "China's 2018&ndash;2021 robot fleet is still mid-life: the replacement wave arrives after 2029",
        "seo_title": "Robot installed base: replacement cycle, retirement window",
        "desc": "China ended 2024 with 2.03m robots in operation; the 2018&ndash;2021 batch of 732k is five to eight years old. Read the tax, IFR-stock and mechanical clocks, the installed-base-vs-flow split, maintenance, used-arm residual value and remanufacturing.",
        "h1": "China's 2018&ndash;2021 robot fleet is still mid-life: the replacement wave arrives after 2029",
        "kicker": "Analysis &middot; December 31, 2026",
        "standfirst": "China ended 2024 with 2,027,190 industrial robots in operation and installed 354,226 more in 2025; the 2018&ndash;2021 batch of about 732,000 units is five to eight years old at the end of 2026. This analysis separates tax depreciation, the IFR twelve-year stock convention and actual mechanical life, reads the installed base against the annual flow, then examines maintenance, used-arm residual value and remanufacturing.",
        "alt": "A lineup of aged six-axis factory arms on one side and a new automated cell on the other, with a three-clock timeline for tax, statistical stock and mechanical life, on a neutral studio background",
        "caption": "Illustration. The 2018&ndash;2021 China fleet sits mid-life; retirement windows split across 2030&ndash;2033, and current installations are expansion rather than substitution. Image generated with AI.",
        "read": "9 min read",
    },
    "de": {
        "lang": "de",
        "title": "Chinas Roboter-Bestand 2018&ndash;2021 ist noch mittellang: die Ersatzwelle kommt erst nach 2029",
        "seo_title": "Roboter-Bestand China: Ersatzzyklus und Austauschfenster",
        "desc": "China hatte Ende 2024 2,03 Mio. Roboter im Einsatz; das 2018&ndash;2021-Kontingent von 732k ist fünf bis acht Jahre alt. Steuer-, IFR-Bestands- und Maschinenuhr, Bestand gegen Zulauf, Wartung, Gebraucht-Restwert und Remanufacturing.",
        "h1": "Chinas Roboter-Bestand 2018&ndash;2021 ist noch mittellang: die Ersatzwelle kommt erst nach 2029",
        "kicker": "Analyse &middot; 31. Dezember 2026",
        "standfirst": "China hatte Ende 2024 2.027.190 Industrieroboter im Einsatz und installierte 2025 weitere 354.226 Einheiten; das 2018&ndash;2021-Kontingent von rund 732.000 Einheiten ist Ende 2026 fünf bis acht Jahre alt. Diese Analyse trennt Steuerabschreibung, die IFR-Zwölf-Jahres-Bestandskonvention und tatsächliche mechanische Lebensdauer, liest den Bestand gegen den jährlichen Zulauf und prüft Wartung, Gebraucht-Restwert und Remanufacturing.",
        "alt": "Reihe älterer Sechsachs-Arme auf einer Seite, neue automatisierte Zelle auf der anderen, eine Drei-Uhren-Zeitleiste für Steuer-, Statistik- und Maschinenlebensdauer vor neutralem Studiohintergrund",
        "caption": "Illustration. Der 2018&ndash;2021-Bestand Chinas ist mittellang; die Austauschfenster liegen 2030&ndash;2033, laufende Installationen sind Expansion statt Substitution. Bild mit KI erzeugt.",
        "read": "9 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "중국 2018&ndash;2021 로봇 집단은 아직 중기: 교체 물결은 2029년 이후에 옵니다",
        "seo_title": "중국 로봇 재교체 주기: 설치 재고, 퇴역 시점",
        "desc": "중국은 2024년 말 203만 대를 운용했고 2018&ndash;2021 집단 73만 2,000대는 연식 5~8년입니다. 세금·IFR 재고·기계 수명 세 시계, 재고 대비 유입, 유지보수, 중고 잔존가치, 재제조를 읽습니다.",
        "h1": "중국 2018&ndash;2021 로봇 집단은 아직 중기: 교체 물결은 2029년 이후에 옵니다",
        "kicker": "분석 &middot; 2026년 12월 31일",
        "standfirst": "중국은 2024년 말 산업용 로봇 202만 7,190대를 운용했고 2025년 35만 4,226대를 추가 설치했습니다. 2018&ndash;2021 집단 약 73만 2,000대는 2026년 말 연식 5~8년입니다. 세금 감가상각, IFR 12년 재고 관행, 실제 기계 수명을 구분하고 재고와 연간 유입을 비교한 뒤 유지보수, 중고 잔존가치, 재제조를 짚습니다.",
        "alt": "한쪽에는 노후 6축 아암이 줄지어, 다른 쪽에는 신규 자동화 셀, 세금·통계 재고·기계 수명 세 시계 타임라인이 놓인 중립 스튜디오 배경",
        "caption": "삽화. 중국 2018&ndash;2021 집단은 중기 수명이고, 퇴역 창구는 2030&ndash;2033년에 걸치며 현재 설치는 대체가 아니라 확장입니다. AI로 생성한 이미지.",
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


BODY_FILES = {"en": "rep-en.html", "de": "rep-de.html", "ko": "rep-ko.html"}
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
