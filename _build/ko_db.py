# -*- coding: utf-8 -*-
"""Renderer for ko/database/*.html (depth-2 pages)."""
import os, html as H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.robotichina.com/"
OUT = os.path.join(ROOT, "ko", "database")

NAV = [
    ("../index.html", "홈"),
    ("../history.html", "역사"),
    ("../people.html", "인물"),
    ("../companies.html", "기업"),
    ("../products.html", "제품"),
    ("../articles.html", "분석"),
    ("../news.html", "뉴스"),
    ("index.html", "데이터베이스"),
    ("../about.html", "소개"),
]

LOGO = """      <svg class="logo-mark" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
        <rect x="8" y="16" width="24" height="15" rx="4" fill="#2563eb"/>
        <rect x="5" y="12" width="4" height="9" rx="2" fill="#f59e0b"/>
        <rect x="31" y="12" width="4" height="9" rx="2" fill="#f59e0b"/>
        <rect x="13" y="20" width="4" height="4" rx="1" fill="#fff"/>
        <rect x="23" y="20" width="4" height="4" rx="1" fill="#fff"/>
        <rect x="18" y="27" width="4" height="4" rx="1" fill="#fff"/>
        <circle cx="9" cy="30" r="2.4" fill="#0d9488"/>
        <circle cx="31" cy="30" r="2.4" fill="#0d9488"/>
      </svg>"""


def head(slug, title, desc, noindex=False, schema="", published=None, alt_en=True):
    robots = "noindex, follow" if noindex else "index, follow"
    canon = "%sko/database/%s" % (BASE, slug)
    alt = ""
    if alt_en:
        alt = ('  <link rel="alternate" hreflang="en" href="%sdatabase/%s">\n'
               '  <link rel="alternate" hreflang="ko" href="%s">\n'
               '  <link rel="alternate" hreflang="x-default" href="%sdatabase/%s">\n' % (BASE, slug, canon, BASE, slug))
    pub = '  <meta property="article:published_time" content="%s">\n' % published if published else ""
    return """<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="%s">
  <title>%s</title>
  <meta name="description" content="%s">
  <link rel="canonical" href="%s">
  <link rel="alternate" type="application/rss+xml" title="China Robotics Insider — Insights" href="%sfeed.xml">
%s  <meta property="og:type" content="article">
  <meta property="og:site_name" content="China Robotics Insider">
  <meta property="og:title" content="%s">
  <meta property="og:description" content="%s">
  <meta property="og:url" content="%s">
%s  <meta property="og:image" content="%sassets/og-default.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="stylesheet" href="../../css/style.css">
%s  <link rel="icon" type="image/svg+xml" href="../../assets/favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="../../assets/favicon-32.png">
  <link rel="shortcut icon" href="../../assets/favicon.ico">
  <link rel="apple-touch-icon" sizes="180x180" href="../../assets/apple-touch-icon.png">
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-M63KB9ZNFK"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-M63KB9ZNFK');</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5339038392744176" crossorigin="anonymous"></script>
</head>""" % (robots, title, desc, canon, BASE, alt, title, desc, canon, pub, BASE, schema)


def nav_html(active="index.html"):
    out = []
    for u, t in NAV:
        cls = ' class="active"' if u == active else ""
        out.append('        <li><a href="%s"%s>%s</a></li>' % (u, cls, t))
    return "\n".join(out)


