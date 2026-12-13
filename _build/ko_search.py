# -*- coding: utf-8 -*-
"""Build ko/search.html + ko/js/search-index.js + ko/js/search.js from Korean pages."""
import os, re, glob, html as H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

NAV = [
    ("index.html", "홈"),
    ("history.html", "역사"),
    ("people.html", "인물"),
    ("companies.html", "기업"),
    ("products.html", "제품"),
    ("articles.html", "분석"),
    ("news.html", "뉴스"),
    ("database/index.html", "데이터베이스"),
    ("about.html", "소개"),
]


def clean(s):
    s = H.unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    return s.replace('"', "'")


items = []
for path in sorted(glob.glob("ko/*.html") + glob.glob("ko/database/*.html")):
    name = os.path.basename(path)
    if name == "search.html":
        continue
    raw = open(path, encoding="utf-8").read()
    if re.search(r'name="robots"[^>]*noindex', raw) and "database" not in path:
        continue
    m = re.search(r"<title>(.*?)</title>", raw, re.S)
    title = clean(m.group(1)) if m else name
    title = re.sub(r"\s*[—-]\s*China Robotics Insider\s*$", "", title)
    d = re.search(r'<meta name="description" content="([^"]*)"', raw, re.S)
    desc = clean(d.group(1)) if d else ""
    k = re.search(r'<span class="kicker">(.*?)</span>', raw, re.S)
    cat = clean(k.group(1)).split("·")[-1].strip() if k else ""
    if not cat:
        cat = "분석" if not name.startswith("person-") else "인물"
    rel = os.path.relpath(path, "ko").replace(os.sep, "/")
    items.append({"u": rel, "t": title, "cat": cat, "k": "", "d": desc})

os.makedirs("ko/js", exist_ok=True)
with open("ko/js/search-index.js", "w", encoding="utf-8", newline="\n") as f:
    f.write("/* China Robotics Insider - 한국어 검색 인덱스 */\nwindow.SEARCH_INDEX = [\n")
    rows = ["  " + '{"u": "%s", "t": "%s", "cat": "%s", "k": "", "d": "%s"}' % (i["u"], i["t"], i["cat"], i["d"]) for i in items]
    f.write(",\n".join(rows))
    f.write("\n];\n")

SEARCH_JS = r"""/* China Robotics Insider - 한국어 사이트 검색 */
(function () {
  'use strict';
  var box = document.getElementById('search-input');
  var results = document.getElementById('search-results');
  var countEl = document.getElementById('search-count');
  if (!box || !results) return;

  function esc(s) {
    var d = document.createElement('div');
    d.textContent = s;
    return d.innerHTML;
  }

  function render() {
    var q = (box.value || '').trim().toLowerCase();
    if (!q) {
      countEl.textContent = '';
      results.innerHTML = '<p class="search-empty">기업, 창업자, 제품명을 입력하면 사이트 전체에서 찾습니다.</p>';
      return;
    }
    var index = window.SEARCH_INDEX || [];
    var hits = index.filter(function (p) {
      return (p.t + ' ' + p.k + ' ' + p.d + ' ' + p.cat).toLowerCase().indexOf(q) !== -1;
    });
    if (!hits.length) {
      countEl.textContent = '0건';
      results.innerHTML = '<p class="search-empty">\u201c' + esc(box.value.trim()) + '\u201d에 대한 결과가 없습니다. \u201c유니트리\u201d, \u201c휴머노이드\u201d, \u201c감속기\u201d로 다시 시도해 보십시오.</p>';
      return;
    }
    countEl.textContent = hits.length + '건';
    results.innerHTML = hits.map(function (p) {
      return '<article class="card search-hit">' +
        '<h3><a href="' + esc(p.u) + '">' + esc(p.t) + '</a></h3>' +
        '<p>' + esc(p.d) + '</p>' +
        '<div class="tag-row"><span class="tag teal">' + esc(p.cat) + '</span></div>' +
        '</article>';
    }).join('');
  }

  var params = new URLSearchParams(window.location.search);
  var q0 = params.get('q');
  if (q0) {
    box.value = q0;
    render();
  }

  box.addEventListener('input', render);
  box.addEventListener('search', render);
})();
"""
open("ko/js/search.js", "w", encoding="utf-8", newline="\n").write(SEARCH_JS)

nav_html = "\n".join('        <li><a href="%s"%s>%s</a></li>' % (u, ' class="active"' if False else "", t) for u, t in NAV)

