# -*- coding: utf-8 -*-
"""Build the trilingual page: China humanoid OEM gross margin vs net profit."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-humanoid-oem-gross-margin"
IMG = "assets/products/china-humanoid-oem-gross-margin.webp"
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
        "title": "Chinese humanoid OEMs: healthy gross margins, negative net profit except Unitree",
        "seo_title": "Humanoid OEM gross margin vs net profit: who loses money",
        "desc": "Unitree sold 5,215 humanoids in 2025 at RMB166,400 each with a 63.18% segment gross margin, yet per-unit gross profit fell 42% year on year. UBTECH moved 1,079 full-size humanoids at 54.6% segment margin and still lost RMB790m; Dobot held 46.1% and lost RMB83.5m. Reported margins are lifted by small-batch scarcity, high-price models and research-education customers; as volume scales, ASP and per-unit margin slide, and R&amp;D, sales and management absorb the hardware profit.",
        "h1": "Chinese humanoid OEMs: healthy gross margins, negative net profit except Unitree",
        "kicker": "Analysis &middot; January 1, 2027",
        "standfirst": "Unitree sold 5,215 humanoids in 2025 at RMB166,400 each with a 63.18% segment gross margin, yet per-unit gross profit fell 42% year on year. UBTECH moved 1,079 full-size humanoids at 54.6% segment margin and still lost RMB790m; Dobot held 46.1% and lost RMB83.5m. The reported gross margins are lifted by small-batch scarcity, high-price models and research-education customers; as volume scales, ASP and per-unit margin slide, and R&amp;D, sales and management lines absorb the hardware profit. This analysis reads the OEM P&amp;L rather than re-tearing down components.",
        "alt": "An OEM balance sheet split into gross margin and net profit lines, humanoid robots and actuator parts in the background, price and margin charts, neutral flat editorial illustration",
        "caption": "Illustration. The gross margin line keeps a share of the sale price after materials, while the net line still carries R&amp;D, sales, management and amortization on top. Image generated with AI.",
        "read": "9 min read",
    },
    "de": {
        "lang": "de",
        "title": "Chinas Humanoid-OEMs: gesunde Bruttomarge, negatives Ergebnis außer Unitree",
        "seo_title": "Humanoid-OEM: Bruttomarge vs Nettogewinn, wer verliert",
        "desc": "Unitree verkaufte 2025 5.215 Humanoide zu je RMB166.400 mit 63,18% Segment-Bruttomarge, doch der Bruttogewinn pro Gerät sank um 42% im Jahresvergleich. UBTECH bewegte 1.079 vollgroße Humanoide bei 54,6% Segmentmarge und verlor trotzdem RMB790 Mio.; Dobot hielt 46,1% und verlor RMB83,5 Mio. Die ausgewiesenen Margen werden durch Kleinserien-Knappheit, teure Modelle und Bildungs-/Forschungskunden gehoben; mit dem Volumen rutschen ASP und Stückmarge, F&amp;E, Vertrieb und Verwaltung absorbieren den Hardware-Gewinn.",
        "h1": "Chinas Humanoid-OEMs: gesunde Bruttomarge, negatives Ergebnis außer Unitree",
        "kicker": "Analyse &middot; 1. Januar 2027",
        "standfirst": "Unitree verkaufte 2025 5.215 Humanoide zu je RMB166.400 mit 63,18% Segment-Bruttomarge, doch der Bruttogewinn pro Gerät sank um 42% im Jahresvergleich. UBTECH bewegte 1.079 vollgroße Humanoide bei 54,6% Segmentmarge und verlor trotzdem RMB790 Mio.; Dobot hielt 46,1% und verlor RMB83,5 Mio. Die Bruttomargen werden durch Knappheit in Kleinserie, teure Modelle und Bildungs-/Forschungskunden gestützt; mit dem Volumen sinken ASP und Stückmarge, F&amp;E-, Vertriebs- und Verwaltungslinien absorbieren den Hardware-Gewinn. Diese Analyse liest die OEM-Gewinnrechnung statt Komponenten erneut zu zerlegen.",
        "alt": "Eine OEM-Bilanz aufgeteilt in Bruttomarge- und Nettogewinn-Zeile, Humanoide und Aktuator-Bauteile im Hintergrund, Preis- und Margendiagramme, neutrale flache Editorial-Illustration",
        "caption": "Illustration. Die Bruttomarge behält nach Materialkosten einen Anteil des Verkaufspreises, die Nettoline trägt darüber F&amp;E, Vertrieb, Verwaltung und Abschreibung. Bild mit KI erzeugt.",
        "read": "9 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "중국 휴머노이드 OEM: 총마진은 양호, 유니트리 외 순손실",
        "seo_title": "휴머노이드 OEM 총마진 vs 순이익, 누가 손실",
        "desc": "유니트리는 2025년 휴머노이드 5,215대를 대당 16.64만 위안·부문 총마진 63.18%로 팔았지만 대당 총이익은 전년比 42% 떨어졌습니다. 유비테크는 풀사이즈 1,079대를 54.6% 부문 마진으로 공급하고도 7.90억 위안을 잃었고, 도봇은 46.1%를 들고 8,353.5만 위안 손실을 냈습니다. 발표 마진은 소량 희소성·고가 모델·연구교육 고객이 받치며, 물량이 늘면 ASP·대당 마진이 미끄러지고 R&D·영업·관리비가 하드웨어 이익을 흡수합니다.",
        "h1": "중국 휴머노이드 OEM: 총마진은 양호, 유니트리 외 순손실",
        "kicker": "분석 &middot; 2027년 1월 1일",
        "standfirst": "유니트리는 2025년 휴머노이드 5,215대를 대당 16.64만 위안·부문 총마진 63.18%로 팔았지만 대당 총이익은 전년比 42% 떨어졌습니다. 유비테크는 풀사이즈 1,079대를 54.6% 부문 마진으로 공급하고도 7.90억 위안 순손실을 냈고, 도봇은 46.1%를 들고 8,353.5만 위안 손실을 냈습니다. 발표 마진은 소량 희소성·고가 모델·연구교육 고객이 받치며, 물량이 늘면 ASP와 대당 마진이 미끄러지고 R&D·영업·관리비가 하드웨어 이익을 흡수합니다. 이 글은 부품 해체가 아니라 OEM 손익계산서를 읽습니다.",
        "alt": "총마진·순이익 라인으로 쪼개진 OEM 대차대조표, 배경에 휴머노이드와 액추에이터 부품, 가격·마진 차트, 중립 플랫 편집 삽화",
        "caption": "삽화. 총마진은 재료비 뒤에 판매가 일부를 남기고, 순이익 라인은 그 위에 R&D·영업·관리·감가상각을 더 부담합니다. AI로 생성한 이미지.",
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


BODY_FILES = {"en": "bm-en.html", "de": "bm-de.html", "ko": "bm-ko.html"}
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
