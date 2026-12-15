# -*- coding: utf-8 -*-
"""Wire the weekly dispatch into news lists, articles, feed and sitemap."""
import os, sys, re

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
sys.path.insert(0, BASE)
import week_dec11_en as EN
import week_dec11_de as DE
import week_dec11_ko as KO

SLUG = EN.SLUG
IMG = "assets/products/china-robotics-week-dec11.webp"
URL = "https://www.robotichina.com/"


def read(p):
    return open(p, encoding="utf-8").read()


def write(p, s):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)


def insert_after(text, anchor, block, once=True):
    i = text.index(anchor) + len(anchor)
    return text[:i] + block + text[i:]


def has(text, needle):
    return needle in text


def fix_ko_source():
    p = os.path.join(ROOT, "ko", SLUG)
    s = read(p)
    s = s.replace('> sina테크', '>sina테크')
    write(p, s)


def wire_en():
    p = os.path.join(ROOT, "news.html")
    s = read(p)
    if has(s, SLUG):
        print("en news already")
        return
    card = f"""
<article class="card news-item">
          <span class="news-date">Dec 15, 2026 · Weekly</span>
          <img class="product-photo" src="{IMG}" alt="A humanoid on an automotive assembly line beside a bionic head and a control waveform" loading="lazy">
          <h3><a href="{SLUG}">{EN.TITLE}</a></h3>
          <p>{EN.DESC}</p>
          <div class="news-src">Source: Seres AIROB · Songyan Dynamics · Zhengxing Innovation · Ti5 Robot · MOFCOM &#8599;</div>
        </article>
"""
    s = insert_after(s, '<div class="card-grid">', card)
    write(p, s)


def wire_de():
    p = os.path.join(ROOT, "de", "news.html")
    s = read(p)
    if has(s, SLUG):
        print("de news already")
        return
    card = f"""
<article class="card news-item">
  <span class="news-date">15. Dez. 2026 · Wochenrückblick</span>
  <img class="product-photo" src="../{IMG}" alt="Ein Humanoide an einem Montageband neben einem bionischen Kopf und einer Steuerkurve" loading="lazy">
  <h3><a href="{SLUG}">{DE.TITLE}</a></h3>
  <p>{DE.DESC}</p>
  <div class="news-src">Analyse: <a href="{SLUG}">China Robotics Insider ↗</a></div>
</article>
"""
    s = insert_after(s, '<div class="card-grid">', card)
    write(p, s)


def wire_ko():
    p = os.path.join(ROOT, "ko", "news.html")
    s = read(p)
    if has(s, SLUG):
        print("ko news already")
        return
    card = f"""

        <article class="news-item">
          <div class="news-date">2026-12-15</div>
          <h3><a href="{SLUG}">{KO.TITLE}</a></h3>
          <p>{KO.DESC} <a href="{SLUG}">전문 분석</a>.</p>
        </article>
"""
    s = insert_after(s, '<div class="news-list">', card)
    write(p, s)


def wire_articles():
    p = os.path.join(ROOT, "articles.html")
    s = read(p)
    if has(s, SLUG):
        print("articles already")
        return
    card = f"""<article class="card">
          <img class="product-photo" src="{IMG}" alt="A humanoid on an automotive assembly line beside a bionic head and a control waveform" loading="lazy">
          <h3><a href="{SLUG}">{EN.TITLE}</a></h3>
          <p>{EN.DESC}</p>
          <div class="tag-row"><span class="tag blue">Industry</span> <span class="tag amber">Weekly</span></div>
        </article>
"""
    s = insert_after(s, '<div class="card-grid">', card)
    write(p, s)


def wire_feed():
    p = os.path.join(ROOT, "feed.xml")
    s = read(p)
    s = s.replace("<lastBuildDate>Thu, 10 Dec 2026 12:00:00 +0000</lastBuildDate>",
                  "<lastBuildDate>Mon, 15 Dec 2026 12:00:00 +0000</lastBuildDate>")
    if has(s, SLUG):
        print("feed already")
        write(p, s)
        return
    item = f"""  <item>
    <title>{EN.TITLE.replace('&', '&amp;')}</title>
    <link>{URL}{SLUG}</link>
    <guid isPermaLink="true">{URL}{SLUG}</guid>
    <pubDate>Mon, 15 Dec 2026 00:00:00 +0000</pubDate>
    <description>{EN.DESC.replace('&', '&amp;')}</description>
    <media:content url="{URL}{IMG}" medium="image"/>
  </item>
"""
    s = s.replace("  <item>", item + "  <item>", 1)
    write(p, s)


def wire_sitemap():
    p = os.path.join(ROOT, "sitemap.xml")
    s = read(p)
    if has(s, f"{URL}{SLUG}<"):
        print("sitemap already")
        return
    block = ""
    for loc in (f"{URL}{SLUG}", f"{URL}de/{SLUG}", f"{URL}ko/{SLUG}"):
        block += f"""  <url>
    <loc>{loc}</loc>
    <lastmod>2026-12-15</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
  </url>
"""
    s = s.replace("</urlset>", block + "</urlset>")
    write(p, s)


fix_ko_source()
wire_en()
wire_de()
wire_ko()
wire_articles()
wire_feed()
wire_sitemap()

print("sitemap urls:", read(os.path.join(ROOT, "sitemap.xml")).count("<loc>"))
print("--- DESC EN ---", EN.DESC)
print("--- DESC DE ---", DE.DESC)
print("--- DESC KO ---", KO.DESC)