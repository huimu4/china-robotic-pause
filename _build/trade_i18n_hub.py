#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""trade_i18n_hub.py — 生成 de/trade.html 与 ko/trade.html 的本地语言入口页。
参数表暂为英文（技术规格以英文数据表为准），入口页说明这一点并直连英文品类页。"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from nav_rebuild import build_nav

CATS = [
    ("harmonic-reducers", "Harmonische Reduzierer", "하모닉 감속기", 7),
    ("planetary-roller-screws", "Planetenrollengewindetriebe", "유성 롤러 스크류", 5),
    ("force-torque-sensors", "Kraft- &amp; Tastsensoren", "힘·촉각 센서", 8),
    ("dexterous-hands", "Dexterous Hands", "다지 손", 5),
    ("integrated-joint-modules", "Integrierte Gelenkmodule", "일체형 관절 모듈", 7),
]

T = {
    "de": dict(
        lang="de", prefix="../", kicker="Handel",
        title="Handel — Robotik-Bauteile aus China beschaffen | China Robotics Insider",
        desc="Parametrische Lieferantenverzeichnisse für chinesische Robotikkomponenten: harmonische Reduzierer, Planetenrollengewindetriebe, Kraftsensoren, Dexterous Hands, Gelenkmodule.",
        h1="Bauteile aus China nach Spezifikation beschaffen",
        lede="Fünf Komponentenkategorien, 32 Lieferanteneinträge, eine Vergleichsansicht. Nach Übersetzung, Last und Stückzahl filtern — dann eine Anfrage statt sechs E-Mails.",
        stats=["Kategorien", "Lieferanteneinträge", "Unternehmensprofile", "Stand"],
        note="<strong>Was das ist.</strong> Ein redaktionelles Verzeichnis, kein Marktplatz. Wir veröffentlichen, wer was baut, wie man vergleicht und was vor der Bestellung zu klären ist. Hier werden keine Bestellungen ausgelöst, keine Zahlungen abgewickelt und keine Provision erhoben. Lieferanten können sich keinen besseren Platz kaufen.",
        notice="Die Parametertabellen sind derzeit auf Englisch — die Spezifikationen stammen aus englischsprachigen Datenblättern. Die Kategorien öffnen sich in der englischen Ansicht.",
        cat_label="Kategorie öffnen",
        how_h="Wie wir die Liste ehrlich halten",
        how=[
            ("Nur belegbare Werte", "Jede Zahl stammt aus einem Katalog, einem Geschäftsbericht oder einer Offenlegung. Fehlt eine Angabe, steht dort <em>Auf Anfrage</em> — wir füllen die Lücke nicht mit einer Schätzung."),
            ("Kein bezahltes Ranking", "Die Einstufung folgt Marktposition und Berichterstattung, nicht Gebühren. Der Eintrag ist kostenlos."),
            ("Korrekturen öffentlich", "Widerspricht ein Lieferant einer Zahl, aktualisieren wir die Zeile und vermerken die Änderung."),
        ],
        cta_h="Sie suchen ein Bauteil, das nicht gelistet ist?",
        cta_p="Nennen Sie Bauteil, Spezifikation und Stückzahl. Fehlt die Kategorie, sagen wir das — statt zu raten.",
        cta_btn="Anfrage senden",
        foot_trade="Handel",
    ),
    "ko": dict(
        lang="ko", prefix="../", kicker="트레이드",
        title="트레이드 — 중국 로봇 부품 소싱 | China Robotics Insider",
        desc="중국 로봇 부품 파라메트릭 공급사 디렉터리: 하모닉 감속기, 유성 롤러 스크류, 힘 센서, 다지 손, 관절 모듈.",
        h1="규격으로 중국 로봇 부품 소싱하기",
        lede="부품 5개 카테고리, 공급사 32곳, 하나의 비교 화면. 감속비·부하·수량으로 걸러낸 뒤 메일 여섯 통 대신 문의 한 번으로 끝내세요.",
        stats=["카테고리", "공급사 항목", "기업 프로필", "기준"],
        note="<strong>이것은 무엇인가.</strong> 마켓플레이스가 아니라 편집 디렉터리입니다. 누가 무엇을 만드는지, 어떻게 비교하는지, 주문 전에 무엇을 확인해야 하는지 게재합니다. 주문·결제·수수료는 이 사이트에서 발생하지 않습니다. 공급사가 광고비로 상단을 살 수 없습니다.",
        notice="파라미터 표는 현재 영어로 제공됩니다. 규격은 영문 데이터시트를 기준으로 하기 때문입니다. 카테고리를 열면 영어 화면으로 이동합니다.",
        cat_label="카테고리 열기",
        how_h="목록의 신뢰를 지키는 방법",
        how=[
            ("출처 있는 값만", "모든 수치는 카탈로그, 사업보고서, 공시에서 가져옵니다. 공개되지 않은 항목은 <em>문의</em>로 표시하며 추정치로 채우지 않습니다."),
            ("유료 순위 없음", "등급은 시장 위치와 보도 기준이며 비용과 무관합니다. 등재는 무료입니다."),
            ("정정은 공개", "공급사가 수치를 이의 제기하면 해당 행을 수정하고 변경 사실을 남깁니다."),
        ],
        cta_h="목록에 없는 부품을 찾으시나요?",
        cta_p="부품, 규격, 수량을 알려주세요. 다루지 않는 카테고리라면 추측하지 않고 그렇게 말씀드립니다.",
        cta_btn="문의 보내기",
        foot_trade="트레이드",
    ),
}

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

