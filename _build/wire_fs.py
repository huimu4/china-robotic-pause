# -*- coding: utf-8 -*-
"""Wire china-force-sensor-wrist-joint-split into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-force-sensor-wrist-joint-split"
IMG = "assets/products/china-force-sensor-wrist-joint-split.webp"
DATE = "2026-12-30"
RSS = "Wed, 30 Dec 2026 07:00:00 +0000"

EN_TITLE = "China won the humanoid wrist sensor race. The bigger force-sensor market still sits in foreign hands"
DE_TITLE = "China hat das Rennen um die Humanoid-Handgelenksensoren gewonnen. Der größere Kraftsensor-Markt liegt noch in ausländischer Hand"
KO_TITLE = "중국은 휴머노이드 손목 센서 경기에서 이겼다. 더 큰 힘센서 시장은 여전히 외국 손에 있다"

EN_DECK = ("Chinese vendors took 92.8% of the 2025 humanoid six-axis sensor segment, but across every robot "
           "segment domestic share was only 58.8% by unit count; the joint layer and the industrial, research "
           "and aerospace high-end remain foreign-led.")
EN_EXCERPT = ("Humanoid wrist and ankle sensors: Link-touch, Kunwei and SRI hold 92.8% of the 2025 segment on "
              "13,200 six-axis units. The broader market is 58.8% domestic; joint torque sensors ship 10-to-1 "
              "and high-end ATI/Kistler design-ins still set the calibration language.")
EN_ALT = "A humanoid arm split into wrist six-axis sensor, ankle sensor and internal joint torque sensors, on a neutral studio background"
EN_NEWS = ("Chinese humanoid robots bought about 13,200 six-axis force/torque sensors worth roughly RMB 330m in "
           "2025, a CCID &amp; China Electronics News survey; the top three vendors, all Chinese, took 92.8% of "
           "that segment: Link-touch (Bluetech) 80.3%, Kunwei Technology 9.2%, Sunrise Instruments (SRI) 3.3%. "
           "The headline is one layer. Measured by unit shipments across all robot segments, MIR Ruiyi Industrial "
           "puts domestic vendors at 58.8% of the Chinese six-axis sensor market in 2025, forecast to reach 83.8% "
           "by 2030; a 2023 revenue tally had ATI 22.4%, SRI 12.2%, Epson 6.4%, Link-touch 4.8% and Kunwei 4.7%, "
           "with domestic suppliers just above 30% combined. The global robot force/torque sensor market was about "
           "USD 680m in 2025, forecast to USD 2.41bn by 2035 at a 13.5% CAGR (Dataintelo); Asia Pacific held 50% "
           "of 2025 value, six-axis units 68% of value, wrist and end-effector mounts 70%, while joint-integrated "
           "sensors grow fastest by position at 16.6% a year and single-axis joint torque sensors at 16.4%. "
           "MIR's 2025 demand mix by unit count: humanoid 43.7%, collaborative 29.7%, traditional industrial "
           "17.2%, automotive testing 3.9%, medical 3.5%, others 2.0%; inside the humanoid book wrists took "
           "53.3%, ankles 46.0%, dexterous hands 0.7%. A humanoid carries two to four six-axis units &mdash; two "
           "wrists and two ankles, some designs substituting three-axis units &mdash; and 28 to 30 single-axis "
           "joint torque sensors; CICC forecasts six-axis penetration above 30%. Link-touch shipped about 70,000 "
           "joint and six-axis sets in H1 2025, designs for one million joint sensors and 200,000 end-effector "
           "six-axis sets a year, and plans roughly 400,000 joint sets against 30,000&ndash;40,000 six-axis sets "
           "in 2026, a near ten-to-one ratio; backers include CATL, SAIC, GAC, AgiBot and Galbot, with a C+ "
           "round above RMB 100m in April 2026. Kunwei holds over 70% of collaborative-robot six-axis per a 2026 "
           "press tally; SRI is strongest in grinding/polishing and automotive crash testing, co-developing ten "
           "six-axis series with ABB and joining KUKA's ready2_grinding package. On price, a volume humanoid "
           "six-axis lists around RMB 10,000 (USD 1,420) in 2025 per Dataintelo; domestic mainstream runs RMB "
           "5,000&ndash;30,000, imported high-end RMB 70,000&ndash;80,000, and the Robotiq FT 300-S for UR arms "
           "lists about USD 10,643. A China Post Securities model takes the six-axis unit from RMB 25,000 in 2024 "
           "to RMB 5,018 by 2030, and the joint single-axis from RMB 2,000 to RMB 524; Fourier launched an "
           "optical humanoid sensor under RMB 5,000 in December 2025. By technology route, strain gauges hold "
           "72&ndash;79.4% of robot six-axis value, optical sensors grow fastest at 21.9% a year, capacitive "
           "14.9% and piezoelectric 9.4%. National standard GB/T 43199-2023 took effect in April 2024; the "
           "consensus gap still sits in sensitivity, crosstalk, overload capability and cross-axis coupling. "
           "Three signals to watch: whether domestic share spreads past the humanoid wrist into traditional "
           "industrial wrist, automotive testing and medical; the joint torque sensor book and its RMB 2,000 "
           "to 524 price curve; and whether vendors publish multi-year zero-drift and overload records that open "
           "aerospace, crash and surgical design-ins. Figures are converted at RMB 7.1 to the dollar; the 92.8% "
           "share is a 2025 China humanoid segment tally and the 58.8% is MIR's all-segment unit-count share, "
           "kept separate. This analysis is based on public documents and is not investment advice.")

DE_DECK = ("Chinesische Anbieter hielten 92,8% des Humanoid-Sechs-Achsen-Segments 2025, doch über alle Roboterklassen "
           "lag der Inlandsanteil bei nur 58,8% nach Stückzahl; die Gelenkschicht und das Industrie-, Forschungs- "
           "und Luftfahrt-Premium bleiben ausländisch geführt.")
DE_EXCERPT = "Handgelenk- und Knöchelsensoren: Link-touch, Kunwei und SRI halten 92,8% des Segments 2025 auf 13.200 Sechs-Achsen-Einheiten. Der breitere Markt ist zu 58,8% heimisch; Gelenksensoren wachsen zehn zu eins, Premium-Design-ins von ATI/Kistler setzen die Kalibrierungssprache."
DE_ALT = "Ein Roboterarm, aufgeteilt in Handgelenk-Sechs-Achsen-Sensor, Knöchelsensor und internen Gelenk-Drehmomentsensor, neutraler Studiohintergrund"
DE_NEWS = ("Chinesische Humanoide kauften 2025 etwa 13.200 Sechs-Achsen-Kraft-/Momentsensoren im Wert von rund "
           "330 Mio. Yuan, so eine CCID &amp; China Electronics News-Erhebung; die drei ersten Anbieter, allesamt "
           "chinesisch, hielten 92,8% dieses Segments: Link-touch (Bluetech) 80,3%, Kunwei Technology 9,2%, "
           "Sunrise Instruments (SRI) 3,3%. Die Schlagzeile ist eine Schicht. Gemessen an den Stückzahlen über "
           "alle Roboterklassen schätzt MIR Ruiyi Industrial den heimischen Anbieteranteil 2025 auf 58,8% des "
           "chinesischen Sechs-Achsen-Marktes, bis 2030 auf 83,8% steigend; eine Umsatzbetrachtung 2023 hatte "
           "ATI 22,4%, SRI 12,2%, Epson 6,4%, Link-touch 4,8% und Kunwei 4,7%, heimische Anbieter zusammen knapp "
           "über 30%. Der globale Roboter-Kraft-/Momentsensor-Markt lag 2025 bei etwa 680 Mio. Dollar, Prognose "
           "2,41 Mrd. Dollar 2035 bei 13,5% CAGR (Dataintelo); Asien-Pazifik hielt 50% des Wertes 2025, Sechs-Achsen "
           "68%, Handgelenks- und End-Effektor-Montagen 70%, gelenkintegrierte Sensoren wachsen positionsbezogen "
           "am schnellsten mit 16,6% jährlich, einachsige Gelenk-Drehmomentsensoren mit 16,4%. MIRs "
           "Nachfragemix 2025 nach Stückzahl: Humanoide 43,7%, Cobots 29,7%, klassische Industrie 17,2%, "
           "Automobiltest 3,9%, Medizin 3,5%, Sonstige 2,0%; im Humanoidbuch Handgelenke 53,3%, Knöchel 46,0%, "
           "Dexterous Hands 0,7%. Ein Humanoid trägt zwei bis vier Sechs-Achsen-Einheiten &mdash; zwei Handgelenke, "
           "zwei Knöchel, einzelne Designs mit Drei-Achsen-Substitution &mdash; sowie 28 bis 30 einachsige "
           "Gelenk-Drehmomentsensoren; CICC prognostiziert Sechs-Achsen-Durchdringung über 30%. Link-touch "
           "verschiffte im H1 2025 etwa 70.000 Gelenk- und Sechs-Achsen-Sätze, plant eine Million Gelenksensoren "
           "und 200.000 End-Effektor-Sechs-Achsen pro Jahr und sieht 2026 rund 400.000 Gelenksätze gegen "
           "30.000&ndash;40.000 Sechs-Achsen-Sätze vor, ein Verhältnis von nahezu zehn zu eins; Geldgeber "
           "CATL, SAIC, GAC, AgiBot und Galbot, C+-Runde über 100 Mio. Yuan im April 2026. Kunwei hält über 70% "
           "des Cobot-Sechs-Achsen nach einer Pressezählung 2026; SRI ist stärkste Position in Schleifen/-Polieren "
           "und Crash-Tests, mit zehn Sechs-Achsen-Serien an der Seite von ABB und im KUKA-ready2_grinding-Paket. "
           "Beim Preis listet ein Massen-Humanoid-Sechs-Achsen 2025 etwa 10.000 Yuan (1.420 Dollar) nach Dataintelo; "
           "heimisches Hauptband 5.000&ndash;30.000 Yuan, importiertes Premium 70.000&ndash;80.000 Yuan, Robotiq "
           "FT 300-S für UR-Arme etwa 10.643 Dollar. Ein China-Post-Modell führt die Sechs-Achsen-Einheit von "
           "25.000 Yuan 2024 auf 5.018 Yuan 2030, das Gelenk einachsig von 2.000 auf 524 Yuan; Fourier brachte "
           "Dezember 2025 einen optischen Humanoidsensor unter 5.000 Yuan. Nach Technologiepfad halten Dehnungsmessstreifen "
           "72&ndash;79,4% des Roboter-Sechs-Achsen-Wertes, optisch wächst am schnellsten mit 21,9% jährlich, "
           "kapazitiv 14,9%, piezoelektrisch 9,4%. Der nationale Standard GB/T 43199-2023 trat im April 2024 in "
           "Kraft; die Konsenslücke sitzt weiter in Empfindlichkeit, Übersprechen, Überlastfähigkeit und "
           "Querkopplung. Drei Signale: ob sich der Inlandsanteil über das Humanoid-Handgelenk hinaus in "
           "Industriehandgelenk, Automobiltest und Medizin ausbreitet; das Gelenk-Drehmomentsensor-Buch und die "
           "Kurve von 2.000 auf 524 Yuan; und ob Anbieter mehrjährige Nullpunkt- und Überlastdaten veröffentlichen, "
           "die Luftfahrt-, Crash- und chirurgische Design-ins öffnen. Umrechnung 7,1 Yuan je Dollar; die 92,8%-Share "
           "ist eine China-Humanoid-Segmentbetrachtung 2025, die 58,8% MIRs All-Segment-Stückzahlshare, getrennt "
           "geführt. Diese Analyse beruht auf öffentlichen Dokumenten und ist keine Anlageberatung.")

KO_DECK = ("2025 휴머노이드 6축 부문은 중국사가 92.8%를 가졌지만, 전 로봇 부문 합산 국내 점유는 수량 기준 58.8%에 불과하다. 관절 계층과 산업·연구·항공우주 고급 구간은 외국 주도다.")
KO_EXCERPT = "손목·발목 센서: 블루터치·쿤웨이·SRI가 2025 부문 92.8%(1만 3,200개)를 차지했다. 전체 시장은 58.8% 국내, 관절 센서는 10대 1로 늘고 고급 ATI/Kistler 설계 도입이 교정 언어를 정한다."
KO_ALT = "손목 6축 센서, 발목 센서, 내부 관절 토크 센서로 분해된 휴머노이드 팔, 중립 스튜디오 배경"
KO_NEWS = ("2025년 중국 휴머노이드 로봇은 약 1만 3,200개의 6축 힘/모멘트 센서를 약 3.3억 위안어치 구매했다(CCID·중국전자신문 조사). 상위 3개 공급사는 모두 중국계로 92.8%를 나눠 가졌다: 블루터치(Link-touch) 80.3%, 쿤웨이(Kunwei) 9.2%, SRI 3.3%. 헤드라인은 한 계층이다. MIR 집계 기준 모든 로봇 부문 단위 수량으로 합치면 2025년 국내 공급사 점유는 58.8%이고 2030년 83.8%로 예상한다. 2023년 매출 집계는 ATI 22.4%, SRI 12.2%, Epson 6.4%, 블루터치 4.8%, 쿤웨이 4.7%였고 국내사 합산이 30%를 간신히 넘었다. 글로벌 로봇 힘/모멘트 센서 시장은 2025년 약 6.8억 달러에서 2035년 24.1억 달러(CAGR 13.5%)로 예상되며(Dataintelo), 아시아태평양이 2025 가치의 50%, 6축이 68%, 손목·말단 장착이 70%를 맡고, 관절 통합 센서는 위치별 16.6%/년, 단축 관절 토크는 16.4%/년으로 가장 빠르게 자란다. MIR 2025 수요 구조(수량 기준)는 휴머노이드 43.7%, 협동 29.7%, 기존 산업 17.2%, 자동차 시험 3.9%, 의료 3.5%, 기타 2.0%다. 휴머노이드 내부는 손목 53.3%, 발목 46.0%, 덱스터러스 핸드 0.7%다. 휴머노이드당 2~4개의 6축(두 손목·두 발목, 일부 3축 대체)과 28~30개의 단축 관절 토크 센서를 달고, CICC는 6축 침투율 30% 이상으로 본다. 블루터치는 2025 상반기 관절·6축 약 7만 세트를 출하했고, 연간 관절 100만·말단 6축 20만 세트 설비를 갖췄으며, 2026년 계획은 관절 약 40만 세트 대 6축 3~4만 세트로 거의 10대 1이다. 투자자는 CATL·SAIC·GAC·智원·갤봇이며 2026년 4월 C+라운드 1억 위안 이상이다. 쿤웨이는 협동 로봇 6축 70% 이상(2026 언론 집계), SRI는 연마·충돌 시험 강세로 ABB와 6축 10 시리즈를 공동 개발했고 KUKA ready2_grinding 패키지에 들어갔다. 가격은 Dataintelo 기준 2025 양산 휴머노이드 6축이 약 1만 위안(1,420달러), 국내 주력 5,000~3만 위안, 수입 고급 7~8만 위안, Robotiq FT 300-S(UR용) 약 10,643달러다. 중우증권 모델은 6축 단가를 2024년 2.5만 위안에서 2030년 5,018위안으로, 관절 단축은 2,000위안에서 524위안으로 본다. Fourier는 2025년 12월 광학 휴머노이드 센서 5,000위안 미만을 냈다. 기술 노선은 스트레인 게이지가 로봇 6축 가치의 72~79.4%, 광학이 21.9%/년 최고 성장, 정전용량 14.9%, 압전 9.4%다. 국가표준 GB/T 43199-2023은 2024년 4월 시행됐고, 남은 격차는 감도·크로스토크·과부하·축간 결합으로 합의된다. 관측점은 셋: 국내 점유가 휴머노이드 손목 밖 산업 손목·자동차 시험·의료로 확산하는지, 관절 토크 센서 책과 2,000→524위안 단가 곡선, 다년 영점 드리프트·과부하 기록을 공개해 항공우주·충돌·수술 설계 도입을 여는지. 환산은 1위안=7.1달러. 92.8%는 2025 중국 휴머노이드 6축 한 부문 집계, 58.8%는 MIR 전 부문 수량 점유로 별도 구분한다. 본 분석은 공개 문서 기반이며 투자 조언이 아니다.")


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
          <div class="tag-row"><span class="tag blue">Sensors</span> <span class="tag amber">Force &amp; Torque</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 30, 2026 &middot; Sensors</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">China won the humanoid wrist sensor race. The bigger force-sensor market still sits in foreign hands</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: CCID &middot; China Electronics News &middot; MIR &middot; Dataintelo &middot; China Post Securities &middot; QYResearch &middot; CICC &middot; Hypersen &middot; Kistler &middot; broker notes &middot; trade press &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">30 December 2026</time><span class="meta-sep">&middot;</span><span>Sensors</span></p>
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
  <div class="tag-row"><span class="tag teal">Sensoren</span><span class="tag">30. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>59 Artikel auf Deutsch", "<p>60 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">30. Dez. 2026 &middot; Sensoren</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">China hat das Rennen um die Humanoid-Handgelenksensoren gewonnen. Der größere Kraftsensor-Markt liegt noch in ausländischer Hand</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: CCID &middot; China Electronics News &middot; MIR &middot; Dataintelo &middot; China Post Securities &middot; QYResearch &middot; CICC &middot; Hypersen &middot; Kistler &middot; Broker-Notizen &middot; Fachpresse</div>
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
            <p class="insight-meta"><time datetime="{DATE}">30. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Sensoren</span></p>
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
          <div class="tag-row"><span class="tag blue">센서</span> <span class="tag amber">2026.12.30</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("126편의 글", "127편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-30</div>
          <h3><a href="{SLUG}.html">중국은 휴머노이드 손목 센서 경기에서 이겼다. 더 큰 힘센서 시장은 여전히 외국 손에 있다</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: CCID &middot; 중국전자신문 &middot; MIR &middot; Dataintelo &middot; 중우증권 &middot; QYResearch &middot; CICC &middot; 하이퍼센 &middot; Kistler &middot; 증권사 노트 &middot; 업계 보도</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 30일</time><span class="meta-sep">&middot;</span><span>센서</span></p>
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
    <description>Chinese vendors took 92.8% of the 2025 humanoid six-axis segment on 13,200 units, but across all robot segments domestic share was only 58.8% by unit count. The joint torque layer and the industrial, research and aerospace high-end remain foreign-led; the 92.8% is a wrist-layer win, not the whole force-sensor market.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
