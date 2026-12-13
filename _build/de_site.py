# -*- coding: utf-8 -*-
"""German (de/) page template for robotichina.com."""
import json, os

ROOT = r"D:\ObsidianVault\机器人精英圈\china-robotic-pause"
DE = os.path.join(ROOT, "de")
SITE = "https://www.robotichina.com"

NAV_HTML = """<nav class="main-nav" aria-label="Hauptnavigation"><ul>
      <li><a href="index.html">Start</a></li><li><a href="history.html">Geschichte</a></li>
      <li><a href="people.html">Köpfe</a></li><li><a href="companies.html">Unternehmen</a></li>
      <li><a href="products.html">Produkte</a></li><li><a href="articles.html">Analysen</a></li>
      <li><a href="news.html">News</a></li><li><a href="database/index.html">Datenbank</a></li><li><a href="about.html">Über uns</a></li>
      <li class="nav-search"><form class="search-form" action="search.html" method="get" role="search">
        <input type="search" name="q" placeholder="Suche …" aria-label="Diese Seite durchsuchen"></form></li>
    </ul></nav>
    <div style="margin-left:12px;font-size:12px;white-space:nowrap;">
      <a href="../index.html" style="opacity:0.6;">EN</a><span style="margin:0 6px;color:var(--ink-300);">|</span>
      <a href="../ko/index.html" style="opacity:0.6;">KO</a><span style="margin:0 6px;color:var(--ink-300);">|</span><strong>DE</strong>
    </div>"""

LOGO = """<svg class="logo-mark" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect x="8" y="16" width="24" height="15" rx="4" fill="#2563eb"/><rect x="5" y="12" width="4" height="9" rx="2" fill="#f59e0b"/><rect x="31" y="12" width="4" height="9" rx="2" fill="#f59e0b"/><rect x="13" y="20" width="4" height="4" rx="1" fill="#fff"/><rect x="23" y="20" width="4" height="4" rx="1" fill="#fff"/><rect x="18" y="27" width="4" height="4" rx="1" fill="#fff"/><circle cx="9" cy="30" r="2.4" fill="#0d9488"/><circle cx="31" cy="30" r="2.4" fill="#0d9488"/></svg>"""

FOOT = """</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-about">
        <a class="brand" href="index.html" style="color:#fff;"><span>China Robotics <b style="color:#fbbf24;">Insider</b></span></a>
        <p>Ein unabhängiger Guide zur chinesischen Robotik-Industrie — Gründer, Unternehmen, Geschichte und Produkte.</p>
      </div>
      <div>
        <h4>Entdecken</h4>
        <a href="history.html">Geschichte</a>
        <a href="people.html">Köpfe</a>
        <a href="companies.html">Unternehmen</a>
        <a href="products.html">Produkte</a>
        <a href="database/index.html">Datenbank</a>
      </div>
      <div>
        <h4>Sparten</h4>
        <a href="companies.html#humanoid">Humanoide &amp; Embodied AI</a>
        <a href="companies.html#industrial">Industrieroboter</a>
        <a href="companies.html#service">Service &amp; Reinigung</a>
        <a href="companies.html#components">Komponenten</a>
      </div>
      <div>
        <h4>Analysen</h4>
        <a href="articles.html">Alle Artikel</a>
        <a href="humanoid-robot-race.html">Das Rennen der Humanoiden</a>
        <a href="china-industrial-robots.html">Industrieroboter</a>
        <a href="china-robot-exports.html">Robotik-Exporte</a>
      </div>
      <div>
        <h4>Seite</h4>
        <a href="about.html">Über uns</a>
        <a href="privacy.html">Datenschutz</a>
        <a href="terms.html">Nutzungsbedingungen</a>
        <a href="contact.html">Kontakt</a>
        <a href="../sitemap.xml">Sitemap</a>
      </div>
      <div>
        <h4>Sprache</h4>
        <a href="../index.html">English</a>
        <a href="../ko/index.html">한국어</a>
        <a href="index.html">Deutsch</a>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> China Robotics Insider. Alle Rechte vorbehalten.</span>
      <span>Unabhängige Redaktion · keine Zugehörigkeit zu den gelisteten Unternehmen.</span>
    </div>
  </div>
</footer>
<script src="../js/main.js"></script>
</body>
</html>
"""


