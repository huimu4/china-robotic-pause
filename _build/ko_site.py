# -*- coding: utf-8 -*-
"""Generate Korean (ko/) pages for robotichina.com from a shared template."""
import json, os, re

ROOT = r"D:\ObsidianVault\机器人精英圈\china-robotic-pause"
KO = os.path.join(ROOT, "ko")
SITE = "https://www.robotichina.com"

NAV_HTML = """<nav class="main-nav"><ul>
      <li><a href="index.html">홈</a></li><li><a href="history.html">산업사</a></li>
      <li><a href="people.html">인물</a></li><li><a href="companies.html">기업</a></li>
      <li><a href="products.html">제품</a></li><li><a href="articles.html">심층 분석</a></li>
      <li><a href="news.html">뉴스</a></li><li><a href="database/index.html">데이터베이스</a></li><li><a href="about.html">소개</a></li>
    </ul></nav>"""

NAV = NAV_HTML + """
    <div style="margin-left:12px;font-size:12px;white-space:nowrap;">
      <a href="../index.html" style="opacity:0.65;">EN</a><span style="margin:0 6px;color:var(--ink-300);">|</span>
      <a href="../de/index.html" style="opacity:0.65;">DE</a><span style="margin:0 6px;color:var(--ink-300);">|</span><strong>한</strong>
    </div>"""

LOGO = """<svg class="logo-mark" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect x="8" y="16" width="24" height="15" rx="4" fill="#2563eb"/><rect x="5" y="12" width="4" height="9" rx="2" fill="#f59e0b"/><rect x="31" y="12" width="4" height="9" rx="2" fill="#f59e0b"/><rect x="13" y="20" width="4" height="4" rx="1" fill="#fff"/><rect x="23" y="20" width="4" height="4" rx="1" fill="#fff"/><rect x="18" y="27" width="4" height="4" rx="1" fill="#fff"/><circle cx="9" cy="30" r="2.4" fill="#0d9488"/><circle cx="31" cy="30" r="2.4" fill="#0d9488"/></svg>"""


def head(slug, title, desc, published, modified=None, og_type="article", extra="", schema="Article",
         bc_name="Insights", bc_href=None):
    url = f"{SITE}/ko/{slug}"
    en = f"{SITE}/{slug}"
    de = f"{SITE}/de/{slug}"
    ld = {
        "@context": "https://schema.org", "@type": schema, "headline": title,
        "description": desc, "inLanguage": "ko", "datePublished": published,
        "dateModified": modified or published,
        "author": {"@type": "Organization", "name": "China Robotics Insider"},
        "publisher": {"@type": "Organization", "name": "China Robotics Insider"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
    }
    bc = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": bc_name, "item": bc_href or f"{SITE}/ko/articles.html"},
            {"@type": "ListItem", "position": 3, "name": title, "item": url},
        ],
    }
    alt_de = (f'  <link rel="alternate" hreflang="de" href="{de}">\n'
              if os.path.exists(os.path.join(ROOT, "de", slug)) else "")
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" type="application/rss+xml" title="China Robotics Insider — Insights" href="{SITE}/feed.xml">
{alt_de}  <link rel="alternate" hreflang="en" href="{en}">
  <link rel="alternate" hreflang="ko" href="{url}">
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
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5339038392744176" crossorigin="anonymous"></script>{extra}
</head>"""


FOOT = """</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-about"><a class="brand" href="index.html" style="color:#fff;"><span>China Robotics <b style="color:#fbbf24;">Insider</b></span></a><p>중국 로봇 산업 독립 가이드.</p></div>
      <div><h4>언어</h4><a href="../index.html">English</a><a href="../de/index.html">Deutsch</a><a href="index.html">한국어</a></div>
      <div><h4>사이트</h4><a href="about.html">소개</a><a href="privacy.html">개인정보</a><a href="terms.html">약관</a></div>
    </div>
    <div class="footer-bottom"><span>© <span id="year">2026</span> China Robotics Insider. All rights reserved.</span></div>
  </div>
</footer>
<script src="../js/main.js"></script>
</body>
</html>
"""


def render(slug, title, desc, kicker, h1, lede, body, published, modified=None, schema="Article", extra="", bc_name=None):
    html = head(slug, title, desc, published, modified, og_type=("article" if schema == "Article" else "website"), schema=schema, extra=extra, bc_name=bc_name or kicker, bc_href=f"{SITE}/ko/{slug}") + f"""
<body>
<header class="site-header">
  <div class="container nav-wrap">
    <a class="brand" href="index.html" aria-label="China Robotics Insider 홈">{LOGO}<span>China Robotics <b>Insider</b></span></a>
    <button class="nav-toggle" aria-label="네비게이션 전환" aria-expanded="false"><span></span><span></span><span></span></button>
    {NAV}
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
    path = os.path.join(KO, slug)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    return path


def nugget(text):
    return ('<div class="blockquote answer-nugget"><strong style="color:var(--blue-600);'
            'text-transform:uppercase;font-size:12px;letter-spacing:.08em;">핵심 요약</strong><br>'
            + text + '</div>')


def ul(items):
    return "<ul>\n" + "\n".join(f"  <li>{i}</li>" for i in items) + "\n</ul>"


def related(items):
    """items: list of (href, label)"""
    return "<h2>관련 분석</h2>\n" + ul([f'<a href="{h}">{t}</a>' for h, t in items])