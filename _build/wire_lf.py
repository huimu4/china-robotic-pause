# -*- coding: utf-8 -*-
"""Wire china-local-robot-fund-lp-flow into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-local-robot-fund-lp-flow"
IMG = "assets/products/china-local-robot-fund-lp-flow.webp"
DATE = "2026-12-31"
RSS = "Wed, 30 Dec 2026 16:12:45 +0000"

EN_TITLE = "Local robot funds in China back anchors, test fields and return-investment rules"
DE_TITLE = "Lokale Roboterfonds in China folgen Ankern, Testfeldern und Rückinvestitionsregeln"
KO_TITLE = "중국 로봇 지방 펀드는 초기 본체보다 앵커·훈련장·반환 투자 조건을 따릅니다"

EN_DECK = ("Hefei, Shenzhen and Shanghai government robot funds route LP capital through state "
           "platforms, landing deals and public test fields, not freely into early bodies. The 2025 "
           "central directive loosens mandatory return-investment multiples and bars buyback guarantees "
           "that read as disguised debt.")
EN_EXCERPT = ("Hefei's government-linked LPs supplied RMB 22.577bn (USD 3.18bn) in H1 2026, 82.7% "
              "of local LP commitments; the money splits among state platforms, landing deals and a "
              "public training field. The 2025 central directive loosens mandatory return-investment "
              "multiples and bars buyback guarantees. Read against Hefei LP reports, Shenzhen bureau "
              "releases and Shanghai SASAC replies.")
EN_ALT = "A stack of three city fund ledgers with LP commitment bars and a return-investment tag on a neutral studio background"
EN_NEWS = ("This analysis reads Hefei, Shenzhen and Shanghai government robot funds against their LP "
           "commitments and fund terms. In H1 2026 Hefei LP commitments totalled RMB 27.312bn "
           "(USD 3.85bn) across 251 events; government-linked LPs supplied RMB 22.577bn (USD 3.18bn), "
           "53.8% of events and 82.7% of amount, +11.7pct YoY. Inside that pool, state investment "
           "platforms held 65.6%, state mother funds 12.4%, city-level guidance 9.6%, provincial "
           "guidance 6.9%, county-level 2.9%; the largest single ticket was a RMB 1.581bn top-up to "
           "the Hefei VC guidance fund, and embodied AI appeared in only three disclosed deals. The "
           "Hefei SASAC reply says Xingtai-backed funds placed RMB 900m (USD 127m) across 27 embodied "
           "projects, landing six deals worth RMB 2.17bn, and the city investment group built a public "
           "training field for RMB 623m; 21 scenario opportunities, 15 matchmakings, 67 firms and 10 "
           "validation projects by April 2026. Anhui's 2026 robot opinion plans RMB 500m a year for "
           "2027-2030 and a RMB 10bn robot/embodied fund cluster, with the provincial special fund "
           "still being set up. Shenzhen's RMB 100bn angel mother fund backed 1,692 projects / 1,151 "
           "firms by end-2025; the finance bureau lists a RMB 5bn AI terminal fund and a RMB 2bn "
           "AI-embodied robot fund; the RMB 10bn embodied fund and ~160 robot projects reported at "
           "pitches remain unconfirmed against the bureau text. Shanghai's three flagship mother funds "
           "run RMB 900bn, ~RMB 600bn committed by Nov 2026, ~80% early stage, >80% of direct leads, "
           "~RMB 300bn leveraged; the AI mother fund alone is RMB 22.5bn across 23 sub-funds. The "
           "Shanghai embodied AI fund is RMB 1bn across body, parts and application; its secondary "
           "S-fund market has traded RMB 34.568bn across 169 tickets by April 30 2026. The January "
           "2025 State Council directive (Guobanfa [2025] No.1) bars setting funds up for investment "
           "attraction, encourages lowering or removing return-investment ratios, and prohibits "
           "disguised equity-as-debt, hidden debt and forced contributions; Shenzhen's 2026 angel "
           "rules drop the mandatory 1.75x return multiple, extend fund life 10 to 15 years and "
           "require at least 10% follow-on. Sources: State Council guidance, Henan rules, Hefei SASAC "
           "reply, Anhui opinion, Shenzhen finance bureau, Shanghai SASAC/Pudong replies, trade press; "
           "RMB 7.1 to the dollar; not investment advice.")

DE_DECK = ("Hefei, Shenzhen und Shanghai binden Roboterfonds-LP-Kapital über staatliche Plattformen, "
           "Ansiedlungsdeals und öffentliche Testfelder, nicht frei zu frühen Körpern. Die "
           "Zentralrichtlinie 2025 lockert verbindliche Rückinvestitions-Vielfache und verbietet "
           "Buyback-Garantien als versteckte Schuld.")
DE_EXCERPT = ("Hefei staatsnahe LPs stellten H1 2026 RMB 22,577 Mrd. (USD 3,18 Mrd.), 82,7% der "
              "lokalen LP-Zusagen; das Geld verteilt sich auf staatliche Plattformen, Ansiedlungsdeals "
              "und ein öffentliches Trainingsfeld. Die Richtlinie 2025 lockert Rückinvestitions-Vielfache "
              "und verbietet Buyback-Garantien. Gelesen gegen Hefei-LP-Berichte, Shenzhen-Amtsmitteilungen "
              "und Shanghai-SASAC-Antworten.")
DE_ALT = "Stapel aus drei Stadt-Fondsladern mit LP-Zusagebalken und einem Rückinvestitions-Stempel vor neutralem Studiohintergrund"
DE_NEWS = ("Diese Analyse liest Hefei-, Shenzhen- und Shanghai-Roboterfonds gegen LP-Zusagen und "
           "Fondsbedingungen. H1 2026 beliefen sich Hefei-LP-Zusagen auf RMB 27,312 Mrd. (USD 3,85 "
           "Mrd.) in 251 Vorgängen; staatsnahe LPs gaben RMB 22,577 Mrd. (USD 3,18 Mrd.), 53,8% der "
           "Vorgänge und 82,7% des Volumens, +11,7 Prozentpunkte zum Vorjahr. Darin hielten staatliche "
           "Investmentplattformen 65,6%, staatliche Mutterfonds 12,4%, Stadt-Ebene 9,6%, Provinz-Ebene "
           "6,9%, Kreis-Ebene 2,9%; das größte Einzelgeschäft war eine Aufstockung des Hefei-VC-"
           "Leitfonds um RMB 1,581 Mrd., und Embodied AI tauchte in nur drei veröffentlichten Deals "
           "auf. Die Hefei-SASAC-Antwort nennt 27 Embodied-Projekte mit RMB 900 Mio. (USD 127 Mio.), "
           "sechs Ansiedlungsdeals mit RMB 2,17 Mrd. sowie ein öffentliches Trainingsfeld des "
           "Stadtinvestors für RMB 623 Mio.; 21 Szenario-Chancen, 15 Vermittlungen, 67 Firmen, 10 "
           "Validierungsprojekte bis April 2026. Anhuis Roboter-Papier 2026 plant RMB 500 Mio. jährlich "
           "2027-2030 und einen RMB-10-Mrd.-Roboter-/Embodied-Fondscluster, der Provinz-Spezialfonds "
           "ist noch im Aufbau. Shenzhens RMB-100-Mrd.-Engel-Mutterfonds trug bis Ende 2025 1.692 "
           "Projekte / 1.151 Firmen; das Finanzamt listet einen RMB-5-Mrd.-KI-Terminalfonds und einen "
           "RMB-2-Mrd.-KI-/Embodied-Roboterfonds; der auf Pitchs genannte RMB-10-Mrd.-Embodiedfonds "
           "und rund 160 Roboterprojekte bleiben gegenüber dem Amtstext unbestätigt. Shanghais drei "
           "Leit-Mutterfonds laufen mit RMB 900 Mrd., ~RMB 600 Mrd. Zusage bis Nov. 2026, ~80% "
           "Frühphase, >80% der Direkt-Leads, ~RMB 300 Mrd. gehebelt; der KI-Mutterfonds allein ist "
           "RMB 22,5 Mrd. in 23 Teilfonds. Der Shanghaier Embodied-AI-Fonds ist RMB 1 Mrd. für Körper, "
           "Teile und Anwendung; der S-PEG-Markt handelte RMB 34,568 Mrd. in 169 Tickets bis 30. April "
           "2026. Die Staatsratsrichtlinie vom Januar 2025 (Guobanfa [2025] Nr.1) verbietet "
           "Investment-Attraktions-Fonds, ermutigt zur Senkung oder Streichung von Rückinvestitions-"
           "quoten und verbietet Equity-as-Debt, versteckte Schulden und Zwangszusagen; Shenzhens "
           "Engel-Regeln 2026 streichen das verbindliche 1,75-fache Rückinvestitions-Vielfach, verlängern "
           "die Fonds-Laufzeit 10 auf 15 Jahre und verlangen mindestens 10% Folgeinvestition. Quellen: "
           "Staatsrats-Richtlinie, Henan-Regeln, Hefei-SASAC-Antwort, Anhui-Papier, Shenzhen-Finanzamt, "
           "Shanghai-SASAC-/Pudong-Antworten, Fachpresse; 7,1 Yuan je Dollar; keine Anlageberatung.")

KO_DECK = ("허페이·선전·상하이 정부 로봇 펀드는 LP 자금을 국영 플랫폼·정주 딜·공공 훈련장으로 돌립니다. 2025 중앙 지침은 강제 반환 투자 배수를 완화하고 명의상 주식·실질 부채인 환매수 보증을 금지합니다.")
KO_EXCERPT = ("허페이 정부 유관 LP는 2026 상반기 2257.7억위안(약 31.8억달러), 현지 LP 출자의 82.7%를 댔으며, 자금은 플랫폼·정주 딜·공공 훈련장으로 나뉩니다. 2025 중앙 지침은 반환 투자 배수를 완화하고 환매수 보증을 금지합니다. 허페이 LP 보고서, 선전 재정국 공개, 상하이 SASAC 답변과 대조합니다.")
KO_ALT = "중립 스튜디오 배경에 LP 출자 막대가 담긴 세 도시 펀드 장부 더미와 반환 투자 태그"
KO_NEWS = ("이 분석은 허페이·선전·상하이 정부 로봇 펀드를 LP 출자와 펀드 조항과 대조합니다. 2026 상반기 허페이 LP 출자는 251건 2731.2억위안(약 38.5억달러)이었고, 정부 유관 LP는 2257.7억위안(약 31.8억달러), 사건 53.8%·금액 82.7%, 전년比 11.7%포인트 올랐습니다. 그 안에서 국영 투자플랫폼 65.6%, 국영 모펀드 12.4%, 지급 9.6%, 성급 6.9%, 현급 2.9%였고, 최대 단일 건은 허페이 벤처 유도펀드 증자 158.1억위안이며, 임베디드 AI는 공개 딜 3건뿐입니다. 허페이 SASAC 답변은 싱타이 계열 펀드가 임베디드 27개 사업에 9억위안(약 1.27억달러), 정주 딜 6건 21.7억위안, 시투 공공 훈련장 6.23억위안을 들였다고 합니다. 4월까지 장면 21건, 매칭 15회, 기업 67개, 검증 10개입니다. 안후이 로봇 의견은 2027~2030 연 5억위안과 100억위안 로봇·임베디드 펀드군을 계획하며 성급 특화 펀드는 설립 중입니다. 선전 100억위안 엔젤 모펀드는 2025 말 1692건·1151기업에 투자했고, 재정국은 50억위안 KI 단말 펀드와 20억위안 KI·임베디드 로봇 펀드를 공개합니다. 피치에 나온 100억위안 임베디드 펀드와 약 160건 로봇 사업은 재정국 문서로 확인되지 않아 미확인입니다. 상하이 세 리딩 모펀드는 9000억위안, 2026년 11월까지 약 6000억 의결, 약 80% 초기, 80% 이상 리드, 약 3000억 견인; KI 모펀드 단독 225억위안·23개 부분 펀드입니다. 상하이 임베디드 AI 펀드는 10억위안으로 본체·부품·응용을 묶고, S펀드 시장은 4월 30일까지 169건 345.68억위안이 거래됐습니다. 2025년 1월 국무원 지침(국반발〔2025〕1호)은 투자 유치 목적 펀드를 금지하고 반환 비율을 낮추거나 없앨 것을 권고하며, 명의상 주식·실질 부채·숨겨진 부채·강제 출자를 금지합니다. 선전 2026 엔젤 규정은 강제 1.75배 반환 배수를 폐지하고 존속 10→15년, 이어 투자 ≥10%를 요구합니다. 출처: 국무원 지침, 허난 규정, 허페이 SASAC 답변, 안후이 의견, 선전 재정국, 상하이 SASAC·푸둥 답변, 업계 보도; 환율 7.1위안=1달러; 투자 자문이 아닙니다.")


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
          <div class="tag-row"><span class="tag blue">Funding</span> <span class="tag amber">Policy</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 31, 2026 &middot; Robot funding</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: State Council guidance &middot; Hefei SASAC reply &middot; Shenzhen finance bureau &middot; Shanghai SASAC replies &middot; trade press &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">31 December 2026</time><span class="meta-sep">&middot;</span><span>Funding</span></p>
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
  <div class="tag-row"><span class="tag teal">Fonds</span><span class="tag">31. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>63 Artikel auf Deutsch", "<p>64 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">31. Dez. 2026 &middot; Roboterfonds</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: Staatsrats-Richtlinie &middot; Hefei-SASAC-Antwort &middot; Shenzhen-Finanzamt &middot; Shanghai-SASAC-Antworten &middot; Fachpresse</div>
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
            <p class="insight-meta"><time datetime="{DATE}">31. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Fonds</span></p>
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
          <div class="tag-row"><span class="tag blue">펀드</span> <span class="tag amber">2026.12.31</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("130편의 글", "131편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-31</div>
          <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: 국무원 지침 · 허페이 SASAC 답변 · 선전 재정국 · 상하이 SASAC 답변 · 업계 보도</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 31일</time><span class="meta-sep">&middot;</span><span>펀드</span></p>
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
    <description>Hefei, Shenzhen and Shanghai government robot funds route LP capital through state platforms, landing deals and public test fields, not freely into early bodies. Hefei government-linked LPs supplied RMB 22.577bn (USD 3.18bn) in H1 2026, 82.7% of local commitments. The 2025 central directive loosens mandatory return-investment multiples and bars buyback guarantees read as disguised debt. Read against Hefei LP reports, Shenzhen bureau releases and Shanghai SASAC replies.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
