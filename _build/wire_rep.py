# -*- coding: utf-8 -*-
"""Wire china-industrial-robot-replacement-cycle into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-industrial-robot-replacement-cycle"
IMG = "assets/products/china-industrial-robot-replacement-cycle.webp"
DATE = "2026-12-31"
RSS = "Thu, 31 Dec 2026 08:05:00 +0000"

EN_TITLE = "China's 2018&ndash;2021 robot fleet is still mid-life: replacement wave after 2029"
DE_TITLE = "Chinas 2018&ndash;2021-Roboter sind mittellang: Ersatzwelle erst nach 2029"
KO_TITLE = "중국 2018&ndash;2021 로봇 집단은 아직 중기: 교체 물결은 2029년 이후"

EN_DECK = ("China ended 2024 with 2.03m robots in operation; the 2018&ndash;2021 batch of 732k is "
           "five to eight years old. Tax depreciation, the IFR twelve-year stock convention and "
           "mechanical life are three different clocks; the retirement window runs 2030&ndash;2033.")
EN_EXCERPT = ("China ended 2024 with 2,027,190 robots in operation and installed 354,226 more in 2025; "
              "the 2018&ndash;2021 batch of about 732,000 units is five to eight years old. The analysis "
              "separates tax, IFR-stock and mechanical clocks, compares the installed base with the annual "
              "flow, and traces maintenance, used-arm residual value and remanufacturing.")
EN_ALT = "A lineup of aged six-axis factory arms on one side and a new automated cell on the other, with a three-clock timeline for tax, statistical stock and mechanical life, on a neutral studio background"
EN_NEWS = ("This analysis separates the three clocks behind any robot replacement call: tax depreciation, "
           "the IFR twelve-year stock convention and actual mechanical life. China ended 2024 with 2,027,190 "
           "industrial robots in operation (43% of the global stock) and installed 295,045 units in 2024; "
           "2025 installations reached 354,226 (+20%), 59% of the global total. The 2018&ndash;2021 cohort "
           "numbers about 732,000 units: 155,000 in 2018, 140,492 in 2019, 168,377 in 2020 and 268,195 in "
           "2021, five to eight years old at the end of 2026. Tax schedules write off five years in the US and "
           "German automotive, six years in German mechanical engineering, but that is a book figure; IFR "
           "sums installations on a twelve-year assumed service life, with a 2000 pilot study suggesting "
           "closer to fifteen; well-maintained arms run ten to fifteen mechanical years, refresh at eight to "
           "twelve, and controller generations jump every three to five years. On the twelve-year convention "
           "the 2018 cohort retires around 2030 and the 2021 cohort around 2033; on fifteen years those dates "
           "move to 2033 and 2036. The installed base is roughly seven times the annual flow, so replacement "
           "is a steady slice, not a rush; most 2025 sales enter new capacity in electronics (96,400 units, "
           "+16%), automotive (78,900, +38%, a peak) and metal and machinery (78,700, +44%). The old foreign-"
           "supplier base sits in pre-2019 automotive and older electronics lines; domestic supplier share "
           "moved from 29% in 2015 to 55% in 2025 (195,000 domestic vs about 160,000 foreign units). On "
           "cost, the arm is 25&ndash;40% of the cell; five-year TCO is 3&ndash;5x hardware; post-warranty "
           "maintenance runs 3&ndash;12% of capex a year, typical about 6%. Used arms list 50&ndash;70% under "
           "new but the whole-cell saving is only 10&ndash;20%; QYResearch sizes the global used market at "
           "about USD 3.2bn in 2025 near 8% CAGR, and ABB has remanufactured about 12,000 robots over "
           "twenty-five years. China's 2026 equipment-renewal program funds project-level upgrades, not a "
           "per-unit robot trade-in. The 2025 China operational stock was not published in the 2026 release. "
           "Sources: IFR World Robotics, NDRC, QYResearch, MIR DATABANK, trade press; RMB 7.1 to the dollar; "
           "not investment advice.")

DE_DECK = ("China hatte Ende 2024 2,03 Mio. Roboter im Einsatz; das 2018&ndash;2021-Kontingent von 732k ist "
           "fünf bis acht Jahre alt. Steuerabschreibung, IFR-Zwölf-Jahres-Konvention und mechanische Lebensdauer "
           "sind drei Uhren; das Austauschfenster liegt 2030&ndash;2033.")
DE_EXCERPT = ("China hatte Ende 2024 2.027.190 Industrieroboter im Einsatz und installierte 2025 weitere "
              "354.226 Einheiten; das 2018&ndash;2021-Kontingent von rund 732.000 Einheiten ist fünf bis acht "
              "Jahre alt. Die Analyse trennt Steuer-, IFR-Bestands- und Maschinenuhr, vergleicht Bestand mit "
              "jährlichem Zulauf und prüft Wartung, Gebraucht-Restwert und Remanufacturing.")
DE_ALT = "Reihe älterer Sechsachs-Arme auf einer Seite, neue automatisierte Zelle auf der anderen, eine Drei-Uhren-Zeitleiste für Steuer-, Statistik- und Maschinenlebensdauer vor neutralem Studiohintergrund"
DE_NEWS = ("Diese Analyse trennt die drei Uhren hinter jeder Ersatzentscheidung: Steuerabschreibung, IFR-"
           "Zwölf-Jahres-Bestandskonvention und tatsächliche mechanische Lebensdauer. China hatte Ende 2024 "
           "2.027.190 Industrieroboter im Einsatz (43% des Weltbestands) und installierte 2024 295.045 "
           "Einheiten; 2025 erreichten die Installationen 354.226 (+20%), 59% der Weltinstallation. Das "
           "2018&ndash;2021-Kontingent umfasst rund 732.000 Einheiten: 155.000 in 2018, 140.492 in 2019, "
           "168.377 in 2020 und 268.195 in 2021, Ende 2026 fünf bis acht Jahre alt. Steuertabellen schreiben "
           "fünf Jahre in US und deutscher Auto, sechs Jahre im deutschen Maschinenbau ab, doch das ist eine "
           "Buchzahl; die IFR summiert Installationen auf zwölf Jahre angenommene Lebensdauer, eine Pilotstudie "
           "von 2000 deutete auf fünfzehn; gepflegte Arme laufen zehn bis fünfzehn mechanische Jahre, Refresh "
           "nach acht bis zwölf, Steuerungsgenerationen springen alle drei bis fünf Jahre. Nach Zwölf-Jahres-"
           "Konvention scheidet der 2018er Bestand um 2030, der 2021er um 2033 aus; auf fünfzehn Jahre verschieben "
           "sich diese Daten auf 2033 und 2036. Der Bestand ist etwa siebenmal so groß wie der jährliche Zulauf, "
           "also ist Ersatz ein gleichmäßiger Anteil, kein Ansturm; die meisten 2025er Verkäufe gehen in neue "
           "Kapazität: Elektronik 96.400 (+16%), Automobil 78.900 (+38%, Peak), Metall und Maschinen 78.700 "
           "(+44%). Der alte ausländische Lieferantenbestand liegt in Automobil- und älteren Elektroniklinien vor "
           "2019; der Inlandsanteil bewegte sich von 29% 2015 auf 55% 2025 (195.000 Inland gegen rund 160.000 "
           "Ausland). An Kosten macht der Arm 25&ndash;40% der Zelle; Fünfjahres-TCO ist das 3&ndash;5fache der "
           "Hardware; Wartung nach Garantie läuft 3&ndash;12% des Capex pro Jahr, typisch rund 6%. Gebrauchte Arme "
           "stehen 50&ndash;70% unter Neu, die Zellen-Ersparnis nur 10&ndash;20%; QYResearch beziffert den "
           "globalen Gebrauchtmarkt 2025 auf rund 3,2 Mrd. USD bei ~8% CAGR, ABB remanufakturierte rund 12.000 "
           "Roboter in fünfundzwanzig Jahren. Chinas Erneuerungsprogramm 2026 fördert projektlevelige Aufrüstungen, "
           "keinen Einzelgerät-Robotertausch. Der 2025er China-Bestand wurde in der 2026er Meldung nicht veröffentlicht. "
           "Quellen: IFR World Robotics, NDRC, QYResearch, MIR DATABANK, Fachpresse; 7,1 Yuan je Dollar; keine "
           "Anlageberatung.")

KO_DECK = ("중국은 2024년 말 203만 대를 운용했고 2018&ndash;2021 집단 73만 2,000대는 연식 5~8년입니다. 세금 감가·IFR 재고·기계 수명은 다른 세 시계; 퇴역 창구는 2030&ndash;2033년입니다.")
KO_EXCERPT = ("중국은 2024년 말 202만 7,190대를 운용했고 2025년 35만 4,226대를 추가 설치했습니다. 2018&ndash;2021 집단 약 73만 2,000대는 연식 5~8년입니다. 세금·IFR 재고·기계 수명 세 시계를 나누고 재고와 연간 유입을 비교한 뒤 유지보수, 중고 잔존가치, 재제조를 짚습니다.")
KO_ALT = "한쪽에는 노후 6축 아암이 줄지어, 다른 쪽에는 신규 자동화 셀, 세금·통계 재고·기계 수명 세 시계 타임라인이 놓인 중립 스튜디오 배경"
KO_NEWS = ("이 분석은 로봇 교체 판단 뒤의 세 시계를 구분합니다: 세금 감가상각, IFR 12년 재고 관행, 실제 기계 수명입니다. 중국은 2024년 말 산업용 로봇 202만 7,190대(세계 재고 43%)를 운용했고 2024년 29만 5,045대를 설치했으며, 2025년 설치는 35만 4,226대(+20%), 세계의 59%입니다. 2018&ndash;2021 집단은 약 73만 2,000대로, 2018년 15만 5,000, 2019년 14만 492, 2020년 16만 8,377, 2021년 26만 8,195대, 2026년 말 연식 5~8년입니다. 세법은 미국·독일 자동차 5년, 독일 기계공학 6년에 감가상각하지만 이는 장부 수치이고, IFR은 12년 가정 수명으로 누적하며 2000년 파일럿은 15년 근접을 시사했습니다. 정비된 아암은 기계 수명 10~15년, 8~12년 갱신, 제어반은 3~5년 세대입니다. 12년 기준으로는 2018 집단 2030년, 2021 집단 2033년 퇴역, 15년 기준으로 2033·2036년입니다. 재고는 연간 유입의 약 7배라 교체는 일회성 물결이 아니라 꾸준한 일부이며, 2025년 판매 대부분은 전자 9만 6,400(+16%), 자동차 7만 8,900(+38%, 최고), 금속·기계 7만 8,700(+44%)의 신규 능력입니다. 구 외국 공급 재고는 2019년 이전 자동차·구형 전자 라인에 몰려 있고, 국산 점유율은 2015년 29%에서 2025년 55%(국산 19만, 외국 약 16만)로 올랐습니다. 비용 측면에서 아암은 셀의 25~40%, 5년 TCO는 하드웨어 3~5배, 보증 후 유지보수는 연 Capex의 3~12%, 대표 약 6%입니다. 중고 아암은 신품 대비 50~70% 싸지만 셀 절감은 10~20%이고, QYResearch는 세계 중고 시장을 2025년 약 32억 달러, CAGR 약 8%로 보며 ABB는 25년간 약 1만 2,000대를 재제조했습니다. 중국 2026 설비 갱신 프로그램은 프로젝트 단위 개조를 지원하며 로봇 한 대 맞교환 보조금은 없습니다. 2025년 중국 운용 재고는 2026 발표에 공개되지 않았습니다. 출처: IFR World Robotics, 발개위, QYResearch, MIR DATABANK, 업계 보도; 환산 7.1위안/달러; 투자 자문이 아닙니다.")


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
          <div class="tag-row"><span class="tag blue">Industrial</span> <span class="tag amber">Aftermarket</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 31, 2026 &middot; Replacement cycle</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: IFR &middot; NDRC &middot; QYResearch &middot; MIR DATABANK &middot; trade press &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">31 December 2026</time><span class="meta-sep">&middot;</span><span>Industrial</span></p>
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
  <div class="tag-row"><span class="tag teal">Industrieroboter</span><span class="tag">31. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>65 Artikel auf Deutsch", "<p>66 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">31. Dez. 2026 &middot; Roboter-Ersatz</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: IFR &middot; NDRC &middot; QYResearch &middot; MIR DATABANK &middot; Fachpresse</div>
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
            <p class="insight-meta"><time datetime="{DATE}">31. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Industrieroboter</span></p>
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
          <div class="tag-row"><span class="tag blue">산업용</span> <span class="tag amber">2026.12.31</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("132편의 글", "133편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-31</div>
          <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: IFR · 발개위 · QYResearch · MIR DATABANK · 업계 보도</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 31일</time><span class="meta-sep">&middot;</span><span>산업용</span></p>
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
    <description>China ended 2024 with 2.03m robots in operation; the 2018&ndash;2021 batch of 732k is five to eight years old. Tax depreciation, the IFR twelve-year stock convention and mechanical life are three clocks; the retirement window runs 2030&ndash;2033, and current installations are expansion rather than substitution.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
