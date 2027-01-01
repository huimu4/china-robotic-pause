# -*- coding: utf-8 -*-
"""Build the trilingual page: VLA model compute cost account."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "vla-model-compute-cost"
IMG = "assets/products/vla-model-compute-cost.webp"
DATE = "2027-01-02"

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
        "title": "Training a Robot VLA Is Not the Expensive Part: Open Weight Bases, Data and the Thousand-GPU Cluster Carry the Cost",
        "seo_title": "VLA training GPU hours: OpenVLA pi0 GR00T compute cost",
        "desc": "The reference open VLA OpenVLA trained on 64 A100s for 14 days, about 21,500 A100-hours that rents for roughly US$30k&ndash;75k at December 2026 cloud rates. The robot-side action model is not where the money goes: the VLM backbone's internet pretraining, teleoperated data and the thousand-GPU clusters at frontier vendors carry the real cost. This analysis splits the VLA compute bill into dual-system architecture and data caliber (episodes vs hours), capital committed to training clusters (rented H100s, lock-in deals, people cost), and per-run post-training and inference cost. Open bases cover 0.45B to 7B; closed tracks keep weights and data private.",
        "h1": "Training a Robot VLA Is Not the Expensive Part: Open Weight Bases, Data and the Thousand-GPU Cluster Carry the Cost",
        "kicker": "Analysis &middot; January 2, 2027",
        "standfirst": "The reference open VLA OpenVLA trained on 64 A100s for 14 days, about 21,500 A100-hours that rents for roughly US$30k&ndash;75k at December 2026 cloud rates. The robot-side action model is not where the money goes: the VLM backbone's internet pretraining, teleoperated data and the thousand-GPU clusters at frontier vendors carry the real cost. This analysis splits the VLA compute bill into architecture and data caliber, capital committed to training clusters, and per-run and inference cost.",
        "alt": "VLA compute bill split: GPU server racks on one side, robot arm and dexterous hand on the other, data-flow and layered cost nodes between them, neutral flat editorial illustration, deep blue and off-white",
        "caption": "Illustration. The robot-side VLA training run is a modest cloud-rental bill; the backbone pretraining, data and frontier clusters carry the larger cost. Image generated with AI.",
        "read": "9 min read",
    },
    "de": {
        "lang": "de",
        "title": "Das Training eines Roboter-VLA ist nicht der teure Teil: Open-Weight-Basen, Daten und der Tausend-GPU-Cluster tragen die Kosten",
        "seo_title": "VLA-Training: GPU-Stunden, OpenVLA, pi0, GR00T Kosten",
        "desc": "Das Referenz-Open-VLA OpenVLA trainierte auf 64 A100s 14 Tage, etwa 21.500 A100-Stunden, die zu Cloud-Preisen vom Dezember 2026 grob US$30k&ndash;75k mieten. Das roboterseitige Aktionsmodell ist nicht der Geldort: das Internet-Pretraining des VLM-Backbones, teleoperierte Daten und die Tausend-GPU-Cluster der Frontier-Anbieter tragen die Realkosten. Diese Analyse teilt die VLA-Rechenrechnung in Zweisystem-Architektur und Datenkaliber (Episoden vs Stunden), Kapital für Trainingscluster (gemietete H100s, Lock-in-Deals, Personalkosten) sowie Lauf- und Inferenzkosten. Offene Basen decken 0,45B bis 7B ab; geschlossene Spuren halten Gewichte und Daten privat.",
        "h1": "Das Training eines Roboter-VLA ist nicht der teure Teil: Open-Weight-Basen, Daten und der Tausend-GPU-Cluster tragen die Kosten",
        "kicker": "Analyse &middot; 2. Januar 2027",
        "standfirst": "Das Referenz-Open-VLA OpenVLA trainierte auf 64 A100s 14 Tage, etwa 21.500 A100-Stunden, die zu Cloud-Preisen vom Dezember 2026 grob US$30k&ndash;75k mieten. Das roboterseitige Aktionsmodell ist nicht der Geldort: das Internet-Pretraining des VLM-Backbones, teleoperierte Daten und die Tausend-GPU-Cluster der Frontier-Anbieter tragen die Realkosten. Diese Analyse teilt die VLA-Rechenrechnung in Architektur und Datenkaliber, Kapital für Trainingscluster sowie Lauf- und Inferenzkosten.",
        "alt": "VLA-Rechenrechnung aufgeteilt: GPU-Serverracks auf der einen, Roboterarm und dexteröse Hand auf der anderen Seite, Datenfluss und gestaffelte Kostenknoten dazwischen, neutrale flache Editorial-Illustration, tiefblau und off-White",
        "caption": "Illustration. Der roboterseitige VLA-Trainingslauf ist eine bescheidene Cloud-Mietrechnung; das Backbone-Pretraining, Daten und Frontier-Cluster tragen die größeren Kosten. Bild mit KI erzeugt.",
        "read": "9 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "로봇 VLA 훈련이 비싼 부분이 아니다: 오픈 웨이트 기반·데이터·천 GPU 클러스터가 부담",
        "seo_title": "VLA 훈련 GPU시간: OpenVLA·pi0·GR00T 비용",
        "desc": "레퍼런스 오픈 VLA OpenVLA는 A100 64장으로 14일, 약 21,500 A100-시간을 훈련했고 2026년 12월 클라우드 시세로 약 US$3만&ndash;7.5만입니다. 로봇 측 동작 모델은 비용이 가는 곳이 아닙니다. VLM 백본 인터넷 선학습, 텔레오퍼레이션 데이터, 프론티어 업체의 천 GPU 클러스터가 실제 부담을 묶습니다. 이 글은 VLA 컴퓨팅 비용을 이중 시스템 아키텍처·데이터 칼리버(에피소드 vs 시간), 훈련 클러스터 자본(임대 H100, 록인 계약, 인건비), 실행·추론 비용으로 나눕니다. 오픈 베이스는 0.45B~7B를 커버하고 폐쇄 라인은 가중치와 데이터를 비공개합니다.",
        "h1": "로봇 VLA 훈련이 비싼 부분이 아니다: 오픈 웨이트 기반·데이터·천 GPU 클러스터가 부담",
        "kicker": "분석 &middot; 2027년 1월 2일",
        "standfirst": "레퍼런스 오픈 VLA OpenVLA는 A100 64장으로 14일, 약 21,500 A100-시간을 훈련했고 2026년 12월 클라우드 시세로 약 US$3만&ndash;7.5만입니다. 로봇 측 동작 모델은 비용이 가는 곳이 아닙니다. VLM 백본 인터넷 선학습, 텔레오퍼레이션 데이터, 프론티어 업체의 천 GPU 클러스터가 실제 부담을 묶습니다. 이 글은 VLA 컴퓨팅 비용을 아키텍처·데이터 칼리버, 훈련 클러스터 자본, 실행·추론 비용으로 나눕니다.",
        "alt": "VLA 컴퓨팅 비용 분할: 한쪽 GPU 서버 랙, 다른쪽 로봇 암과 덱스터러스 핸드, 사이 데이터 흐름과 계층형 비용 노드, 중립 플랫 편집 삽화, 짙은 파랑·미색",
        "caption": "삽화. 로봇 측 VLA 훈련 런은 작은 클라우드 임대 비용이며, 백본 선학습·데이터·프론티어 클러스터가 더 큰 부담을 묶습니다. AI로 생성한 이미지.",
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
          <span class="date">Jan 2, 2027</span>
          <span class="sep">&middot;</span>
          <span class="last-upd">Updated Jan 2, 2027</span>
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


BODY_FILES = {"en": "vla-en.html", "de": "vla-de.html", "ko": "vla-ko.html"}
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
