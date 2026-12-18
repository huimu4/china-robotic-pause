# -*- coding: utf-8 -*-
"""Generic trilingual builder + wirer for robotichina.com daily stories.

Usage:
    python _build/batch_publish.py <module_prefix> [--wire-only|--build-only]

Content modules: <prefix>_en.py, <prefix>_de.py, <prefix>_ko.py
Each module exposes SLUG, TITLE, DESC, KICKER, LEDE, BODY.
The EN module additionally exposes IMG, ALT, CAPTION, DATE, READ,
TAG_EN, TAG_DE, TAGS (list of label), SOURCE_EN, SOURCE_DE, SOURCE_KO.
"""
import os
import sys
import json
import importlib
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
sys.path.insert(0, BASE)

import de_site
import ko_site

SITE = "https://www.robotichina.com"

EN_MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DE_MONTHS = ["Jan.", "Feb.", "März", "Apr.", "Mai", "Juni", "Juli", "Aug.", "Sept.", "Okt.", "Nov.", "Dez."]
KO_MONTHS = None


def en_date(iso):
    y, m, d = [int(x) for x in iso.split("-")]
    return f"{EN_MONTHS[m - 1]} {d}, {y}"


def de_date(iso):
    y, m, d = [int(x) for x in iso.split("-")]
    return f"{d}. {DE_MONTHS[m - 1]} {y}"


def ko_date(iso):
    y, m, d = [int(x) for x in iso.split("-")]
    return f"{y}년 {m}월 {d}일"


def rfc822(iso):
    dt = datetime.strptime(iso, "%Y-%m-%d")
    return dt.strftime("%a, %d %b %Y 09:00:00 +0000")


def load(prefix):
    EN = importlib.import_module(prefix + "_en")
    DE = importlib.import_module(prefix + "_de")
    KO = importlib.import_module(prefix + "_ko")
    return EN, DE, KO


def en_shell(EN):
    src = open(os.path.join(ROOT, "china-korea-robotics-cooperation.html"), encoding="utf-8").read()
    header = src[src.index('<header class="site-header">'):src.index("</header>") + len("</header>")]
    footer = src[src.index('<footer class="site-footer">'):src.index("</html>") + len("</html>")]
    header = header.replace("china-korea-robotics-cooperation.html", EN.SLUG)
    footer = footer.replace("china-korea-robotics-cooperation.html", EN.SLUG)
    return header, footer


def build_en(EN):
    header, footer = en_shell(EN)
    url = f"{SITE}/{EN.SLUG}"
    ld = {
        "@context": "https://schema.org", "@type": "NewsArticle",
        "headline": EN.TITLE, "description": EN.DESC, "inLanguage": "en",
        "datePublished": EN.DATE, "dateModified": EN.DATE,
        "image": f"{SITE}/{EN.IMG}",
        "author": {"@type": "Organization", "name": "China Robotics Insider"},
        "publisher": {"@type": "Organization", "name": "China Robotics Insider"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
    }
    bc = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "News", "item": f"{SITE}/news.html"},
            {"@type": "ListItem", "position": 3, "name": EN.TITLE, "item": url},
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
  <link rel="canonical" href="{url}">
  <link rel="alternate" type="application/rss+xml" title="China Robotics Insider — Insights" href="{SITE}/feed.xml">
  <link rel="alternate" hreflang="en" href="{url}">
  <link rel="alternate" hreflang="de" href="{SITE}/de/{EN.SLUG}">
  <link rel="alternate" hreflang="ko" href="{SITE}/ko/{EN.SLUG}">
  <link rel="alternate" hreflang="x-default" href="{url}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="China Robotics Insider">
  <meta property="og:title" content="{EN.TITLE}">
  <meta property="og:description" content="{EN.DESC}">
  <meta property="og:url" content="{url}">
  <meta property="article:published_time" content="{EN.DATE}">
  <meta property="og:image" content="{SITE}/{EN.IMG}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{EN.TITLE}">
  <meta name="twitter:description" content="{EN.DESC}">
  <meta name="twitter:image" content="{SITE}/{EN.IMG}">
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
          <span class="date">{en_date(EN.DATE)}</span>
          <span class="sep">·</span>
          <span class="read">{EN.READ} min read</span>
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
        <img src="{EN.IMG}" alt="{EN.ALT}" loading="lazy">
        <figcaption>{EN.CAPTION}</figcaption>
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
    return EN.SLUG


def inject_figure(rel, prefix, EN, caption, alt):
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf-8").read()
    if EN.IMG.split("/")[-1] in s:
        return
    fig = f"""
    <div class="container">
      <figure class="p-figure">
        <img src="{prefix}{EN.IMG}" alt="{alt}" loading="lazy">
        <figcaption>{caption}</figcaption>
      </figure>
    </div>
"""
    i = s.index('<section class="page-hero">')
    j = s.index("</section>", i)
    s = s[:j] + fig + s[j:]
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)


