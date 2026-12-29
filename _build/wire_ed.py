# -*- coding: utf-8 -*-
"""Wire china-embodied-data-cost-curve into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-embodied-data-cost-curve"
IMG = "assets/products/china-embodied-data-cost-curve.webp"
DATE = "2026-12-29"
RSS = "Tue, 29 Dec 2026 19:00:00 +0000"

EN_TITLE = "China's data factories raised billions to scale. The data sold most easily is one-off raw material"
DE_TITLE = "Chinas Datenfabriken sammelten Milliarden für die Skalierung. Die am leichtesten verkauften Daten sind Einmal-Rohmaterial"
KO_TITLE = "중국 데이터 공장은 규모에 수십억을 모았다. 가장 팔리기 쉬운 데이터는 일회성 원료다"

EN_DECK = ("China's embodied-data capacity raised RMB 46.07bn in 2026, but the easy-to-sell product is one-off "
           "raw material; the scarce reusable layer is closed-loop return data tied to real deployment.")
EN_EXCERPT = ("Lightwheel crossed RMB 15bn ($2.11bn) in June 2026, 1.5m hours of human video and RMB 550m Q1 "
              "orders. The listing-to-collector price gap runs a hundredfold; high-quality real robots are under 1%; "
              "simulation costs a hundredth of real data but misses a 77-point sim-to-real gap.")
EN_ALT = "A cost ladder of robot data sources &mdash; teleoperation room, body-worn capture, simulation grid and web video clips &mdash; split under neutral studio light"
EN_NEWS = ("The embodied-data layer is being capitalized ahead of its unit economics. Lightwheel Intelligence, a "
           "Chinese collection specialist, crossed a post-money valuation above RMB 15bn ($2.11bn) in June 2026, "
           "with more than 1.5m hours of human-behavior video, 25,000 environment nodes, over 100,000 task types and "
           "RMB 550m ($77.5m) in Q1 2026 orders; six rounds over twelve months totaled about RMB 3.1bn ($437m), "
           "roughly 70% of sector capital per Embodied Global. From January to October 2026, 78 Chinese data "
           "entities closed 143 rounds totaling RMB 46.07bn ($6.49bn), up 271.8% year on year; independent "
           "providers rose from nine to 35 and their funding share from 2.6% to 14.6%. The cost ladder splits four "
           "paths. Real-robot teleoperation lists at RMB 500&ndash;1,000 an hour ($70&ndash;141), about RMB 275 "
           "per effective hour at scale; body-worn capture runs RMB 100&ndash;200/hour; simulation costs about a "
           "hundredth of real data with near-zero marginal cost; internet extraction adds 3&ndash;5× integration "
           "cost. The teleoperation price chain cuts to RMB 120&ndash;150 on buyback, RMB 70&ndash;90 to the "
           "collection company and RMB 40&ndash;70 to the collector, a RMB 250 daily wage. High-quality real "
           "robots are under 1% of domestic output per one industry source; the supply gap is close to 99% on a "
           "conservative reading, with global usable real data in the hundreds of thousands to a million hours "
           "against a head demand in the hundreds of millions. Simulation and human video do the expansion: "
           "Generalist GEN-1 pretrained on 500,000 hours and adapted with one hour of robot data at 99% average "
           "success; Dyna-2 pretrained on over one million first-person hours, lifting zero-shot success from 46% "
           "to 87%; Figure Index holds over 16m clips and $15m paid. The sim-to-real gap remains 77 points: 89.4% "
           "simulation success against 12% real-home generalization in the Stanford HAI AI Index 2026 benchmark. "
           "As of end June 2026 more than 70 training fields are active and 46 more are planned across 18 "
           "provinces; under an idealized 100,000-hour/year model payback takes three years or more. The most "
           "expensive source &mdash; closed-loop return from robots in the field &mdash; is also the layer "
           "hardest to resell and the one most likely to retain value. Figures are converted at RMB 7.1 to the "
           "dollar; listing and resale prices sit at different chain links.")

DE_DECK = ("Chinas Embodied-Daten-Kapazität sammelte 2026 46,07 Mrd. Yuan, doch das leicht verkäufliche Produkt ist "
           "Einmal-Rohmaterial; die knappe wiederverwendbare Schicht ist Closed-Loop-Rückflussdaten an reale Deployment.")
DE_EXCERPT = ("Lightwheel überschritt Juni 2026 15 Mrd. Yuan (2,11 Mrd. Dollar), 1,5 Mio. Stunden Menschenvideo, "
              "550 Mio. Yuan Q1-Aufträge. Die Preisschere reicht hundertfach, hochwertige Echtroboter unter 1 %, "
              "Simulation kostet ein Hundertstel, verfehlt aber eine 77-Punkte-Sim-to-Real-Lücke.")
DE_ALT = "Eine Kostenleiter von Datenquellen: Teleoperationsraum, Körpererfassung, Simulationsgitter und Webvideoclips, neutrales Studio"
DE_NEWS = ("Die Embodied-Daten-Schicht wird vor ihrer Einheitsökonomie kapitalisiert. Lightwheel Intelligence, ein "
           "chinesischer Erfassungsspezialist, überschritt im Juni 2026 eine Post-Money-Bewertung von über 15 Mrd. "
           "Yuan (2,11 Mrd. Dollar), mit mehr als 1,5 Mio. Stunden Menschenverhaltensvideo, 25.000 Umgebungsnodes, "
           "über 100.000 Aufgabentypen und 550 Mio. Yuan (77,5 Mio. Dollar) Q1-2026-Aufträgen; sechs Runden in "
           "zwölf Monaten summierten sich auf etwa 3,1 Mrd. Yuan (437 Mio. Dollar), rund 70 % des Sektorkapitals "
           "laut Embodied Global. Von Januar bis Oktober 2026 schlossen 78 chinesische Datenunternehmen 143 Runden "
           "über 46,07 Mrd. Yuan (6,49 Mrd. Dollar), plus 271,8 % gegenüber dem Vorjahr; unabhängige Anbieter "
           "stiegen von neun auf 35, ihr Finanzierungsanteil von 2,6 % auf 14,6 %. Die Kostenleiter teilt vier "
           "Pfade. Echtroboter-Teleoperation listet mit 500&ndash;1.000 Yuan die Stunde (70&ndash;141 Dollar), "
           "etwa 275 Yuan je wirksamer Stunde im Skalenbetrieb; Körpererfassung läuft 100&ndash;200 Yuan/Stunde; "
           "Simulation kostet etwa ein Hundertstel der Echtroboter-Daten mit near-zero Grenzkosten; Internetextraktion "
           "addiert 3&ndash;5× Integrationskosten. Die Teleoperations-Preiskette senkt sich auf 120&ndash;150 "
           "Yuan Rückkauf, 70&ndash;90 Yuan an das Erfassungsunternehmen und 40&ndash;70 Yuan an den Sammler, ein "
           "Tageslohn von 250 Yuan. Hochwertige Echtroboter liegen nach einer Branchenquelle unter 1 % des Inlands-"
           "Outputs; die Angebotslücke ist auf konservativer Lesart nahe 99 %, mit weltweit verwertbaren Echt-Daten "
           "von Hunderttausenden bis einer Million Stunden gegen eine Kopfnachfrage in Hundert Millionen. "
           "Simulation und Menschenvideo leisten die Expansion: Generalist GEN-1 vortrainierte auf 500.000 Stunden "
           "und adaptierte mit einer Stunde Roboterdaten bei 99 % Durchschnittserfolg; Dyna-2 vortrainierte auf über "
           "einer Million Egostunden, den Zero-Shot-Erfolg von 46 % auf 87 % hebend; Figures Index hält über 16 Mio. "
           "Clips und 15 Mio. Dollar ausgezahlt. Die Sim-to-Real-Lücke bleibt 77 Punkte: 89,4 % Simulationserfolg "
           "gegen 12 % Realhaushalt-Generalization im Stanford-HAI-AI-Index-2026-Benchmark. Ende Juni 2026 sind "
           "über 70 Trainingsplätze aktiv und 46 weitere in Planung in 18 Provinzen; unter einem idealisierten "
           "Modell mit 100.000 Stunden/Jahr dauert die Amortisation drei Jahre oder mehr. Die teuerste Quelle "
           "&mdash; Closed-Loop-Rückfluss von Robotern im Feld &mdash; ist auch die am schwersten weiterzuverkaufende "
           "Schicht und die, die am wahrscheinlichsten Wert behält. Umrechnung 7,1 Yuan je Dollar; Listungs- und "
           "Weiterverkaufspreise sitzen an verschiedenen Kettengliedern.")

KO_DECK = ("2026년 중국 embodied 데이터 용량은 460.69억 위안을 조달했지만 팔리기 쉬운 상품은 일회성 원료이고, 희소한 재사용 층은 실제 배포에 묶인 폐루프 회수 데이터다.")
KO_EXCERPT = ("라이트휠은 2026년 6월 150억 위안(21.1억 달러)을 돌파, 인간 영상 150만 시간, Q1 주문 5.5억 위안. 호가-수집자 차는 100배, 고품질 실제 1% 미만, 시뮬은 1/100 비용이나 77포인트 심투리얼 격차를 못 넘는다.")
KO_ALT = "텔레오퍼레이션 실, 착용형 수집, 시뮬레이션 그리드, 웹 영상 클립으로 이뤄진 로봇 데이터 비용 계단, 중립 스튜디오"
KO_NEWS = ("embodied 데이터 층은 단위 경제보다 먼저 자본화되고 있다. 중국 수집 전문사 라이트휠 인텔리전스는 2026년 6월 포스트머니 150억 위안(21.1억 달러)을 돌파했다. 인간 동작 영상 150만+ 시간, 환경 노드 2.5만 개, 작업 10만+ 종, Q1 주문 5.5억 위안(7,750만 달러)이고, 12개월 6라운드 약 31억 위안(4.37억 달러)으로 Embodied Global 집계 시 분야 자금 약 70%를 차지한다. 2026년 1~10월 중국 데이터기업 78곳이 143건 라운드를 마쳐 460.69억 위안(64.9억 달러, +271.8%)을 모았고, 독립 제공사는 9곳에서 35곳으로, 조달 비중은 2.6%에서 14.6%로 올랐다. 비용 계단은 네 경로로 나뉜다. 실제 로봇 텔레오는 시간당 500~1,000위안(70~141달러) 호가, 규모화 시 유효 시간당 약 275위안; 착용형은 시간당 100~200위안; 시뮬은 실제의 약 1/100 비용에 한계 비용 거의 0; 인터넷 추출은 적응 비용 3~5배를 더한다. 텔레오 가격 사슬은 되사 120~150위안, 수집사 70~90위안, 수집자 40~70위안으로, 일급 약 250위안까지 잘린다. 한 업계 소식통 기준 고품질 실제 로봇은 국산 결과물 1% 미만이고, 공급 격차는 보수적 해석 시 거의 99%다. 전 세계 유용 실제 데이터는 수십만~100만 시간인데 수요는 수억 시간 규모다. 시뮬과 인간 영상이 확장을 맡는다. 제너럴리스트 GEN-1은 50만 시간 사전학습 후 로봇 데이터 1시간으로 평균 99% 적응, Dyna-2는 100만+ 1인칭 시간으로 제로샵 성공 46%→87%, 피겨 Index는 1,600만+ 클립에 1,500만 달러를 지급했다. 심투리얼 격차는 77포인트로 남는다. 스탠퍼드 HAI AI Index 2026 벤치마크에서 시뮬 성공 89.4% vs 실제 가정 일반화 12%다. 2026년 6월 말 기준 훈련장 70여 곳이 가동 중이고 46곳이 18개 성에서 계획 중이며, 연 10만 시간 이상적 모델에서도 회수는 3년 이상이다. 가장 비싼 원천인 현장 로봇의 폐루프 회수는 재판매도 가장 어렵고 가치를 보유할 가능성도 가장 높은 층이다. 환산은 1위안=7.1달러 역산, 호가와 재판매가는 사슬 다른 고리다.")


def read(rel):
    with open(os.path.join(ROOT, rel), "rb") as f:
        raw = f.read()
    crlf = b"\r\n" in raw
    return raw.decode("utf-8-sig").replace("\r\n", "\n"), crlf


def write(rel, text, crlf):
    data = text.encode("utf-8")
    if crlf:
        data = data.replace(b"\n", b"\r\n")
    with open(os.path.join(ROOT, rel), "wb") as f:
        f.write(data)


def insert_after(text, anchor, block):
    i = text.index(anchor)
    j = i + len(anchor)
    return text[:j] + block + text[j:]


def bump_home(path, card):
    t, crlf = read(path)
    assert SLUG not in t
    i = t.index('      <div class="insight-grid">\n')
    gi = i + len('      <div class="insight-grid">\n')
    a1 = t.index("<article", gi)
    a2s = t.index("<article", t.index("</article>", a1))
    a2e = t.index("</article>", a2s) + len("</article>")
    t = t[:gi] + card + "        " + t[a1:a2s] + t[a2e:]
    write(path, t, crlf)


# ------------------------------------------------------------------ EN articles.html
en_card = f"""
<article class="card">
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
          <p>{EN_DECK}</p>
          <div class="tag-row"><span class="tag blue">Data</span> <span class="tag amber">Embodied AI</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 29, 2026 &middot; Data</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">China's data factories raise billions. The easy-to-sell data is one-off raw material</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: Lightwheel &middot; Embodied Global &middot; CAICT &middot; National Data Bureau &middot; MIIT &middot; BAAI &middot; AgiBot World &middot; broker notes &middot; arXiv &middot; trade press &#8599;</div>
        </article>
