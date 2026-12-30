# -*- coding: utf-8 -*-
"""Build the trilingual page: local robot guidance funds, LP flow and return-investment terms."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-local-robot-fund-lp-flow"
IMG = "assets/products/china-local-robot-fund-lp-flow.webp"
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
        "title": "Local robot funds in China back anchors, test fields and return-investment rules more than early bodies",
        "seo_title": "China robot guidance funds: LP flow, return-investment ratio",
        "desc": "Where Hefei, Shenzhen and Shanghai government robot funds commit LP capital: platform-led Hefei, a mother-fund long-money stack in Shenzhen, flagship mother funds plus CVC in Shanghai. The 2025 central directive loosens mandatory return-investment multiples and bars buyback guarantees; read against Hefei LP reports, Shenzhen bureau releases and Shanghai SASAC replies.",
        "h1": "Local robot funds in China back anchors, test fields and return-investment rules more than early bodies",
        "kicker": "Analysis &middot; December 31, 2026",
        "standfirst": "Across Hefei, Shenzhen and Shanghai, public robot capital does not flow freely into early robot bodies. Hefei's government-linked LPs supplied RMB 22.577bn (USD 3.18bn) in H1 2026, 82.7% of local LP commitments; the money splits among state platforms, landing deals and a public training field. The 2025 central directive loosens mandatory return-investment multiples and bars buyback guarantees that read as disguised debt. This analysis reads Hefei LP reports, Shenzhen finance-bureau releases and Shanghai SASAC replies against the fund terms.",
        "alt": "A stack of three city fund ledgers with LP commitment bars and a return-investment tag on a neutral studio background",
        "caption": "Illustration. Public robot capital routes through local anchors, test fields and return-investment terms rather than freely to early bodies. Image generated with AI.",
        "read": "9 min read",
    },
    "de": {
        "lang": "de",
        "title": "Lokale Roboterfonds in China folgen Ankern, Testfeldern und Rückinvestitionsregeln",
        "seo_title": "Kommunale Roboterfonds: LP-Kapital, Rückinvestitionsregeln",
        "desc": "Wohin Staats-Roboterfonds in Hefei, Shenzhen und Shanghai LP-Kapital binden: plattformgeführtes Hefei, Dachfonds-Langgeld-Stack in Shenzhen, Leit-Mutterfonds plus CVC in Shanghai. Die Zentralrichtlinie 2025 lockert verbindliche Rückinvestitions-Vielfache und verbietet Buyback-Garantien; gegen Hefei-LP-Berichte, Shenzher Amtsmitteilungen und Shanghaier SASAC-Antworten gelesen.",
        "h1": "Lokale Roboterfonds in China folgen Ankern, Testfeldern und Rückinvestitionsregeln",
        "kicker": "Analyse &middot; 31. Dezember 2026",
        "standfirst": "In Hefei, Shenzhen und Shanghai fließt öffentliches Roboter-Kapital nicht frei in frühe Roboter-Körper. Hefei staatsnahe LPs stellten H1 2026 RMB 22,577 Mrd. (USD 3,18 Mrd.), 82,7% der lokalen LP-Zusagen; das Geld verteilt sich auf staatliche Plattformen, Ansiedlungsdeals und ein öffentliches Trainingsfeld. Die Zentralrichtlinie 2025 lockert verbindliche Rückinvestitions-Vielfache und verbietet Buyback-Garantien als versteckte Schuld. Diese Analyse liest Hefei-LP-Berichte, Shenzhen-Finanzamtsmitteilungen und Shanghai-SASAC-Antworten gegen die Fondsbedingungen.",
        "alt": "Stapel aus drei Stadt-Fondsladern mit LP-Zusagebalken und einem Rückinvestitions-Stempel vor neutralem Studiohintergrund",
        "caption": "Illustration. Öffentliches Roboter-Kapital läuft über lokale Anker, Testfelder und Rückinvestitionsbedingungen, nicht frei zu frühen Körpern. Bild mit KI erzeugt.",
        "read": "9 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "중국 로봇 지방 펀드는 초기 본체보다 앵커·훈련장·반환 투자 조건을 따릅니다",
        "seo_title": "중국 로봇 정책 펀드: LP 출자 흐름, 현지 투자 조건",
        "desc": "허페이·선전·상하이 정부 로봇 펀드가 LP 자금을 어디에 두는가: 플랫폼 중심 허페이, 모펀드 장기 자금 선전, 리딩 모펀드와 CVC 상하이. 2025 중앙 지침은 강제 반환 투자 배수를 완화하고 환매수 보증을 금지합니다. 허페이 LP 보고서, 선전 재정국 공개, 상하이 SASAC 답변과 대조한 분석입니다.",
        "h1": "중국 로봇 지방 펀드는 초기 본체보다 앵커·훈련장·반환 투자 조건을 따릅니다",
        "kicker": "분석 &middot; 2026년 12월 31일",
        "standfirst": "허페이·선전·상하이에서 공공 로봇 자금은 초기 로봇 본체에 자유롭게 흐르지 않습니다. 허페이 정부 유관 LP는 2026 상반기 2257.7억위안(약 31.8억달러, 현지 LP 출자의 82.7%)을 댔으며, 자금은 국영 플랫폼·정주 딜·공공 훈련장으로 나뉩니다. 2025 중앙 지침은 강제 반환 투자 배수를 완화하고 명의상 주식·실질 부채인 환매수 보증을 금지합니다. 허페이 LP 보고서, 선전 재정국 공개, 상하이 SASAC 답변을 펀드 조항과 대조한 분석입니다.",
        "alt": "중립 스튜디오 배경에 LP 출자 막대가 담긴 세 도시 펀드 장부 더미와 반환 투자 태그",
        "caption": "삽화. 공공 로봇 자금은 초기 본체가 아니라 현지 앵커·훈련장·반환 투자 조건을 따라 배분됩니다. AI로 생성한 이미지.",
        "read": "7분",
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


BODY_FILES = {"en": "lf-en.html", "de": "lf-de.html", "ko": "lf-ko.html"}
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
