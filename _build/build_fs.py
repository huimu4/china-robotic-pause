# -*- coding: utf-8 -*-
"""Build the trilingual page: China force sensors wrist/joint split."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-force-sensor-wrist-joint-split"
IMG = "assets/products/china-force-sensor-wrist-joint-split.webp"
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
        "title": "China won the humanoid wrist sensor race. The bigger force-sensor market still sits in foreign hands",
        "seo_title": "China force sensors: won the wrist, not the joint",
        "desc": "Chinese humanoids bought 13,200 six-axis sensors worth RMB 330m in 2025; top three Chinese vendors took 92.8% of that segment. Across all robot segments domestic vendors held only 58.8% by unit count; joint torque sensors and the industrial, research and aerospace high-end remain foreign-led.",
        "h1": "China won the humanoid wrist sensor race. The bigger force-sensor market still sits in foreign hands",
        "kicker": "Analysis &middot; December 30, 2026",
        "standfirst": "In 2025 Chinese humanoids bought 13,200 six-axis force/torque sensors worth RMB 330m, and the top three Chinese vendors took 92.8% of that segment. Across every robot segment, however, domestic vendors held only 58.8% of the market by unit count; joint torque sensors and the industrial, research and aerospace high-end remain foreign-led. The 92.8% is a win in one layer, not the whole force-sensor market.",
        "alt": "A humanoid arm split into wrist six-axis sensor, ankle sensor and internal joint torque sensors, on a neutral studio background",
        "caption": "Illustration. Chinese force-sensor share splits by mounting position: the humanoid wrist layer is domestic-led, the joint and high-end test-bench layers remain foreign-held. Image generated with AI.",
        "read": "12 min read",
    },
    "de": {
        "lang": "de",
        "title": "China hat das Rennen um die Humanoid-Handgelenksensoren gewonnen. Der größere Kraftsensor-Markt liegt noch in ausländischer Hand",
        "seo_title": "China-Kraftsensoren: Handgelenk gewonnen, Gelenk nicht",
        "desc": "Chinesische Humanoide kauften 2025 13.200 Sechs-Achsen-Sensoren für 330 Mio. Yuan; die drei führenden chinesischen Anbieter hielten 92,8 % dieses Segments. Über alle Roboterklassen lag der Inlandsanteil bei nur 58,8 % nach Stückzahl; Gelenk-Drehmomentsensoren und das Industrie-, Forschungs- und Luftfahrt-Premium bleiben ausländisch geführt.",
        "h1": "China hat das Rennen um die Humanoid-Handgelenksensoren gewonnen. Der größere Kraftsensor-Markt liegt noch in ausländischer Hand",
        "kicker": "Analyse &middot; 30. Dezember 2026",
        "standfirst": "2025 kauften chinesische Humanoide 13.200 Sechs-Achsen-Kraft-/Momentsensoren für 330 Mio. Yuan, die drei führenden chinesischen Anbieter hielten 92,8 % dieses Segments. Über alle Roboterklassen hinweg lag der Inlandsanteil nach Stückzahl jedoch nur bei 58,8 %; Gelenk-Drehmomentsensoren und das Industrie-, Forschungs- und Luftfahrt-Premium bleiben ausländisch geführt. Die 92,8 % sind ein Erfolg in einer Schicht, nicht im gesamten Kraftsensor-Markt.",
        "alt": "Ein Roboterarm, aufgeteilt in Handgelenk-Sechs-Achsen-Sensor, Knöchelsensor und internen Gelenk-Drehmomentsensor, neutraler Studiohintergrund",
        "caption": "Illustration. Der chinesische Kraftsensor-Anteil spaltet sich nach Einbauposition: die Humanoid-Handgelenkschicht ist heimisch geführt, die Gelenk- und Premium-Prüfstandsschicht bleibt ausländisch. Bild mit KI erzeugt.",
        "read": "12 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "중국은 휴머노이드 손목 센서 경기에서 이겼다. 더 큰 힘센서 시장은 여전히 외국 손에 있다",
        "seo_title": "중국 힘센서: 손목은 이겼고 관절은 아니다",
        "desc": "2025년 중국 휴머노이드는 1만 3,200개의 6축 센서를 3.3억 위안어치 구매했고 상위 3개 중국 공급사가 92.8%를 차지했다. 모든 로봇 부문을 합치면 국내 점유는 수량 기준 58.8%에 불과하고 관절 토크 센서와 산업·연구·항공우주 고급 구간은 여전히 외국 주도다.",
        "h1": "중국은 휴머노이드 손목 센서 경기에서 이겼다. 더 큰 힘센서 시장은 여전히 외국 손에 있다",
        "kicker": "분석 &middot; 2026년 12월 30일",
        "standfirst": "2025년 중국 휴머노이드는 1만 3,200개의 6축 힘/모멘트 센서를 3.3억 위안어치 구매했고, 상위 3개 중국 공급사가 이 부문의 92.8%를 나눠 가졌다. 모든 로봇 부문을 합치면 국내 공급사의 점유는 수량 기준 58.8%에 불과하며, 관절 토크 센서와 산업·연구·항공우주 고급 구간은 외국이 주도한다. 92.8%는 한 계층의 승리일 뿐 힘센서 시장 전체의 승리는 아니다.",
        "alt": "손목 6축 센서, 발목 센서, 내부 관절 토크 센서로 분해된 휴머노이드 팔, 중립 스튜디오 배경",
        "caption": "삽화. 중국 힘센서 점유는 장착 위치로 갈린다: 휴머노이드 손목 계층은 국내 주도, 관절과 고급 시험대 계층은 외국이 남아 있다. AI로 생성한 이미지.",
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


BODY_FILES = {"en": "fs-en.html", "de": "fs-de.html", "ko": "fs-ko.html"}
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
