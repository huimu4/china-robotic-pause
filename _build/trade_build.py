#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Render the Trade category pages from data/*.json.

Usage:
    python _build/trade_build.py

Reads   data/<slug>.json
Writes  trade/<slug>.html

One template, five categories. Editing copy means editing JSON, not HTML.
"""
import json
import os
import sys
from string import Template

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "trade")
DB = os.path.join(ROOT, "database")
SITE = "https://www.robotichina.com"

PAGE = Template("""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
  <title>$title_tag</title>
  <meta name="description" content="$description">
  <link rel="canonical" href="$canonical">
  <link rel="alternate" hreflang="x-default" href="$canonical">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="China Robotics Insider">
  <meta property="og:title" content="$h1">
  <meta property="og:description" content="$description">
  <meta property="og:url" content="$canonical">
  <meta property="og:image" content="$site/assets/og-default.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="stylesheet" href="../css/style.css">
  <link rel="stylesheet" href="../css/trade.css">
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    "name": "$h1",
    "description": "$description",
    "url": "$canonical",
    "inLanguage": "en",
    "dateModified": "$updated",
    "isPartOf": {"@type": "WebSite", "name": "China Robotics Insider", "url": "$site/"},
    "mainEntity": {
      "@type": "ItemList",
      "name": "$title suppliers",
      "numberOfItems": $count,
      "itemListElement": [$list_items]
    }
  }
  </script>
  <script type="application/ld+json">
  {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "$site/"},
    {"@type": "ListItem", "position": 2, "name": "Trade", "item": "$site/trade.html"},
    {"@type": "ListItem", "position": 3, "name": "$title", "item": "$canonical"}
  ]}
  </script>
  <link rel="icon" type="image/svg+xml" href="../assets/favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="../assets/favicon-32.png">
  <link rel="shortcut icon" href="../assets/favicon.ico">
  <link rel="apple-touch-icon" sizes="180x180" href="../assets/apple-touch-icon.png">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-M63KB9ZNFK"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-M63KB9ZNFK');</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5339038392744176" crossorigin="anonymous"></script>
</head>
<body>

<header class="site-header">
  <div class="container nav-wrap">
    <a class="brand" href="../index.html" aria-label="China Robotics Insider home">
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
    <button class="nav-toggle" aria-label="Toggle navigation" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
    <nav class="main-nav" aria-label="Primary">
      <ul>
        <li><a href="../index.html">Home</a></li>
        <li><a href="../history.html">History</a></li>
        <li><a href="../people.html">People</a></li>
        <li><a href="../companies.html">Companies</a></li>
        <li><a href="../products.html">Products</a></li>
        <li><a href="../articles.html">Insights</a></li>
        <li><a href="../news.html">News</a></li>
        <li><a href="../database/index.html">Database</a></li>
        <li><a href="../about.html">About</a></li>
        <li class="nav-search">
          <form class="search-form" action="../search.html" method="get" role="search">
            <input type="search" name="q" placeholder="Search…" aria-label="Search this site">
          </form>
        </li>
      </ul>
    </nav>
  </div>
</header>

<main>

  <section class="page-hero">
    <div class="container ph-inner">
      <span class="kicker">$kicker</span>
      <h1>$h1</h1>
      <p>$lede</p>
      <div class="trade-stats">
        <div><b>$count</b><span>Suppliers listed</span></div>
        <div><b>$china</b><span>China-based</span></div>
        <div><b>$bench</b><span>Benchmark</span></div>
        <div><b>$updated_short</b><span>Last updated</span></div>
      </div>
    </div>
  </section>

  <section class="section" style="padding-top:0;">
    <div class="container" id="trade-root">

      <div class="provenance"><div><strong>How to read this page.</strong> $provenance</div></div>

      <div class="trade-filter" id="filter-rows"></div>

      <div class="trade-meta">
        <p id="result-count"></p>
        <div class="trade-sort">
          <label for="sort-select">Sort</label>
          <select id="sort-select">
            <option value="tier">Editorial tier</option>
            <option value="name">Name A–Z</option>
          </select>
        </div>
      </div>

      <div class="supplier-grid" id="supplier-grid" aria-live="polite"></div>

      <div id="compare-wrap" hidden>
        <h2 style="margin:44px 0 6px;font-size:22px;color:var(--ink-900);">Side-by-side</h2>
        <p style="color:var(--ink-500);font-size:14px;margin:0;">Same fields, aligned. Send this view to your engineering team before the first call.</p>
        <table class="compare-table" id="compare-body"></table>
      </div>

      <div class="compare-tray" id="compare-tray" role="region" aria-label="Comparison selection">
        <div class="ct-items" id="compare-items"></div>
        <button class="btn btn-primary" type="button" id="compare-go">Compare</button>
      </div>

    </div>
  </section>

  <section class="section" style="padding-top:0;">
    <div class="container">
      <h2 style="font-size:22px;color:var(--ink-900);margin-bottom:6px;">Price &amp; lead-time index</h2>
      <p style="color:var(--ink-500);font-size:14px;margin:0 0 18px;">One row per spec band. Updated monthly from supplier quotations and public listings.</p>
      <div style="border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;background:var(--bg-soft);">
        <table class="price-index">
          <thead>
            <tr>
              <th>Spec band</th>
              <th>China range (USD/unit)</th>
              <th>Import benchmark</th>
              <th>Lead time</th>
              <th>Sample</th>
            </tr>
          </thead>
          <tbody>
