# -*- coding: utf-8 -*-
"""Wire china-robot-export-customs-breakdown into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-robot-export-customs-breakdown"
IMG = "assets/products/china-robot-export-customs-breakdown.webp"
DATE = "2027-01-02"
RSS = "Sat, 02 Jan 2027 01:20:00 +0000"

EN_TITLE = "China Robot Exports Have No Single Customs Number: Cleaning, Bionic and Arms Are Separate Baskets"
DE_TITLE = "Chinas Roboter-Exporte haben keine Zollnummer: Reiniger, bionische Einheiten und Arme in getrennten Körben"
KO_TITLE = "중국 로봇 수출에 단일 세관번호 없다: 청소기·생체모방·암은 별개 바구니"

EN_DECK = ("The customs ledger splits robot exports across separate HS headings: industrial arms US$1.654bn in "
           "Jan&ndash;Oct 2026 (+22.8%), a wide all-robots basket RMB24.85bn in H1 (+359%) that is over 70% cleaning "
           "machines, and a new 8479.8970 bionic line. China became a net industrial-robot exporter in 2025, but the "
           "surplus is thin (US$296.5m) and 72.1% of imports still come from Japan; ordinary trade is 79.9% of exports.")
EN_EXCERPT = ("There is no single Chinese robot-export customs number. Industrial arms sit under HS 8479.50, humanoid and "
              "quadruped bionic machines under the new 8479.8970 line, cleaning machines under 8508, and parts under 8483, "
              "8501 and 8537. The wide RMB24.85bn H1 2026 basket is over 70% cleaning robots; industrial robots were about "
              "US$0.89bn. The three baskets are not additive, and a 359% headline partly reflects a new tariff line and "
              "cleaning-machine mix rather than an industrial-arm surge.")
EN_ALT = "Customs tariff-barrel breakdown: industrial arms, humanoid and quadruped bionic machines and cleaning robots split across HS codes, export destination map and unit-average chart, neutral flat editorial illustration"
EN_NEWS = ("China's customs statistics do not contain one unified robot-export figure. The industrial-robot bucket "
           "(HS 8479.50 series, plus dedicated welding, transfer, painting and handling lines) reached US$1,654.3m in "
           "exports for January&ndash;October 2026, up 22.8% year on year, with imports US$1,342.7m (+15.8%) and a net "
           "surplus of US$311.6m (+124.6%). In full-year 2025 the bucket exported US$1,672.8m (+48.0%) against imports "
           "US$1,376.2m (+10.5%), a US$296.5m net surplus that turned a prior deficit positive: China became a net "
           "exporter of industrial robots, but the cushion over imports is narrow. By product in Jan&ndash;Oct, plain "
           "industrial robots were US$560.9m (33.9%), other multi-function US$430.5m (26.0%), other-not-listed US$281.3m "
           "(17.0%), collaboratives US$123.8m (7.5%, +60.0%), arc welding US$115.2m (7.0%), painting US$90.6m (5.5%), "
           "IC transfer US$17.6m (-56.4%). Destinations: United States US$191.8m (11.6%, +143.9%), Vietnam US$132.7m "
           "(8.0%, -12.6%), India US$106.1m (6.4%), Thailand US$99.4m (6.0%), South Korea US$98.8m (6.0%), Brazil "
           "US$94.1m (5.7%, +224.3%), Germany US$87.2m (5.3%, +56.8%), Malaysia US$80.2m (4.9%, +109.1%), Russia "
           "US$79.8m (4.8%); ASEAN US$416.9m (25.2%), EU US$312.7m (18.9%, +25.4%). Japan supplied 72.1% of imports at "
           "US$968.4m (+23.6%), against South Korea 9.5% and Germany 5.1%; high-precision and wafer-transfer cells still "
           "come in. A second heading, 8479.8970 for smart bionic humanoids and quadrupeds, opened on 1 January 2026. "
           "January&ndash;July exports were 12,368 units worth RMB949m (US$133.7m) to 95 markets; the Yangtze Delta "
           "(Jiangsu, Zhejiang, Shanghai, Anhui) shipped 7,598 units worth RMB789m, 61.4% of units and 83.1% of value; "
           "Zhejiang alone 5,729 units, RMB585m. The declared unit average moved from RMB52,800 in January to RMB116,100 "
           "in July; November trade data show US$39.58m across 2,750 units at US$14,393/unit to 78 markets, led by UAE "
           "18.16%, Germany 15.41%, United States 15.24%, Japan 12.09%. A third basket, cleaning robots (8508), dominates "
           "the wide all-robots headline: a customs spokesperson put cleaning machines at over 70% of robot export "
           "value; the wide H1 2026 basket was reported at RMB24.85bn (~US$3.50bn, +359%, category undefined), with "
           "cleaning plus bionic RMB18.09bn and industrial RMB6.29bn (~US$0.89bn, +18.6%, 141 markets). On the 2025 wide "
           "basket of US$1.742bn (+51.95%), ordinary trade was 79.9% (US$1,392.6m), processing with imported materials "
           "9.5% (US$165.6m), overseas engineering exports 4.0%, special supervision zones 3.9%, bonded depots 1.4%, "
           "leasing, supplied-materials processing and border trade under 1% each; pure processing trade is under 10%. "
           "Export provinces Jan&ndash;Oct: Guangdong US$455.5m (27.5%), Jiangsu US$323.1m (19.5%), Shanghai US$308.4m "
           "(18.6%), Zhejiang US$116.9m (7.1%), Anhui US$110.7m (6.7%). Unit averages are declared prices, not product "
           "quotes, and the 8479.50, 8479.5090 and 8479.8970 averages differ by SKU mix. Robot parts live under 8483 "
           "(reducers, screws), 8501 (motors) and 8537 (controllers); there is no official components roll-up. Export "
           "control Order No. 63 of 2026 licenses legged robots meeting weight, speed, endurance, jump or climb "
           "thresholds, high-torque joints above 200 N·m and 100 N·m/kg, and related software and technology. Caliber notes: "
           "the three baskets are not additive; wide-basket totals without a defined category are trade-press reports; "
           "research-firm shipment shares differ from customs value; Jan&ndash;Oct, Jan&ndash;Jul and first-half figures "
           "are different periods. RMB7.1 to the dollar; public-document analysis, not investment advice.")

DE_DECK = ("Das Zollbuch teilt Roboter-Exporte auf HS-Positionen auf: Industriearme US$1,654 Mrd. Jan&ndash;Okt 2026 "
           "(+22,8%), ein breiter All-Roboter-Korb RMB24,85 Mrd. im Halbjahr (+359%), über 70% Reiniger, und eine neue "
           "bionische Linie 8479.8970. China wurde 2025 Nettoexporteur, doch der Überschuss ist dünn (US$296,5 Mio.), "
           "72,1% der Importe kommen noch aus Japan; Standardhandel 79,9% der Exporte.")
DE_EXCERPT = ("Es gibt keine einheitliche chinesische Roboter-Export-Zollnummer. Industriearme liegen unter HS 8479.50, "
              "humanoide und vierbeinige bionische Maschinen unter der neuen Linie 8479.8970, Reinigungsmaschinen unter "
              "8508, Bauteile unter 8483, 8501 und 8537. Der breite RMB24,85-Mrd.-Korb im H1 2026 ist über 70% "
              "Reinigungsroboter; Industrieroboter etwa US$0,89 Mrd. Die drei Körbe sind nicht addierbar, ein 359%-Schlag "
              "reflektiert teils eine neue Tariflinie und Reiniger-Mix statt eines Industriearm-Schubs.")
DE_ALT = "Zolltarif-Korbaufteilung: Industriearme, humanoide und vierbeinige bionische Maschinen und Reinigungsroboter auf HS-Codes aufgeteilt, Export-Zielkarte und Stückdurchschnitts-Diagramm, neutrale flache Editorial-Illustration"
DE_NEWS = ("Die chinesische Zollstatistik enthält keine einheitliche Roboter-Export-Zahl. Der Industrieroboter-Korb (HS "
           "8479.50-Serie, plus Schweiß-, Transfer-, Lackier- und Handling-Linien) erreichte Jan&ndash;Okt 2026 "
           "US$1.654,3 Mio. Exporte, plus 22,8% im Jahresvergleich, bei Importen US$1.342,7 Mio. (+15,8%) und einem "
           "Nettoüberschuss US$311,6 Mio. (+124,6%). Gesamtjahr 2025: Exporte US$1.672,8 Mio. (+48,0%), Importe "
           "US$1.376,2 Mio. (+10,5%), Nettoüberschuss US$296,5 Mio.; China wurde Nettoexporteur, doch das Polster ist dünn. "
           "Produkte Jan&ndash;Okt: einfache Industrieroboter US$560,9 Mio. (33,9%), andere Multifunktion US$430,5 Mio. "
           "(26,0%), Sonstige US$281,3 Mio. (17,0%), Kollaborative US$123,8 Mio. (7,5%, +60,0%), Lichtbogenschweißen "
           "US$115,2 Mio. (7,0%), Lackieren US$90,6 Mio. (5,5%), IC-Transfer US$17,6 Mio. (-56,4%). Ziele: USA "
           "US$191,8 Mio. (11,6%, +143,9%), Vietnam US$132,7 Mio. (8,0%, -12,6%), Indien US$106,1 Mio. (6,4%), Thailand "
           "US$99,4 Mio. (6,0%), Südkorea US$98,8 Mio. (6,0%), Brasilien US$94,1 Mio. (5,7%, +224,3%), Deutschland "
           "US$87,2 Mio. (5,3%, +56,8%), Malaysia US$80,2 Mio. (4,9%, +109,1%), Russland US$79,8 Mio. (4,8%); ASEAN "
           "US$416,9 Mio. (25,2%), EU US$312,7 Mio. (18,9%, +25,4%). Japan lieferte 72,1% der Importe, US$968,4 Mio. "
           "(+23,6%), Südkorea 9,5%, Deutschland 5,1%; Präzisions- und Wafer-Transfer-Zellen kommen noch herein. Eine "
           "zweite Position, 8479.8970 für intelligente bionische Humanoide und Vierbeiner, eröffnete am 1. Januar 2026. "
           "Jan&ndash;Jul: 12.368 Einheiten im Wert RMB949 Mio. (US$133,7 Mio.) in 95 Märkte; das Jangtse-Delta "
           "(Jiangsu, Zhejiang, Shanghai, Anhui) schickte 7.598 Einheiten RMB789 Mio., 61,4% der Einheiten und 83,1% des "
           "Werts; Zhejiang allein 5.729 Einheiten RMB585 Mio. Der deklarierte Stückdurchschnitt stieg von RMB52.800 im "
           "Januar auf RMB116.100 im Juli; November-Handelsdaten: US$39,58 Mio. über 2.750 Einheiten zu US$14.393/Einheit "
           "in 78 Märkte, angeführt von VAE 18,16%, Deutschland 15,41%, USA 15,24%, Japan 12,09%. Ein dritter Korb, "
           "Reinigungsroboter (8508), dominiert die breite All-Roboter-Schlagzeile; ein Zollsprecher bezifferte Reiniger "
           "auf über 70% des Roboter-Exportwerts. Der breite H1-2026-Korb wurde mit RMB24,85 Mrd. (~US$3,50 Mrd., "
           "+359%, Kategorie undefiniert) berichtet, Reinigung plus bionisch RMB18,09 Mrd., Industrie RMB6,29 Mrd. "
           "(~US$0,89 Mrd., +18,6%, 141 Märkte). Am breiten 2025-Korb US$1,742 Mrd. (+51,95%) war der Standardhandel "
           "79,9% (US$1.392,6 Mio.), Verarbeitung mit zugeführtem Material 9,5% (US$165,6 Mio.), Auslandsbau 4,0%, "
           "Sonderüberwachungszonen 3,9%, Zolllager 1,4%, Leasing, überlassenes Material und Grenzhandel je unter 1%; "
           "reine Verarbeitung liegt unter 10%. Exportprovinzen Jan&ndash;Okt: Guangdong US$455,5 Mio. (27,5%), Jiangsu "
           "US$323,1 Mio. (19,5%), Shanghai US$308,4 Mio. (18,6%), Zhejiang US$116,9 Mio. (7,1%), Anhui US$110,7 Mio. "
           "(6,7%). Stückdurchschnitte sind deklarierte Preise, keine Angebote, und die 8479.50-, 8479.5090- und "
           "8479.8970-Schnitte unterscheiden sich im SKU-Mix. Bauteile liegen unter 8483 (Getriebe, Spindeln), 8501 "
           "(Motoren) und 8537 (Steuerungen); eine offizielle Komponenten-Aufrechnung gibt es nicht. Exportkontrolle "
           "Verordnung Nr. 63 von 2026 lizenziert Beinroboter mit Gewichts-, Geschwindigkeits-, Ausdauer-, Sprung- oder "
           "Kletter-Schwellen, Hochmomentintegralgelenke über 200 N·m und 100 N·m/kg sowie zugehörige Software und "
           "Technologie. Kaliber: die drei Körbe sind nicht addierbar; breite Korbbestände ohne definierte Kategorie "
           "sind Fachpresse-Berichte; Forschungs-Anteile unterscheiden sich vom Zollwert; Jan&ndash;Okt, Jan&ndash;Jul "
           "und Halbjahr sind verschiedene Perioden. RMB7,1 zum Dollar; öffentlich-dokumentierte Analyse, keine "
           "Anlageberatung.")

KO_DECK = ("세관 장부가 로봇 수출을 별도 HS호번으로 나눕니다: 산업용 암 1~10월 US$16.543억(+22.8%), 상반기 폭넓은 바구니 RMB248.5억(+359%), 70% 이상 청소기, 신설 생체모방 라인 8479.8970. 중국은 2025 순수출국이 됐지만 흑자는 얇고(US$2.965억), 수입 72.1%는 일본산, 일반무역 79.9%입니다.")
KO_EXCERPT = ("단일 중국 로봇 수출 세관번호는 없습니다. 산업용 암은 HS 8479.50, 휴머노이드·사족 생체모방은 신설 8479.8970, 청소기는 8508, 부품은 8483·8501·8537에 잡힙니다. 2026 상반기 RMB248.5억 폭넓은 바구니의 70% 이상은 청소 로봇이고 산업용은 약 US$8.9억입니다. 세 바구니는 가산 불가하며, 359% 헤드라인은 신설 관세호번과 청소기 믹스에 기반할 뿐 산업용 암 급증은 아닙니다.")
KO_ALT = "세관 관세호번 바구니 분할: 산업용 암, 휴머노이드·사족 생체모방, 청소 로봇이 HS코드로 쪼개진 모습, 수출 목적지 지도와 단가 평균 차트, 중립 플랫 편집 삽화"
KO_NEWS = ("중국 세관 통계에 단일 로봇 수출 수치는 없습니다. 산업용 로봇 바구니(HS 8479.50 시리즈, 용접·이송·도장·핸들링 라인 포함)는 2026년 1~10월 수출 US$16.543억, 전년比 +22.8%, 수입 US$13.427억(+15.8%), 순흑자 US$3.116억(+124.6%)입니다. 2025 연간 수출 US$16.728억(+48.0%), 수입 US$13.762억(+10.5%), 순흑자 US$2.965억으로 전년 적자를 뒤집고 순수출국이 됐지만, 수입 위 완충 폭은 좁습니다. 제품별 1~10월: 일반 산업용 US$5.609억(33.9%), 기타 다기능 US$4.305억(26.0%), 기타 미열거 US$2.813억(17.0%), 협업 US$1.238억(7.5%, +60.0%), 아크 용접 US$1.152억(7.0%), 도장 US$0.906억(5.5%), IC 이송 US$0.176억(-56.4%). 목적지: 미국 US$1.918억(11.6%, +143.9%), 베트남 US$1.327억(8.0%, -12.6%), 인도 US$1.061억(6.4%), 태국 US$0.994억(6.0%), 한국 US$0.988억(6.0%), 브라질 US$0.941억(5.7%, +224.3%), 독일 US$0.872억(5.3%, +56.8%), 말레이시아 US$0.802억(4.9%, +109.1%), 러시아 US$0.798억(4.8%); 아세안 US$4.169억(25.2%), EU US$3.127억(18.9%, +25.4%). 수입은 일본이 72.1% US$9.684억(+23.6%), 한국 9.5%, 독일 5.1%이며, 고정밀·웨이퍼 이송 셀은 여전히 들어옵니다. 둘째 호번 8479.8970 지능형 생체모방 휴머노이드·사족은 2026년 1월 1일 신설됐습니다. 1~7월 수출 12,368대·RMB9.49억(US$1.337억), 95개 시장; 양쯔강 삼각주(장쑤·저장·상하이·안후이)가 7,598대·RMB7.89억(대수 61.4%, 금액 83.1%)을 보냈고, 저장 단독 5,729대·RMB5.85억입니다. 신고 평균 단가는 1월 RMB5.28만→7월 RMB11.61만 위안으로 올랐고, 11월 무역 데이터는 US$0.3958억·2,750대·US$14,393/대, 78개국, UAE 18.16%·독일 15.41%·미국 15.24%·일본 12.09%입니다. 셋째 바구니 청소 로봇(8508)이 폭넓은 헤드라인을 지배합니다. 세관 발언자는 청소기를 로봇 수출액의 70% 이상으로 봤고, 폭넓은 H1 2026 바구니는 RMB248.5억(~US$35.0억, +359%, 카테고리 미정의)으로 보도됐으며 청소+생체모방 RMB180.9억, 산업용 RMB62.9억(~US$8.9억, +18.6%, 141개 시장)입니다. 2025 폭넓은 바구니 US$17.422억(+51.95%)에서 일반무역 79.9%(US$13.926억), 수입자재 가공 9.5%(US$1.656억), 대외공사 4.0%, 특수감독구역 3.9%, 보세장소 1.4%, 리스·자재제공·변경무역 각 1% 미만; 순수 가공무역은 10% 미만입니다. 수출 성 1~10월: 광둥 US$4.555억(27.5%), 장쑤 US$3.231억(19.5%), 상하이 US$3.084억(18.6%), 저장 US$1.169억(7.1%), 안후이 US$1.107억(6.7%). 단가 평균은 신고 가격으로 제품 견적이 아니며 8479.50·8479.5090·8479.8970 평균은 SKU 믹스에 따라 다릅니다. 부품은 8483(감속기·스크류)·8501(모터)·8537(제어기)에 있으며 공식 부품 합계는 없습니다. 2026년 제63호 수출통제는 무게·속도·지속시간·점프·등반 임계치를 넘는 족형 로봇, 200 N·m·100 N·m/kg 초과 고토크 관절, 관련 소프트웨어·기술을 허가 대상으로 합니다. 칼리버 노트: 세 바구니는 가산 불가, 카테고리 미정의 폭넓은 수치는 매체 보도, 연구기관 출하 점유율은 세관 가치와 다른 척도, 1~10월·1~7월·상반기는 다른 기간입니다. RMB7.1/달러, 공개 문서 기반 분석, 투자 자문 아니다.")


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
          <div class="tag-row"><span class="tag blue">Customs</span> <span class="tag amber">Exports</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Jan 2, 2027 &middot; Customs caliber</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: GACC &middot; UIBE trade monitor &middot; MOFCOM guide &middot; trade press &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2 January 2027</time><span class="meta-sep">&middot;</span><span>Customs &amp; Trade</span></p>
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
  <div class="tag-row"><span class="tag teal">Zoll-Export</span><span class="tag">2. Jan. 2027</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>69 Artikel auf Deutsch", "<p>70 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">2. Jan. 2027 &middot; Zollkaliber</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: GACC &middot; UIBE-Handelsmonitor &middot; MOFCOM-Leitfaden &middot; Fachpresse</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2. Januar 2027</time><span class="meta-sep">&middot;</span><span>Zoll &amp; Handel</span></p>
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
          <div class="tag-row"><span class="tag blue">세관</span> <span class="tag amber">2027.01.02</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("136편의 글", "137편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2027-01-02</div>
          <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: 세관총서 · UIBE 무역 모니터 · MOFCOM 가이드 · 업계 보도</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2027년 1월 2일</time><span class="meta-sep">&middot;</span><span>세관·무역</span></p>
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
    <description>Robot exports split across separate HS headings: industrial arms 8479.50, bionic humanoids/quadrupeds 8479.8970, cleaning machines 8508, parts under 8483/8501/8537. The wide RMB24.85bn basket is over 70% cleaning; the three baskets are not additive; 2025 surplus is thin and 72.1% of imports still come from Japan.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
