# -*- coding: utf-8 -*-
"""Wire the Luxshare / OpenAI story into news lists, articles, feed and sitemap."""
import os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
sys.path.insert(0, BASE)
import luxshare_openai_en as EN
import luxshare_openai_de as DE
import luxshare_openai_ko as KO

SLUG = EN.SLUG
IMG = "assets/products/luxshare-openai-device.webp"
URL = "https://www.robotichina.com/"


def read(p):
    return open(p, encoding="utf-8").read()


def write(p, s):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)


def insert_after(text, anchor, block):
    i = text.index(anchor) + len(anchor)
    return text[:i] + block + text[i:]


def wire_en():
    p = os.path.join(ROOT, "news.html")
    s = read(p)
    if SLUG in s:
        print("en news already")
        return
    card = f"""
<article class="card news-item">
          <span class="news-date">Dec 16, 2026 · Supply chain</span>
          <img class="product-photo" src="{IMG}" alt="A screenless white AI puck on an inspection bench with an assembly line behind it" loading="lazy">
          <h3><a href="{SLUG}">{EN.TITLE}</a></h3>
          <p>{EN.DESC}</p>
          <div class="news-src">Source: Reuters · Fortune · National Business Daily &#8599;</div>
        </article>
"""
    s = insert_after(s, '<div class="card-grid">', card)
    write(p, s)


def wire_de():
    p = os.path.join(ROOT, "de", "news.html")
    s = read(p)
    if SLUG in s:
        print("de news already")
        return
    card = f"""
<article class="card news-item">
  <span class="news-date">16. Dez. 2026 · Lieferkette</span>
  <img class="product-photo" src="../{IMG}" alt="Ein bildschirmloser weißer KI-Puck auf einem Prüfplatz, dahinter eine Montagelinie" loading="lazy">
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
    if SLUG in s:
        print("ko news already")
        return
    card = f"""

        <article class="news-item">
          <div class="news-date">2026-12-16</div>
          <h3><a href="{SLUG}">{KO.TITLE}</a></h3>
          <p>{KO.DESC} <a href="{SLUG}">전문 분석</a>.</p>
        </article>
"""
    s = insert_after(s, '<div class="news-list">', card)
    write(p, s)


def wire_articles():
    p = os.path.join(ROOT, "articles.html")
    s = read(p)
    if SLUG in s:
        print("articles already")
        return
    card = f"""<article class="card">
          <img class="product-photo" src="{IMG}" alt="A screenless white AI puck on an inspection bench with an assembly line behind it" loading="lazy">
          <h3><a href="{SLUG}">{EN.TITLE}</a></h3>
          <p>{EN.DESC}</p>
          <div class="tag-row"><span class="tag blue">Industry</span> <span class="tag amber">Supply chain</span></div>
        </article>
"""
    s = insert_after(s, '<div class="card-grid">', card)
    write(p, s)


def wire_feed():
    p = os.path.join(ROOT, "feed.xml")
    s = read(p)
    if SLUG in s:
        print("feed already")
        return
    item = f"""  <item>
    <title>{EN.TITLE.replace('&', '&amp;')}</title>
    <link>{URL}{SLUG}</link>
    <guid isPermaLink="true">{URL}{SLUG}</guid>
    <pubDate>Wed, 16 Dec 2026 09:00:00 +0000</pubDate>
    <description>{EN.DESC.replace('&', '&amp;')}</description>
    <media:content url="{URL}{IMG}" medium="image"/>
  </item>
"""
    s = s.replace("  <item>", item + "  <item>", 1)
    write(p, s)


def wire_sitemap():
    p = os.path.join(ROOT, "sitemap.xml")
    s = read(p)
    if f"{URL}{SLUG}<" in s:
        print("sitemap already")
        return
    block = ""
    for loc in (f"{URL}{SLUG}", f"{URL}de/{SLUG}", f"{URL}ko/{SLUG}"):
        block += f"""  <url>
    <loc>{loc}</loc>
    <lastmod>2026-12-16</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
  </url>
"""
    s = s.replace("</urlset>", block + "</urlset>")
    write(p, s)


wire_en()
wire_de()
wire_ko()
wire_articles()
wire_feed()
wire_sitemap()
print("sitemap urls:", read(os.path.join(ROOT, "sitemap.xml")).count("<loc>"))