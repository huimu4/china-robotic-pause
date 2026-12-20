#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Render the Trade category pages from data/*.json, in English, German and Korean.

Usage:
    python _build/trade_build.py            # all three languages
    python _build/trade_build.py de         # one language

Reads   data/<slug>.json
        _build/trade_i18n_de.py, _build/trade_i18n_ko.py
Writes  trade/<slug>.html
        de/trade/<slug>.html
        ko/trade/<slug>.html

One template, five categories, three languages. Editing copy means editing JSON
or the i18n module, never the generated HTML.
"""
import importlib.util
import json
import os
import sys
from string import Template

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
SITE = "https://www.robotichina.com"

# code, url prefix, relative prefix, html lang, og locale
LANGS = [
    # code, url prefix, site-root prefix, language-root prefix, html lang, og locale
    ("en", "", "../", "../", "en", "en_US"),
    ("de", "de/", "../../", "../", "de", "de_DE"),
    ("ko", "ko/", "../../", "../", "ko", "ko_KR"),
]

EN_UI = {
    "suppliers_listed": "Suppliers listed",
    "china_based": "China-based",
    "benchmark": "Benchmark",
    "updated_short": "Dec 2026",
    "last_updated": "Last updated",
    "how_to_read": "How to read this page.",
    "sort": "Sort",
    "sort_tier": "Editorial tier",
    "sort_name": "Name A–Z",
    "compare": "Compare",
    "compare_h2": "Side-by-side",
    "compare_lede": "Same fields, aligned. Send this view to your engineering team before the first call.",
    "price_h2": "Price &amp; lead-time index",
    "price_lede": "One row per spec band. Updated monthly from supplier quotations and public listings.",
    "th_band": "Spec band",
    "th_cn": "China range (USD/unit)",
    "th_imp": "Import benchmark",
    "th_lead": "Lead time",
    "th_sample": "Sample",
    "method": "Method: ",
    "cta_h3": "Sourcing this part?",
    "cta_p": "Tell us the spec and the volume. We route the enquiry to the makers that actually fit, and say so when none do.",
    "cta_btn": "Send an enquiry",
    "on_request": "On request",
    "nav_home": "Home", "nav_atlas": "Atlas", "nav_insights": "Insights",
    "nav_trade": "Trade", "nav_about": "About",
    "foot_about": "An independent guide to China's robotics industry — founders, companies, history and products.",
    "foot_explore": "Explore", "foot_trade": "Trade", "foot_site": "Site",
    "foot_overview": "Overview",
    "foot_articles": "Analyses",
    "foot_history": "News",
    "foot_contact": "Contact",
    "foot_db": "Supplier Database",
    "rights": "All rights reserved.",
    "foot_note": "Independent editorial coverage · Not affiliated with any company listed · No transaction is executed on this site.",
    "search_ph": "Search…",
    "search_label": "Search this site",
    "brand_aria": "China Robotics Insider home",
    "nav_aria": "Primary",
    "bc_home": "Home",
    "bc_trade": "Trade",
    "privacy": "Privacy Policy",
    "terms": "Terms of Service",
    "sitemap": "Sitemap",
}

SAMPLE = {
    "en": {},
    "de": {
        "4 size bands, published list prices": "4 Größensprünge, öffentliche Listenpreise",
        "Supplier quotes, 2025–26": "Zuliefererangebote 2025–26",
        "Import range only": "Nur Import-Spanne belegt",
        "No published band": "Keine öffentliche Spanne",
        "Ranges from our sensor coverage": "Spannen aus unserer Sensor-Berichterstattung",
        "Editorial estimate": "Redaktionelle Schätzung",
        "Published from-price": "Öffentlicher Einstiegspreis",
        "Vendor from-price, volume": "Hersteller-Einstiegspreis, Staffel",
        "RMB 4,000–8,000 vs 8,000–18,000": "4.000–8.000 RMB vs. 8.000–18.000 RMB",
    },
    "ko": {
        "4 size bands, published list prices": "4개 사이즈 구간, 공개 가격표",
        "Supplier quotes, 2025–26": "공급사 견적, 2025–26",
        "Import range only": "수입 구간만 확인",
        "No published band": "공개 구간 없음",
        "Ranges from our sensor coverage": "당사 센서 보도 범위",
        "Editorial estimate": "편집 추정",
        "Published from-price": "공개 시작가",
        "Vendor from-price, volume": "제조사 시작가, 물량 기준",
        "RMB 4,000–8,000 vs 8,000–18,000": "4,000–8,000위안 vs 8,000–18,000위안",
    },
}

LEAD = {
    "en": {},
    "de": {"14–28 days": "14–28 Tage"},
    "ko": {"14–28 days": "14–28일"},
}

# Spec cells are short values from the data files; only the ones carrying words need translating.
SPEC_I18N = {
    "de": {
        "~1,140 points": "~1.140 Messpunkte",
        "~1,140 points per hand": "~1.140 Messpunkte pro Hand",
        "~10k units, 2025": "~10.000 Einheiten 2025",
        "~15.6% full market": "~15,6 % des Gesamtmarkts",
        "~5k hands/month": "~5.000 Hände/Monat",
        "~73% humanoid share, 2025": "~73 % Humanoiden-Anteil 2025",
        "0.5% accuracy, $200–800": "0,5 % Genauigkeit, 200–800 USD",
        "A2 hand": "A2-Hand",
        "Actuator module": "Aktormodul",
        "B round, ~$1.4B": "Serie B, ~1,4 Mrd. USD",
        "Both": "Beides",
        "Compact": "Kompakt",
        "Compact available": "Kompakt verfügbar",
        "Drive + motor": "Antrieb + Motor",
        "Full-body capacitive e-skin": "Kapazitive Ganzkörper-E-Haut",
        "G1 hand": "G1-Hand",
        "Gearbox + motor": "Getriebe + Motor",
        "High-DOF": "Hohe DOF",
        "High-end series": "High-End-Serie",
        "Integrated": "Integriert",
        "Integrated drive": "Integrierter Antrieb",
        "Joint and reducer": "Gelenk und Reduzierer",
        "Mass production": "Serienfertigung",
        "Micro module": "Mikromodul",
        "Motor + gearbox": "Motor + Getriebe",
        "Motor + reducer + encoder": "Motor + Reduzierer + Encoder",
        "Motor + reducer + encoder + drive": "Motor + Reduzierer + Encoder + Antrieb",
        "Motor + reducer + screw": "Motor + Reduzierer + Gewindetrieb",
        "Multi-model": "Mehrmodell",
        "No": "Nein",
        "On request": "Auf Anfrage",
        "Premium import": "Premium-Import",
        "Premium reference": "Premium-Referenz",
        "Private": "Privat",
        "Ramp-up": "Hochlauf",
        "Reducer core": "Reduzierer-Kern",
        "Reverse roller screws": "Rollenumkehrtriebe",
        "Roller screws": "Rollengewindetriebe",
        "Sealed joint": "Geschlossenes Gelenk",
        "Servo actuator": "Servoaktor",
        "Servo system": "Servosystem",
        "Six-axis": "Sechsachsig",
        "Tactile": "Taktil",
        "Trial production": "Musterfertigung",
        "unlisted": "nicht börsennotiert",
        "Vision-guided": "Bildgeführt",
        "Yes": "Ja",
        "Φ16–32 mm full series": "Φ16–32 mm, volle Serie",
        "6.5 mm and 9.5 mm": "6,5 mm und 9,5 mm",
    },
    "ko": {
        "~1,140 points": "~1,140 포인트",
        "~1,140 points per hand": "손당 ~1,140 포인트",
        "~10k units, 2025": "2025년 ~1만 대",
        "~15.6% full market": "전체 시장 ~15.6%",
        "~5k hands/month": "월 ~5,000개",
        "~73% humanoid share, 2025": "2025년 휴머노이드 점유율 ~73%",
        "0.5% accuracy, $200–800": "정확도 0.5%, 200~800달러",
        "A2 hand": "A2 핸드",
        "Actuator module": "액추에이터 모듈",
        "B round, ~$1.4B": "B 라운드, ~14억 달러",
        "Both": "둘 다",
        "Compact": "컴팩트",
        "Compact available": "컴팩트 제공",
        "Drive + motor": "드라이브 + 모터",
        "Full-body capacitive e-skin": "전신 정전용량 전자피부",
        "G1 hand": "G1 핸드",
        "Gearbox + motor": "기어박스 + 모터",
        "High-DOF": "고자유도",
        "High-end series": "하이엔드 시리즈",
        "Integrated": "일체형",
        "Integrated drive": "드라이브 일체",
        "Joint and reducer": "관절·감속기",
        "Mass production": "양산",
        "Micro module": "초소형 모듈",
        "Motor + gearbox": "모터 + 기어박스",
        "Motor + reducer + encoder": "모터 + 감속기 + 엔코더",
        "Motor + reducer + encoder + drive": "모터 + 감속기 + 엔코더 + 드라이브",
        "Motor + reducer + screw": "모터 + 감속기 + 스크루",
        "Multi-model": "멀티 모델",
        "No": "아니오",
        "On request": "요청 시",
        "Premium import": "프리미엄 수입",
        "Premium reference": "프리미엄 기준",
        "Private": "비상장",
        "Ramp-up": "램프업",
        "Reducer core": "감속기 코어",
        "Reverse roller screws": "역방향 롤러 스크루",
        "Roller screws": "롤러 스크루",
        "Sealed joint": "밀폐형 관절",
        "Servo actuator": "서보 액추에이터",
        "Servo system": "서보 시스템",
        "Six-axis": "6축",
        "Tactile": "촉각",
        "Trial production": "시험 생산",
        "unlisted": "비상장",
        "Vision-guided": "비전 기반",
        "Yes": "예",
        "Φ16–32 mm full series": "Φ16–32 mm 전 시리즈",
        "6.5 mm and 9.5 mm": "6.5 mm, 9.5 mm",
    },
}

PAGE = Template("""<!DOCTYPE html>
<html lang="$lang">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
  <title>$title_tag</title>
  <meta name="description" content="$description">
  <link rel="canonical" href="$canonical">