CSS = """
  .hub-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:28px;}
  .hub-card{display:block;padding:24px;background:var(--bg-card);border:1px solid var(--line);border-radius:var(--radius);text-decoration:none;transition:border-color .16s ease,transform .16s ease;}
  .hub-card:hover{border-color:#3a4150;transform:translateY(-2px);}
  .hub-card h3{margin:0 0 8px;font-size:19px;color:var(--ink-900);}
  .hub-card .hc-meta{margin-top:14px;font-size:12px;color:var(--ink-300);}
  .hub-card .hc-meta b{color:var(--ink-700);font-variant-numeric:tabular-nums;}
  .trade-stats{display:flex;flex-wrap:wrap;margin-top:26px;border:1px solid var(--line);border-radius:10px;overflow:hidden;background:var(--bg-soft);max-width:760px;}
  .trade-stats div{flex:1 1 0;min-width:130px;padding:14px 18px;border-right:1px solid var(--line);}
  .trade-stats div:last-child{border-right:0;}
  .trade-stats b{display:block;font-size:1.4rem;color:#fff;font-variant-numeric:tabular-nums;line-height:1.2;}
  .trade-stats span{display:block;font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-300);margin-top:2px;}
  .provenance{background:rgba(255,138,31,.06);border-left:3px solid var(--amber-500);border-radius:0 8px 8px 0;padding:16px 18px;font-size:13.5px;line-height:1.7;color:var(--ink-700);margin-top:24px;}
  .provenance strong{color:var(--ink-900);}
  .notice{font-size:13px;color:var(--ink-500);margin-top:14px;}
  @media(max-width:820px){.hub-grid{grid-template-columns:1fr;}}
"""


