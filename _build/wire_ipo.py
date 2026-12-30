# -*- coding: utf-8 -*-
"""Wire china-robot-ipo-listing-channel into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-robot-ipo-listing-channel"
IMG = "assets/products/china-robot-ipo-listing-channel.webp"
DATE = "2026-12-31"
RSS = "Wed, 30 Dec 2026 23:34:47 +0000"

EN_TITLE = "China's unprofitable robot bodies list in Hong Kong, not on the STAR Market"
DE_TITLE = "Chinas verlustbehaftete Roboter-Körper listen in Hongkong, nicht an der STAR Market"
KO_TITLE = "중국 미수익 로봇 본체는 스타마켓이 아닌 홍콩에 상장되고 PS 배수로 거래됩니다"

EN_DECK = ("Unprofitable humanoid and body makers file through HKEX Chapter 18C; STAR Market "
           "fifth-set names are already profitable or near it. The two rulebooks are read against "
           "Unitree, UBTech and Dobot, the 2026 queue, break-rate and PS multiples.")
EN_EXCERPT = ("Unitree listed on the STAR Market near RMB 61.0bn and closed 30 December 2026 near "
              "RMB 268.5bn; unprofitable UBTech and Dobot listed through HKEX 18C and trade on PS "
              "multiples. The STAR Market's five standards are compared with 18C's market-cap, "
              "revenue and R&D tests, then against listed samples, the 39-firm 2026 queue and the "
              "secondary-market multiples.")
EN_ALT = "Two stock exchange gateways side by side, one marked HKEX 18C and one STAR Market fifth set, with listing application folders and PS multiple tags on a neutral studio background"
EN_NEWS = ("This analysis reads the STAR Market's five listing standards against HKEX Chapter 18C's "
           "market-cap, revenue and R&D tests, then against listed samples, the 2026 queue and the "
           "multiples the secondary market pays. Unitree (688836.SH) listed on the STAR Market on "
           "19 August 2026 at RMB 150.80 over 404.46m shares, an offering near RMB 61.0bn; by "
           "30 December 2026 it closed at RMB 663.85, a market value near RMB 268.5bn on 2025 revenue "
           "of RMB 1.699bn (humanoid RMB 868m, 51.1%; quadruped RMB 698m), a PS near 36x at issue "
           "and near 158x at the close. UBTech (9880.HK), listed 29 December 2023 under 18C, "
           "posted 2025 revenue RMB 2.001bn (+53.3%), net loss RMB 790m, gross margin 37.7%, R&D "
           "25.6%; humanoid revenue RMB 821m, 1,079 units at about RMB 760k each, 41.1% of revenue; "
           "cash near RMB 4.9bn and three H-share placements raised about HK$6.5bn; the 30 December "
           "2026 close was HK$68.55, market value HK$34.64bn, PS near 16x. Dobot (2432.HK), listed "
           "December 2024 under 18C, posted 2025 revenue RMB 492m (+31.7%), net loss RMB 84.05m, "
           "100,000+ cobot shipments; cash about RMB 2.4bn and two placements about HK$1.8bn; valued "
           "HK$16.67bn at 31 December 2025, PS near 31x. By 26 November 2026 at least 39 embodied-AI "
           "and upstream companies had listed: 26 on HKEX, 3 on the STAR Market, 3 on ChiNext, 3 on the "
           "main boards, 4 on the BSE; 11 were body makers and only Unitree had humanoids as its main "
           "business. Of the 26 HKEX newcomers, 19 broke issue price; the six core-component makers on "
           "ChiNext and the BSE all rose, averaging over 70%. Huan Dong withdrew its STAR Market IPO on "
           "21 September 2026; AgiBot was reported to have no IPO window in 2026 and raised RMB "
           "1&ndash;1.5bn instead; Youyi Zhihé paused its 18C debut with one Hefei state-backed "
           "cornerstone about HK$110m; Weiyi Zhizao cut its price range and listed without a "
           "cornerstone. A Caixin-cited investor puts the Hong Kong queue at roughly 100 humanoid-"
           "labelled firms, fewer than 20 meeting basic conditions and about three likely to complete "
           "the first wave. Sources: HKEX rules, SSE listing rules, State Council/CSRC opinion, annual "
           "reports, Lixinger, trade press; RMB 7.1 to the dollar and about RMB 0.92 per HK$; not "
           "investment advice.")

DE_DECK = ("Verlustbehaftete Humanoid- und Körperhersteller melden sich über HKEX Kapitel 18C; "
           "STAR-Market-Namen des fünften Satzes sind bereits profitabel oder nahe daran. Die "
           "Regelwerke gegen Unitree, UBTech und Dobot, Warteschlange, Bruchrate und PS-Vielfache.")
DE_EXCERPT = ("Unitree ging an die STAR Market mit Ausgabewert nahe RMB 61,0 Mrd. und schloss 30. "
              "Dezember 2026 nahe RMB 268,5 Mrd.; die verlustbehafteten UBTech und Dobot listen über "
              "HKEX 18C und handeln nach PS-Vielfachen. Die fünf STAR-Standards werden den 18C-"
              "Marktwert-, Umsatz- und F&E-Tests gegenübergestellt, dann den Beispielen, der 39-"
              "Firmen-Warteschlange und den Sekundärmarkt-Vielfachen.")
DE_ALT = "Zwei Börsen-Gateways nebeneinander, eines mit HKEX 18C und eines mit STAR Market fünfter Satz, daneben Börsenprojektmappen und PS-Vielfach-Tags vor neutralem Studiohintergrund"
DE_NEWS = ("Diese Analyse liest die fünf STAR-Market-Standards gegen die 18C-Marktwert-, Umsatz- und "
           "F&E-Tests, dann gegen gelistete Beispiele, die Warteschlange 2026 und die vom Sekundärmarkt "
           "gezahlten Vielfachen. Unitree (688836.SH) ging am 19. August 2026 an die STAR Market, "
           "Ausgabepreis RMB 150,80 über 404,46 Mio. Aktien, Angebot nahe RMB 61,0 Mrd.; am 30. "
           "Dezember 2026 schloss es bei RMB 663,85, Marktwert nahe RMB 268,5 Mrd. bei 2025er Umsatz "
           "RMB 1,699 Mrd. (Humanoid RMB 868 Mio., 51,1%; Vierbeiner RMB 698 Mio.), PS nahe 36x bei "
           "Emission und nahe 158x beim Schluss. UBTech (9880.HK), gelistet 29. Dezember 2023 unter "
           "18C, erzielte 2025 Umsatz RMB 2,001 Mrd. (+53,3%), Nettoverlust RMB 790 Mio., Bruttomarge "
           "37,7%, F&E 25,6%; Humanoid-Umsatz RMB 821 Mio., 1.079 Einheiten zu etwa RMB 760 Tsd., "
           "41,1% des Umsatzes; Kasse nahe RMB 4,9 Mrd., drei H-Aktien-Platzierungen rund HK$6,5 Mrd.; "
           "Schluss 30. Dezember HK$68,55, Marktwert HK$34,64 Mrd., PS nahe 16x. Dobot (2432.HK), "
           "gelistet Dezember 2024 unter 18C, erzielte 2025 Umsatz RMB 492 Mio. (+31,7%), Nettoverlust "
           "RMB 84,05 Mio., 100.000+ Cobot-Auslieferungen; Kasse rund RMB 2,4 Mrd., zwei Platzierungen "
           "rund HK$1,8 Mrd.; bewertet HK$16,67 Mrd. am 31. Dezember 2025, PS nahe 31x. Bis 26. "
           "November 2026 hatten mindestens 39 Embodied-AI- und Upstream-Firmen gelistet: 26 HKEX, 3 "
           "STAR, 3 ChiNext, 3 Hauptboard, 4 BSE; 11 Körperbauer, nur Unitree mit Humanoiden als "
           "Hauptgeschäft. Von 26 HKEX-Neulingen brachen 19 den Ausgabepreis; die sechs "
           "Kernkomponenten-Hersteller auf ChiNext/BSE stiegen alle, im Schnitt über 70%. Huan Dong zog "
           "seine STAR-Anmeldung am 21. September 2026 zurück; AgiBot hatte 2026 kein IPO-Fenster und "
           "nahm statt dessen RMB 1&ndash;1,5 Mrd. auf; Youyi Zhihé pausierte das 18C-Debüt mit einem "
           "Hefei-Staats-Cornerstone rund HK$110 Mio.; Weiyi Zhizao kürzte die Preisspanne ohne "
           "Cornerstone. Ein von Caixin zitierter Investor schätzt die Hongkong-Warteschlange auf rund "
           "100 humanoid-markierte Firmen, weniger als 20 mit Bedingungen, etwa drei in der ersten "
           "Welle. Quellen: HKEX-Regeln, SSE-Regeln, Staatsrats-/CSRC-Stellungnahme, Jahresberichte, "
           "Lixinger, Fachpresse; 7,1 Yuan je Dollar, etwa 0,92 Yuan je HK$; keine Anlageberatung.")

KO_DECK = ("미수익 휴머노이드·본체 업체는 홍콩 18C로 신청하고, 스타마켓 다섯 번째 세트 이름은 이미 수익을 냅니다. 두 규칙서를 유트리·UBTech·Dobot, 대기열, 붙꺾임률, PS 배수와 대조합니다.")
KO_EXCERPT = ("유트리는 발행 시 시총 약 610억위안으로 스타마켓에 올라 2026년 12월 30일 약 2,685억위안에 마감했습니다. 미수익 UBTech·Dobot은 홍콩 18C로 상장해 PS 배수로 거래됩니다. 스타마켓 다섯 기준을 18C 시총·매출·R&D 테스트와 비교한 뒤 표본, 39곳 대기열, 이차시장 배수와 읽어냅니다.")
KO_ALT = "중립 스튜디오 배경에 나란히 놓인 두 증권게이트(홍콩 18C·스타마켓 다섯 번째 세트), 상장 신청 폴더와 PS 배수 태그"
KO_NEWS = ("이 분석은 스타마켓 다섯 상장 기준을 홍콩 18C 시총·매출·R&D 테스트와 대조한 뒤, 상장 표본, 2026 대기열, 이차시장 배수와 읽어냅니다. 유트리(688836.SH)는 2026년 8월 19일 스타마켓 상장, 발행가 150.80위안×4억 446만 주, 시총 약 610억위안; 12월 30일 종가 663.85위안, 시총 약 2,685억위안, 2025 매출 16.99억위안(휴머노이드 8.68억 51.1%, 사족 6.98억), 발행 PS 약 36배, 마감 약 158배입니다. UBTech(9880.HK)은 2023년 12월 29일 18C 상장, 2025 매출 20.01억위안(+53.3%), 순손실 7.90억, 총마진 37.7%, R&D 25.6%; 휴머노이드 8.21억, 1,079대, 대당 약 76만위안, 41.1%; 현금 약 49억, H주 배치 3차례 약 65억홍콩달러; 종가 HK$68.55, 시총 346.42억홍콩달러, PS 약 16배입니다. Dobot(2432.HK)은 2024년 12월 18C 상장, 2025 매출 4.92억위안(+31.7%), 순손실 8,405만위안, 협동로봇 10만 대+; 현금 약 24억, 배치 2차례 약 18억홍콩달러; 2025년 12월 31일 시총 166.66억홍콩달러, PS 약 31배입니다. 2026년 11월 26일까지 임베디드AI·업스트림 최소 39개사 상장: 홍콩 26, 스타 3, 창업판 3, 주본체 3, 북증거소 4; 본체 11곳, 휴머노이드 주력은 유트리 한 곳입니다. 홍콩 신주 26곳 중 19곳이 발행가를 깼고, 창업판·북증거소 부품 6곳은 모두 평균 70% 넘게 올랐습니다. 환둥은 9월 21일 스타 IPO를 철회했고, 즈위안은 2026년 IPO 창구가 없어 10~15억위안 라운드를 받았으며, 요이즈히허는 18C 데뷔를 멈추고 합페이 국영 코너스톤 약 1.1억홍콩달러뿐이었고, 웨이이즈자오는 가격을 낮추고 코너스톤 없이 재추진했습니다. 차이신 인용 투자자는 홍콩 대기열을 약 100개 휴머노이드 라벨로 보고, 요건 충족 20곳 미만, 첫 물결 약 3곳으로 봅니다. 출처: HKEX 규칙, 상하이증시 규칙, 국무원/CSRC 의견, 연차보고서, Lixinger, 업계 보도; 환산 7.1위안/달러, 약 0.92위안/홍콩달러; 투자 자문이 아닙니다.")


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
          <div class="tag-row"><span class="tag blue">IPO</span> <span class="tag amber">Listing</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 31, 2026 &middot; Robot listing</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: HKEX rules &middot; SSE listing rules &middot; annual reports &middot; Lixinger &middot; trade press &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">31 December 2026</time><span class="meta-sep">&middot;</span><span>IPO</span></p>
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
  <div class="tag-row"><span class="tag teal">Börse</span><span class="tag">31. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>64 Artikel auf Deutsch", "<p>65 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">31. Dez. 2026 &middot; Roboter-Börse</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: HKEX-Regeln &middot; SSE-Regeln &middot; Jahresberichte &middot; Lixinger &middot; Fachpresse</div>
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
            <p class="insight-meta"><time datetime="{DATE}">31. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Börse</span></p>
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
          <div class="tag-row"><span class="tag blue">상장</span> <span class="tag amber">2026.12.31</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("131편의 글", "132편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-31</div>
          <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: HKEX 규칙 · 상하이증시 규칙 · 연차보고서 · Lixinger · 업계 보도</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 31일</time><span class="meta-sep">&middot;</span><span>상장</span></p>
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
    <description>Unprofitable humanoid and body makers file through HKEX Chapter 18C; STAR Market fifth-set names are already profitable or near it. Unitree listed on the STAR Market near RMB 61.0bn and closed 30 December 2026 near RMB 268.5bn; unprofitable UBTech and Dobot listed through HKEX 18C and trade on PS multiples. The two rulebooks are read against listed samples, the 39-firm 2026 queue, break-rate and PS multiples.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