def head(slug, title, desc, published="2026-09-01", modified=None, og_type="article", schema="Article",
         bc_name="Analysen", alt_ko=True):
    url = f"{SITE}/de/{slug}"
    en = f"{SITE}/{slug}"
    ko = f"{SITE}/ko/{slug}"
    ld = {
        "@context": "https://schema.org", "@type": schema, "headline": title,
        "description": desc, "inLanguage": "de", "datePublished": published,
        "dateModified": modified or published,
        "author": {"@type": "Organization", "name": "China Robotics Insider"},
        "publisher": {"@type": "Organization", "name": "China Robotics Insider"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
    }
    bc = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Start", "item": f"{SITE}/de/index.html"},
            {"@type": "ListItem", "position": 2, "name": bc_name, "item": f"{SITE}/de/{bc_name.lower()}.html"},
            {"@type": "ListItem", "position": 3, "name": title, "item": url},
        ],
    }
    alt_ko_tag = (f'  <link rel="alternate" hreflang="ko" href="{ko}">\n'
                  if alt_ko and os.path.exists(os.path.join(ROOT, "ko", slug)) else "")
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" type="application/rss+xml" title="China Robotics Insider — Insights" href="{SITE}/feed.xml">
{alt_ko_tag}  <link rel="alternate" hreflang="en" href="{en}">
  <link rel="alternate" hreflang="de" href="{url}">
  <link rel="alternate" hreflang="x-default" href="{en}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="China Robotics Insider">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="article:published_time" content="{published}">
  <meta property="og:image" content="{SITE}/assets/og-default.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="stylesheet" href="../css/style.css">
  <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
  </script>
  <script type="application/ld+json">
{json.dumps(bc, ensure_ascii=False, indent=2)}
  </script>
  <link rel="icon" type="image/svg+xml" href="../assets/favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="../assets/favicon-32.png">
  <link rel="shortcut icon" href="../assets/favicon.ico">
  <link rel="apple-touch-icon" sizes="180x180" href="../assets/apple-touch-icon.png">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-M63KB9ZNFK"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-M63KB9ZNFK');</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5339038392744176" crossorigin="anonymous"></script>
</head>"""


def render(slug, title, desc, kicker, h1, lede, body, published="2026-09-01", modified=None,
           schema="Article", bc_name="analysen", extra_head=""):
    og = "article" if schema == "Article" else "website"
    html = head(slug, title, desc, published, modified, og_type=og, schema=schema, bc_name=bc_name) + f"""
<body>
<header class="site-header">
  <div class="container nav-wrap">
    <a class="brand" href="index.html" aria-label="China Robotics Insider Startseite">{LOGO}<span>China Robotics <b>Insider</b></span></a>
    <button class="nav-toggle" aria-label="Navigation umschalten" aria-expanded="false"><span></span><span></span><span></span></button>
    {NAV_HTML}
  </div>
</header>
<main>
  <section class="page-hero">
    <div class="container ph-inner">
      <span class="kicker">{kicker}</span>
      <h1>{h1}</h1>
      <p>{lede}</p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="prose" style="max-width:860px;">
{body}
      </div>
    </div>
  </section>
""" + FOOT
    path = os.path.join(DE, slug)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    return path


def ul(items):
    return "<ul>\n" + "\n".join(f"  <li>{i}</li>" for i in items) + "\n</ul>"


def related(items):
    return "<h2>Weiterlesen</h2>\n" + ul([f'<a href="{h}">{t}</a>' for h, t in items])