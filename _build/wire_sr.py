# -*- coding: utf-8 -*-
"""Wire china-roller-screw-grinder-bottleneck into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-roller-screw-grinder-bottleneck"
IMG = "assets/products/china-roller-screw-grinder-bottleneck.webp"
DATE = "2026-12-29"
RSS = "Tue, 29 Dec 2026 08:00:00 +0000"

EN_TITLE = "China's screw plants are built. The grinders still decide the output"
DE_TITLE = "Chinas Spindelwerke sind gebaut. Die Schleifer entscheiden über die Lieferung"
KO_TITLE = "중국 스크루 공장은 지어졌다. 연삭기가 출하를 가른다"

EN_DECK = ("Million-unit screw capacity announced in China through 2026 rests on high-precision thread grinders "
           "that run 12&ndash;24 month lead times at tens of millions RMB per unit. Domestic grinders are in small batch; "
           "yield and long-term accuracy are not yet proven.")
EN_EXCERPT = ("Leaderdrive's 10 July 2026 inquiry response: micron-class nut grinding relies on German and Japanese "
              "grinders, 12&ndash;24 months out, tens of millions RMB per unit. Domestic head makers run 60&ndash;70% yield "
              "against above 85% overseas.")
EN_ALT = "High-precision thread grinders beside a row of planetary roller screws under cool workshop light"
EN_NEWS = ("The million-unit screw capacity plans announced across China in 2026 are plants and purchase orders; the "
           "delivery constraint is the high-precision thread grinder. Leaderdrive (688017.SH) disclosed in its 10 July 2026 "
           "inquiry response that micron-class nut grinding can still be produced only by a handful of German and Japanese "
           "brands, at tens of millions RMB per unit, on 12&ndash;24 month schedules, with weak after-sales support. Its "
           "price comparables run from RMB 1.5&ndash;2.0m per domestic grinder, EUR 0.6&ndash;1.0m per German machine, to "
           "RMB 3.20m per Huachen unit. Domestic grinders are still in pilot and small batch: Qinchuan Machine Tool's HJ109/"
           "HJ110 cover F300&ndash;F8000; Huachen booked a 100-unit precision grinder order with Fullmax; Refine Precision's "
           "SK76 grinders have shipped to Best, Wuzhou, Sanlian and Lingyi, but contribute negligible revenue. Maker ramp "
           "plans are stepped: Shuanglin (300100.SZ) has a 100k-set Ninghai line in small batch, planning 1.0m sets; "
           "Wuzhou Xinchun (603667.SH) raised RMB 1.0bn for 980k planetary roller screws and 2.10m miniature ball screws; "
           "Beite (603009.SH) plans 2.60m sets in Kunshan and 0.80m in Thailand on about RMB 2.75bn of total investment, "
           "and states screws have not yet moved the results. Public broker figures put domestic head-maker yield at "
           "60&ndash;70% against above 85% overseas, with lead accuracy two to three grades lower, dynamic load about 30% "
           "lower and life 20&ndash;50% shorter. Incumbents add capacity on their own clock: THK's Dalian second phase of "
           "about 27,000 m&sup2; finishes in December 2027; Schaeffler-Ewellix held about EUR 400m of humanoid orders at "
           "Q3 2026, with 83 sample orders up 300% versus FY2025. Third-party trackers put Europe-Japan-US lead times at "
           "6&ndash;9 months.")

DE_DECK = ("Die 2026 in China angekündigte Millionen-Einheiten-Kapazität ruht auf hochpräzisen Gewindeschleifern mit "
           "12&ndash;24 Monaten Lieferzeit zu mehreren Millionen Yuan pro Einheit. Heimische Schleifer sind in Kleinserie; "
           "Ausbeute und Langzeitgenauigkeit sind noch nicht bewiesen.")
DE_EXCERPT = ("Leaderdrives Anfrageantwort vom 10. Juli 2026: Mikrometer-Muttergewindeschliff hängt an deutschen und "
              "japanischen Schleifern, 12&ndash;24 Monate Vorlauf, mehrere Millionen Yuan pro Einheit. Inlands-Tophersteller "
              "liegen bei 60&ndash;70% Ausbeute, über 85% im Ausland.")
DE_ALT = "Hochpräzise Gewindeschleifer neben einer Reihe von Planeten-Rollenspindeln im kühlen Werkstattlicht"
DE_NEWS = ("Die 2026 in China angekündigten Millionen-Einheiten-Pläne sind Werke und Bestellungen; der Lieferengpass ist "
           "der hochpräzise Gewindeschleifer. Leaderdrive (688017.SH) stellte in seiner Anfrageantwort vom 10. Juli 2026 "
           "dar, dass mikrometer-genauer Muttergewindeschliff noch von wenigen deutschen und japanischen Marken komme, zu "
           "mehreren Millionen Yuan pro Einheit, in 12&ndash;24 Monaten Lieferzeit, mit schwachem After-Sales. Die "
           "Preisvergleiche reichen von 1,5&ndash;2,0 Mio. Yuan für Inlands-Schleifer, 0,6&ndash;1,0 Mio. Euro für eine "
           "deutsche Maschine bis 3,20 Mio. Yuan für Huachen. Heimische Schleifer sind noch in Pilot und Kleinserie: "
           "Qinchuan HJ109/HJ110 decken F300&ndash;F8000 ab; Huachen erhielt eine 100-Maschinen-Bestellung von Fullmax; "
           "Refine Precision SK76 sind an Best, Wuzhou, Sanlian und Lingyi geliefert, tragen aber kaum zum Umsatz bei. "
           "Die Hersteller-Rampen sind gestaffelt: Shuanglin (300100.SZ) hat eine 100k-Einheiten-Linie in Ninghai in "
           "Kleinserie, geplant 1,0 Mio. Einheiten; Wuzhou Xinchun (603667.SH) nahm 1,0 Mrd. Yuan für 980k "
           "Planeten-Rollenspindeln und 2,10 Mio. Miniatur-Kugelspindeln auf; Beite (603009.SH) plant 2,60 Mio. Einheiten "
           "in Kunshan und 0,80 Mio. in Thailand bei rund 2,75 Mrd. Yuan Gesamtinvestition, die Spindeln hätten das Ergebnis "
           "noch nicht bewegt. Broker-Zahlen setzen Inlands-Topausbeute auf 60&ndash;70% gegenüber über 85% im Ausland, "
           "Führungsgenauigkeit zwei bis drei Klassen niedriger, dynamische Last rund 30% niedriger, Lebensdauer "
           "20&ndash;50% kürzer. Die Incumbent bauen im eigenen Takt aus: THK Dalian zweite Phase von etwa 27.000 m&sup2; "
           "endet Dezember 2027; Schaeffler-Ewellix hielt Q3 2026 rund 400 Mio. Euro Humanoid-Aufträge, 83 Sample Orders "
           "plus 300% gegenüber FY2025. Dritt-Tracker sehen Europa-Japan-US-Lieferzeiten bei 6&ndash;9 Monaten.")

KO_DECK = ("2026년 중국에서 발표된 백만 단위 스크루 용량은 12~24개월 납기, 대당 수천만 위안의 고정밀 나사 연삭기에 "
           "달려 있다. 국산 연삭기는 소량 로트 단계이며 수율과 장기 정밀도는 아직 검증되지 않았다.")
KO_EXCERPT = ("녹의협파 2026년 7월 10일 문답: 마이크로미터 너트 나사산 연삭은 독일·일본 연삭기, 12~24개월 납기, "
              "대당 수천만 위안에 의존한다. 국산 상위사 수율 60~70%, 해외 85% 이상.")
KO_ALT = "작업장 차가운 조명 아래 행성 롤러스크루 여러 대 옆 놓인 고정밀 나사 연삭기"
KO_NEWS = ("2026년 중국 전역에서 발표된 백만 단위 스크루 용량 계획은 공장과 발주지, 실제 출하 병목은 고정밀 나사 "
           "연삭기다. 녹의협파(688017.SH)는 2026년 7월 10일 문답 회신에서 마이크로미터급 너트 나사산 연삭이 독일·"
           "일본 소수 브랜드에만 의존하며 대당 수천만 위안, 12~24개월 납기, 애프터 지원이 약하다고 밝혔다. 가격 비교는 "
           "국산 연삭기 150~200만 위안, 독일기 60~100만 유로, 화진 장비 320만 위안까지 이어진다. 국산 연삭기는 아직 "
           "파일럿·소량 로트다. 진촨공장기 HJ109/HJ110은 F300~F8000을 커버하고, 화진은 풀맥스에 100대 정밀 연삭기 "
           "주문을 받았으며, 일파정밀 SK76은 베스트·우저우·삼련·영의에 인도됐으나 매출 기여는 미미하다. 제조사 램프는 "
           "계단식이다. 쌍림(300100.SZ) 닝하이 10만 세트 라인 소량 생산, 100만 세트 계획; 우저우신춘(603667.SH)은 "
           "98만 세트 행성 롤러스크루·210만 세트 마이크로 볼스크루에 10억 위안을 조달했고, 베이트(603009.SH)는 "
           "쿤산 260만 세트·태국 80만 세트, 총투자 약 27.5억 위안을 계획하며 스크루가 실적에 아직 영향을 주지 않는다고 "
           "밝혔다. 증권사 공개 수치는 국산 상위사 수율 60~70%, 해외 85% 이상, 리드 정밀도 2~3등급 낮고 최대 동하중 "
           "약 30% 낮으며 수명 20~50% 짧다. 기존 강자는 자기 일정에 맞춰 늘린다. THK 다롄 2기 약 2만7,000㎡는 "
           "2027년 12월 완공, 셰플러 에웰릭스는 2026년 3분기 휴머노이드 수주 약 4억 유로, 샘플 83건 FY2025 대비 +300%다. "
           "제3자 트래커는 유럽·일본·미국 납기를 6~9개월로 본다.")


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
          <div class="tag-row"><span class="tag blue">Components</span> <span class="tag amber">Capacity</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 29, 2026 &middot; Components</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">China's announced screw capacity is still waiting on its grinders</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: Leaderdrive inquiry response &middot; Qinchuan IR &middot; Huachen filings &middot; Shuanglin annual report &middot; Wuzhou inquiry &middot; THK materials &middot; Schaeffler factbook &middot; Singularity Research &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">29 December 2026</time><span class="meta-sep">&middot;</span><span>Components</span></p>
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
  <div class="tag-row"><span class="tag teal">Komponenten</span><span class="tag">29. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>56 Artikel auf Deutsch", "<p>57 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">29. Dez. 2026 &middot; Komponenten</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">Chinas angekündigte Spindel-Kapazität wartet noch auf die Schleifer</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: Leaderdrive-Anfrageantwort &middot; Qinchuan-IR &middot; Huachen-Berichte &middot; Shuanglin-Jahresbericht &middot; Wuzhou-Anfrage &middot; THK-Material &middot; Schaeffler-Factbook &middot; Singularity Research</div>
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
            <p class="insight-meta"><time datetime="{DATE}">29. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Komponenten</span></p>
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
          <div class="tag-row"><span class="tag blue">부품</span> <span class="tag amber">2026.12.29</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("123편의 글", "124편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-29</div>
          <h3><a href="{SLUG}.html">중국 발표 스크루 용량은 아직 연삭기를 기다리는 중</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: 녹의협파 문답 &middot; 진촨공장기 IR &middot; 화진 공시 &middot; 쌍림 연보 &middot; 우저우 문답 &middot; THK 자료 &middot; 셰플러 팩트북 &middot; Singularity Research</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 29일</time><span class="meta-sep">&middot;</span><span>부품</span></p>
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
    <description>China's announced million-unit screw capacity rests on high-precision thread grinders on 12&ndash;24 month lead times at tens of millions RMB per unit. Leaderdrive's 10 July 2026 inquiry response shows micron-class nut grinding still relies on German and Japanese brands. Domestic head makers run 60&ndash;70% yield against above 85% overseas; maker ramp plans are stepped and screws have not yet moved the results.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