"""
t, crlf = read("news.html")
assert SLUG not in t
i = t.index('<article class="card news-item">')
t = t[:i] + en_news + "\n        " + t[i:]
write("news.html", t, crlf)
print("en news ok")

# ------------------------------------------------------------------ EN homepage
en_c1 = f"""        <article class="insight-card">
          <a class="insight-media" href="{SLUG}.html" tabindex="-1" aria-hidden="true">
            <img src="{IMG}" alt="{EN_ALT}" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="{DATE}">29 December 2026</time><span class="meta-sep">&middot;</span><span>Data</span></p>
            <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
            <p class="insight-excerpt">{EN_EXCERPT}</p>
            <a class="insight-link" href="{SLUG}.html">Read the analysis <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
"""
bump_home("index.html", en_c1)
print("en homepage ok")

# ------------------------------------------------------------------ DE articles.html
de_card = f"""
<article class="card">
  <div class="tag-row"><span class="tag teal">Daten</span><span class="tag">29. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>58 Artikel auf Deutsch", "<p>59 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">29. Dez. 2026 &middot; Daten</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">Chinas Datenfabriken sammeln Milliarden. Die leicht verkauften Daten sind Einmal-Rohmaterial</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: Lightwheel &middot; Embodied Global &middot; CAICT &middot; Nationales Datenamt &middot; MIIT &middot; BAAI &middot; AgiBot World &middot; Broker-Notizen &middot; arXiv &middot; Fachpresse</div>