$alternates
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="China Robotics Insider">
  <meta property="og:locale" content="$og_locale">
  <meta property="og:title" content="$h1">
  <meta property="og:description" content="$description">
  <meta property="og:url" content="$canonical">
  <meta property="og:image" content="$site/assets/og-default.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="stylesheet" href="${prefix}css/style.css">
  <link rel="stylesheet" href="${prefix}css/trade.css">
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    "name": "$h1",
    "description": "$description",
    "url": "$canonical",
    "inLanguage": "$lang",
    "dateModified": "$updated",
    "isPartOf": {"@type": "WebSite", "name": "China Robotics Insider", "url": "$site/"},
    "mainEntity": {
      "@type": "ItemList",
      "name": "$title_text",
      "numberOfItems": $count,
      "itemListElement": [$list_items]
    }
  }
  </script>
  <script type="application/ld+json">
  {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "$bc_home", "item": "$home_url"},
    {"@type": "ListItem", "position": 2, "name": "$bc_trade", "item": "$trade_url"},
    {"@type": "ListItem", "position": 3, "name": "$title_text", "item": "$canonical"}
  ]}
  </script>
  <link rel="icon" type="image/svg+xml" href="${prefix}assets/favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="${prefix}assets/favicon-32.png">
  <link rel="shortcut icon" href="${prefix}assets/favicon.ico">
  <link rel="apple-touch-icon" sizes="180x180" href="${prefix}assets/apple-touch-icon.png">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-M63KB9ZNFK"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-M63KB9ZNFK');</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5339038392744176" crossorigin="anonymous"></script>
