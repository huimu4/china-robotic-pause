# -*- coding: utf-8 -*-
"""Wire china-raas-rental-showroom-factory into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-raas-rental-showroom-factory"
IMG = "assets/products/china-raas-rental-showroom-factory.webp"
DATE = "2026-12-30"
RSS = "Wed, 30 Dec 2026 15:00:00 +0000"

EN_TITLE = "China's robot-as-a-service boom is renting machines to galas and showrooms. The factory payroll hasn't changed hands"
DE_TITLE = "Chinas Robot-as-a-Service-Boom vermietet Maschinen für Galas und Messen. Der Fabriken-Lohnzettel ist noch nicht übergeben"
KO_TITLE = "중국 RaaS 붐은 갈회와 전시장에 로봇을 빌린다. 공장 인건비는 아직 넘어가지 않았다"

EN_DECK = ("China's 2025 rental market was about RMB 1bn (USD 141m), and most orders came from galas and showrooms. "
           "Even warehouse AMR leader Geek+ booked only 0.10% of H1 2025 revenue from RaaS; subsidies back equipment "
           "purchase, not the service that holds the asset.")
EN_EXCERPT = ("Rental capital funded platforms, channel networks and asset scheduling, not a proven factory payback "
              "model. Qingtianzu raised seven rounds at a RMB 7bn valuation; Geek+'s RaaS line shrank to 0.10% of "
              "revenue. Event order density pays the unit; factory hours have not yet cleared break-even.")
EN_ALT = "A split scene: a robot waving at a gala stage on one side, a quiet factory floor on the other, on a neutral studio background"
EN_NEWS = ("China's robot rental market was worth about RMB 1bn (roughly USD 141m) in 2025, by the estimate circulated "
           "by rental platforms and consultancy iiMedia, and more than half of orders came from the festive calendar: "
           "annual meetings, store openings, expos, weddings and birthday parties. A humanoid that fetched RMB "
           "10,000&ndash;20,000 a day in spring 2025 listed from RMB 1,796 a day with an engineer on JD's rental store "
           "by March 2026; a Unitree Go2 dog started at RMB 78 a day. The RaaS factory story hires a robot by the hour, "
           "keeps paying only while it works, and leaves uptime and maintenance to the operator; in China in 2025 the "
           "revenue that landed came mostly from gala rentals. The best-funded platform, Qingtianzu, launched in "
           "Shanghai on 22 December 2025 backed by AgiBot and Feikuo Technology and raised seven rounds through 2026: a "
           "Hillhouse-led seed in January, angel and angel+ totaling about RMB 100m at a RMB 3bn valuation in March, a "
           "Pre-A in April, A and A+ in May at a RMB 7bn unicorn valuation, and a seventh strategic round in November. "
           "By April 2026 it could schedule over 4,000 robots with nearly 400 city partners; its Spring Festival book "
           "exceeded 5,000 orders, up about 70% week on week. The capital funded platforms, channel networks and asset "
           "scheduling rather than a proven factory unit-economics model. The clearest counter-signal is Geek+ (HKEX: "
           "2590), the world's largest warehouse AMR maker: H1 2025 revenue RMB 1.0247bn, RaaS services RMB 1.072m, "
           "0.10% of revenue (RMB 3.767m in H1 2024); full-year 2025 other/RaaS RMB 2.463m against RMB 3.171bn total, "
           "and the segment is described in broker notes as a strategically shrinking trial tool. On the event side, a "
           "partner operator runs six robots, averages about ten orders a month at a RMB 2,500 average price and estimates "
           "a six-to-eight-month payback that includes platform subsidies and off-platform orders; festive orders were "
           "over 54% of the Qingtianzu Spring Festival book, entertainment and commercial marketing together 65%, "
           "first-time renters about 30%. Rents fell roughly 80% in a year while transport, setup, on-site engineer and "
           "safety costs behind a booking did not. The institutional gap: provincial 2025 renewal subsidies discount "
           "equipment finance leases that end in ownership &mdash; Henan and Jiangsu 2% of contract value plus 2% "
           "annualized interest capped at RMB 2m per company per year, Fujian RMB 2m+ leases up to three years at 2% "
           "capped at RMB 500k per project, Gansu 50% of SME lease interest at no more than 3% &mdash; not a "
           "provider-held RaaS service fee. Overseas benchmarks: indicative RaaS USD 8&ndash;15 per robot-hour; Formic "
           "from USD 8 an hour on three shifts, USD 25k annual saving per system, 98% renewal and 99.8% uptime "
           "(vendor-reported); a USD 120k tending cell breaks even near USD 8.50&ndash;10 an hour on two shifts and "
           "USD 17&ndash;20 on one. China's 2025 installed base was 354,200 industrial robots, 59% of global "
           "installations (IFR World Robotics 2026), most bought and integrated as projects; an industry estimate puts "
           "roughly four in ten deployed humanoids in entertainment or reception and about two in ten in factories. "
           "Figures are converted at RMB 7.1 to the dollar; event rental, industrial leasing and warehouse AMR service "
           "revenue are different calibres and are not merged; the 2026 RMB 10bn and USD 2.4bn&ndash;5.4bn forecasts "
           "are third-party estimates, not installed revenue. This analysis is based on public documents and is not "
           "investment advice.")

DE_DECK = ("Chinas Vermietmarkt 2025 lag bei rund 1 Mrd. Yuan (141 Mio. Dollar), die meisten Aufträge kamen von Galas "
           "und Messen. Selbst AMR-Führer Geek+ verbuchte 0,10% des Halbjahresumsatzes mit RaaS; die Subventionen "
           "stützen den Kauf, nicht den Dienst, der das Asset hält.")
DE_EXCERPT = ("Das Mietkapital finanzierte Plattformen, Kanalnetze und Asset-Scheduling, kein bewährtes Fabrik-"
              "Rückzahlmodell. Qingtianzu sammelte sieben Runden bei 7 Mrd. Yuan Bewertung; Geek+s RaaS-Linie schrumpfte "
              "auf 0,10% des Umsatzes. Event-Auftragsdichte trägt die Einheit, Fabrikstunden erreichen den Break-even "
              "noch nicht.")
DE_ALT = "Geteilte Szene: ein Roboter winkt auf einer Galabühne, daneben eine ruhige Fabrikhalle, neutraler Studiohintergrund"
DE_NEWS = ("Chinas Robotermarkt im Verleih belief sich 2025 auf rund 1 Mrd. Yuan (etwa 141 Mio. Dollar), nach der von "
           "Vermietplattformen und der Beratung iiMedia verbreiteten Schätzung; mehr als die Hälfte der Aufträge kam vom "
           "Festkalender: Jahresfeiern, Ladeneröffnungen, Messen, Hochzeiten und Geburtstage. Ein Humanoid, der im Frühjahr "
           "2025 10.000&ndash;20.000 Yuan pro Tag kostete, listete im JD-Vermietshop bis März 2026 ab 1.796 Yuan pro "
           "Tag mit Techniker; ein Unitree-Go2-Hund startete bei 78 Yuan pro Tag. Die Fabrik-RaaS-Geschichte mietet einen "
           "Roboter nach Stunden, zahlt nur während der Arbeit und überlässt Uptime und Wartung dem Betreiber; in China "
           "landete 2025 der tatsächlich vereinnahmte Ertrag vor allem mit Gala-Vermietung. Die am besten finanzierte "
           "Plattform Qingtianzu startete am 22. Dezember 2025 in Shanghai, getragen von AgiBot und Feikuo Technology, "
           "und sammelte sieben Runden bis 2026: ein von Hillhouse geführtes Seed im Januar, Angel und Angel+ mit rund "
           "100 Mio. Yuan bei 3 Mrd. Yuan Bewertung im März, Pre-A im April, A und A+ im Mai bei 7 Mrd. Yuan "
           "Einhorn-Bewertung, eine siebte strategische Runde im November. Bis April 2026 konnte sie über 4.000 Roboter "
           "mit rund 400 Stadtpartnern disponieren; das Frühlingsfest-Buch überschritt 5.000 Aufträge, plus etwa 70% "
           "Woche zu Woche. Das Kapital finanzierte Plattformen, Kanalnetze und Asset-Scheduling statt eines bewährten "
           "Fabrik-Unit-Economics-Modells. Das klarste Gegenzeichen ist Geek+ (HKEX: 2590), weltgrößter Lager-AMR-"
           "Hersteller: H1 2025 Umsatz 1,0247 Mrd. Yuan, RaaS 1,072 Mio. Yuan, 0,10% des Umsatzes (3,767 Mio. Yuan H1 "
           "2024); Gesamtjahr 2025 Sonstige/RaaS 2,463 Mio. Yuan bei 3,171 Mrd. Yuan Gesamt, das Segment wird in "
           "Broker-Notizen als strategisch schrumpfendes Trial-Instrument beschrieben. Auf der Event-Seite führt ein "
           "Partnerbetreiber sechs Roboter, durchschnittlich zehn Aufträge im Monat zu 2.500 Yuan Durchschnittspreis und "
           "schätzt einen Sechs- bis Achtmonats-Rückzahlzeitraum, der Plattformsubventionen und Aufträge außerhalb der "
           "Plattform einschließt; Festaufträge machten über 54% des Qingtianzu-Frühlingsfest-Buchs aus, Unterhaltung "
           "und Kommerzmarketing zusammen 65%, Erstmieter etwa 30%. Die Mieten fielen in einem Jahr um etwa 80%, während "
           "Transport, Aufbau, Vor-Ort-Techniker und Sicherheit hinter einer Buchung nicht sanken. Die institutionelle "
           "Lücke: provinzielle Erneuerungsbeihilfen 2025 vergünstigen Gerätefinanzierungsleasing, das in Eigentum "
           "endet &mdash; Henan und Jiangsu 2% des Vertragswerts plus 2% annualisiert, Deckel 2 Mio. Yuan je Unternehmen "
           "und Jahr; Fujian 2 Mio. Yuan+ Leasing bis drei Jahre zu 2%, Deckel 500k Yuan je Projekt; Gansu 50% der "
           "KMU-Leasingzinsen bei höchstens 3% &mdash; nicht eine vom Anbieter gehaltene RaaS-Dienstgebühr. Auslands-"
           "Benchmarks: Richtwert RaaS 8&ndash;15 Dollar je Roboterstunde; Formic ab 8 Dollar/Stunde im Dreischichtbetrieb, "
           "25.000 Dollar Jahresersparnis je System, 98% Verlängerung und 99,8% Uptime (vendor-reported); eine 120k-Dollar-"
           "Zelle erreicht den Break-even nahe 8,50&ndash;10 Dollar/Stunde in zwei Schichten und 17&ndash;20 in einer. "
           "Chinas Installationsbestand 2025 betrug 354.200 Industrieroboter, 59% der Weltinstallationen (IFR World "
           "Robotics 2026), die meisten als Projekte gekauft und integriert; eine Branchenschätzung setzt rund vier von "
           "zehn Humanoide in Unterhaltung oder Empfang und etwa zwei von zehn in Fabriken. Umrechnung 7,1 Yuan je "
           "Dollar; Event-Vermietung, Industrieleasing und Lager-AMR-Serviceumsatz sind verschiedene Kaliber und werden "
           "nicht zusammengeführt; die 2026er Prognosen über 10 Mrd. Yuan und 2,4&ndash;5,4 Mrd. Dollar sind "
           "Drittschätzungen, kein installierter Umsatz. Diese Analyse beruht auf öffentlichen Dokumenten und ist keine "
           "Anlageberatung.")

KO_DECK = ("2025 중국 임대 시장은 약 10억 위안(1억 4,100만 달러), 주문 대부분이 갈회·전시장에서 나왔다. 창고 AMR 1위 지지아조차 상반기 매출의 0.10%만 RaaS에서 올렸고, 보조금은 장비 구매를 밀어준다.")
KO_EXCERPT = ("임대 자본은 플랫폼·채널망·자산 스케줄링에 갔고, 증명된 공장 회수 모델은 아니다. 칭톈쭤는 70억 위안 기업가치에 일곱 라운드를 거쳤고, 지지아 RaaS는 매출 0.10%로 줄었다. 이벤트 밀도가 단위를 메우고 공장 시간은 아직 손익분기점을 못 넘었다.")
KO_ALT = "갈회 무대에서 손을 흔드는 로봇과 조용한 공장 바닥으로 나뉜 장면, 중립 스튜디오 배경"
KO_NEWS = ("2025년 중국 로봇 임대 시장은 약 10억 위안(약 1억 4,100만 달러)으로, 주문 절반 이상이 축제 일정—연말 회식·매장 오픈·전시회·결혼식·생일 파티—에서 나왔다. 2025년 봄 하루 1만~2만 위안을 받던 휴머노이드는 2026년 3월 제이디 임대 숍에서 엔지니어 포함 하루 1,796위안부터, 유니트리 Go2 강아지는 78위안부터 목록에 올랐다. RaaS 공장 스토리는 시간당 로봇을 빌려 가동하는 동안만 지불하고 가동률·유지보수를 운영사에 맡긴다. 하지만 2025년 중국에서 실제 잡힌 수입은 공장 인건비가 아니라 갈회 대여에서 나왔다. 가장 자금을 많이 받은 칭톈쭤는 즈위안·페이쿠어 기반으로 2025년 12월 22일 상하이에서 출범해 2026년 일곱 라운드를 거쳤다: 1월 힐하우스 주도 시드, 3월 엔젤·엔젤+ 합산 약 1억 위안(기업가치 30억), 4월 Pre-A, 5월 A·A+(기업가치 70억 위안 유니콘), 11월 일곱 번째 전략 라운드. 4월 기준 4,000대 이상을 스케줄링하고 도시 파트너 약 400명을 묶었고, 춘제 장부는 5,000건을 넘겨 전주比 약 70% 올랐다. 자금은 증명된 공장 단위 경제 모델이 아니라 플랫폼·채널망·자산 스케줄링으로 흘렀다. 가장 명확한 반신호는 글로벌 1위 창고 AMR 업체 지지아(Geek+, HKEX: 2590)다. 2025 상반기 매출 10.247억 위안, RaaS 107.2만 위안(0.10%, 2024 상반기 376.7만 위안); 연간 2025 기타/RaaS 246.3만 위안, 총 31.71억 위안이며 증권 노트상 시험 홍보용 도구로 전략 축소 중이다. 이벤트 측면에서 파트너 운영자는 로봇 6대로 한 달 약 10건, 평균 2,500위안을 받고 6~8개월 회수를 추정하는데, 이 수치에는 플랫폼 보조금과 플랫폼 밖 주문이 포함된다. 칭톈쭤 춘제 장부에서 축제 주문은 54% 초과, 공연+상업 마케팅 65%, 첫 임대 고객 약 30%였다. 1년 사이 임대료는 약 80% 떨어졌지만 운송·설치·현장 엔지니어·안전 비용은 내려가지 않았다. 제도적 틈: 2025년 성별 설비 갱신 보조금은 소유권으로 끝나는 금융 리스를 할인한다—허난·장쑤 계약금액 2%+연 2%, 기업당 연 200만 위안 한도; 푸젠 200만 위안 이상 최장 3년 연 2%, 프로젝트당 연 50만 위안; 간쑤 중소기업 리스 이자 50%, 금리 3% 이하—공급사가 자산을 보유한 RaaS 서비스료는 아니다. 해외 벤치마크: RaaS 8~15달러/로봇시간; 포므크 삼교대 8달러/시간부터, 시스템당 연 2.5만 달러 절약, 갱신 98%·가동률 99.8%(공급사 보고); 12만 달러 셀은 이교대 8.50~10달러, 단교대 17~20달러에서 손익분기점을 넘는다. IFR World Robotics 2026 기준 2025 중국 설치는 35.42만 대(전 세계 59%)로 대부분 프로젝트로 사서 통합됐고, 업계 추정은 투입 휴머노이드 약 4할이 엔터테인먼트·접객, 약 2할이 공장이다. 환산은 위안 7.1=1달러; 이벤트 대여·공업 리스·창고 AMR 서비스는 다른 계층으로 합치지 않으며, 2026년 100억 위안·24~54억 달러 예측은 제3자 추정이지 설치 매출이 아니다. 본 분석은 공개 문서 기반이며 투자 조언이 아니다.")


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
          <div class="tag-row"><span class="tag blue">RaaS</span> <span class="tag amber">Rental</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 30, 2026 &middot; RaaS</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">China's robot-as-a-service boom is renting machines to galas and showrooms. The factory payroll hasn't changed hands</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: platform filings &middot; Geek+ HKEX reports &middot; broker notes &middot; provincial subsidy rules &middot; IFR &middot; National Bureau of Statistics &middot; Formic &middot; trade press &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">30 December 2026</time><span class="meta-sep">&middot;</span><span>RaaS</span></p>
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
  <div class="tag-row"><span class="tag teal">RaaS</span><span class="tag">30. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>60 Artikel auf Deutsch", "<p>61 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">30. Dez. 2026 &middot; RaaS</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">Chinas Robot-as-a-Service-Boom vermietet Maschinen für Galas und Messen. Der Fabriken-Lohnzettel ist noch nicht übergeben</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: Plattformangaben &middot; Geek+-HKEX-Berichte &middot; Broker-Notizen &middot; Provinzielle Förderregeln &middot; IFR &middot; Statistikamt &middot; Formic &middot; Fachpresse</div>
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
            <p class="insight-meta"><time datetime="{DATE}">30. Dezember 2026</time><span class="meta-sep">&middot;</span><span>RaaS</span></p>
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
          <div class="tag-row"><span class="tag blue">RaaS</span> <span class="tag amber">2026.12.30</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("127편의 글", "128편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-30</div>
          <h3><a href="{SLUG}.html">중국 RaaS 붐은 갈회와 전시장에 로봇을 빌린다. 공장 인건비는 아직 넘어가지 않았다</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: 플랫폼 공시 · 지지아 HKEX 보고 · 증권사 노트 · 성별 보조금 규정 · IFR · 국가통계국 · 포므크 · 업계 보도</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 30일</time><span class="meta-sep">&middot;</span><span>RaaS</span></p>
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
    <description>China's 2025 rental market was about RMB 1bn (USD 141m), mostly gala and showroom bookings. Qingtianzu raised seven rounds at a RMB 7bn valuation; Geek+ booked only 0.10% of H1 2025 revenue from RaaS. Subsidies back equipment purchase, not the service that keeps the asset; event order density pays the unit, factory hours have not cleared break-even.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
