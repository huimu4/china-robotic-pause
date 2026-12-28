# -*- coding: utf-8 -*-
"""Build the trilingual page: China roller-screw grinder bottleneck."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-roller-screw-grinder-bottleneck"
IMG = "assets/products/china-roller-screw-grinder-bottleneck.webp"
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
        "title": "China's screw plants are built. The grinders still decide the output",
        "seo_title": "China's screw plants built. Grinders decide output",
        "desc": "China's screw makers announced million-unit capacity plans in 2026, but the high-precision thread grinders behind them run 12–24 month lead times at tens of millions RMB per unit. Domestic grinders are in small batch; yield and long-term accuracy are not yet proven.",
        "h1": "China's screw plants are built. The grinders still decide the output",
        "kicker": "Analysis &middot; December 29, 2026",
        "standfirst": "Leaderdrive's 10 July 2026 inquiry response shows the real constraint: the grinders that cut a nut thread to a few microns come from a handful of German and Japanese brands, on 12–24 month schedules. Chinese makers race against grinder delivery, heat-treatment know-how and a 60–70% yield against above 85% overseas. The buildings are financed; the machines and the yield record remain to be proved.",
        "alt": "High-precision thread grinders beside a row of planetary roller screws under cool workshop light",
        "caption": "Illustration. China's announced screw capacity tracks grinder delivery times and a 60–70% versus above-85% yield gap. Image generated with AI.",
        "read": "11 min read",
    },
    "de": {
        "lang": "de",
        "title": "Chinas Spindelwerke sind gebaut. Die Schleifer entscheiden über die Lieferung",
        "seo_title": "Chinas Spindelwerke gebaut. Schleifer entscheiden",
        "desc": "Chinas Spindelhersteller kündigten 2026 Millionen-Einheiten-Kapazitäten an, doch die hochpräzisen Gewindeschleifer dahinter haben 12–24 Monate Lieferzeit zu mehreren Millionen Yuan pro Einheit. Heimische Schleifer sind in Kleinserie; Ausbeute und Langzeitgenauigkeit sind noch nicht bewiesen.",
        "h1": "Chinas Spindelwerke sind gebaut. Die Schleifer entscheiden über die Lieferung",
        "kicker": "Analyse &middot; 29. Dezember 2026",
        "standfirst": "Leaderdrives Antwort auf die Anfrage vom 10. Juli 2026 zeigt die wahre Grenze: die Schleifmaschinen, die ein Muttergewinde auf wenige Mikrometer schleifen, kommen von einer Handvoll deutscher und japanischer Marken, auf 12–24 Monate geplanter Lieferung. Chinas Hersteller laufen gegen Maschinen-Lieferzeit, Wärmebehandlungs-Know-how und eine Ausbeute von 60–70% gegenüber über 85% im Ausland. Die Gebäude sind finanziert; die Maschinen und der Ausbeutebeleg fehlen noch.",
        "alt": "Hochpräzise Gewindeschleifer neben einer Reihe von Planeten-Rollenspindeln im kühlen Werkstattlicht",
        "caption": "Illustration. Chinas angekündigte Spindel-Kapazität folgt den Schleifmaschinen-Lieferzeiten und einer Ausbeute 60–70% gegenüber über 85%. Bild mit KI erzeugt.",
        "read": "11 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "중국 스크루 공장은 지어졌다. 연삭기가 출하를 가른다",
        "seo_title": "중국 스크루 공장 완공, 연삭기가 출하 결정",
        "desc": "중국 스크루 제조사는 2026년 백만 단위 용량을 발표했으나, 그 뒤의 고정밀 나사 연삭기는 12~24개월 납기에 대당 수천만 위안이다. 국산 연삭기는 소량 로트 단계며 수율과 장기 정밀도는 아직 검증되지 않았다.",
        "h1": "중국 스크루 공장은 지어졌다. 연삭기가 출하를 가른다",
        "kicker": "분석 &middot; 2026년 12월 29일",
        "standfirst": "녹의협파 2026년 7월 10일 문답 회신이 실제 병목을 보여준다. 나사산을 마이크로미터로 깎는 연삭기는 독일·일본 소수 업체의 12~24개월 납기다. 중국 제조사는 연삭기 납기, 열처리 노하우, 60~70% 대 85% 이상의 수율 격차와 싼다. 건물은 세워졌고 설비와 수율 기록은 증명이 남았다.",
        "alt": "작업장 차가운 조명 아래 행성 롤러스크루 여러 대 옆 놓인 고정밀 나사 연삭기",
        "caption": "삽화. 중국 발표 스크루 용량은 연삭기 납기와 60~70% 대 85% 이상 수율 격차를 따른다. AI로 생성한 이미지.",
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


BODY_FILES = {"en": "sr-en.html", "de": "sr-de.html", "ko": "sr-ko.html"}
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