def build(lang):
    t = T[lang]
    P = t["prefix"]
    nav = build_nav("", lang, "Trade")
    url = f"https://www.robotichina.com/{lang}/trade.html"

    cards = "".join(f'''
        <a class="hub-card" href="{P}trade/{slug}.html">
          <h3>{name}</h3>
          <div class="hc-meta"><b>{n}</b> · {t['cat_label']}</div>
        </a>''' for slug, de_name, ko_name, n in CATS
        for name in [de_name if lang == "de" else ko_name])

    how = "".join(f'''<div style="padding:20px;background:var(--bg-card);border:1px solid var(--line);border-radius:var(--radius);">
          <h3 style="font-size:15px;color:var(--ink-900);margin:0 0 8px;">{h}</h3>
          <p style="font-size:13.5px;color:var(--ink-500);line-height:1.65;margin:0;">{b}</p>
        </div>''' for h, b in t["how"])

    page = f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
  <title>{t['title']}</title>
  <meta name="description" content="{t['desc']}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="https://www.robotichina.com/trade.html">
  <link rel="alternate" hreflang="de" href="https://www.robotichina.com/de/trade.html">
  <link rel="alternate" hreflang="ko" href="https://www.robotichina.com/ko/trade.html">
  <link rel="alternate" hreflang="x-default" href="https://www.robotichina.com/trade.html">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="China Robotics Insider">
  <meta property="og:title" content="{t['h1']}">
  <meta property="og:description" content="{t['desc']}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="https://www.robotichina.com/assets/og-default.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="stylesheet" href="{P}css/style.css">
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
      <div class="trade-stats">
        <div><b>5</b><span>{t['stats'][0]}</span></div>
        <div><b>32</b><span>{t['stats'][1]}</span></div>
        <div><b>20+</b><span>{t['stats'][2]}</span></div>
        <div><b>2026-12</b><span>{t['stats'][3]}</span></div>
      </div>
    </div>
  </section>

  <section class="section" style="padding-top:0;">
    <div class="container">
      <div class="provenance">{t['note']}</div>
      <p class="notice">{t['notice']}</p>
      <div class="hub-grid">{cards}
      </div>
    </div>
  </section>

  <section class="section" style="padding-top:0;">
    <div class="container">
      <h2 style="font-size:22px;color:var(--ink-900);margin-bottom:10px;">{t['how_h']}</h2>
      <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:18px;">{how}
      </div>
    </div>
  </section>

  <section class="section" style="padding-top:0;">
    <div class="container">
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
        <p>China Robotics Insider</p>
      </div>
      <div>
        <h4>Atlas</h4>
        <a href="{P}atlas.html">Atlas</a>
        <a href="{P}companies.html">{'Unternehmen' if lang == 'de' else '기업'}</a>
        <a href="{P}people.html">{'Gründer' if lang == 'de' else '창업자'}</a>
        <a href="{P}products.html">{'Produkte' if lang == 'de' else '제품'}</a>
      </div>
      <div>
        <h4>{t['foot_trade']}</h4>
        <a href="{P}trade.html">{'Übersicht' if lang == 'de' else '개요'}</a>
        <a href="{P}trade/harmonic-reducers.html">{CATS[0][1] if lang == 'de' else CATS[0][2]}</a>
        <a href="{P}trade/planetary-roller-screws.html">{CATS[1][1] if lang == 'de' else CATS[1][2]}</a>
        <a href="{P}trade/force-torque-sensors.html">{CATS[2][1] if lang == 'de' else CATS[2][2]}</a>
        <a href="{P}trade/dexterous-hands.html">{CATS[3][1] if lang == 'de' else CATS[3][2]}</a>
      </div>
      <div>
        <h4>{'Seite' if lang == 'de' else '사이트'}</h4>
        <a href="{P}articles.html">{'Analysen' if lang == 'de' else '인사이트'}</a>
        <a href="{P}about.html">{'Über uns' if lang == 'de' else '소개'}</a>
        <a href="{P}history.html">{'Geschichte' if lang == 'de' else '역사'}</a>
        <a href="{P}contact.html">{'Kontakt' if lang == 'de' else '문의'}</a>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> China Robotics Insider.</span>
      <span>{'Unabhängige Redaktion' if lang == 'de' else '독립 편집 보도'}</span>
    </div>
  </div>
</footer>

<script src="{P}js/main.js"></script>
</body>
</html>
'''
    out = ROOT / lang / "trade.html"
    out.write_text(page, encoding="utf-8")
    print(f"[{lang}] {out.relative_to(ROOT)}")


if __name__ == "__main__":
    for lang in ("de", "ko"):
        build(lang)