def body(slug, kicker, h1, lede, cn, subtitle, chips, official, img, img_alt, fig, content, active="index.html"):
    chip_html = " ".join('<span class="chip %s">%s</span>' % (c[1], c[0]) for c in chips)
    official_html = ""
    if official:
        official_html = '<p><a class="btn-primary" target="_blank" rel="noopener noreferrer" href="%s">공식 사이트 ↗</a></p>' % official
    figure = ""
    if img:
        figure = """      <figure class="p-figure">
        <img src="../../%s" alt="%s" loading="lazy">
        <figcaption>%s</figcaption>
      </figure>""" % (img.lstrip("./"), H.escape(img_alt), H.escape(fig))
    return """
<body>

<header class="site-header">
  <div class="container nav-wrap">
    <a class="brand" href="../index.html" aria-label="China Robotics Insider 홈">
%s
      <span>China Robotics <b>Insider</b></span>
    </a>
    <button class="nav-toggle" aria-label="메뉴 열기" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
    <nav class="main-nav" aria-label="주요 메뉴">
      <ul>
%s
        <li class="nav-search">
          <form class="search-form" action="../search.html" method="get" role="search">
            <input type="search" name="q" placeholder="검색…" aria-label="사이트 검색">
          </form>
        </li>
      </ul>
    </nav>
  </div>
</header>

<main>
  <section class="page-hero">
    <div class="container ph-inner">
      <span class="kicker">%s</span>
      <h1>%s</h1>
      <p>%s</p>
      <div class="p-chips">%s</div>
%s    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="person-head">
        <div class="p-h-meta">
          <span class="p-cn">%s</span>
          <h2>%s</h2>
          %s
        </div>
      </div>

      <div class="prose" style="max-width:860px;">
%s
      </div>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-about">
        <a class="brand" href="../index.html" style="color:#fff;">
          <span>China Robotics <b style="color:#fbbf24;">Insider</b></span>
        </a>
        <p>중국 로봇 산업을 창업자, 기업, 역사, 제품으로 정리하는 독립 편집 사이트입니다.</p>
      </div>
      <div>
        <h4>둘러보기</h4>
        <a href="../history.html">발전사</a>
        <a href="../people.html">창업자와 핵심 인물</a>
        <a href="../companies.html">기업과 스타트업</a>
        <a href="../products.html">대표 제품</a>
      </div>
      <div>
        <h4>산업 분야</h4>
        <a href="../companies.html#humanoid">휴머노이드·구현체 AI</a>
        <a href="../companies.html#industrial">산업용 로봇</a>
        <a href="../companies.html#service">서비스·청소</a>
        <a href="../companies.html#components">부품·생태계</a>
      </div>
      <div>
        <h4>분석</h4>
        <a href="../articles.html">전체 글</a>
        <a href="../humanoid-robot-race.html">휴머노이드 대경주</a>
        <a href="../china-robot-vacuums.html">로봇청소기</a>
        <a href="../china-industrial-robots.html">산업용 로봇</a>
        <a href="../china-robot-funding-2026-roundup.html">로봇 투자</a>
      </div>
      <div>
        <h4>사이트</h4>
        <a href="../about.html">소개</a>
        <a href="../privacy.html">개인정보처리방침</a>
        <a href="../terms.html">이용약관</a>
        <a href="../contact.html">문의</a>
        <a href="../../sitemap.xml">사이트맵</a>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© 2026 China Robotics Insider. All rights reserved.</span>
      <span>독립 편집 · 등재된 기업과 무관합니다.</span>
    </div>
  </div>
</footer>

<script src="../../js/main.js"></script>
</body>
</html>
""" % (LOGO, nav_html(active), kicker, h1, lede, chip_html,
       figure + "\n" if figure else "", cn, subtitle, official_html, content)


def write(slug, html):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, slug + ".html")
    open(p, "w", encoding="utf-8", newline="\n").write(html)
    return p


def spec(rows):
    tr = "".join('        <tr><th>%s</th><td>%s</td></tr>\n' % (k, v) for k, v in rows)
    return '        <table class="spec-table">\n%s        </table>\n' % tr


def table(headers, rows):
    th = "".join("<th>%s</th>" % h for h in headers)
    tr = "".join("<tr>%s</tr>\n" % "".join("<td>%s</td>" % c for c in r) for r in rows)
    return '        <table class="spec-table">\n        <tr>%s</tr>\n%s        </table>\n' % (th, tr)


def ul(items):
    return "        <ul>\n" + "".join("          <li>%s</li>\n" % i for i in items) + "        </ul>\n"


def timeline(items):
    return '        <ul class="timeline">\n' + "".join("          <li>%s</li>\n" % i for i in items) + "        </ul>\n"


def h2(t):
    return "        <h2>%s</h2>\n" % t


def para(t):
    return "        <p>%s</p>\n" % t