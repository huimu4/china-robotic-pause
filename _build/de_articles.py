# -*- coding: utf-8 -*-
"""German article index, search page and search index."""
import os, re, json, io, html

ROOT = r"D:\ObsidianVault\机器人精英圈\china-robotic-pause"
DE = os.path.join(ROOT, "de")
SITE = "https://www.robotichina.com"
SKIP = {"index.html", "news.html", "search.html", "articles.html", "history.html", "people.html",
        "companies.html", "products.html", "about.html", "contact.html", "privacy.html", "terms.html"}


def read(p):
    return io.open(p, encoding="utf-8").read()


def field(s, pat):
    m = re.search(pat, s, re.S)
    return html.unescape(m.group(1).strip()) if m else ""


arts = []
for name in sorted(os.listdir(DE)):
    if not name.endswith(".html") or name in SKIP:
        continue
    s = read(os.path.join(DE, name))
    title = field(s, r"<title>(.*?)</title>")
    desc = field(s, r'<meta name="description" content="(.*?)"')
    pub = field(s, r'<meta property="article:published_time" content="(.*?)"')
    kick = field(s, r'<span class="kicker">(.*?)</span>')
    cat = kick.split("·")[0].strip() if kick else "Analyse"
    if not title or not desc:
        continue
    arts.append(dict(slug=name, title=title, desc=desc, pub=pub or "2026-09-01", cat=cat))

arts.sort(key=lambda a: a["pub"], reverse=True)

MON = ["Jan.", "Feb.", "März", "Apr.", "Mai", "Juni", "Juli", "Aug.", "Sep.", "Okt.", "Nov.", "Dez."]


def de_date(iso):
    try:
        y, m, d = iso.split("-")
        return f"{int(d)}. {MON[int(m)-1]} {y}"
    except Exception:
        return iso


cards = []
for a in arts:
    cards.append(f"""<article class="card">
  <div class="tag-row"><span class="tag teal">{a['cat']}</span><span class="tag">{de_date(a['pub'])}</span></div>
  <h3><a href="{a['slug']}">{a['title'].split(' | ')[0]}</a></h3>
  <p>{a['desc']}</p>
</article>""")

body = f"""
<div class="article-meta"><div class="byline"><span class="author">China Robotics Insider</span><span class="sep">·</span><span class="date">{len(arts)} Artikel auf Deutsch</span></div></div>
<p>Lieferkette, Humanoide, Industrieroboter, Börsen und Politik — jede Analyse erklärt, wie die chinesische Robotik tatsächlich funktioniert, mit Zahlen und genannten Quellen.</p>
""" + "\n".join(cards)

S = __import__("de_site")
htmlpage = S.head("articles.html",
                  "Analysen zur chinesischen Robotik | China Robotics Insider",
                  f"Alle {len(arts)} deutschen Analysen zu Chinas Robotik: humanoide Roboter, Lieferkette, Industrieroboter, Börse und Regulierung.",
                  published="2026-08-20", modified="2026-12-13", schema="CollectionPage", bc_name="articles") + f"""
<body>
<header class="site-header">
  <div class="container nav-wrap">
    <a class="brand" href="index.html" aria-label="China Robotics Insider Startseite">{S.LOGO}<span>China Robotics <b>Insider</b></span></a>
    <button class="nav-toggle" aria-label="Navigation umschalten" aria-expanded="false"><span></span><span></span><span></span></button>
    {S.NAV_HTML}
  </div>
</header>
<main>
  <section class="page-hero">
    <div class="container ph-inner">
      <span class="kicker">Analysen</span>
      <h1>Analysen zur chinesischen Robotik</h1>
      <p>{len(arts)} Artikel auf Deutsch: Lieferkette, Humanoide, Industrieroboter, Börse und Regulierung.</p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="card-grid">
{chr(10).join(cards)}
      </div>
    </div>
  </section>
""" + S.FOOT
io.open(os.path.join(DE, "articles.html"), "w", encoding="utf-8", newline="\n").write(htmlpage)