page = """<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>검색 — China Robotics Insider</title>
  <meta name="description" content="China Robotics Insider 한국어판에서 기업, 창업자, 제품, 역사, 뉴스를 검색합니다.">
  <meta name="robots" content="noindex, follow">
  <link rel="canonical" href="https://www.robotichina.com/ko/search.html">
  <link rel="alternate" href="https://www.robotichina.com/ko/search.html" hreflang="ko">
  <link rel="alternate" href="https://www.robotichina.com/search.html" hreflang="en">
  <link rel="alternate" href="https://www.robotichina.com/ko/search.html" hreflang="x-default">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="China Robotics Insider">
  <meta property="og:title" content="검색 — China Robotics Insider">
  <meta property="og:description" content="한국어판에서 기업, 창업자, 제품, 역사, 뉴스를 검색합니다.">
  <meta property="og:url" content="https://www.robotichina.com/ko/search.html">
  <meta property="og:image" content="https://www.robotichina.com/assets/og-default.jpg">
  <link rel="stylesheet" href="../css/style.css">
  <link rel="icon" type="image/svg+xml" href="../assets/favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="../assets/favicon-32.png">
  <link rel="shortcut icon" href="../assets/favicon.ico">
  <link rel="apple-touch-icon" sizes="180x180" href="../assets/apple-touch-icon.png">
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-M63KB9ZNFK"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-M63KB9ZNFK');</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5339038392744176" crossorigin="anonymous"></script>
</head>
<body>

<header class="site-header">
  <div class="container nav-wrap">
    <a class="brand" href="index.html" aria-label="China Robotics Insider 홈">
      <svg class="logo-mark" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
        <rect x="8" y="16" width="24" height="15" rx="4" fill="#2563eb"/>
        <rect x="5" y="12" width="4" height="9" rx="2" fill="#f59e0b"/>
        <rect x="31" y="12" width="4" height="9" rx="2" fill="#f59e0b"/>
        <rect x="13" y="20" width="4" height="4" rx="1" fill="#fff"/>
        <rect x="23" y="20" width="4" height="4" rx="1" fill="#fff"/>
        <rect x="18" y="27" width="4" height="4" rx="1" fill="#fff"/>
        <circle cx="9" cy="30" r="2.4" fill="#0d9488"/>
        <circle cx="31" cy="30" r="2.4" fill="#0d9488"/>
      </svg>
      <span>China Robotics <b>Insider</b></span>
    </a>
    <button class="nav-toggle" aria-label="메뉴 열기" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
    <nav class="main-nav" aria-label="주요 메뉴">
      <ul>
__NAV__
        <li class="nav-search">
          <form class="search-form" action="search.html" method="get" role="search">
            <input type="search" name="q" placeholder="검색…" aria-label="사이트 검색">
          </form>
        </li>
      </ul>
    </nav>
  </div>
</header>

<main class="search-page">
  <section class="page-hero">
    <div class="container ph-inner">
      <span class="kicker">검색</span>
      <h1>사이트 검색</h1>
      <p>기업, 창업자, 제품, 분석 기사를 한국어판에서 찾습니다.</p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <form class="search-box" action="search.html" method="get" role="search">
        <input type="search" id="search-input" name="q" placeholder="“유니트리”, “왕싱싱”, “휴머노이드”…" aria-label="검색어">
      </form>
      <p class="search-count" id="search-count"></p>
      <div class="card-grid" id="search-results"></div>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-about">
        <a class="brand" href="index.html" style="color:#fff;">
          <span>China Robotics <b style="color:#fbbf24;">Insider</b></span>
        </a>
        <p>중국 로봇 산업을 창업자, 기업, 역사, 제품으로 정리하는 독립 편집 사이트입니다.</p>
      </div>
      <div>
        <h4>둘러보기</h4>
        <a href="history.html">발전사</a>
        <a href="people.html">창업자와 핵심 인물</a>
        <a href="companies.html">기업과 스타트업</a>
        <a href="products.html">대표 제품</a>
      </div>
      <div>
        <h4>산업 분야</h4>
        <a href="companies.html#humanoid">휴머노이드·구현체 AI</a>
        <a href="companies.html#industrial">산업용 로봇</a>
        <a href="companies.html#service">서비스·청소</a>
        <a href="companies.html#components">부품·생태계</a>
      </div>
      <div>
        <h4>분석</h4>
        <a href="articles.html">전체 글</a>
        <a href="humanoid-robot-race.html">휴머노이드 대경주</a>
        <a href="china-robot-vacuums.html">로봇청소기</a>
        <a href="china-industrial-robots.html">산업용 로봇</a>
        <a href="china-robot-funding-2026-roundup.html">로봇 투자</a>
      </div>
      <div>
        <h4>사이트</h4>
        <a href="about.html">소개</a>
        <a href="privacy.html">개인정보처리방침</a>
        <a href="terms.html">이용약관</a>
        <a href="contact.html">문의</a>
        <a href="../sitemap.xml">사이트맵</a>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© 2026 China Robotics Insider. All rights reserved.</span>
      <span>독립 편집 · 등재된 기업과 무관합니다.</span>
    </div>
  </div>
</footer>

<script src="js/search-index.js"></script>
<script src="js/search.js"></script>
<script src="../js/main.js"></script>
</body>
</html>
"""
page = page.replace("__NAV__", nav_html)
open("ko/search.html", "w", encoding="utf-8", newline="\n").write(page)
print("index items: %d" % len(items))
print("search.html: %d bytes" % os.path.getsize("ko/search.html"))