</head>
<body>

<header class="site-header">
  <div class="container nav-wrap">
    <a class="brand" href="${lp}index.html" aria-label="$brand_aria">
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
    <nav class="main-nav" aria-label="$nav_aria">
      <ul>
        <li><a href="${lp}index.html">$nav_home</a></li>
        <li><a href="${lp}atlas.html">$nav_atlas</a></li>
        <li><a href="${lp}articles.html">$nav_insights</a></li>
        <li><a href="${lp}trade.html" aria-current="page">$nav_trade</a></li>
        <li><a href="${lp}about.html">$nav_about</a></li>
        <li class="nav-search">
          <form class="search-form" action="${lp}search.html" method="get" role="search">
            <input type="search" name="q" placeholder="$search_ph" aria-label="$search_label">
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
        <div><b>$count</b><span>$suppliers_listed</span></div>
        <div><b>$china</b><span>$china_based</span></div>
        <div><b>$bench</b><span>$benchmark</span></div>
        <div><b>$updated_short</b><span>$last_updated</span></div>
      </div>
    </div>
  </section>

  <section class="section" style="padding-top:0;">
    <div class="container" id="trade-root">

      <div class="provenance"><div><strong>$how_to_read</strong> $provenance</div></div>

      <div class="trade-filter" id="filter-rows"></div>

      <div class="trade-meta">
        <p id="result-count"></p>
        <div class="trade-sort">
          <label for="sort-select">$sort</label>
          <select id="sort-select">
            <option value="tier">$sort_tier</option>
            <option value="name">$sort_name</option>
          </select>
        </div>
      </div>

      <div class="supplier-grid" id="supplier-grid" aria-live="polite"></div>

      <div id="compare-wrap" hidden>
        <h2 style="margin:44px 0 6px;font-size:22px;color:var(--ink-900);">$compare_h2</h2>
        <p style="color:var(--ink-500);font-size:14px;margin:0;">$compare_lede</p>
        <table class="compare-table" id="compare-body"></table>
      </div>

      <div class="compare-tray" id="compare-tray" role="region" aria-label="$compare">
        <div class="ct-items" id="compare-items"></div>
        <button class="btn btn-primary" type="button" id="compare-go">$compare</button>
      </div>

    </div>
  </section>

  <section class="section" style="padding-top:0;">
    <div class="container">
      <h2 style="font-size:22px;color:var(--ink-900);margin-bottom:6px;">$price_h2</h2>
      <p style="color:var(--ink-500);font-size:14px;margin:0 0 18px;">$price_lede</p>
      <div style="border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;background:var(--bg-soft);">
        <table class="price-index">
          <thead>
            <tr>
              <th>$th_band</th>
              <th>$th_cn</th>
              <th>$th_imp</th>
              <th>$th_lead</th>
              <th>$th_sample</th>
            </tr>
          </thead>
          <tbody>
