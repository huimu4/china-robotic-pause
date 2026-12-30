# -*- coding: utf-8 -*-
"""Wire china-humanoid-factory-acceptance-kpi into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-humanoid-factory-acceptance-kpi"
IMG = "assets/products/china-humanoid-factory-acceptance-kpi.webp"
DATE = "2026-12-30"
RSS = "Wed, 30 Dec 2026 19:30:00 +0000"

EN_TITLE = "A 98% success rate does not pass factory acceptance. The second order does."
DE_TITLE = "Eine Erfolgsquote von 98 % besteht die Werksabnahme nicht. Die Zweitbestellung schon."
KO_TITLE = "98% 성공률로는 공장 수락을 통과하지 못한다. 두 번째 주문이 통과시킨다."

EN_DECK = ("Public humanoid pilot numbers are mostly targets or single scorecard slices. "
           "Factory acceptance needs a named station holding the takt, measured availability, an MTBF inside the downtime "
           "budget, and a repeat paid order from the same customer.")
EN_EXCERPT = ("A 98% demo success rate is not a passed acceptance. Figure-BMW ran 1,250+ hours but the 99% success "
              "and zero-intervention KPIs were targets, and Forbes found one working machine at a time. The real validation "
              "is the second paid order, measured availability and a failure interval that fits the downtime budget.")
EN_ALT = "A factory acceptance checklist and a robot cell on a neutral studio background, with a station gauge and an order stamp motif"
EN_NEWS = ("The best-documented humanoid deployment in the West ran about 1,250 hours over ten months at BMW's Spartanburg "
           "plant: Figure 02 loaded more than 90,000 sheet-metal parts and helped build over 30,000 BMW X3s on ten-hour "
           "weekday shifts. Figure published three KPIs &mdash; an 84-second total cycle with a 37-second load window, above "
           "99% successful cycles per shift, and zero human interventions per shift &mdash; but those were requirements and "
           "targets, and neither Figure nor BMW has published whether they were met. A Forbes review found the 2025 pilot "
           "ran one robot at a time with a second rotating for charging; the June 2026 follow-up was a non-production test "
           "with two or three robots, and after it ended no Figure robot was operating at the plant. Of four robots in the "
           "promotional video, BMW said one did the job and three did not participate; whether BMW paid, BMW declined to say. "
           "Factory acceptance does not run on demo success. A real plant opens a defined operational design domain &mdash; a "
           "named station, part mix, shift pattern &mdash; and scores task success, per-piece takt and intervention rate, "
           "paralleling the Western PPAP-style supplier qualification against OEE and ISO 22400 metrics. A 98% success rate "
           "is only the quality slice of OEE (availability times performance times quality); without availability and "
           "performance it is not comparable across vendors. A shift length is not uptime; a fastest recorded cycle is a "
           "peak, not the line's slowest acceptable cycle; an intervention rate splits voice commands, physical resets and "
           "unjams that are not equal labour. Cases reviewed: Xiaomi's March 2026 self-tapping-nut station ran three "
           "continuous hours at 90.2% install success and a 76-second takt, later cited at 98%; a two-robot sorting station "
           "ran 8h5m with two top-ups and a wheeled helper; figures are official and not third-party verified. Dongfeng's "
           "Mengshi half-humanoid sorts irregular hoses with a worker backstop, and the team concedes the night-shift "
           "failure rate may be higher; a Zhaofeng plant ran 15 Leju robots over two months and ~1,000 hours on 60,000+ "
           "parts at a 98% loading success, not independently verified. Boston Dynamics' Atlas at Hyundai's Georgia centre "
           "ran a one-week parts-sequencing test: 10&ndash;20 components per task, 60&ndash;120 seconds each, 98% end-to-end "
           "completion, 9.5% intervention rate (mostly voice), about one interruption every 20 minutes; runtime and "
           "availability were not published. Apptronik's Apollo 2 at Mercedes was reported at 96% on bracket kitting, but "
           "the metric definition is undefined and the project remains a proof of concept. The 2026 MIIT/SASAC real-scene "
           "action plan (document Gongxin Ting Lian Ke Han [2026] No. 256) asks provinces for at least 20 scenario units and "
           "central SOEs at least 10, and separates verified solutions from routine deployment under the slogan verify one, "
           "deploy a batch, drive a segment. On capital, four commitments sit under the word order, and only a repeat paid "
           "deployment validates the station: framework agreement, paid pilot, demo fleet, repeat commercial order. The "
           "strongest public acceptance signal is a second site: Agility's Digit GXO deployment in Georgia led to two more "
           "GXO facilities from early 2027, alongside AGCO and Asylon USAF programs, backed by USD 300m+ committed Digit 5 "
           "orders subject to milestones, features and specs, with 80,000+ cumulative operating hours and eight new customer "
           "deployments in 2026. Chinese 3C deals follow framework-then-pilot: AgiBot Elf G2 signed a several-hundred-"
           "million-yuan framework with Longcheer in October 2025, aired an eight-hour line broadcast in April 2026, and "
           "placed dozens of units on Lens Technology phone test stations (MMI, ANT, CAM, CAMCV) in November 2026 as a "
           "standardized sample to replicate only if process adaptation, integration and delivery all clear. UBTech sold "
           "921 full-size humanoids in H1 2026 but published little task-level operating data. On cost, the hardware body "
           "is cited falling from RMB 350,000 to about RMB 170,000, while custom fixtures, vision, PLC/MES/WMS integration, "
           "fencing and commissioning still run around RMB 80,000 per non-standard station &mdash; near a third of initial "
           "spend. A large automotive plant's downtime hour is estimated at USD 2.3m (Siemens Senseye 2024 survey); "
           "benchmarks frame good availability near 85&ndash;90%, first-pass yield 98&ndash;99.5%, world-class OEE above 85%. "
           "The comparator wage: China above-scale production workers RMB 80,739/year (~USD 11,372) in 2025; US BLS "
           "production-occupation employer cost USD 39.25/hour. The jobs that survive a real line stay narrow: bin-to-station "
           "handling, simple tending, labelling, inspection, test, patrol; welding and heavy assembly remain rare. Figures "
           "convert at RMB 7.1 to the dollar; success, uptime and hour figures are vendor- or customer-reported, "
           "projections and committed multi-year orders are milestone-conditioned, and this analysis is based on public "
           "documents and is not investment advice.")

DE_DECK = ("Öffentliche Humanoid-Pilotenzahlen sind meist Ziele oder einzelne Wertkartenschnitte. Die Werksabnahme "
           "braucht eine Station, die den Takt hält, gemessene Verfügbarkeit, einen MTBF im Ausfallbudget und einen "
           "wiederholten bezahlten Auftrag desselben Kunden.")
DE_EXCERPT = ("Eine 98%-Demo-Erfolgsquote ist keine bestandene Abnahme. Figure-BMW lief 1.250+ Stunden, doch die 99%-Erfolg "
              "und Null-Interventions-KPIs waren Ziele, und Forbes fand zeitweise eine Arbeitsmaschine. Die echte Validierung "
              "ist die zweite bezahlte Bestellung, gemessene Verfügbarkeit und ein Fehlerabstand im Ausfallbudget.")
DE_ALT = "Werksabnahme-Checkliste und eine Roboterzelle vor neutralem Studiohintergrund, mit Taktskala und Auftragsstempel-Motiv"
DE_NEWS = ("Der am besten dokumentierte humanoide Einsatz im Westen lief rund 1.250 Stunden über zehn Monate im BMW-Werk "
           "Spartanburg: Figure 02 belud mehr als 90.000 Blechteile und half, über 30.000 BMW X3 an Zehn-Stunden-"
           "Werktagsschichten zu bauen. Figure nannte drei KPIs &mdash; 84-Sekunden-Gesamtzyklus mit 37-Sekunden-Beladefenster, "
           "über 99% erfolgreiche Zyklen pro Schicht, null menschliche Eingriffe pro Schicht &mdash; doch das waren Anforderungen "
           "und Ziele, und weder Figure noch BMW hat veröffentlicht, ob sie erreicht wurden. Eine Forbes-Nachprüfung fand, "
           "der Pilot 2025 lief mit einem Roboter zeitweise, der zweite rotierte zum Laden; der Nachfolgeversuch im Juni 2026 "
           "war ein Nicht-Produktionstest mit zwei bis drei Robotern, und nach dessen Ende lief kein Figure-Roboter mehr im "
           "Werk. Von vier Robotern im Promo-Video sagte BMW, einer habe gearbeitet, drei nicht teilgenommen; ob BMW "
           "bezahlte, lehnte BMW ab zu beantworten. Die Werksabnahme läuft nicht nach Demo-Erfolg. Ein echtes Werk öffnet "
           "einen definierten Einsatzbereich &mdash; benannte Station, Teilemix, Schichtmodell &mdash; und bewertet Aufgabenerfolg, "
           "Einzelteiltakt und Eingriffsrate, parallel zur westlichen PPAP-artigen Zulieferqualifikation gegen OEE- und "
           "ISO-22400-Kennzahlen. Eine 98%-Erfolgsquote ist nur der Qualitätsschnitt der OEE (Verfügbarkeit mal Leistung mal "
           "Qualität); ohne Verfügbarkeit und Leistung ist sie zwischen Anbietern nicht vergleichbar. Schichtlänge ist keine "
           "Uptime; schnellster Lauf ist ein Peak, nicht der langsamste zulässige Zyklus; die Eingriffsrate teilt Sprachbefehle, "
           "physische Rücksetzer und Entklemmungen, die keine gleiche Arbeit sind. Fälle: Xiaomis März-2026-Nutstation lief "
           "drei Stunden am Stück bei 90,2% Montageerfolg und 76-Sekunden-Takt, später mit 98% angegeben; eine Zweiroboter-"
           "Sortierstation lief 8h5m mit zwei Nachladungen und rollendem Helfer; Zahlen offiziell, nicht Dritt-verifiziert. "
           "Dongfengs Mengshi-Halbhumanoid sortiert unregelmäßige Schläuche mit Arbeiter-Rückhalt, das Team räumt eine höhere "
           "Nachtfehlerrate ein; ein Zhaofeng-Werk lief 15 Leju-Roboter über zwei Monate und ~1.000 Stunden mit 60.000+ "
           "Teilen bei 98% Beladeerfolg, nicht unabhängig verifiziert. Boston Dynamics' Atlas im Hyundai-Zentrum in Georgia "
           "lief einen einwöchigen Sequenzier-Test: 10&ndash;20 Komponenten je Aufgabe, 60&ndash;120 Sekunden je Stück, 98% "
           "End-to-End-Abschluss, 9,5% Eingriffsrate (meist Sprache), etwa ein Eingriff alle 20 Minuten; Laufzeit und "
           "Verfügbarkeit blieben unveröffentlicht. Apptroniks Apollo 2 bei Mercedes wurde mit 96% am Brackett-Kitting "
           "berichtet, die Kennzahldefinition ist aber unbestimmt, Proof of Concept. Der MIIT-/SASAC-Aktionsplan 2026 "
           "(Dokument Gongxin Ting Lian Ke Han [2026] Nr. 256) bittet Provinzen um mindestens 20 Szenarioeinheiten und "
           "zentrale Staatsunternehmen um mindestens 10 und trennt verifizierte Lösungen vom Routineeinsatz nach dem "
           "Slogan eines verifizieren, ein Bündel einsetzen, einen Segment befördern. Beim Kapital sitzen vier Zusagen unter "
           "dem Wort Auftrag, und nur die wiederholte bezahlte Installation validiert die Station: Rahmenvereinbarung, "
           "bezahlter Pilot, Demo-Flotte, wiederholter kommerzieller Auftrag. Das stärkste öffentliche Abnahmesignal ist ein "
           "zweiter Standort: Agilitys Digit-GXO-Einsatz in Georgia führte ab Anfang 2027 zu zwei weiteren GXO-Einrichtungen, "
           "neben AGCO- und Asylon-USAF-Programmen, gestützt auf USD 300 Mio.+ festgelegte Digit-5-Aufträge mit Meilenstein-, "
           "Feature- und Spezifikationsbedingungen, 80.000+ kumulierten Betriebsstunden und acht neuen Kundeninstallationen "
           "2026. Chinesische 3C-Deals folgen Rahmen-dann-Pilot: AgiBot Elf G2 schloss Oktober 2025 einen mehrere-hundert-"
           "Millionen-Yuan-Rahmen mit Longcheer, sendete April 2026 eine Achtstunden-Liveübertragung und platzierte November "
           "2026 Dutzende Einheiten auf Lens-Technology-Handyteststationen (MMI, ANT, CAM, CAMCV) als standardisierte "
           "Stichprobe, die repliziert wird, wenn Prozessanpassung, Integration und Lieferung alle durchlaufen. UBTech "
           "verkaufte 921 großformatige Humanoide im H1 2026, veröffentlichte aber wenig aufgabenbezogene Betriebsdaten. Beim "
           "Kosten: der Hardware-Body fällt von 350.000 auf rund 170.000 Yuan, während Vorrichtungen, Vision, PLC/MES/WMS-"
           "Integration, Zäune und Inbetriebnahme noch rund 80.000 Yuan je Nichtstandardstation laufen &mdash; nahe ein Drittel "
           "des Ersteinwurfs. Eine Ausfallstunde im großen Autowerk wird auf 2,3 Mio. Dollar geschätzt (Siemens Senseye 2024); "
           "Benchmarks setzen gute Verfügbarkeit nahe 85&ndash;90%, Erstfehlerquote 98&ndash;99,5%, Weltklasse-OEE über 85%. "
           "Vergleichslohn: chinesische Produktion über Schwellen RMB 80.739/Jahr (~11.372 Dollar) 2025; US-BLS-"
           "Arbeitgeberkosten 39,25 Dollar/Stunde. Die Jobs, die eine echte Linie überleben, bleiben eng: Behälter-zu-Station, "
           "einfaches Tending, Etikettierung, Inspektion, Test, Streif; Schweißen und Schwermontage bleiben selten. Umrechnung "
           "7,1 Yuan je Dollar; Erfolg, Uptime und Stunden sind Anbieter-/Kunden-Angaben, Prognosen und festgelegte Mehrjahres-"
           "aufträge sind meilensteingebunden; diese Analyse beruht auf öffentlichen Dokumenten und ist keine Anlageberatung.")

KO_DECK = ("공개된 휴머노이드 파일럿 숫자는 대부분 목표이거나 스코어카드 한 조각이다. 공장 수락에는 택트를 지키는 지정 스테이션, 측정 가용성, 다운타임 예산 안 MTBF, 반복 유료 주문이 필요하다.")
KO_EXCERPT = ("98% 데모 성공률은 통과한 수락이 아니다. Figure–BMW는 1,250시간을 돌렸으나 99% 성공·제로 개입 KPI는 목표였고, 포브스 점검에선 한 번에 한 대만 일했다. 진짜 검증은 두 번째 유료 주문, 측정 가용성, 예산 안 고장 간격이다.")
KO_ALT = "공장 수락 체크리스트와 로봇 셀을 중립 스튜디오 배경에, 택트 게이지와 주문 도장 모티브"
KO_NEWS = ("서구에서 가장 잘 기록된 휴머노이드 투입은 BMW 스파탄버그 공장에서 약 10개월 1,250시간 이상을 돌린 Figure 02였다. 9만여 판금 부품을 적재하고 3만여 X3 만드를 도왔다. Figure는 84초 총 사이클(37초 적재 창), 조당 99% 이상 성공, 조당 개입 제로 세 가지 KPI를 냈지만 이는 요건이자 목표였고 달성 여부는 공개되지 않았다. 포브스 점검에 따르면 2025 파일럿은 한 대가 일하고 한 대가 충전 교대를 돌렸으며, 2026년 6월 후속은 비생산 시험 2~3대였고 종료 후 공장에 운행 중인 Figure가 없었다. 홍보 영상 네 대 중 한 대만 작업에 참여했고 대금 지급 여부는 BMW가 답변을 거부했다. 공장 수락은 데모 성공률로 돌아가지 않는다. 실제 공장은 정해진 운영 설계 범위(이름 붙은 스테이션·부품 구성·교대 모드)를 열고 작업 성공·단품 택트·개입률로 점수 매기며, 서구 PPAP 식 공급자 적격화와 OEE·ISO 22400 지표에 대응한다. 98% 성공률은 OEE(가용성×성능×품질)의 품질 조각일 뿐, 가용성·성능이 없으면 업체 간 비교가 안 된다. 조 길이가 가동률이 아니고, 최고 기록 사이클이 피크이며, 개입률은 음성 명령·물리 리셋·잼 해제를 같은 노동으로 묶지 않는다. 사례: 샤오미 2026년 3월 너트 스테이션은 3시간 연속 90.2% 체결 성공·76초 택트, 이후 98%로 보도; 이중 로봇 정렬 스테이션은 8분 5분 운영에 두 번 충전·바퀴 보조 로봇을 썼고 공식 수치로 제3자 검증은 없다. 둥펑 멍스 반신 휴머노이드는 불규칙 호스를 분류하고 작업자가 백스톱을 서며 야간 실패율이 더 높을 수 있다고 인정한다. 자오펑 공장은 레쥬 15대로 두 달·약 1,000시간 6만여 부품 98% 적재 성공(독립 검증 없음)이다. 현대 조지아 센터의 보스턴다이나믹스 Atlas는 주간 순서 지정 시험에서 작업당 10~20개, 개당 60~120초, 종단간 98% 완료, 개입률 9.5%(대부분 음성, 약 20분에 한 번)였고 계획 운영 시간·가용성은 공개되지 않았다. 아폴로 2 벤츠 시제품은 96%로 보도됐으나 지표 정의가 불명확한 PoC다. 2026년 공신부·국자위 실증 행동계획(공신탁련과함〔2026〕256호)은 성에 20개, 중앙 국유기업에 10개 이상 시나리오 단위를 요청하고 검증 해결책과 상시 투입을 갈라 하나 검증해 한 묶음 배치한다는 슬로건을 단다. 자본 측면에서는 '주문' 아래 프레임 합의·유료 파일럿·데모 함대·반복 상용 배치 네 가지 약속이 있고, 반복 유료 배치만 스테이션을 검증한다. 가장 강한 수락 신호는 두 번째 현장이다. Agility Digit의 GXO 조지아 투입은 2027년 초 두 곳 추가 GXO 시설로 이어졌고 AGCO·Asylon 미 공군 프로그램과 함께 Digit 5 연계 3억 달러 이상 마일스톤 조건부 확약, 8만여 누적 운영시간, 2026년 신규 고객 8곳 배치를 뒷받침한다. 중국 3C 거래는 프레임 다음 파일럿 경로다. 아기봇 Elf G2는 2025년 10월 롱치와 수억 위안 프레임을 맺고 2026년 4월 8시간 생중계를 했으며, 11월 렌즈테크 휴대폰 시험 스테이션(MMI·ANT·CAM·CAMCV)에 수십 대를 놓고 공정 적응·연동·납품이 통과해야 복제되는 표준 샘플로 삼았다. UBTech는 상반기 전신 휴머노이드 921대를 팔았지만 작업 단위 운영 데이터는 거의 공개하지 않았다. 비용 측면에서 본체는 35만 위안→약 17만 위안으로 떨어지지만 맞춤 지그·비전·PLC/MES/WMS 연동·펜스·시운전이 비표준 스테이션당 약 8만 위안, 초기 투입의 3분의 1 가까이 든다. 대형 자동차 공장 다운타임 1시간은 약 230만 달러(지멘스 Senseye 2024 조사)로 추정되고, 벤치마크는 양호 가용성 85~90%, 1차 합격률 98~99.5%, 세계급 OEE 85% 이상을 목표로 한다. 비교 임금은 중국 규모 이상 생직 연봉 80,739위안(약 1만 1,372달러, 2025), 미국 BLS 생산직 고용주 비용 39.25달러/시간이다. 실제 라인을 견디는 일은 빈투-스테이션 핸들링·단순 머신 텐딩·라벨·검사·시험·순찰로 좁고 용접·중조립은 여전히 드물다. 환율 7.1위안=1달러; 성공률·가동률·시간 수치는 업체·고객 발표, 예측과 확약 다년 주문은 마일스톤 조건부이며, 본 분석은 공개 문서 기반 투자 조언이 아니다.")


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
          <div class="tag-row"><span class="tag blue">Humanoid</span> <span class="tag amber">Acceptance</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 30, 2026 &middot; Humanoid</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: company statements &middot; Forbes / AInvest review &middot; MIIT &middot; Agility &middot; exchange filings &middot; OEE benchmarks &middot; trade press &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">30 December 2026</time><span class="meta-sep">&middot;</span><span>Humanoid</span></p>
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
  <div class="tag-row"><span class="tag teal">Humanoid</span><span class="tag">30. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>61 Artikel auf Deutsch", "<p>62 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">30. Dez. 2026 &middot; Humanoid</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: Firmenangaben &middot; Forbes/AInvest-Prüfung &middot; MIIT &middot; Agility &middot; Börsenfilings &middot; OEE-Benchmarks &middot; Fachpresse</div>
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
            <p class="insight-meta"><time datetime="{DATE}">30. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Humanoid</span></p>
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
          <div class="tag-row"><span class="tag blue">Humanoid</span> <span class="tag amber">2026.12.30</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("128편의 글", "129편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-30</div>
          <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: 기업 공시 · 포브스/AInvest 점검 · 공신부 · Agility · 증권사 필링 · OEE 벤치마크 · 업계 보도</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 30일</time><span class="meta-sep">&middot;</span><span>Humanoid</span></p>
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
    <description>Figure 02 ran 1,250+ hours at BMW Spartanburg, but its 99% success and zero-intervention KPIs were targets, not published results. A demo success rate does not pass factory acceptance: the validation is a station holding the takt, measured availability, an MTBF inside the downtime budget, and a repeat paid order. Figure-BMW, Atlas-Hyundai, Agility-GXO and Chinese 3C pilots read against real line KPIs.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
