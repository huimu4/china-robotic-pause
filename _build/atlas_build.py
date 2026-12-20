#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
atlas_build.py — 从本语言的 companies / people / products 页抽卡片，生成 atlas.html。
用法：python _build/atlas_build.py [en|de|ko ...]
"""
import re, pathlib, datetime, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from nav_rebuild import build_nav

T = {
    "en": dict(
        lang="en", prefix="", path="",
        title="Atlas — China's Robotics Companies, Founders and Machines",
        desc="A searchable atlas of China's robotics industry: {c} companies by sector, {p} founders and researchers, and {pr} machines shipping today.",
        kicker="Atlas", h1="China's Robotics Atlas",
        lede="Every company, founder and machine we have documented — in one view. Filter the map by sector, search a name, then read the profile.",
        stats=["Companies", "Founders &amp; researchers", "Machines", "Weekly"],
        tabs=["Companies", "People", "Products"],
        search="Search", ph="Company name…", sector="Sector", all_sectors="All sectors",
        empty="No company matches that search. Try a shorter name.",
        note='Full profiles live on the <a href="companies.html" style="color:var(--blue-500);">Companies</a> page. Founding dates and listings come from company disclosures.',
        cta_h="Missing a company?",
        cta_p="Tell us who should be on the map. We add entries after verifying the filing, the funding round or the shipping record.",
        cta_btn="Suggest an entry",
        f_atlas="Atlas", f_trade="Trade", f_site="Site",
        f_links=["Companies &amp; Startups", "Founders &amp; Key Figures", "Cutting-edge Products", "Company Database"],
        f_trade_links=["Sourcing overview", "Harmonic Reducers", "Planetary Roller Screws", "Force &amp; Tactile Sensors", "Dexterous Hands", "Joint Modules"],
        f_site_links=["History", "Insights", "About", "Privacy Policy", "Contact"],
        f_about="An independent guide to China's robotics industry — founders, companies, history and products.",
        f_copy="Independent editorial coverage · Not affiliated with any company listed.",
        date_mod_label="Weekly",
    ),
    "de": dict(
        lang="de", prefix="../", path="de/",
        title="Atlas — Chinas Robotik-Unternehmen, Gründer und Maschinen",
        desc="Ein durchsuchbarer Atlas der chinesischen Robotik: {c} Unternehmen nach Sektor, {p} Gründer und Forscher, {pr} Maschinen im Einsatz.",
        kicker="Atlas", h1="Chinas Robotik-Atlas",
        lede="Alle Unternehmen, Gründer und Maschinen, die wir dokumentiert haben — in einer Ansicht. Nach Sektor filtern, Namen suchen, Profil lesen.",
        stats=["Unternehmen", "Gründer &amp; Forscher", "Maschinen", "Wöchentlich"],
        tabs=["Unternehmen", "Menschen", "Produkte"],
        search="Suche", ph="Unternehmensname…", sector="Sektor", all_sectors="Alle Sektoren",
        empty="Kein Unternehmen passt zu dieser Suche. Versuchen Sie einen kürzeren Namen.",
        note='Die vollständigen Profile stehen auf der Seite <a href="companies.html" style="color:var(--blue-500);">Unternehmen</a>. Gründungsdaten und Börsennotierungen stammen aus Unternehmensangaben.',
        cta_h="Fehlt ein Unternehmen?",
        cta_p="Sagen Sie uns, wer auf die Karte gehört. Wir nehmen Einträge auf, nachdem wir Handelsregister, Finanzierungsrunde oder Auslieferungen geprüft haben.",
        cta_btn="Eintrag vorschlagen",
        f_atlas="Atlas", f_trade="Handel", f_site="Seite",
        f_links=["Unternehmen &amp; Start-ups", "Gründer &amp; Schlüsselfiguren", "Produkte", "Unternehmensdatenbank"],
        f_trade_links=["Beschaffung", "Harmonische Reduzierer", "Planetenrollengewindetriebe", "Kraft- &amp; Tastsensoren", "Dexterous Hands", "Gelenkmodule"],
        f_site_links=["Geschichte", "Analysen", "Über uns", "Datenschutz", "Kontakt"],
        f_about="Ein unabhängiger Guide zur chinesischen Robotik-Industrie — Gründer, Unternehmen, Geschichte und Produkte.",
        f_copy="Unabhängige Redaktion · Nicht mit den gelisteten Unternehmen verbunden.",
        date_mod_label="Wöchentlich",
    ),
    "ko": dict(
        lang="ko", prefix="../", path="ko/",
        title="아틀라스 — 중국 로봇 기업, 창업자, 제품",
        desc="중국 로봇 산업을 검색할 수 있는 아틀라스: 섹터별 기업 {c}곳, 창업자·연구자 {p}명, 출하 중인 제품 {pr}종.",
        kicker="아틀라스", h1="중국 로봇 아틀라스",
        lede="우리가 기록한 모든 기업, 창업자, 제품을 한 화면에. 섹터로 걸러내고 이름으로 검색한 뒤 프로필을 읽으세요.",
        stats=["기업", "창업자·연구자", "제품", "매주 갱신"],
        tabs=["기업", "인물", "제품"],
        search="검색", ph="기업명…", sector="섹터", all_sectors="전체 섹터",
        empty="검색과 일치하는 기업이 없습니다. 더 짧은 이름으로 시도해 보세요.",
        note='전체 프로필은 <a href="companies.html" style="color:var(--blue-500);">기업</a> 페이지에 있습니다. 설립 연도와 상장 정보는 기업 공시에서 가져왔습니다.',
        cta_h="빠진 기업이 있나요?",
        cta_p="지도에 올려야 할 기업을 알려주세요. 등록, 투자 라운드, 출하 기록을 확인한 뒤 추가합니다.",
        cta_btn="항목 제안",
        f_atlas="아틀라스", f_trade="트레이드", f_site="사이트",
        f_links=["기업 &amp; 스타트업", "창업자 &amp; 핵심 인물", "제품", "기업 데이터베이스"],
        f_trade_links=["소싱 개요", "하모닉 감속기", "유성 롤러 스크루", "힘·촉각 센서", "다지 손", "관절 모듈"],
        f_site_links=["역사", "인사이트", "소개", "개인정보처리방침", "문의"],
        f_about="중국 로봇 산업에 대한 독립 가이드 — 창업자, 기업, 역사, 제품.",
        f_copy="독립 편집 보도 · 등재된 기업과 무관합니다.",
        date_mod_label="매주",
    ),
}

STORAGE = {
    "en": dict(prefix="", path="", db="database/index.html", trade="trade", name="atlas.html"),
    "de": dict(prefix="../", path="de/", db="database/index.html", trade="trade", name="de/atlas.html"),
    "ko": dict(prefix="../", path="ko/", db="database/index.html", trade="trade", name="ko/atlas.html"),
}

SECTOR_LABEL = {
    "en": {"humanoid": "Humanoid &amp; Embodied AI", "industrial": "Industrial Robots",
           "service": "Service &amp; Cleaning Robots", "aerial": "Aerial &amp; Special Robots",
           "components": "Components &amp; Ecosystem"},
    "de": {"humanoid": "Humanoide &amp; Embodied AI", "industrial": "Industrieroboter",
           "service": "Service- &amp; Reinigungsroboter", "aerial": "Flug- &amp; Spezialroboter",
           "components": "Komponenten &amp; Ökosystem"},
    "ko": {"humanoid": "휴머노이드·임바디드 AI", "industrial": "산업용 로봇",
           "service": "서비스·청소 로봇", "aerial": "항공·특수 로봇",
           "components": "부품·생태계"},
}


def strip_tags(s):
    return re.sub(r'<[^>]+>', '', s).strip()


def read(base, name):
    p = base / name
    return p.read_text(encoding="utf-8", errors="ignore") if p.exists() else ""


def div_blocks(html, marker):
    stack, out = [], []
    for m in re.finditer(r'<(/?)div\b([^>]*)>', html):
        if m.group(1) == '':
            stack.append((m.end(), m.group(2)))
        else:
            if stack:
                start, attrs = stack.pop()
                if marker in attrs:
                    out.append((start, html[start:m.start()]))
    out.sort(key=lambda x: x[0])
    return out


def collect(base, filename, markers):
    """多容器兼容：不同语言版本的列表页可能用 profile-grid 或 card-grid。"""
    if isinstance(markers, str):
        markers = [markers]
    for mk in markers:
        groups = _collect_one(base, filename, mk)
        if groups:
            return groups
    return []


def _collect_one(base, filename, grid_marker):
    html = read(base, filename)
    h2s = [(m.start(), strip_tags(m.group(1))) for m in re.finditer(r'<h2[^>]*>(.*?)</h2>', html, re.S)]
    groups = []
    for start, body in div_blocks(html, grid_marker):
        arts = re.findall(r'<article class="(?:profile-card|card)">.*?</article>', body, re.S)
        if not arts:
            continue
        name = ""
        for pos, txt in h2s:
            if pos < start:
                name = txt
            else:
                break
        pre = html[:start]
        sect = pre.rfind('<section')
        sid = ""
        if sect != -1:
            tag = html[sect:html.find('>', sect) + 1]
            idm = re.search(r'id="([^"]+)"', tag)
            if idm:
                sid = idm.group(1)
        groups.append((name, sid, arts))
    return groups


CSS = """
  .atlas-shell{max-width:1240px;margin:0 auto;padding:0 20px;}
  .atlas-tabs{display:flex;gap:8px;margin:0 0 28px;border-bottom:1px solid var(--line);overflow-x:auto;}
  .atlas-tab{appearance:none;background:none;border:0;border-bottom:2px solid transparent;color:var(--ink-500);font:inherit;font-weight:600;font-size:15px;padding:14px 16px;cursor:pointer;transition:color .15s ease,border-color .15s ease;margin-bottom:-1px;white-space:nowrap;}
  .atlas-tab:hover{color:var(--ink-900);}
  .atlas-tab[aria-selected="true"]{color:#fff;border-bottom-color:var(--amber-400);}
  .atlas-tab .cnt{font-size:12px;color:var(--ink-300);margin-left:6px;font-variant-numeric:tabular-nums;}
  .atlas-panel[hidden]{display:none;}
  .atlas-layout{display:grid;grid-template-columns:210px minmax(0,1fr);gap:36px;align-items:start;}
  .atlas-side{position:sticky;top:88px;}
  .atlas-side .as-label{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-300);margin:0 0 10px;font-weight:700;}
  .atlas-filters{list-style:none;padding:0;margin:0 0 22px;}
  .atlas-filters li{margin-bottom:2px;}
  .atlas-filters button{display:block;width:100%;text-align:left;background:none;border:0;color:var(--ink-500);font:inherit;font-size:13.5px;padding:7px 10px;border-radius:6px;cursor:pointer;}
  .atlas-filters button:hover{background:var(--bg-soft);color:var(--ink-900);}
  .atlas-filters button[aria-pressed="true"]{background:#20242e;color:#fff;font-weight:600;}
  .atlas-filters button .n{float:right;color:var(--ink-300);font-size:12px;font-variant-numeric:tabular-nums;}
  .atlas-search{width:100%;background:#12141b;border:1px solid var(--line);border-radius:8px;color:var(--ink-900);font:inherit;font-size:13.5px;padding:9px 12px;}
  .atlas-search:focus{outline:none;border-color:#3a4150;}
  .atlas-empty{padding:48px 0;color:var(--ink-300);font-size:14px;}
  .atlas-group{margin-bottom:40px;}
  .atlas-sub{font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--amber-400);margin:0 0 16px;font-weight:700;}
  .atlas-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;}
  .atlas-grid .profile-card{margin:0;padding:18px;}
  .atlas-grid .profile-card img.product-photo{width:100%;height:150px;object-fit:cover;border-radius:8px;margin-bottom:14px;border:1px solid var(--line-soft);background:var(--bg-soft);}
  .atlas-grid .profile-card .profile-top{gap:12px;margin-bottom:12px;}
  .atlas-grid .profile-card .avatar{width:44px;height:44px;font-size:1rem;}
  .atlas-grid .profile-card .p-photo{width:48px;height:48px;}
  .atlas-grid .profile-card .pname{font-size:1rem;line-height:1.3;}
  .atlas-grid .profile-card .pname .cn{display:block;font-size:0.82rem;color:var(--ink-300);font-weight:600;margin-top:2px;}
  .atlas-grid .profile-card .prole{font-size:0.8rem;}
  .atlas-grid .profile-card p.bio{font-size:0.875rem;line-height:1.6;margin-bottom:12px;display:-webkit-box;-webkit-line-clamp:5;-webkit-box-orient:vertical;overflow:hidden;}
  .atlas-grid .profile-card .fact{font-size:0.8rem;padding-top:10px;}
  .atlas-grid .card{margin:0;padding:18px;}
  .atlas-grid .card .product-photo{height:150px;}
  .atlas-grid .card:not(:has(img.product-photo))::before{content:"";display:block;height:150px;border-radius:8px;background:var(--bg-soft);border:1px solid var(--line-soft);margin-bottom:16px;}
  .atlas-grid .card h3{font-size:1rem;}
  .atlas-grid .card p{font-size:0.875rem;line-height:1.6;display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden;}
  .atlas-stats{display:flex;flex-wrap:wrap;gap:0;margin-top:26px;border:1px solid var(--line);border-radius:10px;overflow:hidden;max-width:760px;background:var(--bg-soft);}
  .atlas-stats div{flex:1 1 0;min-width:130px;padding:14px 18px;border-right:1px solid var(--line);}
  .atlas-stats div:last-child{border-right:0;}
  .atlas-stats b{display:block;font-size:1.4rem;color:#fff;font-variant-numeric:tabular-nums;line-height:1.2;}
  .atlas-stats span{display:block;font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-300);margin-top:2px;}
  @media(max-width:1100px){.atlas-grid{grid-template-columns:repeat(2,minmax(0,1fr));}}
  @media(max-width:860px){
    .atlas-layout{grid-template-columns:1fr;gap:20px;}
    .atlas-side{position:static;}
    .atlas-filters{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:16px;}
    .atlas-filters li{margin:0;}
    .atlas-filters button{border:1px solid var(--line);border-radius:999px;padding:6px 12px;font-size:12.5px;}
    .atlas-filters button .n{display:none;}
  }
  @media(max-width:620px){.atlas-grid{grid-template-columns:1fr;}}
"""

HEADER = """<header class="site-header">
  <div class="container nav-wrap">
    <a class="brand" href="{P}index.html" aria-label="China Robotics Insider">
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
    <button class="nav-toggle" aria-label="Menu" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
    {NAV}
  </div>
</header>"""


def build(lang):
    base = ROOT if lang == "en" else ROOT / lang
    t = T[lang]
    P = t["prefix"]

    comp_groups = collect(base, "companies.html", ["profile-grid", "card-grid"])
    people_groups = collect(base, "people.html", ["profile-grid", "card-grid"])
    prod_groups = collect(base, "products.html", ["card-grid", "profile-grid"])

    tc = sum(len(g[2]) for g in comp_groups)
    tp = sum(len(g[2]) for g in people_groups)
    tr = sum(len(g[2]) for g in prod_groups)

    # 公司分组
    secs, filter_items = [], []
    any_companies = bool(comp_groups) and tc > 0
    for name, sid, arts in comp_groups:
        label = SECTOR_LABEL[lang].get(sid, name or sid)
        cards = []
        for a in arts:
            pn = re.search(r'<div class="pname">(.*?)</div>', a, re.S)
            nm = re.sub(r'\s+', ' ', strip_tags(pn.group(1))).strip() if pn else ""
            a2 = a.replace('<article class="profile-card">',
                           f'<article class="profile-card" data-sector="{sid}" data-name="{nm}">', 1)
            cards.append(a2)
        secs.append(f'''
      <div class="atlas-group" data-group="{sid}">
        <h3 class="atlas-sub">{label}</h3>
        <div class="atlas-grid">{"".join(cards)}</div>
      </div>''')
        filter_items.append(
            f'<li><button data-sector="{sid}" aria-pressed="false">{label}<span class="n">{len(arts)}</span></button></li>')

    people_blocks = "".join(f'''
      <div class="atlas-group">
        <h3 class="atlas-sub">{name}</h3>
        <div class="atlas-grid">{"".join(arts)}</div>
      </div>''' for name, sid, arts in people_groups)

    prod_blocks = "".join(f'''
      <div class="atlas-group">
        <h3 class="atlas-sub">{name}</h3>
        <div class="atlas-grid">{"".join(arts)}</div>
      </div>''' for name, sid, arts in prod_groups)

    today = datetime.date.today().isoformat()
    url = f"https://www.robotichina.com/{t['path']}atlas.html"
    nav = build_nav("", lang, "Atlas")

    page = f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
  <title>{t['title']}</title>
  <meta name="description" content="{t['desc'].format(c=tc, p=tp, pr=tr)}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="https://www.robotichina.com/atlas.html">
  <link rel="alternate" hreflang="de" href="https://www.robotichina.com/de/atlas.html">
  <link rel="alternate" hreflang="ko" href="https://www.robotichina.com/ko/atlas.html">
  <link rel="alternate" hreflang="x-default" href="https://www.robotichina.com/atlas.html">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="China Robotics Insider">
  <meta property="og:title" content="{t['h1']}">
  <meta property="og:description" content="{t['desc'].format(c=tc, p=tp, pr=tr)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="https://www.robotichina.com/assets/og-default.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="stylesheet" href="{P}css/style.css">
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    "name": "{t['h1']}",
    "url": "{url}",
    "inLanguage": "{t['lang']}",
    "dateModified": "{today}",
    "isPartOf": {{"@type": "WebSite", "name": "China Robotics Insider", "url": "https://www.robotichina.com/"}}
  }}
  </script>
  <script type="application/ld+json">
  {{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {{"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.robotichina.com/{t['path']}index.html"}},
    {{"@type": "ListItem", "position": 2, "name": "Atlas", "item": "{url}"}}
  ]}}
  </script>
  <link rel="icon" type="image/svg+xml" href="{P}assets/favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="{P}assets/favicon-32.png">
  <link rel="shortcut icon" href="{P}assets/favicon.ico">
  <link rel="apple-touch-icon" sizes="180x180" href="{P}assets/apple-touch-icon.png">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-M63KB9ZNFK"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-M63KB9ZNFK');</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5339038392744176" crossorigin="anonymous"></script>
<style>{CSS}</style>
</head>
<body>

{HEADER.format(P=P, NAV=nav)}

<main>

  <section class="page-hero">
    <div class="container ph-inner">
      <span class="kicker">{t['kicker']}</span>
      <h1>{t['h1']}</h1>
      <p>{t['lede']}</p>
      <div class="atlas-stats">
        <div><b>{tc}</b><span>{t['stats'][0]}</span></div>
        <div><b>{tp}</b><span>{t['stats'][1]}</span></div>
        <div><b>{tr}</b><span>{t['stats'][2]}</span></div>
        <div><b>{t['date_mod_label']}</b><span>{t['stats'][3]}</span></div>
      </div>
    </div>
  </section>

  <section class="section" style="padding-top:36px;">
    <div class="atlas-shell">

      <div class="atlas-tabs" role="tablist" aria-label="Atlas">
        <button class="atlas-tab" role="tab" id="tab-companies" aria-controls="panel-companies" aria-selected="true" data-tab="companies">{t['tabs'][0]}<span class="cnt">{tc}</span></button>
        <button class="atlas-tab" role="tab" id="tab-people" aria-controls="panel-people" aria-selected="false" data-tab="people">{t['tabs'][1]}<span class="cnt">{tp}</span></button>
        <button class="atlas-tab" role="tab" id="tab-products" aria-controls="panel-products" aria-selected="false" data-tab="products">{t['tabs'][2]}<span class="cnt">{tr}</span></button>
      </div>

      <div class="atlas-panel" id="panel-companies" role="tabpanel" aria-labelledby="tab-companies">
        <div class="atlas-layout">
          <aside class="atlas-side">
            <p class="as-label">{t['search']}</p>
            <input class="atlas-search" id="atlas-q" type="search" placeholder="{t['ph']}" aria-label="{t['search']}">
            <p class="as-label" style="margin-top:22px;">{t['sector']}</p>
            <ul class="atlas-filters" id="atlas-filters">
              <li><button data-sector="all" aria-pressed="true">{t['all_sectors']}<span class="n">{tc}</span></button></li>
              {"".join(filter_items)}
            </ul>
            <p style="font-size:12px;color:var(--ink-300);line-height:1.6;margin:0;">{t['note']}</p>
          </aside>
          <div>
            <div id="atlas-companies">{"".join(secs)}
            </div>
            <div class="atlas-empty" id="atlas-empty" hidden>{t['empty']}</div>
          </div>
        </div>
      </div>

      <div class="atlas-panel" id="panel-people" role="tabpanel" aria-labelledby="tab-people" hidden>
        {people_blocks}
      </div>

      <div class="atlas-panel" id="panel-products" role="tabpanel" aria-labelledby="tab-products" hidden>
        {prod_blocks}
      </div>

    </div>
  </section>

  <section class="section" style="padding-top:0;">
    <div class="atlas-shell">
      <div class="cta-band">
        <div>
          <h3>{t['cta_h']}</h3>
          <p>{t['cta_p']}</p>
        </div>
        <a class="btn btn-primary" href="{P}contact.html">{t['cta_btn']}</a>
      </div>
    </div>
  </section>

</main>

<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-about">
        <a class="brand" href="{P}index.html" style="color:#fff;">
          <span>China Robotics <b style="color:#fbbf24;">Insider</b></span>
        </a>
        <p>{t['f_about']}</p>
      </div>
      <div>
        <h4>{t['f_atlas']}</h4>
        <a href="{P}companies.html">{t['f_links'][0]}</a>
        <a href="{P}people.html">{t['f_links'][1]}</a>
        <a href="{P}products.html">{t['f_links'][2]}</a>
        <a href="{P}database/index.html">{t['f_links'][3]}</a>
      </div>
      <div>
        <h4>{t['f_trade']}</h4>
        <a href="{P}trade.html">{t['f_trade_links'][0]}</a>
        <a href="{P}trade/harmonic-reducers.html">{t['f_trade_links'][1]}</a>
        <a href="{P}trade/planetary-roller-screws.html">{t['f_trade_links'][2]}</a>
        <a href="{P}trade/force-torque-sensors.html">{t['f_trade_links'][3]}</a>
        <a href="{P}trade/dexterous-hands.html">{t['f_trade_links'][4]}</a>
        <a href="{P}trade/integrated-joint-modules.html">{t['f_trade_links'][5]}</a>
      </div>
      <div>
        <h4>{t['f_site']}</h4>
        <a href="{P}history.html">{t['f_site_links'][0]}</a>
        <a href="{P}articles.html">{t['f_site_links'][1]}</a>
        <a href="{P}about.html">{t['f_site_links'][2]}</a>
        <a href="{P}privacy.html">{t['f_site_links'][3]}</a>
        <a href="{P}contact.html">{t['f_site_links'][4]}</a>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> China Robotics Insider.</span>
      <span>{t['f_copy']}</span>
    </div>
  </div>
</footer>

<script>
(function () {{
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.atlas-tab'));
  var panels = {{companies: document.getElementById('panel-companies'), people: document.getElementById('panel-people'), products: document.getElementById('panel-products')}};

  function show(name, push) {{
    if (!panels[name]) name = 'companies';
    tabs.forEach(function (t) {{ t.setAttribute('aria-selected', t.dataset.tab === name ? 'true' : 'false'); }});
    Object.keys(panels).forEach(function (k) {{ panels[k].hidden = (k !== name); }});
    if (push) {{
      var u = new URL(location.href);
      if (name === 'companies') u.searchParams.delete('tab'); else u.searchParams.set('tab', name);
      history.replaceState(null, '', u.toString());
    }}
  }}
  tabs.forEach(function (t) {{ t.addEventListener('click', function () {{ show(t.dataset.tab, true); }}); }});
  show(new URL(location.href).searchParams.get('tab') || 'companies', false);

  var btns = Array.prototype.slice.call(document.querySelectorAll('#atlas-filters button'));
  var groups = Array.prototype.slice.call(document.querySelectorAll('#atlas-companies .atlas-group'));
  var q = document.getElementById('atlas-q');
  var empty = document.getElementById('atlas-empty');
  var sector = 'all';

  function apply() {{
    var term = (q.value || '').trim().toLowerCase();
    var visible = 0;
    groups.forEach(function (g) {{
      var groupOn = (sector === 'all' || sector === g.dataset.group);
      var cards = Array.prototype.slice.call(g.querySelectorAll('.profile-card'));
      var groupVisible = 0;
      cards.forEach(function (c) {{
        var nm = (c.dataset.name || '').toLowerCase();
        var hit = groupOn && (!term || nm.indexOf(term) !== -1);
        c.style.display = hit ? '' : 'none';
        if (hit) groupVisible++;
      }});
      g.style.display = groupVisible ? '' : 'none';
      visible += groupVisible;
    }});
    empty.hidden = visible > 0;
  }}

  btns.forEach(function (b) {{
    b.addEventListener('click', function () {{
      sector = b.dataset.sector;
      btns.forEach(function (x) {{ x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }});
      apply();
    }});
  }});
  q.addEventListener('input', apply);
}})();
</script>
<script src="{P}js/main.js"></script>
</body>
</html>
'''

    out = ROOT / ("atlas.html" if lang == "en" else f"{lang}/atlas.html")
    out.write_text(page, encoding="utf-8")
    print(f"[{lang}] {out.relative_to(ROOT)} — {tc} companies / {tp} people / {tr} products")


def main():
    for lang in (sys.argv[1:] or ["en"]):
        build(lang)


if __name__ == "__main__":
    main()