$price_rows
          </tbody>
        </table>
      </div>
      <p style="color:var(--ink-300);font-size:12.5px;margin-top:10px;line-height:1.6;">$method$price_method</p>
    </div>
  </section>

  <section class="section" style="padding-top:0;">
    <div class="container">
      <div class="cta-band">
        <div>
          <h3>$cta_h3</h3>
          <p>$cta_p</p>
        </div>
        <a class="btn btn-primary" href="${lp}contact.html">$cta_btn</a>
      </div>
    </div>
  </section>

</main>

<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-about">
        <a class="brand" href="${lp}index.html" style="color:#fff;">
          <span>China Robotics <b style="color:#fbbf24;">Insider</b></span>
        </a>
        <p>$foot_about</p>
      </div>
      <div>
        <h4>$foot_explore</h4>
        <a href="${lp}atlas.html">$foot_overview</a>
        <a href="${lp}articles.html">$foot_articles</a>
        <a href="${lp}news.html">$foot_history</a>
      </div>
      <div>
        <h4>$foot_trade</h4>
$footer_trade
      </div>
      <div>
        <h4>$foot_site</h4>
        <a href="${lp}about.html">$nav_about</a>
        <a href="${lp}privacy.html">$privacy</a>
        <a href="${lp}terms.html">$terms</a>
        <a href="${lp}contact.html">$foot_contact</a>
        <a href="${prefix}sitemap.xml">$sitemap</a>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> China Robotics Insider. $rights</span>
      <span>$foot_note</span>
    </div>
  </div>
</footer>

