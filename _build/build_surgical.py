# -*- coding: utf-8 -*-
"""Build the trilingual page: China's surgical robots, prices and the consumable annuity."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-surgical-robots-price-war"
IMG = "assets/products/china-surgical-robots.webp"
DATE = "2026-12-27"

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
        "title": "China's surgical robots won the tender. The margin is still in the consumable",
        "seo_title": "China's surgical robots won the tender. The margin isn't.",
        "desc": "Beijing wrote a price code for robot surgery, provinces cut machine prices by a quarter, and domestic brands took 63% of laparoscopic awards. The annuity behind the install base is still missing.",
        "h1": "China's surgical robots won the tender. The margin is still in the consumable",
        "kicker": "Analysis &middot; December 27, 2026",
        "standfirst": "In 2026 Beijing wrote a national fee code for robot surgery, forced provincial bulk buying and lifted the permit cap. Domestic brands now win most laparoscopic tenders, at prices 25% lower than a year ago. The machines are arriving faster than the recurring revenue that is supposed to pay for them.",
        "alt": "A white multi-arm surgical robot on a trolley beside an operating table under a surgical lamp",
        "caption": "Illustration. A multi-port surgical robot averages about RMB 11.4m ($1.6m) in Chinese public tenders, against RMB 16m for a da Vinci. Image generated with AI.",
        "read": "10 min read",
    },
    "de": {
        "lang": "de",
        "title": "Chinas Operationsroboter gewinnen die Ausschreibung &ndash; die Marge bleibt beim Verbrauchsmaterial",
        "seo_title": "Chinas Roboterchirurgie: gewonnen, nicht verdient",
        "desc": "Peking schreibt eine Geb&uuml;hrenposition f&uuml;r Roboterchirurgie, die Provinzen dr&uuml;cken den Ger&auml;tepreis um ein Viertel, chinesische Marken holen 63% der Laparoskopie-Zuschl&auml;ge. Die Rente hinter dem installierten Bestand fehlt weiter.",
        "h1": "Chinas Operationsroboter gewinnen die Ausschreibung &ndash; die Marge bleibt beim Verbrauchsmaterial",
        "kicker": "Analyse &middot; 27. Dezember 2026",
        "standfirst": "2026 hat Peking eine nationale Geb&uuml;hrenposition f&uuml;r Roboterchirurgie geschrieben, provinziale Mengenvergaben erzwungen und die Genehmigungsquote angehoben. Chinesische Marken gewinnen die meisten Laparoskopie-Ausschreibungen, zu Preisen, die ein Viertel unter dem Vorjahr liegen. Die Maschinen kommen schneller an als der wiederkehrende Umsatz, der sie bezahlen soll.",
        "alt": "Ein wei&szlig;er Operationsroboter mit mehreren Armen auf einem Wagen neben einem Operationstisch unter einer Operationsleuchte",
        "caption": "Illustration. Ein Mehrarm-Operationsroboter kostet in chinesischen Ausschreibungen im Schnitt 11,4 Mio. Yuan (1,6 Mio. Dollar), ein da Vinci rund 16 Mio. Bild mit KI erzeugt.",
        "read": "9 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "중국 수술로봇은 입찰에서 이겼다. 마진은 아직 소모품에 있다",
        "desc": "중국은 수술로봇 수가 코드를 만들고 성 단위 대량구매로 기계값을 25% 깎았으며, 복강경 입찰의 63%를 자국 브랜드가 가져갔다. 설치 기반을 떠받칠 반복 매출은 아직 없다.",
        "h1": "중국 수술로봇은 입찰에서 이겼다. 마진은 아직 소모품에 있다",
        "kicker": "분석 &middot; 2026년 12월 27일",
        "standfirst": "2026년 중국은 수술로봇 전용 수가를 만들고, 성 단위 대량구매를 의무화하고, 허가 쿼터를 143.6% 늘렸다. 복강경 입찰은 이미 자국 브랜드가 다수이고 값은 1년 만에 25% 내렸다. 기계는 그 기계를 먹여 살릴 반복 매출보다 빠르게 들어오고 있다.",
        "alt": "수술등 아래 수술대 옆에 서 있는 흰색 다관절 수술로봇",
        "caption": "삽화. 중국 공개입찰에서 다관절 수술로봇 평균 낙찰가는 1,143만 위안(약 161만 달러), 다빈치는 1,597만 위안이다. AI로 생성한 이미지.",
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
          <span class="date">Dec 27, 2026</span>
          <span class="sep">&middot;</span>
          <span class="last-upd">Updated Dec 27, 2026</span>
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


BODY_FILES = {"en": "surg-en.html", "de": "surg-de.html", "ko": "surg-ko.html"}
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