$price_rows
          </tbody>
        </table>
      </div>
      <p style="color:var(--ink-300);font-size:12.5px;margin-top:10px;line-height:1.6;">Method: $price_method</p>
    </div>
  </section>

  <section class="section" style="padding-top:0;">
    <div class="container">
      <div class="cta-band">
        <div>
          <h3>Sourcing this part?</h3>
          <p>Tell us the spec and the volume. We route the enquiry to the makers that actually fit, and say so when none do.</p>
        </div>
        <a class="btn btn-primary" href="../contact.html">Send an enquiry</a>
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
        <p>An independent guide to China's robotics industry — founders, companies, history and products.</p>
      </div>
      <div>
        <h4>Explore</h4>
        <a href="../history.html">Development History</a>
        <a href="../people.html">Founders &amp; Key Figures</a>
        <a href="../companies.html">Companies &amp; Startups</a>
        <a href="../products.html">Cutting-edge Products</a>
      </div>
      <div>
        <h4>Trade</h4>
$footer_trade
      </div>
      <div>
        <h4>Site</h4>
        <a href="../about.html">About</a>
        <a href="../privacy.html">Privacy Policy</a>
        <a href="../terms.html">Terms of Service</a>
        <a href="../contact.html">Contact</a>
        <a href="../sitemap.xml">Sitemap</a>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> China Robotics Insider. All rights reserved.</span>
      <span>Independent editorial coverage · Not affiliated with any company listed · No transaction is executed on this site.</span>
    </div>
  </div>
</footer>

<script type="application/json" id="supplier-data">
$inline_json
</script>
<script src="../js/trade.js"></script>
<script src="../js/main.js"></script>
</body>
</html>
""")


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main():
    if not os.path.isdir(OUT):
        os.makedirs(OUT)

    files = sorted(
        f for f in os.listdir(DATA)
        if f.endswith(".json")
    )
    if not files:
        print("no data files")
        return 1

    built = []
    index = []

    for name in files:
        d = load(os.path.join(DATA, name))
        slug = d["slug"]
        sups = d["suppliers"]

        # guard: never emit a profile link to a page that does not exist
        for s in sups:
            p = s.get("profile") or ""
            if p and not os.path.exists(os.path.join(DB, p)):
                s["profile"] = ""

        count = len(sups)
        china = sum(1 for s in sups if s.get("country") == "China")
        bench = sum(1 for s in sups if s.get("tier") == "benchmark")

        list_items = ", ".join(
            '{"@type": "ListItem", "position": %d, "name": "%s (%s)"}'
            % (i + 1, s["name"].replace('"', ""), s["name_zh"])
            for i, s in enumerate(sups)
        )

        price_rows = "\n".join(
            '            <tr><td>%s</td><td class="price-pending">Sampling in progress</td>'
            '<td class="price-pending">—</td><td class="price-pending">—</td>'
            '<td class="price-pending">—</td></tr>' % r["band"]
            for r in d.get("price_rows", [])
        )

        footer_trade = "\n".join(
            '        <a href="%s.html">%s</a>' % (o["slug"], o["title"])
            for o in [load(os.path.join(DATA, f)) for f in files]
        ) + '\n        <a href="../database/index.html">Supplier Database</a>'

        inline = json.dumps(
            {"slug": slug, "filters": d["filters"],
             "spec_labels": d["spec_labels"], "suppliers": sups},
            ensure_ascii=False, indent=1
        )

        html = PAGE.substitute(
            title_tag="%s in China — Filter by Spec | Trade" % d["title"],
            title=d["title"],
            description=d["description"],
            canonical="%s/trade/%s.html" % (SITE, slug),
            site=SITE,
            kicker=d["kicker"],
            h1=d["h1"],
            lede=d["lede"],
            updated=d["updated"],
            updated_short="Dec 2026",
            count=count,
            china=china,
            bench=bench,
            provenance=d["provenance"],
            price_rows=price_rows,
            price_method=d["price_method"],
            footer_trade=footer_trade,
            list_items=list_items,
            inline_json=inline,
        )

        out_path = os.path.join(OUT, "%s.html" % slug)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)

        built.append(slug)
        index.append((slug, d["title"], count))

    print("built %d pages: %s" % (len(built), ", ".join(built)))
    for s, t, c in index:
        print("  trade/%s.html  (%s, %d suppliers)" % (s, t, c))
    return 0


if __name__ == "__main__":
    sys.exit(main())
