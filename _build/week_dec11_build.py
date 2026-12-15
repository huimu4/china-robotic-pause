# -*- coding: utf-8 -*-
"""Render the Dec 11-15, 2026 weekly dispatch in EN, DE and KO."""
import os, sys, json

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
sys.path.insert(0, BASE)

import week_dec11_en as EN
import week_dec11_de as DE
import week_dec11_ko as KO
import de_site
import ko_site

SITE = "https://www.robotichina.com"
DATE = "2026-12-15"


def en_page():
    src = open(os.path.join(ROOT, "china-korea-robotics-cooperation.html"), encoding="utf-8").read()
    header = src[src.index('<header class="site-header">'):src.index("</header>") + len("</header>")]
    footer = src[src.index('<footer class="site-footer">'):src.index("</html>") + len("</html>")]
    header = header.replace("china-korea-robotics-cooperation.html", EN.SLUG)
    footer = footer.replace("china-korea-robotics-cooperation.html", EN.SLUG)

    ld = {
        "@context": "https://schema.org", "@type": "NewsArticle",
        "headline": EN.TITLE, "description": EN.DESC, "inLanguage": "en",
        "datePublished": DATE, "dateModified": DATE,
        "image": f"{SITE}/assets/products/china-robotics-week-dec11.webp",
        "author": {"@type": "Organization", "name": "China Robotics Insider"},
        "publisher": {"@type": "Organization", "name": "China Robotics Insider"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": f"{SITE}/{EN.SLUG}"},
    }
    bc = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "News", "item": f"{SITE}/news.html"},
            {"@type": "ListItem", "position": 3, "name": EN.TITLE, "item": f"{SITE}/{EN.SLUG}"},
        ],
    }
    head = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
  <title>{EN.TITLE} | China Robotics Insider</title>
  <meta name="description" content="{EN.DESC}">
  <link rel="canonical" href="{SITE}/{EN.SLUG}">
  <link rel="alternate" type="application/rss+xml" title="China Robotics Insider — Insights" href="{SITE}/feed.xml">
  <link rel="alternate" hreflang="en" href="{SITE}/{EN.SLUG}">
  <link rel="alternate" hreflang="de" href="{SITE}/de/{EN.SLUG}">
  <link rel="alternate" hreflang="ko" href="{SITE}/ko/{EN.SLUG}">
  <link rel="alternate" hreflang="x-default" href="{SITE}/{EN.SLUG}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="China Robotics Insider">
  <meta property="og:title" content="{EN.TITLE}">
  <meta property="og:description" content="{EN.DESC}">
  <meta property="og:url" content="{SITE}/{EN.SLUG}">
  <meta property="article:published_time" content="{DATE}">
  <meta property="og:image" content="{SITE}/assets/products/china-robotics-week-dec11.webp">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{EN.TITLE}">
  <meta name="twitter:description" content="{EN.DESC}">
  <meta name="twitter:image" content="{SITE}/assets/products/china-robotics-week-dec11.webp">
  <link rel="stylesheet" href="css/style.css">
  <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
  </script>
  <script type="application/ld+json">
{json.dumps(bc, ensure_ascii=False, indent=2)}
  </script>
  <link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png">
  <link rel="shortcut icon" href="assets/favicon.ico">
  <link rel="apple-touch-icon" sizes="180x180" href="assets/apple-touch-icon.png">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-M63KB9ZNFK"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-M63KB9ZNFK');</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5339038392744176" crossorigin="anonymous"></script>
</head>
<body>
"""
    body = f"""
{header}
<main>
<section class="page-hero">
    <div class="container ph-inner">
      <span class="kicker">{EN.KICKER}</span>
      <h1>{EN.TITLE}</h1>
      <p>{EN.LEDE}</p>
      <div class="article-meta">
        <div class="byline">
          <span class="author">By <a href="about.html" style="color:var(--ink-800);text-decoration:underline;text-underline-offset:2px;">China Robotics Insider</a></span>
          <span class="sep">·</span>
          <span class="date">Dec 15, 2026</span>
          <span class="sep">·</span>
          <span class="last-upd">Updated Dec 15, 2026</span>
          <span class="sep">·</span>
          <span class="read">6 min read</span>
        </div>
        <div class="interact-row">
          <a class="interact-btn" href="https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2Fwww.robotichina.com%2F{EN.SLUG}" target="_blank" rel="noopener">LinkedIn</a>
          <a class="interact-btn" href="https://twitter.com/intent/tweet?url=https%3A%2F%2Fwww.robotichina.com%2F{EN.SLUG}" target="_blank" rel="noopener">Share on X</a>
          <button class="interact-btn copy-btn" data-url="https://www.robotichina.com/{EN.SLUG}" type="button">Copy link</button>
        </div>
      </div>
    </div>
    <div class="container">
      <figure class="p-figure">
        <img src="assets/products/china-robotics-week-dec11.webp" alt="A silver humanoid on an automotive assembly line beside a bionic human head and a robotic arm linked by a control waveform" loading="lazy">
        <figcaption>Illustration. Between December 11 and 15, China's robot story moved from the stage to the production line, the supply chain and the rulebook.</figcaption>
      </figure>
    </div>
  </section>
  <section class="section">
    <div class="container">
      <div class="prose" style="max-width:860px;">
{EN.BODY}
      </div>
    </div>
  </section>
</main>
{footer}
"""
    with open(os.path.join(ROOT, EN.SLUG), "w", encoding="utf-8", newline="\n") as f:
        f.write(head + body)


def inject_figure(rel, prefix, caption):
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf-8").read()
    if "china-robotics-week-dec11.webp" in s:
        return
    fig = f"""
    <div class="container">
      <figure class="p-figure">
        <img src="{prefix}assets/products/china-robotics-week-dec11.webp" alt="{caption}" loading="lazy">
      </figure>
    </div>
"""
    i = s.index('<section class="page-hero">')
    j = s.index("</section>", i)
    s = s[:j] + fig + s[j:]
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)


def run():
    # DE first (KO page exists after), KO next, then DE again so both side links resolve
    de_site.render(DE.SLUG, DE.TITLE, DE.DESC, DE.KICKER, DE.TITLE, DE.LEDE, DE.BODY,
                   published=DATE, bc_name="news")
    ko_site.render(KO.SLUG, KO.TITLE, KO.DESC, KO.KICKER, KO.TITLE, KO.LEDE, KO.BODY,
                   published=DATE, bc_name="뉴스")
    de_site.render(DE.SLUG, DE.TITLE, DE.DESC, DE.KICKER, DE.TITLE, DE.LEDE, DE.BODY,
                   published=DATE, bc_name="news")
    en_page()
    inject_figure(os.path.join("de", EN.SLUG), "../",
                  "Ein silberner Humanoide an einem Montageband neben einem bionischen Kopf und einer Steuerkurve")
    inject_figure(os.path.join("ko", EN.SLUG), "../",
                  "자동차 조립 라인 옆의 휴머노이드와 바이오닉 얼굴, 제어 신호 파형")
    for p in (EN.SLUG, os.path.join("de", EN.SLUG), os.path.join("ko", EN.SLUG)):
        print(p, os.path.getsize(os.path.join(ROOT, p)))


if __name__ == "__main__":
    run()