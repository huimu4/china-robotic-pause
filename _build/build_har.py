# -*- coding: utf-8 -*-
"""Build the trilingual page: China's harmonic reducer margin compression."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-harmonic-margin-compression"
IMG = "assets/products/china-harmonic-margin.webp"
DATE = "2026-12-28"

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
        "title": "China's reducer boom is volume. The margin is a different story",
        "seo_title": "Record reducer volume. Margins slip the other way",
        "desc": "China's largest harmonic reducer maker grew revenue 45% in nine months of 2026, but gross margin fell to 32.7% from 52.5% in 2021. The price war started in standard industrial units and is moving into humanoid-size reducers.",
        "h1": "China's reducer boom is volume. The margin is a different story",
        "kicker": "Analysis &middot; December 28, 2026",
        "standfirst": "Leaderdrive's gross margin dropped from 52.5% in 2021 to 32.7% in the first three quarters of 2026, even as revenue rose 45%. The price war began in the cheap standard industrial tier and is now reaching the small-size reducers that go into humanoid arms; one maker holds a thin profit, the rest scale on capex and investor money.",
        "alt": "A row of compact harmonic reducers on a machinist's workbench beside a robotic arm joint",
        "caption": "Illustration. China's reducer industry shipped a record volume in 2026 while unit prices kept falling; the leader's gross margin fell below 33%. Image generated with AI.",
        "read": "11 min read",
    },
    "de": {
        "lang": "de",
        "title": "Chinas Getriebeboom ist das Volumen. Die Marge ist eine andere Geschichte",
        "seo_title": "Rekord-Getriebeabsatz, die Marge läuft davon",
        "desc": "Chinas größter Harmonic-Getriebehersteller steigerte in den ersten neun Monaten 2026 den Umsatz um 45%, die Bruttomarge fiel aber von 52,5% (2021) auf 32,7%. Der Preiskampf begann im Standardsegment und erreicht jetzt die Humanoide-Größe.",
        "h1": "Chinas Getriebeboom ist das Volumen. Die Marge ist eine andere Geschichte",
        "kicker": "Analyse &middot; 28. Dezember 2026",
        "standfirst": "Die Bruttomarge von Leaderdrive fiel von 52,5% (2021) auf 32,7% in den ersten drei Quartalen 2026, obwohl der Umsatz um 45% wuchs. Der Preiskampf begann im günstigen Standard-IndustrieSegment und erreicht jetzt die kleinen Getriebe für humanoide Arme; ein Hersteller hält eine dünne Marge, die anderen skalieren mit Kapital und Anlegergeld.",
        "alt": "Eine Reihe kompakter Harmonic-Getriebe auf einem Werkbanktisch neben einem Roboterarm-Gelenk",
        "caption": "Illustration. Chinas Getriebeindustrie lieferte 2026 Rekordvolumen bei weiter fallenden Preisen; die Bruttomarge des Marktführers fiel unter 33%. Bild mit KI erzeugt.",
        "read": "10 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "중국 감속기 출하량은 기록 경신인데, 마진은 다른 이야기",
        "desc": "중국 최대 하모닉 감속기 업체는 2026년 9개월 매출을 45% 늘렸으나 매출총이익률은 2021년 52.5%에서 32.7%로 떨어졌다. 가격 전쟁은 표준 산업용 등급에서 시작해 휴머노이드 소형급으로 번지는 중이다.",
        "h1": "중국 감속기 출하량은 기록 경신인데, 마진은 다른 이야기",
        "kicker": "분석 &middot; 2026년 12월 28일",
        "standfirst": "녹의협파의 매출총이익률은 2021년 52.5%에서 2026년 3분기 32.7%로 떨어졌고, 매출은 45% 늘었다. 가격 전쟁은 저가 표준 산업용 등급에서 시작해 휴머노이드 팔의 소형 감속기로 옮아가고 있다. 한 업체만 얇은 마진을 유지하고 나머지는 자본과 투자자 자금으로 스케일링한다.",
        "alt": "로봇 팔 관절 옆 작업대에 놓인 소형 하모닉 감속기 여러 대",
        "caption": "삽화. 중국 감속기 산업은 2026년 기록 물량을 출하했으나 단가는 계속 내렸고, 리더 업체 마진은 33% 아래로 떨어졌다. AI로 생성한 이미지.",
        "read": "8분",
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
          <span class="date">Dec 28, 2026</span>
          <span class="sep">&middot;</span>
          <span class="last-upd">Updated Dec 28, 2026</span>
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


BODY_FILES = {"en": "har-en.html", "de": "har-de.html", "ko": "har-ko.html"}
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
