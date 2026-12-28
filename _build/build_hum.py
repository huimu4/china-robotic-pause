# -*- coding: utf-8 -*-
"""Build the trilingual page: China's humanoid order book, deliveries and invoices."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-humanoid-order-book"
IMG = "assets/products/china-humanoid-invoices.webp"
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
        "title": "China built 40,000 humanoids in six months. The invoices are another matter",
        "seo_title": "40,000 humanoids built. The invoices are another matter",
        "desc": "China's factories made over 40,000 humanoids in the first half of 2026 and shipped about 25,000 worldwide. The buyers were vocational universities, provincial labs and local state platforms, paying on a treasury calendar.",
        "h1": "China built 40,000 humanoids in six months. The invoices are another matter",
        "kicker": "Analysis &middot; December 28, 2026",
        "standfirst": "Production, shipments and revenue are three different numbers, and in 2026 they tell three different stories. A public procurement contract from Harbin shows why: half the money is paid after acceptance, and only after the finance bureau releases the budget.",
        "alt": "A humanoid robot standing in a bright university training hall beside workbenches and spare joints",
        "caption": "Illustration. A vocational university in Harbin paid RMB 9.8m ($1.38m) for one humanoid teaching and data-collection centre, with half the sum due after fiscal release. Image generated with AI.",
        "read": "11 min read",
    },
    "de": {
        "lang": "de",
        "title": "China baute in sechs Monaten 40.000 Humanoide. Die Rechnungen sind etwas anderes",
        "seo_title": "40.000 Humanoide gebaut, wenige bezahlt",
        "desc": "Chinas Fabriken bauten im ersten Halbjahr 2026 &uuml;ber 40.000 Humanoide und lieferten weltweit rund 25.000 aus. Die K&auml;ufer waren Berufsuniversit&auml;ten, Provinzlabore und kommunale Staatsplattformen, die nach dem Kalender der Finanzkasse zahlen.",
        "h1": "China baute in sechs Monaten 40.000 Humanoide. Die Rechnungen sind etwas anderes",
        "kicker": "Analyse &middot; 28. Dezember 2026",
        "standfirst": "Produktion, Auslieferung und Umsatz sind drei verschiedene Zahlen, und 2026 erz&auml;hlen sie drei verschiedene Geschichten. Ein Beschaffungsvertrag aus Harbin zeigt warum: Die H&auml;lfte wird nach der Abnahme f&auml;llig, und erst nachdem die Finanzbeh&ouml;rde das Budget freigegeben hat.",
        "alt": "Ein humanoider Roboter in einer hellen Lehrhalle einer Universit&auml;t, neben Werkb&auml;nken und Ersatzgelenken",
        "caption": "Illustration. Eine Berufsuniversit&auml;t in Harbin zahlte 9,8 Mio. Yuan (1,38 Mio. Dollar) f&uuml;r ein Lehr- und Datensammelzentrum, die H&auml;lfte davon nach Freigabe der Haushaltsmittel. Bild mit KI erzeugt.",
        "read": "10 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "중국은 6개월에 휴머노이드 4만 대를 만들었다. 청구서는 다른 문제다",
        "desc": "중국 공장은 2026년 상반기에 휴머노이드 4만 대 이상을 생산하고 세계에 약 2만 5천 대를 출하했다. 구매자는 직업대학, 성급 연구소, 지방 국유 플랫폼이었고, 이들은 재정 당국의 달력에 맞춰 지급한다.",
        "h1": "중국은 6개월에 휴머노이드 4만 대를 만들었다. 청구서는 다른 문제다",
        "kicker": "분석 &middot; 2026년 12월 28일",
        "standfirst": "생산, 출하, 매출은 서로 다른 세 숫자이고 2026년에는 세 가지 다른 이야기를 한다. 하얼빈의 공공조달 계약서가 이유를 보여준다. 절반은 검수 후, 그리고 재정 당국이 예산을 방출한 뒤에 지급된다.",
        "alt": "대학의 밝은 실습장에 서 있는 휴머노이드 로봇, 작업대와 예비 관절 부품",
        "caption": "삽화. 하얼빈의 한 직업대학은 휴머노이드 교육·데이터 수집 센터에 980만 위안(약 138만 달러)을 지급했고, 절반은 재정 자금 방출 후에 지급된다. AI로 생성한 이미지.",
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


BODY_FILES = {"en": "hum-en.html", "de": "hum-de.html", "ko": "hum-ko.html"}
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
