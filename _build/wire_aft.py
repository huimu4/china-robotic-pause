# -*- coding: utf-8 -*-
"""Wire robot-aftermarket-spare-parts-margin into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "robot-aftermarket-spare-parts-margin"
IMG = "assets/products/robot-aftermarket-spare-parts-margin.webp"
DATE = "2027-01-02"
RSS = "Sat, 02 Jan 2027 08:10:00 +0000"

EN_TITLE = "Spare Parts and Repair Out-earn New Robot Arms: Why Chinese OEMs Still Hide the Aftermarket Inside Project Margins"
DE_TITLE = "Ersatzteile und Wartung verdienen mehr als neue Roboterarme: Warum chinesische Hersteller das Aftermarket noch verstecken"
KO_TITLE = "부품과 수리가 신규 로봇 암보다 이익이 크다: 중국 OEM이 애프터마켓을 아직 숨기는 이유"

EN_DECK = ("A 96-line UR cobot parts catalog lists a UR5e at US$39,083; controller plus pendant "
           "US$13,327, median SKU US$4,380. Aftermarket parts and service carry 30&ndash;50% gross "
           "margin against 10&ndash;20% on new machines. Chinese OEMs still book the service layer "
           "inside project-system margin.")
EN_EXCERPT = ("Spare parts and repair earn more than new robot arms: aftermarket services run about "
              "2.5&times; the operating margin of new equipment, with parts marked 2.5&times; to 30&times; "
              "cost by how proprietary they are. China's 2.03m installed robots pay the parts and repair "
              "bills; FANUC reports service at 16.5% of group sales, Komatsu's aftermarket ratio reached 51%. "
              "Estun and Step Beyond do not break out a service segment; the aftermarket stays hidden inside "
              "project margin.")
EN_ALT = "Robot aftermarket split: a robotic arm on one side, a tray of spare joints, controller and teach pendant on the other, service-contract and margin nodes between them, neutral flat editorial illustration, deep blue and off-white"
EN_NEWS = ("A line-by-line catalog of 96 Universal Robots cobot spare parts (dealer list prices, Sep 2026) puts a "
           "UR5e at about US$39,083. One controller box plus teach pendant reaches US$13,327, or 30.6&ndash;34.1% "
           "of the whole arm; the median spare SKU is US$4,380; a CB5.5 controller alone is US$9,862 (25.2% of the "
           "arm), a Size-5 joint US$9,878. Only 32 of 96 SKUs sit under US$500 and 18 under US$200; seals run "
           "US$143, the CR2450 battery US$17. Refurbished B-stock joints save only about a fifth rather than half, "
           "with discounts from 5.3% (Size-1 elbow) to 30.2% (Size-3 elbow). Industry aftermarket benchmarks bracket "
           "margin: new equipment gross margin 10&ndash;20% (15&ndash;25% broader B2B manufacturing) versus "
           "30&ndash;50% for spare parts; aftermarket services earn about 2.5&times; the operating margin of new "
           "equipment, and 40&ndash;50% of some manufacturers' profit already comes from services. Markups layer by "
           "part type: commodity standard parts about 2.5&times; cost, simple proprietary 3&ndash;5&times;, fully "
           "proprietary own-designed parts 10&ndash;30&times;; about 73% of parts SKUs are estimated mispriced, and "
           "the independent aftermarket grows over 9% a year. Maintenance contracts resolve into three tiers: spot "
           "response (call-out and labor, parts quoted each time), annual inspection only, and full maintenance "
           "bundling inspection, defined parts and labor. The demand base is the installed fleet, not this year's "
           "sales. IFR World Robotics 2026: China ended 2024 with 2,027,000 operational industrial robots (+15.5%) "
           "and installed 354,226 units in 2025 (+20%); global stock 5,079,078, global installations 603,307. Other "
           "trackers use a different caliber: MIR 2025 China sales 334,000 (+13.6%), base past 2m, domestic share "
           "above 54%; GGII 2025 output 773,100 (+28%), sales 342,600 (+13.50%); China Machinery Federation 2025 "
           "sales 361,000, 59% of global market. Production, sales, installations and stock are separate series and "
           "are not summed. Mature-market reference: construction and mining equipment run about two-thirds of profit "
           "from aftermarket, one-third from new machines; Chinese industry operating profit is about 36% aftermarket "
           "against 67% in Europe and the US; Komatsu's aftermarket revenue ratio rose 33% (2010) to 51% (2024). New "
           "machines gross 30&ndash;35%; overseas repair/service terminal margin 50&ndash;60%, overseas parts "
           "45&ndash;50%; related-party transfer pricing leaves reported Chinese parts margin near 20% before a "
           "6%-of-turnover commission model. Sany Heavy Equipment International booked maintenance services and "
           "other RMB207.96m in H1 2026; Tongli parts and repair service RMB271m (+97.39%), about 75% of full-year "
           "2025. Robot incumbents: FANUC reports service at 16.5% of group business, 280-plus locations and 2,300-plus "
           "staff across 100-plus countries, H1 FY2027 service sales JPY76.214bn (+12.7%) around a one-million-unit "
           "base; repair factory 460-plus test equipment, 13,000-plus repair types, parts warehouse 17,000 part "
           "numbers over 2m parts. ABB runs annual flat-rate maintenance contracts and reports 12,000-plus cumulative "
           "remanufactured robots; robotics division about US$2.3bn 2024 revenue at 12.1% EBITA, sold to SoftBank at "
           "US$5.375bn EV in October 2025, EU cleared March 2026. Yaskawa robotics H1 FY111 revenue JPY118.44bn "
           "(&minus;0.7%), operating profit JPY5.974bn (&minus;43.3%). In China, third-party shops cover cables, "
           "capacitors and motors only; the lower control system and encrypted chips stay with the maker. Listed "
           "Chinese OEMs do not break out a service or parts segment: Estun 2025 revenue RMB4.888bn, 29.45% gross "
           "margin; H1 2026 revenue RMB2.578bn (+1.14%), net profit RMB161.3m; Step Beyond H1 2026 revenue "
           "RMB1.891bn (+15.00%), non-GAAP net loss RMB33.55m, 17.87% gross margin. Aftermarket revenue, share and "
           "margin for Chinese OEMs are not disclosed and are not estimated. Caliber: dealer list prices are not "
           "transaction prices; B-stock is a separate grade; aftermarket, segment and commission-on-turnover margins "
           "are different layers; rental-market figures are separate from maintenance and repair. RMB7.1 to the "
           "dollar; public-document analysis, not investment advice.")

DE_DECK = ("Eine 96-teilige UR-Cobot-Teileliste listet eine UR5e mit US$39.083; Controller plus Pendant "
           "US$13.327, mittleres SKU US$4.380. Ersatzteile und Service tragen 30&ndash;50% Bruttomarge gegen "
           "10&ndash;20% auf Neugeräten. Chinesische OEMs buchen die Service-Ebene noch in der Projektmarge.")
DE_EXCERPT = ("Ersatzteile und Reparatur verdienen mehr als neue Roboterarme: Services laufen etwa auf "
              "2,5&times; der Betriebsmarge neuer Maschinen, Teile werden nach Eigentumsgrad 2,5&times; bis 30&times; "
              "Kosten aufgeschlagen. Chinas 2,03 Mio. installierte Roboter bezahlen die Teile- und Reparaturrechnung; "
              "FANUC meldet Service mit 16,5% des Gruppenumsatzes, Komatsu erreicht 51% Aftermarket-Quote. Estun und "
              "Step Beyond weisen kein Dienstleistungssegment aus; das Aftermarket bleibt in der Projektmarge verborgen.")
DE_ALT = "Roboter-Aftermarket aufgeteilt: Roboterarm auf der einen, Tray mit Gelenken, Controller und Pendant auf der anderen Seite, Servicevertrag- und Margin-Knoten dazwischen, neutrale flache Editorial-Illustration, tiefblau und off-White"
DE_NEWS = ("Eine zeilenweise Katalogisierung von 96 Universal-Robotics-Cobot-Ersatzteilen (Händler-Listenpreise, Sep 2026) "
           "setzt eine UR5e mit etwa US$39.083 an. Controllerbox plus Teach-Pendant erreichen US$13.327, 30,6&ndash;34,1% "
           "des Armes; mittleres SKU US$4.380; CB5.5-Controller allein US$9.862 (25,2% des Armes), ein Größ-5-Gelenk "
           "US$9.878. Nur 32 von 96 SKUs liegen unter US$500, 18 unter US$200; Dichtungen US$143, CR2450-Batterie US$17. "
           "Generalüberholte B-Ware-Gelenke sparen nur etwa ein Fünftel statt der Hälfte, Rabatte von 5,3% (Größ-1-"
           "Ellbogen) bis 30,2% (Größ-3-Ellbogen). Benchmarks: Neugeräte-Bruttomarge 10&ndash;20% (15&ndash;25% breitere "
           "B2B-Fertigung), Ersatzteile 30&ndash;50%; Services erzielen etwa die 2,5-fache Betriebsmarge neuer Maschinen, "
           "40&ndash;50% des Gewinns mancher Hersteller stammen bereits aus Services. Aufschläge: Standardteile rund "
           "2,5&times; Kosten, einfache proprietäre 3&ndash;5&times;, voll proprietäre 10&ndash;30&times;; etwa 73% der "
           "SKUs gelten als falsch bepreist, das unabhängige Aftermarket wächst über 9% jährlich. Drei Wartungsstufen: "
           "Störungseinsatz (Abruf und Arbeit, Teile je Einsatz), Inspektion allein, Vollwartung mit Bündelung. "
           "Nachfragebasis ist der installierte Bestand, nicht der Jahresabsatz. IFR World Robotics 2026: China Ende 2024 "
           "2.027.000 betriebene Roboter (+15,5%), 2025 Installationen 354.226 (+20%); Weltbestand 5.079.078, Welt-"
           "installationen 603.307. Andere Kaliber: MIR 2025 China-Absatz 334.000 (+13,6%), Bestand über 2m, Inlandsanteil "
           "über 54%; GGII 2025 Produktion 773.100 (+28%), Absatz 342.600 (+13,50%); Maschinenbauverband 2025 Absatz "
           "361.000, 59% des Weltmarkts. Produktion, Absatz, Installationen und Bestand sind getrennte Reihen und werden "
           "nicht summiert. Reifmarkt-Referenz: Bau- und Bergbauausrüstung etwa zwei Drittel Gewinn Aftermarket, ein Drittel "
           "Neugerät; chinesischer Betriebsgewinn etwa 36% Aftermarket gegen 67% Europa/USA; Komatsu Aftermarket-Quote 33% "
           "(2010) auf 51% (2024). Neue Maschinen 30&ndash;35% Marge; Ausland Reparatur/Service 50&ndash;60%, Auslandsteile "
           "45&ndash;50%; verbundene Verrechnung lässt chinesische Teile-Marge nahe 20% vor dem 6%-Umsatz-Kommissionsmodell. "
           "Sany Heavy Equipment International buchte Wartung und sonstige RMB207,96m im H1 2026; Tongli Teile und Reparatur "
           "RMB271m (+97,39%), etwa 75% des Jahres 2025. Robot-Inkumbenten: FANUC Service 16,5% des Konzerns, 280-plus "
           "Standorte, 2.300-plus Mitarbeiter in 100-plus Ländern, H1 FY2027 Serviceumsatz JPY762,14 Mrd. (+12,7%) um "
           "1-Millionen-Bestand; Reparaturwerk 460-plus Prüfgeräte, 13.000-plus Reparaturarten, Lager 17.000 Nummern über "
           "2 Millionen Teile. ABB betreibt jährliche Pauschal-Wartungsverträge, 12.000-plus kumulierte remanufactured "
           "Roboter; Robotik etwa US$2,3 Mrd. 2024, EBITA 12,1%, SoftBank-Verkauf US$5,375 Mrd. EV Oktober 2025, EU "
           "März 2026 freigegeben. Yaskawa Robotik H1 FY111 Umsatz JPY118,44 Mrd. (&minus;0,7%), Betriebsergebnis JPY5,974 "
           "Mrd. (&minus;43,3%). In China decken Dritte Kabel, Kondensatoren, Motoren ab; Kontrollsystem und verschlüsselte "
           "Chips bleiben beim Hersteller. Chinesische OEMs weisen kein Dienstleistungs- oder Teilesegment aus: Estun 2025 "
           "Umsatz RMB4,888 Mrd., 29,45% Bruttomarge; H1 2026 RMB2,578 Mrd. (+1,14%), Nettogewinn RMB161,3m; Step Beyond "
           "H1 2026 RMB1,891 Mrd. (+15,00%), Non-GAAP-Verlust RMB33,55m, 17,87% Marge. Aftermarket-Erlös, Anteil und "
           "Marge chinesischer OEMs sind nicht offengelegt und werden nicht geschätzt. Kaliber: Listenpreise keine "
           "Transaktionspreise, B-Ware separate Güteklasse; Aftermarket-, Segment- und Kommissions-Marge verschiedene "
           "Ebenen; Leasingzahlen getrennt von Wartung/Reparatur. RMB7,1 zum Dollar; öffentliche Analyse, keine "
           "Anlageberatung.")

KO_DECK = ("UR 협동로봇 부품 96개 목록은 UR5e를 US$39,083, 컨트롤러+펜던트 US$13,327, 중간 SKU "
           "US$4,380으로 냅니다. 부품·서비스는 신규 장비 10~20%에 견줘 30~50% 총마진을 올립니다. "
           "중국 OEM은 서비스 층위를 아직 프로젝트 시스템 마진에 묻어둡니다.")
KO_EXCERPT = ("부품과 수리가 신규 로봇 암보다 이익이 큽니다. 서비스는 신규 장비 영업마진의 약 2.5배, 부품은 "
              "독자성에 따라 원가 2.5배~30배로 마크업됩니다. 중국 203만 대 설치 기반이 비용을 대고, FANUC는 "
              "서비스를 그룹 매출 16.5%로 보고하며 Komatsu 애프터마켓 비중은 51%에 달합니다. Estun, Step Beyond는 "
              "서비스 부문을 분리 공개하지 않습니다.")
KO_ALT = "로봇 애프터마켓 분할: 한쪽 로봇 암, 다른쪽 조인트·컨트롤러·펜던트 트레이, 사이 서비스 계약·마진 노드, 중립 플랫 편집 삽화, 짙은 파랑·미색"
KO_NEWS = ("UR 협동로봇 부품 96개 라인 목록(딜러 리스트 가격, 2026년 9월)은 UR5e를 약 US$39,083으로 냅니다. 컨트롤러 "
           "박스+티치 펜던트는 US$13,327(암의 30.6~34.1%), 중간 SKU US$4,380, CB5.5 컨트롤러 단독 US$9,862(25.2%), "
           "크기 5 조인트 US$9,878입니다. 96개 중 US$500 미만 32개, US$200 미만 18개; 실링 US$143, CR2450 배터리 "
           "US$17입니다. 재제조 B급 조인트는 절반이 아니라 약 5분의 1만 절감, 할인 5.3%(크기 1 팔꿈치)~30.2%(크기 3 "
           "팔꿈치)입니다. 벤치마크: 신규 장비 총마진 10~20%, 부품 30~50%; 서비스 영업마진은 신규 장비 약 2.5배, 일부 "
           "제조사 이익 40~50%가 이미 서비스에서 납니다. 마크업은 표준품 2.5배, 단순 전용품 3~5배, 완전 전용품 "
           "10~30배; 부품 SKU 약 73%가 잘못 책정됐다는 추정이며 독립 애프터마켓은 연 9% 이상 성장합니다. 정비 계약은 "
           "호출 대응, 연간 점검만, 종합 정비 세 단계입니다. 수요 기반은 연간 판매가 아니라 설치 플릿입니다. IFR "
           "World Robotics 2026: 중국 2024 말 운영 로봇 2,027,000대(+15.5%), 2025 설치 354,226대(+20%); 세계 재고 "
           "5,079,078, 세계 설치 603,307입니다. 다른 조사는 별도 칼리버: MIR 2025 중국 판매 334,000(+13.6%), 재고 "
           "200만 돌파, 국산 54% 이상; GGII 2025 생산 773,100(+28%), 판매 342,600(+13.50%); 기계공업연합회 2025 판매 "
           "361,000, 세계 59%. 생산·판매·설치·재고는 별도 시계열로 합산하지 않습니다. 성숙 시장 참고: 건설·광산 "
           "장비는 이익 약 3분의 2가 애프터마켓, 3분의 1이 신규; 중국 영업이익 약 36% 애프터마켓 대비 유럽·미국 67%; "
           "Komatsu 애프터마켓 비중 33%(2010)→51%(2024). 신규 장비 30~35% 마진, 해외 수리·서비스 50~60%, 해외 부품 "
           "45~50%; 연관 이전가격下 중국 부품 마진은 약 20%, 매출 기준 6% 커미션 모델 전환. Sany Heavy Equipment "
           "International는 2026 상반기 정비 서비스 및 기타 RMB2.0796억을 계상; Tongli 부품·수리 RMB2.71억(+97.39%), "
           "2025년 연간 약 75%. 로봇 인컴번트: FANUC는 서비스를 그룹 16.5%로 보고, 100개국 이상 280+ 거점·2,300+ 인력, "
           "FY2027 상반기 서비스 매출 JPY762.14억(+12.7%), 100만 대 기반; 수리 공장 시험 장비 460+, 수리 유형 13,000+, "
           "부품 창고 17,000 번호·200만 부품. ABB는 연간 정액제 정비 계약, 재제조 로봇 누적 12,000+; 로보틱스 2024 약 "
           "US$23억, EBITA 12.1%, 2025년 10월 SoftBank에 US$53.75억 EV 매각, 2026년 3월 EU 승인. Yaskawa 로보틱스 "
           "FY111 상반기 매출 JPY1,184.4억(-0.7%), 영업이익 JPY59.74억(-43.3%). 중국 제3 수리점은 케이블·커패시터·모터만 "
           "커버하고 제어 시스템·암호화 칩은 제조사 보유입니다. 중국 상장 OEM은 서비스·부품 부문을 분리 공개하지 않습니다: "
           "Estun 2025 매출 RMB48.88억, 총마진 29.45%; 2026 상반기 RMB25.78억(+1.14%), 순이익 RMB1.613억; Step Beyond "
           "2026 상반기 RMB18.91억(+15.00%), 비GAAP 순손실 RMB3,355만, 총마진 17.87%. 중국 OEM 애프터마켓 매출·비중·마진은 "
           "미공개이며 추정하지 않습니다. 칼리버: 리스트 가격은 실거래가 아님, B급은 별도 등급; 애프터마켓·부문·커미션 "
           "마진은 다른 층위; 리스 시장은 정비·수리와 별도 칼리버. RMB7.1/달러; 공개 문서 기반 분석, 투자 자문 아님.")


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
          <div class="tag-row"><span class="tag blue">Aftermarket</span> <span class="tag amber">Service</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Jan 2, 2027 &middot; Aftermarket</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: dealer catalogs &middot; aftermarket benchmarks &middot; brokerages &middot; listed-company disclosures &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2 January 2027</time><span class="meta-sep">&middot;</span><span>Aftermarket &amp; Service</span></p>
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
  <div class="tag-row"><span class="tag teal">Aftermarket &amp; Service</span><span class="tag">2. Jan. 2027</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>71 Artikel auf Deutsch", "<p>72 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">2. Jan. 2027 &middot; Aftermarket</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: Händlerkataloge &middot; Aftermarket-Benchmarks &middot; Brokerage &middot; Börsenberichte</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2. Januar 2027</time><span class="meta-sep">&middot;</span><span>Aftermarket &amp; Service</span></p>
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
          <div class="tag-row"><span class="tag blue">애프터마켓</span> <span class="tag amber">2027.01.02</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("138편의 글", "139편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2027-01-02</div>
          <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: 딜러 카탈로그 · 애프터마켓 벤치마크 · 증권가 · 상장사 공시</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2027년 1월 2일</time><span class="meta-sep">&middot;</span><span>애프터마켓·서비스</span></p>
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
    <description>UR cobot parts catalog lists a UR5e at US$39,083; aftermarket parts and service run 30-50% gross margin against 10-20% on new machines, services about 2.5x the new-equipment operating margin. China's 2.03m installed robots pay the bills; FANUC service is 16.5% of group sales, Komatsu aftermarket ratio 51%. Chinese listed OEMs still book service inside project-system margin and do not break out a service segment.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
