# -*- coding: utf-8 -*-
"""Build the trilingual page: China RaaS rental, showroom vs factory."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-raas-rental-showroom-factory"
IMG = "assets/products/china-raas-rental-showroom-factory.webp"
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
        "title": "China's robot-as-a-service boom is renting machines to galas and showrooms. The factory payroll hasn't changed hands",
        "seo_title": "China's RaaS boom rents robots to galas, not factories",
        "desc": "China's 2025 robot rental market was about RMB 1bn (USD 141m), and most orders came from galas and showrooms. Even warehouse AMR leader Geek+ booked only 0.10% of H1 2025 revenue from RaaS; subsidies back equipment purchase, not the service that keeps the asset.",
        "h1": "China's robot-as-a-service boom is renting machines to galas and showrooms. The factory payroll hasn't changed hands",
        "kicker": "Analysis &middot; December 30, 2026",
        "standfirst": "China's robot rental market was about RMB 1bn (roughly USD 141m) in 2025, and more than half of orders came from the festive calendar: annual meetings, store openings, expos, weddings and birthdays. The RaaS factory story hires a robot by the hour and leaves uptime and maintenance to the operator. In China the revenue that landed in 2025 came mostly from gala rentals, not factory payrolls; even the world's largest warehouse AMR maker, Geek+, booked only 0.10% of H1 2025 revenue from RaaS.",
        "alt": "A split scene: a robot waving at a gala stage on one side, a quiet factory floor on the other, on a neutral studio background",
        "caption": "Illustration. China's rental capital flows to event and showroom bookings; the factory hourly-service model has not yet cleared its break-even. Image generated with AI.",
        "read": "12 min read",
    },
    "de": {
        "lang": "de",
        "title": "Chinas Robot-as-a-Service-Boom vermietet Maschinen für Galas und Messen. Der Fabriken-Lohnzettel ist noch nicht übergeben",
        "seo_title": "Chinas RaaS boomt: Roboter für Galas, nicht Fabriken",
        "desc": "Chinas Robotervermietung lag 2025 bei rund 1 Mrd. Yuan (141 Mio. Dollar), der Großteil der Aufträge kam von Galas und Messen. Selbst AMR-Führer Geek+ verbuchte 0,10 % des Halbjahresumsatzes mit RaaS; die Subventionen stützen den Kauf, nicht den Dienst, der das Asset hält.",
        "h1": "Chinas Robot-as-a-Service-Boom vermietet Maschinen für Galas und Messen. Der Fabriken-Lohnzettel ist noch nicht übergeben",
        "kicker": "Analyse &middot; 30. Dezember 2026",
        "standfirst": "Chinas Robotermarkt im Verleih belief sich 2025 auf rund 1 Mrd. Yuan (etwa 141 Mio. Dollar), und mehr als die Hälfte der Aufträge kam vom Festkalender: Jahresfeiern, Ladeneröffnungen, Messen, Hochzeiten und Geburtstage. Die Fabrik-RaaS-Geschichte mietet einen Roboter nach Stunden und überlässt Uptime und Wartung dem Betreiber. In China landete 2025 der tatsächlich vereinnahmte Ertrag vor allem mit Gala-Vermietung, nicht mit Fabriken-Lohnzetteln; selbst der weltgrößte Lager-AMR-Hersteller Geek+ verbuchte 0,10 % des Halbjahresumsatzes mit RaaS.",
        "alt": "Geteilte Szene: ein Roboter winkt auf einer Galabühne, daneben eine ruhige Fabrikhalle, neutraler Studiohintergrund",
        "caption": "Illustration. Chinas Mietkapital fließt in Event- und Messemieten; das Fabrik-Stundenmodell hat den Break-even noch nicht erreicht. Bild mit KI erzeugt.",
        "read": "12 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "중국 RaaS 붐은 갈회와 전시장에 로봇을 빌린다. 공장 인건비는 아직 넘어가지 않았다",
        "seo_title": "중국 RaaS: 공장이 아니라 갈회에 로봇을 빌린다",
        "desc": "2025년 중국 로봇 임대 시장은 약 10억 위안(1억 4,100만 달러)으로 주문 대부분이 갈회·전시장에서 나왔다. 창고 AMR 1위 지지아조차 상반기 매출의 0.10%만 RaaS에서 올렸고, 보조금은 장비 구매를 밀어준다.",
        "h1": "중국 RaaS 붐은 갈회와 전시장에 로봇을 빌린다. 공장 인건비는 아직 넘어가지 않았다",
        "kicker": "분석 &middot; 2026년 12월 30일",
        "standfirst": "2025년 중국 로봇 임대 시장은 약 10억 위안(약 1억 4,100만 달러)으로 주문 절반 이상이 연말 회식·매장 오픈·전시회·결혼식·생일 축제 일정에서 나왔다. RaaS의 공장 스토리는 시간당 로봇을 빌려 가동률과 유지보수를 운영사에 맡긴다. 하지만 2025년 중국에서 실제로 잡힌 수입은 공장 인건비가 아니라 갈회 대여에서 나왔고, 글로벌 1위 창고 AMR 업체 지지아조차 상반기 매출의 0.10%만 RaaS에서 올렸다.",
        "alt": "갈회 무대에서 손을 흔드는 로봇과 조용한 공장 바닥으로 나뉜 장면, 중립 스튜디오 배경",
        "caption": "삽화. 중국 임대 자본은 이벤트·전시장 대여로 흐르고, 공장 시간당 서비스 모델은 아직 손익분기점을 넘지 못했다. AI로 생성한 이미지.",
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


BODY_FILES = {"en": "rs-en.html", "de": "rs-de.html", "ko": "rs-ko.html"}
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