# ---------- search page ----------
search = f"""<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Suche — China Robotics Insider</title>
  <meta name="description" content="Unternehmen, Gründer, Produkte, Geschichte und News im deutschen Angebot von China Robotics Insider durchsuchen.">
  <meta name="robots" content="noindex, follow">
  <link rel="canonical" href="{SITE}/de/search.html">
  <link rel="alternate" href="{SITE}/de/search.html" hreflang="de">
  <link rel="alternate" href="{SITE}/ko/search.html" hreflang="ko">
  <link rel="alternate" href="{SITE}/search.html" hreflang="en">
  <link rel="alternate" href="{SITE}/search.html" hreflang="x-default">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="China Robotics Insider">
  <meta property="og:title" content="Suche — China Robotics Insider">
  <meta property="og:description" content="Unternehmen, Gründer, Produkte und Analysen durchsuchen.">
  <meta property="og:url" content="{SITE}/de/search.html">
  <meta property="og:image" content="{SITE}/assets/og-default.jpg">
  <link rel="stylesheet" href="../css/style.css">
  <link rel="icon" type="image/svg+xml" href="../assets/favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="../assets/favicon-32.png">
  <link rel="shortcut icon" href="../assets/favicon.ico">
  <link rel="apple-touch-icon" sizes="180x180" href="../assets/apple-touch-icon.png">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-M63KB9ZNFK"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-M63KB9ZNFK');</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5339038392744176" crossorigin="anonymous"></script>
</head>
<body>
<header class="site-header">
  <div class="container nav-wrap">
    <a class="brand" href="index.html" aria-label="China Robotics Insider Startseite">{S.LOGO}<span>China Robotics <b>Insider</b></span></a>
    <button class="nav-toggle" aria-label="Navigation umschalten" aria-expanded="false"><span></span><span></span><span></span></button>
    {S.NAV_HTML}
  </div>
</header>

<main class="search-page">
  <section class="page-hero">
    <div class="container ph-inner">
      <span class="kicker">Suche</span>
      <h1>Website durchsuchen</h1>
      <p>Unternehmen, Gründer, Produkte und Analysen im deutschen Angebot.</p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <form class="search-box" action="search.html" method="get" role="search">
        <input type="search" id="search-input" name="q" placeholder="„Unitree“, „Humanoid“, „Getriebe“ …" aria-label="Suchbegriff">
      </form>
      <p class="search-count" id="search-count"></p>
      <div class="card-grid" id="search-results"></div>
    </div>
  </section>
</main>
""" + S.FOOT.replace("""<script src="../js/main.js"></script>""",
                     """<script src="js/search-index.js"></script>
<script src="js/search.js"></script>
<script src="../js/main.js"></script>""")
io.open(os.path.join(DE, "search.html"), "w", encoding="utf-8", newline="\n").write(search)

# ---------- search index ----------
items = []
for name in sorted(os.listdir(DE)):
    if not name.endswith(".html") or name in {"search.html"}:
        continue
    s = read(os.path.join(DE, name))
    if 'name="robots" content="noindex' in s:
        continue
    title = field(s, r"<title>(.*?)</title>")
    desc = field(s, r'<meta name="description" content="(.*?)"')
    kick = field(s, r'<span class="kicker">(.*?)</span>')
    if not title:
        continue
    items.append({"u": name, "t": title, "cat": kick.split("·")[0].strip() or "Seite", "k": "", "d": desc})

jspath = os.path.join(DE, "js")
os.makedirs(jspath, exist_ok=True)
with io.open(os.path.join(jspath, "search-index.js"), "w", encoding="utf-8", newline="\n") as f:
    f.write("/* China Robotics Insider - deutsche Suche */\nwindow.SEARCH_INDEX = [\n")
    f.write(",\n".join("  " + json.dumps(i, ensure_ascii=False) for i in items))
    f.write("\n];\n")

# ---------- search.js ----------
search_js = r"""/* China Robotics Insider - Suche (DE) */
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
      results.innerHTML = '<p class="search-empty">Geben Sie einen Firmen-, Gründer- oder Produktnamen ein.</p>';
      return;
    }
    var index = window.SEARCH_INDEX || [];
    var hits = index.filter(function (p) {
      return (p.t + ' ' + p.k + ' ' + p.d + ' ' + p.cat).toLowerCase().indexOf(q) !== -1;
    });
    if (!hits.length) {
      countEl.textContent = '0 Treffer';
      results.innerHTML = '<p class="search-empty">Keine Treffer f\u00fcr \u201e' + esc(box.value.trim()) + '\u201c. Versuchen Sie \u201eUnitree\u201c, \u201eHumanoid\u201c oder \u201eGetriebe\u201c.</p>';
      return;
    }
    countEl.textContent = hits.length + ' Treffer';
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
  if (q0) { box.value = q0; render(); }

  box.addEventListener('input', render);
  box.addEventListener('search', render);
})();
"""
io.open(os.path.join(jspath, "search.js"), "w", encoding="utf-8", newline="\n").write(search_js)
print("articles:", len(arts), "index:", len(items))