def build(prefix):
    EN, DE, KO = load(prefix)
    de_site.render(DE.SLUG, DE.TITLE, DE.DESC, DE.KICKER, DE.TITLE, DE.LEDE, DE.BODY,
                   published=EN.DATE, bc_name="news")
    ko_site.render(KO.SLUG, KO.TITLE, KO.DESC, KO.KICKER, KO.TITLE, KO.LEDE, KO.BODY,
                   published=EN.DATE, bc_name="뉴스")
    de_site.render(DE.SLUG, DE.TITLE, DE.DESC, DE.KICKER, DE.TITLE, DE.LEDE, DE.BODY,
                   published=EN.DATE, bc_name="news")
    build_en(EN)
    inject_figure(os.path.join("de", EN.SLUG), "../", EN, DE.CAPTION, DE.ALT)
    inject_figure(os.path.join("ko", EN.SLUG), "../", EN, KO.CAPTION, KO.ALT)
    for p in (EN.SLUG, os.path.join("de", EN.SLUG), os.path.join("ko", EN.SLUG)):
        print("built", p, os.path.getsize(os.path.join(ROOT, p)))


def read(p):
    return open(p, encoding="utf-8").read()


def write(p, s):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)


def insert_after(text, anchor, block):
    i = text.index(anchor) + len(anchor)
    return text[:i] + block + text[i:]


def wire(prefix):
    EN, DE, KO = load(prefix)
    slug = EN.SLUG
    img = EN.IMG

    p = os.path.join(ROOT, "news.html")
    s = read(p)
    if slug not in s:
        card = f"""<article class="card news-item">
          <span class="news-date">{en_date(EN.DATE)} · {EN.TAG_EN}</span>
          <img class="product-photo" src="{img}" alt="{EN.ALT}" loading="lazy">
          <h3><a href="{slug}">{EN.TITLE}</a></h3>
          <p>{EN.DESC}</p>
          <div class="news-src">{EN.SOURCE_EN}</div>
        </article>
"""
        s = insert_after(s, '<div class="card-grid">\n', card)
        write(p, s)

    p = os.path.join(ROOT, "de", "news.html")
    s = read(p)
    if slug not in s:
        card = f"""<article class="card news-item">
  <span class="news-date">{de_date(EN.DATE)} · {EN.TAG_DE}</span>
  <img class="product-photo" src="../{img}" alt="{DE.ALT}" loading="lazy">
  <h3><a href="{slug}">{DE.TITLE}</a></h3>
  <p>{DE.DESC}</p>
  <div class="news-src">{EN.SOURCE_DE}</div>
</article>
"""
        s = insert_after(s, '<div class="card-grid">', card)
        write(p, s)

    p = os.path.join(ROOT, "ko", "news.html")
    s = read(p)
    if slug not in s:
        card = f"""
        <article class="news-item">
          <div class="news-date">{EN.DATE}</div>
          <h3><a href="{slug}">{KO.TITLE}</a></h3>
          <p>{KO.DESC}</p>
          <div class="news-src">{EN.SOURCE_KO}</div>
        </article>
"""
        s = insert_after(s, '<div class="news-list">', card)
        write(p, s)

    p = os.path.join(ROOT, "articles.html")
    s = read(p)
    if slug not in s:
        tag_parts = []
        for i, t in enumerate(EN.TAGS):
            cls = "blue" if i % 2 == 0 else "amber"
            tag_parts.append('<span class="tag ' + cls + '">' + t + '</span>')
        tags = " ".join(tag_parts)
        card = f"""<article class="card">
          <img class="product-photo" src="{img}" alt="{EN.ALT}" loading="lazy">
          <h3><a href="{slug}">{EN.TITLE}</a></h3>
          <p>{EN.DESC}</p>
          <div class="tag-row">{tags}</div>
        </article>
"""
        s = insert_after(s, '<div class="card-grid">\n', card)
        write(p, s)

    p = os.path.join(ROOT, "feed.xml")
    s = read(p)
    if slug not in s:
        item = f"""  <item>
    <title>{EN.TITLE.replace('&', '&amp;')}</title>
    <link>{SITE}/{slug}</link>
    <guid isPermaLink="true">{SITE}/{slug}</guid>
    <pubDate>{rfc822(EN.DATE)}</pubDate>
    <description>{EN.DESC.replace('&', '&amp;')}</description>
    <media:content url="{SITE}/{img}" medium="image"/>
  </item>
"""
        s = s.replace("  <item>", item + "  <item>", 1)
        s = s.replace("</lastBuildDate>", "</lastBuildDate>")
        write(p, s)

    p = os.path.join(ROOT, "sitemap.xml")
    s = read(p)
    if f"{SITE}/{slug}<" not in s:
        block = ""
        for loc in (f"{SITE}/{slug}", f"{SITE}/de/{slug}", f"{SITE}/ko/{slug}"):
            block += f"""  <url>
    <loc>{loc}</loc>
    <lastmod>{EN.DATE}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
  </url>
"""
        s = s.replace("</urlset>", block + "</urlset>")
        write(p, s)
    print("wired", slug, "sitemap urls:", read(os.path.join(ROOT, "sitemap.xml")).count("<loc>"))


if __name__ == "__main__":
    prefix = sys.argv[1]
    mode = sys.argv[2] if len(sys.argv) > 2 else "all"
    if mode in ("all", "build"):
        build(prefix)
    if mode in ("all", "wire"):
        wire(prefix)