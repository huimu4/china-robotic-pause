# -*- coding: utf-8 -*-
"""Wire china-humanoid-oem-gross-margin into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-humanoid-oem-gross-margin"
IMG = "assets/products/china-humanoid-oem-gross-margin.webp"
DATE = "2027-01-01"
RSS = "Fri, 01 Jan 2027 01:20:00 +0000"

EN_TITLE = "Chinese Humanoid OEMs: Gross Margins Look Fine, Net Profit Is Mostly Negative"
DE_TITLE = "Chinas Humanoid-OEMs: Bruttomarge solide, Nettoergebnis meist negativ"
KO_TITLE = "중국 휴머노이드 OEM: 총마진은 괜찮고, 순이익은 대부분 적자"

EN_DECK = ("Unitree keeps a 63.18% humanoid segment margin but per-unit gross profit fell 42% in 2025; "
           "UBTECH moved 1,079 full-size humanoids at 54.6% and still lost RMB790m. Dobot held 46.1% "
           "and lost RMB83.5m. R&D, sales and management eat the hardware margin; the BOM falls fast, "
           "the price falls faster.")
EN_EXCERPT = ("Unitree sold 5,215 humanoids in 2025 at RMB166,400 with a 63.18% segment gross margin, yet "
              "per-unit gross profit dropped 42% year on year. UBTECH's 1,079 full-size humanoids ran at "
              "54.6% segment margin but the company still lost RMB790m; Dobot held 46.1% and lost RMB83.5m. "
              "The high reported margins rest on small-batch scarcity, high-price models and research-education "
              "customers; as volume scales, ASP and per-unit margin slide and operating costs absorb the profit.")
EN_ALT = "An OEM balance sheet split into gross margin and net profit lines, humanoid robots and actuator parts in the background, price and margin charts, neutral flat editorial illustration"
EN_NEWS = ("China's listed humanoid OEMs report healthy gross margins but mostly negative net results in 2025. "
           "Unitree (688836.SH) booked RMB1.699bn revenue (US$239m) at a 60.44% blended gross margin, with the "
           "humanoid segment at 63.18%; net profit RMB278m, non-GAAP RMB590.8m. It sold 5,215 humanoids (5,511 "
           "shipped) at an RMB166,400 ASP, but per-unit gross profit fell from RMB180,400 to RMB105,100, about "
           "42% down; humanoid margin slid from 87.67% (2023) to 69.26% (2024) to 63.18% (2025), and the "
           "blended margin was down to 54.02% across the first three quarters of 2026. UBTECH (9880.HK) revenue "
           "RMB2.001bn, blended gross margin 37.7%, but the 1,079 full-size humanoids ran at a 54.6% segment "
           "margin with segment gross profit RMB448m; net loss RMB790m, attributable RMB703m. R&D RMB507m "
           "(25.4% of revenue), selling RMB471m (23.5%), management RMB336m (16.8%) together consume the RMB754m "
           "gross profit; cash held near RMB4.9bn after three H-share placements about HK$6.5bn. Dobot (2432.HK) "
           "revenue RMB492.2m at 46.1% gross margin, net loss RMB83.5m, R&D RMB115m up 59.7%; embodied "
           "intelligent robots were only RMB200.4m, 4.1% of revenue; cash about RMB2.4bn after two placements "
           "about HK$1.8bn. Unlisted peers' reported margins: Deep Robotics 52.83%, Leju 40.78%, five-company "
           "average 44.44%; AgiBot's gross margin is undisclosed. Caliber notes: sales, shipments and paid "
           "deployments are counted on different revenue-recognition dates; full-size and mid-size humanoids are "
           "not comparable SKUs; broker BOM ranges are teardown estimates, not audited factory costs. On the cost "
           "curve, China-supply-chain BOM is estimated about US$46k per unit versus about US$131k without; Chinese "
           "average humanoid price fell from above RMB500k in 2023 to about RMB160k by mid-2025, near 72% "
           "compression. Localization: motor and motion control above 85%, six-axis force sensors about 55%, "
           "harmonic reducers just past 50%, planetary roller screws about 28.7%. Mainstream embodied price "
           "RMB150k&ndash;350k; annual operating cost RMB70k&ndash;150k. A 2026 Morgan Stanley survey: 72% of "
           "prospective buyers want a unit under RMB100k (53% in 2025), 82% require payback within three years, "
           "average 26-month horizon, only 18% satisfied with current products, down five points. AgiBot (Zhiyuan) "
           "grew revenue from about RMB300k (2023) to RMB60m (2024), RMB1.05bn (2025), nearly RMB2.0bn in H1 "
           "2026; valuation above RMB60bn, about 57x 2025 PS, about 15x annualized H1 2026; gross margin not "
           "public. H1 2026 humanoid financing reached RMB44.5bn, above the prior full year. Sources: listed "
           "annual reports and prospectuses, HKEX/SSE filings, Huxiu, Everbright Securities, Everbright, MIR, "
           "Counterpoint, IDC, Morgan Stanley, Goldman Sachs, trade press; RMB7.1 to the dollar; not investment "
           "advice.")

DE_DECK = ("Unitree hält eine Humanoid-Segmentmarge von 63,18%, doch der Bruttogewinn pro Gerät sank 2025 um "
           "42%; UBTECH bewegte 1.079 vollgroße Humanoide bei 54,6% und verlor trotzdem RMB790 Mio. Dobot "
           "hielt 46,1% und verlor RMB83,5 Mio. F&E, Vertrieb und Verwaltung zehren an der Hardware-Marge; BOM "
           "fällt schnell, Preis fällt schneller.")
DE_EXCERPT = ("Unitree verkaufte 2025 5.215 Humanoide zu RMB166.400 mit 63,18% Segment-Bruttomarge, doch der "
               "Bruttogewinn pro Gerät sank um 42% im Jahresvergleich. UBTECHs 1.079 vollgroße Humanoide lagen "
               "bei 54,6% Segmentmarge, das Unternehmen verlor trotzdem RMB790 Mio.; Dobot hielt 46,1% und verlor "
               "RMB83,5 Mio. Die hohen Margen ruhen auf Kleinserien-Knappheit, teuren Modellen und "
               "Bildungs-/Forschungskunden; mit dem Volumen rutschen ASP und Stückmarge, Betriebskosten absorbieren "
               "den Gewinn.")
DE_ALT = "Eine OEM-Bilanz aufgeteilt in Bruttomarge- und Nettogewinn-Zeile, Humanoide und Aktuator-Bauteile im Hintergrund, Preis- und Margendiagramme, neutrale flache Editorial-Illustration"
DE_NEWS = ("Chinas börsennotierte Humanoid-OEMs weisen 2025 solide Bruttomargen, aber meist negatives Nettoergebnis "
           "aus. Unitree (688836.SH) verbuchte RMB1,699 Mrd. Umsatz (US$239 Mio.) bei 60,44% kombinierter "
           "Bruttomarge, das Humanoid-Segment bei 63,18%; Nettogewinn RMB278 Mio., non-GAAP RMB590,8 Mio. Es "
           "verkaufte 5.215 Humanoide (5.511 ausgeliefert) zu einem ASP von RMB166.400, doch der Bruttogewinn "
           "pro Gerät sank von RMB180.400 auf RMB105.100, etwa 42% weniger; die Humanoid-Marge glitt von 87,67% "
           "(2023) über 69,26% (2024) auf 63,18% (2025), die kombinierte Marge lag in den ersten drei Quartalen "
           "2026 bei 54,02%. UBTECH (9880.HK) Umsatz RMB2,001 Mrd., kombinierte Bruttomarge 37,7%, die 1.079 "
           "vollgroßen Humanoide liefen bei 54,6% Segmentmarge mit Segment-Bruttogewinn RMB448 Mio.; Nettoverlust "
           "RMB790 Mio., anteilig RMB703 Mio. F&E RMB507 Mio. (25,4% des Umsatzes), Vertrieb RMB471 Mio. "
           "(23,5%), Verwaltung RMB336 Mio. (16,8%) zehren zusammen den Bruttogewinn von RMB754 Mio. auf; Cash "
           "nahe RMB4,9 Mrd. nach drei H-Aktien-Platzierungen etwa HK$6,5 Mrd. Dobot (2432.HK) Umsatz RMB492,2 "
           "Mio. bei 46,1% Bruttomarge, Nettoverlust RMB83,5 Mio., F&E RMB115 Mio. plus 59,7%; embodied "
           "intelligente Roboter nur RMB200,4 Mio., 4,1% des Umsatzes; Cash etwa RMB2,4 Mrd. nach zwei "
           "Platzierungen etwa HK$1,8 Mrd. Nicht börsennotierte Peers: Deep Robotics 52,83%, Leju 40,78%, "
           "Fünf-Schnitt 44,44%; AgiBots Bruttomarge ist nicht veröffentlicht. Kaliber: Verkauf, Auslieferung und "
           "bezahlter Einsatz werden an unterschiedlichen Umsatzrealisierungszeitpunkten gezählt; vollgroße und "
           "mittelgroße Humanoide sind keine vergleichbaren SKUs; Broker-BOM-Bereiche sind Teardown-Schätzungen, "
           "keine geprüften Werkskosten. Zur Kostenkurve: die BOM mit chinesischer Lieferkette wird auf etwa "
           "US$46k je Einheit geschätzt, ohne Kette etwa US$131k; der chinesische Durchschnittspreis fiel von über "
           "RMB500k 2023 auf etwa RMB160k Mitte 2025, nahe 72% Kompression. Lokalisierung: Motor und "
           "Bewegungssteuerung über 85%, Sechs-Achs-Kraftsensoren etwa 55%, Harmonic-Getriebe knapp über 50%, "
           "Planetenrollenspindeln etwa 28,7%. Hauptpreis embodied RMB150k&ndash;350k, Jahresbetriebskosten "
           "RMB70k&ndash;150k. Morgan-Stanley-Erhebung 2026: 72% der Interessenten wollen ein Gerät unter "
           "RMB100k (53% 2025), 82% fordern Payback innerhalb drei Jahre, Durchschnitt 26 Monate, nur 18% zufrieden, "
           "minus fünf Punkte. AgiBot (Zhiyuan) wuchs von etwa RMB300k (2023) auf RMB60m (2024), RMB1,05 Mrd. "
           "(2025), fast RMB2,0 Mrd. H1 2026; Bewertung über RMB60 Mrd., etwa 57x 2025 PS, etwa 15x "
           "annualisiertes H1 2026; Bruttomarge nicht öffentlich. Die H1-2026-Finanzierung erreichte RMB44,5 "
           "Mrd., über dem gesamten Vorjahr. Quellen: Börsenberichte und Prospekte, HKEX/SSE, Huxiu, Everbright, "
           "MIR, Counterpoint, IDC, Morgan Stanley, Goldman Sachs, Fachpresse; RMB7,1 zum Dollar; keine "
           "Anlageberatung.")

KO_DECK = ("유니트리는 휴머노이드 부문 마진 63.18%를 유지하지만 대당 총이익은 2025년 42% 감소했습니다. 유비테크는 풀사이즈 1,079대를 54.6%에 공급하고도 7.90억 위안을 잃었고, 도봇은 46.1%로 8,353.5만 위안 손실. R&D·영업·관리비가 하드웨어 마진을 잠식합니다. BOM은 빠르게 내리고 가격은 더 빠르게 내립니다.")
KO_EXCERPT = ("유니트리는 2025년 휴머노이드 5,215대를 16.64만 위안·63.18% 부문 총마진으로 팔았지만 대당 총이익은 전년比 42% 떨어졌습니다. 유비테크 풀사이즈 1,079대는 54.6% 부문 마진에도 7.90억 위안 순손실, 도봇은 46.1%로 8,353.5만 위안 손실. 높은 마진은 소량 희소성·고가 모델·연구교육 고객에 기대며, 물량이 늘면 ASP와 대당 마진이 미끄러지고 운영비가 이익을 흡수합니다.")
KO_ALT = "총마진·순이익 라인으로 쪼개진 OEM 대차대조표, 배경에 휴머노이드와 액추에이터 부품, 가격·마진 차트, 중립 플랫 편집 삽화"
KO_NEWS = ("중국 상장 휴머노이드 OEM은 2025년 건전한 총마진을 보이지만 순이익은 대부분 적자입니다. 유니트리(688836.SH)는 매출 16.99억 위안(US$2.39억), 혼합 총마진 60.44%, 휴머노이드 부문 63.18%; 순이익 2.78억 위안, 비GAAP 5.908억 위안. 휴머노이드 판매 5,215대(출하 5,511), ASP 16.64만 위안, 대당 총이익은 18.04만→10.51만 위안으로 약 42% 감소. 휴머노이드 마진은 87.67%(2023)→69.26%(2024)→63.18%(2025)로 미끄러졌고, 2026 3분기 누적 혼합 마진은 54.02%입니다. 유비테크(9880.HK) 매출 20.01억 위안, 혼합 총마진 37.7%, 풀사이즈 1,079대는 54.6% 부문 마진·부문 총이익 4.48억 위안; 순손실 7.90억 위안, 귀속 7.03억 위안. R&D 5.07억(매출 25.4%), 영업 4.71억(23.5%), 관리 3.36억(16.8%)이 총이익 7.54억을 잠식; 현금 약 49억 위안, 3차 H주 배포 약 65억 홍콩달러 뒤. 도봇(2432.HK) 매출 4.922억 위안, 총마진 46.1%, 순손실 8,353.5만 위안, R&D 1.15억(+59.7%); 임베디드 로봇은 2.004억 위안, 매출 4.1%에 불과; 현금 약 24억 위안, 2차 약 18억 홍콩달러. 비상장 피어 마진: 딥로보틱스 52.83%, 르쥐 40.78%, 5개사 평균 44.44%; 즈위위안 총마진은 미공개입니다. 칼리버: 판매·출하·유료 배치는 다른 매출 인식 시점으로 집계, 풀사이즈·중형은 동일 SKU 아님, 브로커 BOM 구간은 티어다운 추정치로 감사 공장 원가가 아닙니다. 비용 곡선: 중국 공급망 BOM 대당 약 US$4.6만, 비중국 약 US$13.1만; 중국 평균가는 2023년 50만 위안 이상에서 2025 중 약 16만 위안으로 약 72% 압축. 국산화: 모터·모션컨트롤 85%+, 6축 힘센서 약 55%, 하모닉 감속기 50% 갓 넘음, 유성롤러 스크류 약 28.7%. 주류 임베디드 가격 15~35만 위안, 연운영비 7~15만 위안. 2026 모건스탠리 조사: 72%가 10만 위안 미만 요구(2025년 53%), 82% 3년 내 페이백, 평균 26개월, 만족도 18%로 5%p 하락. 즈위위안(아지봇)은 매출 약 30만 위안(2023)→6,000만(2024)→10.5억(2025)→2026H1 약 20억; 밸류 600억 위안 이상, 2025 PS 약 57배, 2026H1 연율 약 15배; 총마진 미공개. 2026H1 휴머노이드 펀딩 445억 위안으로 전년 전체를 넘었습니다. 출처: 상장 연보·공시서류, HKEX/SSE, 후시우, 에버브라이트, MIR, Counterpoint, IDC, 모건스탠리, 골드만삭스, 업계 보도; 환산 위안 7.1/달러; 투자 자문 아니다.")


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
          <div class="tag-row"><span class="tag blue">Humanoid</span> <span class="tag amber">Margins</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Jan 1, 2027 &middot; OEM margins</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: annual reports &middot; prospectus &middot; filings &middot; trade press &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">1 January 2027</time><span class="meta-sep">&middot;</span><span>Humanoid</span></p>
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
  <div class="tag-row"><span class="tag teal">Humanoid-OEM</span><span class="tag">1. Jan. 2027</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>68 Artikel auf Deutsch", "<p>69 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">1. Jan. 2027 &middot; OEM-Margen</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: Jahresberichte &middot; Prospekte &middot; Börsenunterlagen &middot; Fachpresse</div>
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
            <p class="insight-meta"><time datetime="{DATE}">1. Januar 2027</time><span class="meta-sep">&middot;</span><span>Humanoid-OEM</span></p>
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
          <div class="tag-row"><span class="tag blue">휴머노이드</span> <span class="tag amber">2027.01.01</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("135편의 글", "136편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2027-01-01</div>
          <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: 연보 · 공시서류 · 업계 보도</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2027년 1월 1일</time><span class="meta-sep">&middot;</span><span>휴머노이드</span></p>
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
    <description>Unitree keeps a 63.18% humanoid segment margin but per-unit gross profit fell 42%; UBTECH and Dobot still post net losses despite 46&ndash;55% gross margins. R&amp;D, sales and management absorb the hardware profit; the BOM falls fast, the price falls faster.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
