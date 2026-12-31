# -*- coding: utf-8 -*-
"""Wire china-eldercare-robot-purchase-finance into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-eldercare-robot-purchase-finance"
IMG = "assets/products/china-eldercare-robot-purchase-finance.webp"
DATE = "2027-01-01"
RSS = "Fri, 01 Jan 2027 00:40:00 +0000"

EN_TITLE = "China Eldercare Robots: Institutions and Government Buy, Households Lag"
DE_TITLE = "Pflegeroboter China: Träger und Behörden kaufen, Haushalte hinken nach"
KO_TITLE = "중국 요양로봇: 기관·정부 구매, 가정 지갑은 뒤처져"

EN_DECK = ("323m aged 60+ and a 5m&ndash;5.5m care-worker shortage back a ~RMB9.1bn 2025 market, yet "
           "institutions take ~50% of deployments, community 30%, home 20%. Subsidies cap at "
           "RMB1,500&ndash;2,000/unit; LTC insurance pays services, not robot hardware.")
EN_EXCERPT = ("China's 2025 eldercare robot market is about RMB9.1bn, but deployment splits roughly institutions "
              "50%, community 30%, home 20%. The payer is a nursing home, civil-affairs bureau or subsidized "
              "community program; subsidies cap at RMB1,500&ndash;2,000 per hardware unit, LTC insurance reimburses "
              "care services rather than robot hardware, and many purchased units sit idle.")
EN_ALT = "A government procurement ledger and an institutional care floor on one side, a household wallet on the other, care robots and nursing beds in the background, neutral flat editorial illustration"
EN_NEWS = ("China's eldercare robot market reached about RMB9.1bn in 2025, near 20% growth, but the buyers are "
           "institutions and government programs, not households. China counts 323.38m people aged 60+ (23.0%) and "
           "223.65m aged 65+ (15.9%), with over 130m living alone or in empty nests and more than 44m disabled or "
           "semi-disabled older adults; the care-worker shortage is put at roughly 5m&ndash;5.5m, 85&ndash;95% in home and "
           "community settings. Surveys of deployment split roughly institutions 50%, community 30%, home 20%. "
           "Procurement samples: the Pingtan Junshan center bought four delivery robots at RMB178,000 each and three "
           "guide robots at RMB120,000 each in an RMB1.106m package; Fenyang bought three incontinence-care robots "
           "at RMB39,000 each; Yichun vocational college one wellness robot at RMB117,300; an Xi'an college one "
           "home-care robot at RMB25,000 and one moxibustion robot at RMB77,000. Policy: the MIIT&ndash;MCA 2025&ndash;2027 "
           "pilot validates home products across &ge;200 households and &ge;200 units, community and institutional "
           "across &ge;20 sites; the November 2026 four-ministry plan upgrades 2,000 public nursing homes and "
           "targets 73% nursing-type beds and 70% community coverage by 2030. Household subsidies sit in the 2026 "
           "trade-in: Beijing caps RMB1,500/unit across ten categories, Anhui 20% capped RMB2,000/unit; hardware "
           "only, no operation or service. LTC insurance covered 308.55m enrollees with 1.9291m benefit recipients "
           "at end-2025; fund income RMB36.962bn, payout RMB18.644bn; employees about 70%, residents about 50%, "
           "annual ceiling half local per-capita disposable income; it reimburses care services, not robot hardware, "
           "and exoskeleton therapy is the closest hardware exception in eleven provinces and cities. Care-worker "
           "pay averages RMB5,165/month (29,043 survey), Shanghai RMB6,202; county institutions pay RMB3,000&ndash;7,000, "
           "a Beijing senior about RMB7,000 plus RMB500&ndash;1,000 monthly subsidy, one worker covering 6&ndash;12 residents. "
           "Idle-unit evidence: a Beijing chain's 2020 companion robot neared idle after the novelty wore off; an "
           "institution exoskeleton weighed 3kg and demanded balance; only two eldercare verticals among 400+ "
           "Beijing models, both emotion-entertainment; feeding robots miss force, angle and distance. Japan "
           "benchmark: since 2015 central subsidies, over 70% of nursing homes used at least one robot by 2022; "
           "subsidies up to JPY1m transfer/bathing device, JPY300k sensor; 2024 productivity bonus 10/100 "
           "units/month; staffing 3:1 toward 3:0.9. Stanford: robot-adopting homes added care workers +28%, nurses "
           "+39%, employment about +26%, non-regular roles; robots complement, not replace. Sources: MCA 2025 "
           "bulletin, NHSA, CSIP 2026 report, procurement filings, Caixin, Tencent, Beijing Daily, Shandong University "
           "journal, BC CRR, MDPI, Stanford; RMB7.1 to the dollar; not investment advice.")

DE_DECK = ("Über 323 Mio. ab 60 und ein Pflegekräftemangel von 5&ndash;5,5 Mio. stützen 2025 einen Markt von rund "
           "RMB9,1 Mrd.; Einsätze grob Einrichtungen 50%, Gemeinde 30%, Haushalt 20%. Förderung RMB1.500&ndash;2.000 "
           "je Gerät; Pflegeversicherung zahlt Dienste, keine Roboterhardware.")
DE_EXCERPT = ("Der chinesische Markt 2025 liegt bei rund RMB9,1 Mrd., die Einsätze verteilen sich grob auf "
              "Einrichtungen 50%, Gemeinde 30%, Haushalt 20%. Zahler ist ein Pflegeheim, eine Zivilbehörde oder ein "
              "gefördertes Gemeindeangebot; die Förderung ist auf RMB1.500&ndash;2.000 je Hardware gedeckelt, die "
              "Pflegeversicherung vergütet Dienste statt Roboterhardware, viele Geräte stehen untätig.")
DE_ALT = "Ein Beschaffungsbuch und ein Pflegesaal auf der einen Seite, eine Haushaltsbörse auf der anderen, Pflegeroboter und Pflegebetten im Hintergrund, neutrale flache Editorial-Illustration"
DE_NEWS = ("Chinas Pflegeroboter-Markt erreichte 2025 rund RMB9,1 Mrd., nahe 20% Wachstum, doch Käufer sind "
           "Einrichtungen und Staatsprogramme, keine Haushalte. China zählt 323,38 Mio. Menschen ab 60 (23,0%) und "
           "223,65 Mio. ab 65 (15,9%), über 130 Mio. Alleinstehende oder Leer-Nest, mehr als 44 Mio. behinderte "
           "oder halbbehinderte Ältere; der Pflegekräftemangel liegt bei rund 5&ndash;5,5 Mio., 85&ndash;95% in Heim- und "
           "Gemeindeversorgung. Die Einsätze verteilen sich grob auf Einrichtungen 50%, Gemeinde 30%, Haushalt 20%. "
           "Beschaffungsbeispiele: Junshan Pingtan vier Lieferroboter je RMB178.000, drei Führungsroboter je "
           "RMB120.000 im Paket RMB1,106 Mio.; Fenyang drei Inkontinenzroboter je RMB39.000; Yichun ein "
           "Wellness-Roboter RMB117.300; Xi'an ein Heimroboter RMB25.000 und ein Moxibustionsroboter RMB77.000. "
           "Politik: Der MIIT&ndash;MCA-Pilot 2025&ndash;2027 validiert Heimprodukte über &ge;200 Haushalte und &ge;200 "
           "Einheiten, Gemeinde/Institutionen über &ge;20 Standorte; der Vier-Ministerien-Plan November 2026 "
           "modernisiert 2.000 öffentliche Heime, Ziel 2030 73% Pflegebetten, 70% Gemeindeversorgung. "
           "Haushaltsförderung im Tauschprogramm 2026: Peking RMB1.500/Einheit, Anhui 20% gedeckelt RMB2.000/"
           "Einheit, Hardware ohne Betrieb/Service. Die Pflegeversicherung erfasste Ende 2025 308,55 Mio. "
           "Versicherte, 1,9291 Mio. Leistungsberechtigte; Fondseinnahmen RMB36,962 Mrd., Auszahlung RMB18,644 "
           "Mrd.; Angestellte etwa 70%, Einwohner etwa 50%, Jahresobergrenze halbes lokales Pro-Kopf-Verfügbares; "
           "sie vergütet Pflegedienstleistungen, keine Roboterhardware, nächste Ausnahme Exoskelett-Therapie in 11 "
           "Provinzen. Pflegekräfte verdienen im Schnitt RMB5.165/Monat (29.043 Befragte), Shanghai RMB6.202; "
           "Kreisheime RMB3.000&ndash;7.000, ein Berliner Senior RMB7.000 plus RMB500&ndash;1.000 monatlich, eine Kraft "
           "betreut 6&ndash;12 Bewohner. Leerlauf: Ein Begleitroboter einer Pekinger Kette von 2020 wurde nach dem "
           "Neufefekt nahezu untätig; ein Institutionen-Exoskelett wog 3kg und forderte Balance; nur zwei "
           "Altenpflege-Vertikale unter 400+ Pekinger Modellen, beide Emotion/Unterhaltung; Fütterroboten verfehlen "
           "Kraft, Winkel, Distanz. Japan: seit 2015 zentrale Förderung, über 70% der Heime nutzten 2022 mindestens "
           "einen Roboter; Zuschuss bis JPY1m Transfer/Badegerät, JPY300k Sensor; Produktivitätsbonus 10/100 "
           "Einheiten/Monat; Personal 3:1 auf 3:0,9. Stanford: robotergestützte Heime +28% Pflegekräfte, +39% "
           "Pflegepersonal, Beschäftigung etwa +26%, nicht regulär; Roboter ergänzen, ersetzen nicht. Quellen: "
           "MCA-Bulletin 2025, NHSA, CSIP 2026, Beschaffungen, Caixin, Tencent, Beijing Daily, Shandong University, "
           "BC CRR, MDPI, Stanford; RMB7,1 je Dollar; keine Anlageberatung.")

KO_DECK = ("60세 이상 3억 2,338만 명, 요양보호사 부족 500만~550만 명이 받치는 2025 시장 약 91억 위안. 배치는 기관 50%, 지역사회 30%, 가정 20%. 보조금 대당 1,500~2,000위안; 장기요양보험은 서비스만 급여합니다.")
KO_EXCERPT = ("2025년 시장 약 91억 위안, 배치는 기관 50%, 커뮤니티 30%, 가정 20%입니다. 지급자는 요양원·민정국·보조금 프로그램이고, 보조금은 하드웨어 대당 1,500~2,000위안 상한, 장기요양보험은 로봇 하드웨어가 아닌 돌봄 서비스를 급여하며, 다수 기기가 유휴입니다.")
KO_ALT = "한쪽에는 정부 조달 장부와 기관 요양 공간, 다른 쪽에는 가정 지갑, 배경에 요양로봇과 요양 침대, 중립 플랫 편집 삽화"
KO_NEWS = ("2025년 중국 요양로봇 시장은 약 91억 위안, 약 20% 성장했지만 구매자는 가정이 아니라 기관·정부 프로그램입니다. 60세 이상 3억 2,338만 명(23.0%), 65세 이상 2억 2,365만 명(15.9%), 독거·공동노인 1.3억 명 이상, 장애·반장애 4,400만 명 이상; 요양보호사 부족 500만~550만 명, 85~95%가 재택·지역사회입니다. 배치는 기관 50%, 커뮤니티 30%, 가정 20%입니다. 조달 샘플: 핑탄 준산 배송 4대 17.8만 위안, 안내 3대 12만 위안(패키지 110.6만 위안); 페이양 배변케어 3대 3.9만 위안; 이춘 웰니스 1대 11.73만 위안; 시안 재택 1대 2.5만 위안, 뜸질기 7.7만 위안. 정책: MIIT&ndash;MCA 2025~2027 시범은 재택 &ge;200가구·&ge;200대, 지역사회·기관 &ge;20개소 검증; 2026.11 4부처 방안은 공립원 2,000개 개조, 2030 요양침상 73%, 커뮤니티 70% 목표. 가정 보조금은 2026 교환 프로그램: 베이징 대당 1,500위안, 안후이 20% 최대 2,000위안, 하드웨어만, 운영·서비스 미포함. 장기요양보험은 2025 말 가입 3억 855만 명, 수급 192만 9,100명; 기금 수입 369.62억 위안, 지출 186.44억 위안; 직장인 약 70%, 주민 약 50%, 연 한도 지역 1인당 가처분소득 절반; 로봇 하드웨어 아닌 돌봄 서비스 급여, 가장 가까운 예외는 11개 성 외골격 치료. 요양보호사 월평균 5,165위안(29,043명), 상하이 6,202위안; 지역 기관 3,000~7,000위안, 베이징 중견 7,000위안+500~1,000위안 보조, 1명이 6~12명 케어. 유휴: 베이징 연쇄점 2020 동반 로봇은 신기함 사라진 뒤 거의 방치; 기관 외골격 3kg·균형 요구; 400+ 모델 중 요양 범용 두 개뿐(감정·오락); 식사 로봇 힘·각도·거리 미달. 일본: 2015년부터 중앙 보조, 2022년 70%+ 기관 최소 1대; 이송·목욕 100만 엔/대, 센서 30만 엔; 생산성 가산 10/100 단위/월; 배치 3:1→3:0.9. Stanford: 로봇 도입 기관 보호사 +28%, 간호사 +39%, 총고용 약 +26%, 비정규 집중; 보완·비대체. 출처: 민정부 공보 2025, NHSA, CSIP 2026, 조달 공고, 차이신, 텐센트, 베이징 데일리, 산둥대학, BC CRR, MDPI, Stanford; 환산 위안 7.1/달러; 투자 자문 아님.")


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
          <div class="tag-row"><span class="tag blue">Eldercare</span> <span class="tag amber">Policy</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Jan 1, 2027 &middot; Eldercare finance</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: MCA &middot; NHSA &middot; CSIP &middot; procurement filings &middot; trade press &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">1 January 2027</time><span class="meta-sep">&middot;</span><span>Eldercare</span></p>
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
  <div class="tag-row"><span class="tag teal">Pflegeroboter</span><span class="tag">1. Jan. 2027</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>67 Artikel auf Deutsch", "<p>68 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">1. Jan. 2027 &middot; Altenpflege-Finanzierung</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: MCA &middot; NHSA &middot; CSIP &middot; Beschaffungen &middot; Fachpresse</div>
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
            <p class="insight-meta"><time datetime="{DATE}">1. Januar 2027</time><span class="meta-sep">&middot;</span><span>Pflegeroboter</span></p>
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
          <div class="tag-row"><span class="tag blue">요양로봇</span> <span class="tag amber">2027.01.01</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("134편의 글", "135편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2027-01-01</div>
          <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: 민정부 · NHSA · CSIP · 조달 공고 · 업계 보도</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2027년 1월 1일</time><span class="meta-sep">&middot;</span><span>요양로봇</span></p>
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
    <description>China's eldercare robot market is about RMB9.1bn in 2025, but institutions and government programs buy; households lag. Subsidies cap RMB1,500&ndash;2,000/unit and LTC insurance pays services, not hardware.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
