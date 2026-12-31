# -*- coding: utf-8 -*-
"""Wire china-cobot-europe-entry-barrier into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-cobot-europe-entry-barrier"
IMG = "assets/products/china-cobot-europe-entry-barrier.webp"
DATE = "2027-01-01"
RSS = "Fri, 01 Jan 2027 00:10:00 +0000"

EN_TITLE = "Chinese Cobots Reach Europe on Cheap Arms; Real Barrier Is Certification and Service"
DE_TITLE = "Chinesische Cobots kommen billig nach Europa: Mauer ist Zertifizierung und Service"
KO_TITLE = "중국 협동로봇, 저렴한 아암으로 유럽 진입… 장벽은 인증·유통·서비스"

EN_DECK = ("AUBO/Elite cobots list at &euro;12,9k&ndash;16,9k ex-VAT in Germany; UR and Korean peers near "
           "&euro;29,5k&ndash;39,5k. EU duty is 1.70%; the real entry barriers are CE compliance, UPC patent "
           "suits naming distributors, and local spares and service.")
EN_EXCERPT = ("AUBO i3/i5 lists at &euro;12,900 ex-VAT on the German Unchained Robotics marketplace; the comparable "
              "UR5e trades at US$38.4k&ndash;43.5k, and EU duty on HS 8479.50 is 1.70%. The analysis traces the CE "
              "compliance chain, the UPC patent action naming Dobot and its European distributors, the shrinking "
              "European market and thin channel, and the integration, spares and service stack that absorbs the "
              "bare-arm discount.")
EN_ALT = "A European factory floor with a Chinese collaborative arm on one side and a European incumbent cell on the other, a CE checklist and a spares warehouse in the background, neutral studio illustration"
EN_NEWS = ("Chinese cobots reach Europe through a thin distributor layer, not main-line procurement. On the German "
           "Unchained Robotics marketplace, AUBO i3/i5 list at &euro;12,900 ex-VAT, Elite EC66 around &euro;16,875, "
           "AUBO i16 &euro;21,000; Korean Doosan M0609 sits near &euro;29,500 plus tax and freight, German NEURA MAiRA M "
           "at &euro;39,500, and the Danish UR5e resells at US$38,400&ndash;43,544. The EU third-country duty on HS "
           "8479.50 industrial robots is only 1.70%, against a 25% US Section 301 tariff, so the border does not erase "
           "the Chinese arm's price position. The real entry wall runs through three layers. Compliance: the Machinery "
           "Directive 2006/42/EC is replaced by Regulation (EU) 2023/1230 from 20 Jan 2027; EN ISO 10218-1/-2:2025 "
           "were listed as harmonised standards on 7 Sep 2026, absorbing former ISO/TS 15066; safety functions must meet "
           "PLd Cat 3 to ISO 13849-1, with EU AI Act, CRA and RED overlays. Legal: on 18 Nov 2026 Teradyne Robotics filed "
           "UPC_CFI_0004177/2026 in Copenhagen against Shenzhen Dobot, Dobot Europe and three distributors in Denmark, "
           "the Netherlands and Sweden; a UPC claim can reach the dealer, not only the manufacturer. Market: EU-27 "
           "installed 60,500 robots in 2025 (&minus;11%); Germany 24,800 (&minus;8%), Italy 7,800 (&minus;11%), France "
           "4,500, Spain 4,300; EU stock 712,000. Cobots were 66,240 global installs (+7%), the first year below the "
           "overall market's 11% rise; the top five hold ~45% of arm revenue, no vendor above 12%; Teradyne robotics "
           "segment revenue fell to US$308.295m in 2025 from US$375.183m in 2023. Cost: the arm is 25&ndash;40% of the "
           "cell; integration runs US$10k&ndash;30k simple, US$25k&ndash;75k standard, US$75k&ndash;200k+ complex; "
           "year-one spares 10&ndash;20% of unit price; training &euro;1,500&ndash;3,000 per engineer; spare lead time "
           "from China four to six weeks. Estun's Polish plant does local assembly, config and stock, first phase about "
           "1,000 robots a year, headroom to 15,000. Sources: European Commission Access2Markets, IFR WR2026, Pheonix "
           "Research, distributor listings, trade press; RMB 7.1 to the dollar; not investment advice.")

DE_DECK = ("AUBO/Elite-Cobots listen in Deutschland mit &euro;12,9k&ndash;16,9k exkl. MwSt.; UR und koreanische "
           "Konkurrenten nahe &euro;29,5k&ndash;39,5k. Der EU-Zoll liegt bei 1,70%; die echten Barrieren sind "
           "CE-Konformität, UPC-Patentverfahren mit Vertriebspartnern sowie regionale Ersatzteile und Service.")
DE_EXCERPT = ("AUBO i3/i5 stehen auf dem deutschen Unchained-Marktplatz mit &euro;12.900 exkl. MwSt.; der vergleichbare "
              "UR5e liegt bei US$38,4k&ndash;43,5k, der EU-Zoll auf HS 8479.50 bei 1,70%. Die Analyse liest die "
              "CE-Konformitätskette, das UPC-Patentverfahren gegen Dobot und seine europäischen Händler, den schrumpfenden "
              "europäischen Markt und dünnen Kanal sowie den Integrations-, Ersatzteil- und Service-Stack, der den "
              "Armrabatt aufzehrt.")
DE_ALT = "Europäische Fabrikhalle mit chinesischem Kooperationsarm auf der einen und einer europäischen Zelle auf der anderen Seite, CE-Checkliste und Ersatzteillager im Hintergrund, neutrale Studioillustration"
DE_NEWS = ("Chinesische Cobots erreichen Europa über eine dünne Vertriebsebene, nicht über Linienbeschaffung. Auf dem "
           "deutschen Unchained-Marktplatz listen AUBO i3/i5 mit &euro;12.900 exkl. MwSt., Elite EC66 rund &euro;16.875, "
           "AUBO i16 &euro;21.000; das koreanische Doosan M0609 liegt nahe &euro;29.500 plus Steuer und Fracht, das "
           "deutsche NEURA MAiRA M bei &euro;39.500, der dänische UR5e bei US$38.400&ndash;43.544. Der EU-Drittlandszoll "
           "auf Industrieroboter HS 8479.50 beträgt nur 1,70%, gegenüber einem 25%-US-Section-301-Zoll; die Zollstelle "
           "trägt also die Preisposition des chinesischen Arms nicht ab. Die echte Eintrittsmauer hat drei Schichten. "
           "Konformität: Die Maschinenrichtlinie 2006/42/EC wird ab 20. Jan 2027 durch die Verordnung (EU) 2023/1230 "
           "ersetzt; EN ISO 10218-1/-2:2025 wurden am 7. Sep 2026 als harmonisierte Normen gelistet und übernehmen die "
           "bisherige ISO/TS 15066; Sicherheitsfunktionen müssen PLd Cat 3 nach ISO 13849-1 erfüllen, mit EU-KI-Verordnung, "
           "CRA und RED. Rechtlich: Am 18. Nov 2026 hat Teradyne Robotics in Kopenhagen UPC_CFI_0004177/2026 gegen "
           "Shenzhen Dobot, Dobot Europe und drei Vertriebspartner in Dänemark, den Niederlanden und Schweden eingereicht; "
           "ein UPC-Anspruch kann den Händler erreichen, nicht nur den Hersteller. Markt: Die EU-27 installierte 2025 "
           "60.500 Roboter (&minus;11%); Deutschland 24.800 (&minus;8%), Italien 7.800 (&minus;11%), Frankreich 4.500, "
           "Spanien 4.300; EU-Bestand 712.000. Cobots waren 66.240 Installationen weltweit (+7%), das erste Jahr unter "
           "dem 11%-Anstieg des Gesamtmarktes; die fünf größten halten rund 45% des Arm-Umsatzes, kein Anbieter über 12%; "
           "der Teradyne-Robotik-Umsatz fiel auf US$308,295 Mio. 2025 gegen US$375,183 Mio. 2023. Kosten: Der Arm ist "
           "25&ndash;40% der Zelle; Integration US$10k&ndash;30k einfach, US$25k&ndash;75k Standard, US$75k&ndash;200k+ "
           "komplex; Ersatzteile erstes Jahr 10&ndash;20% des Gerätepreises; Schulung &euro;1.500&ndash;3.000 je Ingenieur; "
           "Ersatzteil-Lieferzeit aus China vier bis sechs Wochen. Estuns polnisches Werk übernimmt lokale Montage, "
           "Konfiguration und Lager, erste Phase rund 1.000 Roboter/Jahr, Spielraum bis 15.000. Quellen: Europäische "
           "Kommission Access2Markets, IFR WR2026, Pheonix Research, Händlerlistungen, Fachpresse; RMB 7,1 je Dollar; "
           "keine Anlageberatung.")

KO_DECK = ("AUBO·Elite 협동로봇은 독일에서 부가세 별도 &euro;12,9k&ndash;16,9k, UR·한국 경쟁사는 &euro;29,5k&ndash;39,5k 근방. EU 관세 1.70%; 실제 장벽은 CE 적합성, 유통업체를 지목한 UPC 특허 소송, 지역 부품·서비스입니다.")
KO_EXCERPT = ("AUBO i3/i5는 독일 Unchained 마켓플레이스에서 &euro;12,900 부가세 별도, 동급 UR5e는 US$38,4k&ndash;43,5k, HS 8479.50 EU 관세 1.70%입니다. CE 적합성 체인, Dobot과 유럽 대리점을 상대로 한 UPC 특허 소송, 위축된 유럽 시장과 얇은 유통망, 맨 아암 할인을 소진하는 통합·부품·서비스 비용을 짚습니다.")
KO_ALT = "한쪽에는 중국 협동 아암, 다른 쪽에는 유럽 기존 강자 셀이 놓인 유럽 공장 바닥, 배경에 CE 체크리스트와 부품 창고, 중립 스튜디오 삽화"
KO_NEWS = ("중국 협동로봇은 라인 조달이 아니라 얇은 유통층을 통해 유럽에 들어갑니다. 독일 Unchained 마켓플레이스에서 AUBO i3/i5는 부가세 별도 &euro;12,900, Elite EC66 약 &euro;16,875, AUBO i16 &euro;21,000입니다. 한국 Doosan M0609는 약 &euro;29,500+세금·운임, 독일 NEURA MAiRA M &euro;39,500, 덴마크 UR5e는 US$38,400&ndash;43,544입니다. HS 8479.50 산업용 로봇 EU 제3국 관세는 1.70%에 불과하고 미국 Section 301 관세는 25%여서, 국경이 중국 아암의 가격 위치를 지우지 않습니다. 진입벽은 세 층위입니다. 적합성: 기계 지침 2006/42/EC가 2027.1.20부터 기계 규정 (EU) 2023/1230으로 대체되고, EN ISO 10218-1/-2:2025는 2026.9.7 조화 표준으로 등재돼 구 ISO/TS 15066을 흡수했으며, 안전 기능은 ISO 13849-1 PLd Cat 3을 만족해야 하고 AI Act·CRA·RED가 중첩됩니다. 법률: 2026.11.18 Teradyne Robotics가 코펜하겐에서 UPC_CFI_0004177/2026을 제기해 선전 Dobot·Dobot Europe와 덴마크·네덜란드·스웨덴 유통업체 세 곳을 지목했고, UPC 주장은 제조사뿐 아니라 대리점까지 미칠 수 있습니다. 시장: EU-27은 2025년 로봇 6만 500대(-11%) 설치, 독일 2만 4,800(-8%), 이탈리아 7,800(-11%), 프랑스 4,500, 스페인 4,300, EU 재고 71만 2,000입니다. 협동로봇은 세계 설치 6만 6,240대(+7%)로 전체 11% 상승 아래 첫 해이고, 상위 5사가 아암 매출 약 45%, 12% 초과 없으며, Teradyne 로봇 부문 매출은 2023년 US$3억 7,518만에서 2025년 US$3억 830만으로 감소했습니다. 비용: 아암은 셀의 25~40%, 통합은 단순 US$1만&ndash;3만, 표준 US$2만 5,000&ndash;7만 5,000, 복잡 US$7만 5,000&ndash;20만+, 1년 차 부품 10~20%, 교육 엔지니어당 &euro;1,500&ndash;3,000, 중국발 부품 리드타임 4~6주입니다. Estun 폴란드 공장이 현지 조립·구성·재고를 맡고 1단계 연 약 1,000대, 1만 5,000대 여력입니다. 출처: 유럽연합 Access2Markets, IFR WR2026, Pheonix Research, 대리점 목록, 업계 보도; 환산 위안 7.1/달러; 투자 자문 아님.")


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
          <div class="tag-row"><span class="tag blue">Cobots</span> <span class="tag amber">Europe</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Jan 1, 2027 &middot; Europe entry</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: European Commission &middot; IFR &middot; Pheonix Research &middot; distributor listings &middot; trade press &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">1 January 2027</time><span class="meta-sep">&middot;</span><span>Cobots</span></p>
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
  <div class="tag-row"><span class="tag teal">Cobots</span><span class="tag">1. Jan. 2027</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>66 Artikel auf Deutsch", "<p>67 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">1. Jan. 2027 &middot; Europa-Eintritt</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: Europäische Kommission &middot; IFR &middot; Pheonix Research &middot; Händlerlisten &middot; Fachpresse</div>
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
            <p class="insight-meta"><time datetime="{DATE}">1. Januar 2027</time><span class="meta-sep">&middot;</span><span>Cobots</span></p>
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
          <div class="tag-row"><span class="tag blue">협동로봇</span> <span class="tag amber">2027.01.01</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("133편의 글", "134편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2027-01-01</div>
          <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: 유럽연합 · IFR · Pheonix Research · 대리점 목록 · 업계 보도</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2027년 1월 1일</time><span class="meta-sep">&middot;</span><span>협동로봇</span></p>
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
    <description>Chinese cobots reach Europe on cheap arms; the real barrier is the CE compliance chain, UPC patent suits naming distributors, and local spares and service. EU duty on HS 8479.50 is only 1.70%.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