<script type="application/json" id="supplier-data">
$inline_json
</script>
<script src="${prefix}js/trade.js"></script>
<script src="${prefix}js/main.js"></script>
</body>
</html>
""")


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_i18n(code):
    path = os.path.join(HERE, "trade_i18n_%s.py" % code)
    spec = importlib.util.spec_from_file_location("trade_i18n_%s" % code, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def price_rows_html(rows, bands, ui, code):
    samples = SAMPLE.get(code, {})
    leads = LEAD.get(code, {})
    on_req = ui["on_request"]
    out = []

    def tr_lead(v):
        if v in leads:
            return leads[v]
        return on_req if v == "On request" else v

    def tr_sample(v):
        return samples.get(v, v)

    for i, r in enumerate(rows):
        band = bands[i] if bands and i < len(bands) else r.get("band", "")
        cn = r.get("cn") or on_req
        cn = on_req if cn == "On request" else cn
        imp = r.get("imp") or "—"
        imp = on_req if imp == "On request" else imp
        lead = tr_lead(r.get("lead") or "On request")
        sample = tr_sample(r.get("sample") or "—")
        cls = ' class="price-pending"' if (cn == on_req and imp in (on_req, "—")) else ""
        out.append(
            "            <tr><td>%s</td><td%s>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>"
            % (band, cls, cn, imp, lead, sample)
        )
    return "\n".join(out)


def main(argv):
    want = [a for a in argv if a in ("en", "de", "ko")] or ["en", "de", "ko"]

    files = sorted(f for f in os.listdir(DATA) if f.endswith(".json"))
    if not files:
        print("no data files")
        return 1

    docs = {f: load(os.path.join(DATA, f)) for f in files}
    slugs = [docs[f]["slug"] for f in files]
    en_titles = {docs[f]["slug"]: docs[f]["title"] for f in files}

    for code, url_prefix, prefix, lp, html_lang, og_locale in LANGS:
        if code not in want:
            continue

        mod = None
        ui = dict(EN_UI)
        if code != "en":
            mod = load_i18n(code)
            ui.update(mod.UI)
        pages = mod.PAGES if mod else {}

        out_dir = os.path.join(ROOT, url_prefix.replace("/", os.sep), "trade")
        os.makedirs(out_dir, exist_ok=True)

        for name in files:
            d = docs[name]
            slug = d["slug"]
            tr = pages.get(slug, {})

            sups = [dict(s) for s in d["suppliers"]]
            for s in sups:
                p = s.get("profile") or ""
                if p and not os.path.exists(os.path.join(ROOT, "database", p)):
                    s["profile"] = ""

            if tr.get("sup"):
                for s in sups:
                    t = tr["sup"].get(s["id"])
                    if t:
                        s["type"], s["note"] = t[0], t[1]

            spec_words = SPEC_I18N.get(code)
            if spec_words:
                for s in sups:
                    s["specs"] = [spec_words.get(v, v) for v in (s.get("specs") or [])]

            filters = []
            for flt in d["filters"]:
                label = tr.get("filters", {}).get(flt["key"], flt["label"])
                opts = []
                for o in flt["options"]:
                    okey = "%s:%s" % (flt["key"], o["value"])
                    opts.append({"value": o["value"],
                                 "label": tr.get("options", {}).get(okey, o["label"])})
                filters.append({"key": flt["key"], "label": label, "options": opts})

            spec_labels = tr.get("spec_labels", d["spec_labels"])
            title = tr.get("title", d["title"])
            count = len(sups)
            china = sum(1 for s in sups if s.get("country") == "China")
            bench = sum(1 for s in sups if s.get("tier") == "benchmark")

            list_items = ", ".join(
                '{"@type": "ListItem", "position": %d, "name": "%s (%s)"}'
                % (i + 1, s["name"].replace('"', ""), s["name_zh"])
                for i, s in enumerate(sups)
            )

            price_rows = price_rows_html(d.get("price_rows", []), tr.get("bands"), ui, code)

            footer_trade = "\n".join(
                '        <a href="%s.html">%s</a>'
                % (s, pages.get(s, {}).get("title", en_titles[s]))
                for s in slugs
            ) + '\n        <a href="%sdatabase/index.html">%s</a>' % (lp, ui["foot_db"])

            inline = json.dumps(
                {"slug": slug, "filters": filters,
                 "spec_labels": spec_labels, "suppliers": sups},
                ensure_ascii=False, indent=1
            )

            alternates = "\n".join(
                '  <link rel="alternate" hreflang="%s" href="%s/%strade/%s.html">'
                % (c, SITE, p, slug)
                for c, p, _pf, _lp, _hl, _ol in LANGS
            ) + '\n  <link rel="alternate" hreflang="x-default" href="%s/trade/%s.html">' % (SITE, slug)

            canonical = "%s/%strade/%s.html" % (SITE, url_prefix, slug)

            params = dict(ui)  # flat UI keys first, page params override below
            params.update(
                lang=html_lang,
                og_locale=og_locale,
                title_text=title,
                title_tag=("%s in China — Filter by Spec | Trade" % title) if code == "en"
                          else "%s | China Robotics Insider" % title,
                description=tr.get("description", d["description"]),
                canonical=canonical,
                alternates=alternates,
                home_url="%s/%s" % (SITE, url_prefix),
                trade_url="%s/%strade.html" % (SITE, url_prefix),
                site=SITE,
                prefix=prefix,
                lp=lp,
                kicker=tr.get("kicker", d["kicker"]),
                h1=tr.get("h1", d["h1"]),
                lede=tr.get("lede", d["lede"]),
                updated=d["updated"],
                count=count,
                china=china,
                bench=bench,
                provenance=tr.get("provenance", d["provenance"]),
                price_rows=price_rows,
                price_method=ui.get("price_method") or d["price_method"],
                footer_trade=footer_trade,
                list_items=list_items,
                inline_json=inline,
                bc_home=ui["bc_home"],
                bc_trade=ui["bc_trade"],
            )

            html = PAGE.substitute(params)

            out_path = os.path.join(out_dir, "%s.html" % slug)
            with open(out_path, "w", encoding="utf-8", newline="\n") as f:
                f.write(html)

        print("%s: wrote %d pages to %s" % (code, len(files), os.path.relpath(out_dir, ROOT)))

    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