</article>
"""
t, crlf = read("de/news.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', de_news)
write("de/news.html", t, crlf)
print("de news ok")

# ------------------------------------------------------------------ DE homepage
de_c1 = f"""        <article class="insight-card">
          <a class="insight-media" href="{SLUG}.html" tabindex="-1" aria-hidden="true">
            <img src="../{IMG}" alt="{DE_ALT}" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="{DATE}">29. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Daten</span></p>
            <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
            <p class="insight-excerpt">{DE_EXCERPT}</p>
            <a class="insight-link" href="{SLUG}.html">Zur Analyse <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
"""
bump_home("de/index.html", de_c1)
print("de homepage ok")

# ------------------------------------------------------------------ KO articles.html
ko_card = f"""
<article class="card">
          <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
          <p>{KO_DECK}</p>
          <div class="tag-row"><span class="tag blue">데이터</span> <span class="tag amber">2026.12.29</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("125편의 글", "126편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-29</div>
          <h3><a href="{SLUG}.html">중국 데이터 공장은 수십억을 모은다. 팔리기 쉬운 데이터는 일회성 원료다</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: 라이트휠 &middot; Embodied Global &middot; CAICT &middot; 국가데이터국 &middot; MIIT &middot; BAAI &middot; AgiBot World &middot; 증권사 노트 &middot; arXiv &middot; 업계 보도</div>
        </article>
"""
t, crlf = read("ko/news.html")
assert SLUG not in t
anchor = '      <div class="news-list">\n'
t = insert_after(t, anchor, ko_news)
write("ko/news.html", t, crlf)
print("ko news ok")

# ------------------------------------------------------------------ KO homepage
ko_c1 = f"""        <article class="insight-card">
          <a class="insight-media" href="{SLUG}.html" tabindex="-1" aria-hidden="true">
            <img src="../{IMG}" alt="{KO_ALT}" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 29일</time><span class="meta-sep">&middot;</span><span>데이터</span></p>
            <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
            <p class="insight-excerpt">{KO_EXCERPT}</p>
            <a class="insight-link" href="{SLUG}.html">분석 읽기 <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
"""
bump_home("ko/index.html", ko_c1)
print("ko homepage ok")

# ------------------------------------------------------------------ sitemap
t, crlf = read("sitemap.xml")
assert SLUG not in t
urls = ""
for lg in ("", "de/", "ko/"):
    urls += f"""  <url>
    <loc>https://www.robotichina.com/{lg}{SLUG}.html</loc>
    <lastmod>{DATE}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
  </url>
"""
t = t.replace("</urlset>", urls + "</urlset>")
write("sitemap.xml", t, crlf)
print("sitemap ok")

# ------------------------------------------------------------------ feed
t, crlf = read("feed.xml")
assert SLUG not in t
item = f"""  <item>
    <title>{EN_TITLE}</title>
    <link>https://www.robotichina.com/{SLUG}.html</link>
    <guid isPermaLink="true">https://www.robotichina.com/{SLUG}.html</guid>
    <pubDate>{RSS}</pubDate>
    <description>China's embodied-data capacity raised RMB 46.07bn in 2026, but the easy-to-sell product is one-off raw material. Lightwheel crossed RMB 15bn ($2.11bn) in June 2026; the listing-to-collector gap runs a hundredfold, high-quality real robots are under 1%, and simulation costs a hundredth of real data but misses a 77-point sim-to-real gap.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
