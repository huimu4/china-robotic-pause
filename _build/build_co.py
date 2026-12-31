# -*- coding: utf-8 -*-
"""Build the trilingual page: Chinese cobots entering Europe / CE, channel, service."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-cobot-europe-entry-barrier"
IMG = "assets/products/china-cobot-europe-entry-barrier.webp"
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
        "title": "Chinese cobots reach Europe on cheap arms; the real barrier is certification, channel and service",
        "seo_title": "Cobots in Europe: CE mark, distributors and after-sales",
        "desc": "AUBO and Elite cobots list at &euro;12.9k&ndash;16.9k ex-VAT in Germany against UR and Korean peers near &euro;29.5k&ndash;39.5k. The EU duty is 1.70%; the real entry barriers are the CE compliance chain, UPC patent suits that name distributors, and local spares and service.",
        "h1": "Chinese cobots reach Europe on cheap arms; the real barrier is certification, channel and service",
        "kicker": "Analysis &middot; January 1, 2027",
        "standfirst": "On the German Unchained Robotics marketplace, a Chinese AUBO i3 or i5 lists at &euro;12,900 excluding VAT; the comparable Danish UR5e trades at US$38,400&ndash;43,544 in reseller listings, and the EU third-country duty on HS 8479.50 is only 1.70%. Yet Germany installed 24,800 robots in 2025 (&minus;8%) and Italy 7,800 (&minus;11%); Chinese brands still reach European floors through a thin distributor layer rather than main-line procurement. The bottleneck is the compliance chain, patent liability reaching the dealer, and a service-and-spares network the arm quote does not cover.",
        "alt": "A European factory floor with a Chinese collaborative arm on one side and a European incumbent cell on the other, a CE compliance checklist and a service-spares warehouse in the background, neutral studio illustration",
        "caption": "Illustration. The Chinese arm carries the lower shelf price; the EU entry ticket runs through CE documentation, patent liability and regional spares and service. Image generated with AI.",
        "read": "9 min read",
    },
    "de": {
        "lang": "de",
        "title": "Chinesische Cobots kommen mit billigen Armen nach Europa: die Eintrittsmauer ist Zertifizierung, Vertrieb und Service",
        "seo_title": "Cobots Europa: CE-Zertifizierung, Vertrieb und Service",
        "desc": "AUBO- und Elite-Cobots listen in Deutschland mit &euro;12,9k&ndash;16,9k exkl. MwSt., UR- und koreanische Konkurrenten nahe &euro;29,5k&ndash;39,5k. Der EU-Zoll liegt bei 1,70%; die echten Eintrittsbarrieren sind die CE-Konformitätskette, UPC-Patentverfahren mit Vertriebspartnern sowie regionale Ersatzteile und Service.",
        "h1": "Chinesische Cobots kommen mit billigen Armen nach Europa: die Eintrittsmauer ist Zertifizierung, Vertrieb und Service",
        "kicker": "Analyse &middot; 1. Januar 2027",
        "standfirst": "Auf dem deutschen Marktplatz Unchained Robotics steht ein chinesischer AUBO i3 oder i5 mit &euro;12.900 zuzüglich MwSt.; der vergleichbare dänische UR5e liegt in Händlerangeboten bei US$38.400&ndash;43.544, der EU-Drittlandszoll auf HS 8479.50 bei nur 1,70%. Deutschland installierte 2025 24.800 Roboter (&minus;8%), Italien 7.800 (&minus;11%); chinesische Marken erreichen europäische Fabriken weiterhin über eine dünne Vertriebsebene statt über Linienbeschaffung. Der Engpass ist die Konformitätskette, Patenthaftung bis zum Händler und ein Ersatzteil- und Servicenetz, das im Armangebot nicht steht.",
        "alt": "Europäische Fabrikhalle mit einem chinesischen Kooperationsarm auf der einen und einer europäischen Zelle auf der anderen Seite, CE-Checkliste und Ersatzteillager im Hintergrund, neutrale Studioillustration",
        "caption": "Illustration. Der chinesische Arm trägt den niedrigeren Regalpreis; das EU-Eintrittsticket läuft über CE-Dokumentation, Patenthaftung und regionale Ersatzteile und Service. Bild mit KI erzeugt.",
        "read": "9 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "중국 협동로봇은 저렴한 아암으로 유럽에 들어가지만, 진입 장벽은 인증·유통·서비스입니다",
        "seo_title": "중국 협동로봇 유럽: CE 인증, 유통, 애프터서비스",
        "desc": "AUBO·Elite 협동로봇은 독일에서 부가세 별도 &euro;12,9k&ndash;16,9k, UR·한국 경쟁사는 &euro;29,5k&ndash;39,5k 근방입니다. EU 관세는 1.70%; 실제 진입 장벽은 CE 적합성 체인, 유통업체까지 끌어들이는 UPC 특허 소송, 지역 부품·서비스입니다.",
        "h1": "중국 협동로봇은 저렴한 아암으로 유럽에 들어가지만, 진입 장벽은 인증·유통·서비스입니다",
        "kicker": "분석 &middot; 2027년 1월 1일",
        "standfirst": "독일 Unchained Robotics 마켓플레이스에서 중국산 AUBO i3·i5는 부가세 별도 &euro;12,900, 동급 덴마크 UR5e는 대리점 목록에서 US$38,400&ndash;43,544, HS 8479.50 EU 제3국 관세는 1.70%입니다. 독일은 2025년 로봇 2만 4,800대(-8%), 이탈리아 7,800대(-11%)를 설치했고, 중국 브랜드는 아직 라인 조달이 아니라 얇은 유통층을 통해서만 유럽 공장에 들어갑니다. 병목은 적합성 체인, 대리점에 미치는 특허 책임, 아암 견적에 포함되지 않은 부품·서비스망입니다.",
        "alt": "한쪽에는 중국 협동 아암, 다른 쪽에는 유럽 기존 강자 셀이 놓인 유럽 공장 바닥, 배경에 CE 체크리스트와 부품 창고, 중립 스튜디오 삽화",
        "caption": "삽화. 중국 아암은 진열 가격이 낮고, EU 진입 티켓은 CE 문서, 특허 책임, 지역 부품·서비스를 통과해야 합니다. AI로 생성한 이미지.",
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


BODY_FILES = {"en": "co-en.html", "de": "co-de.html", "ko": "co-ko.html"}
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
