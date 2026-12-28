# -*- coding: utf-8 -*-
"""Wire china-dexterous-hand-supply-chain into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-dexterous-hand-supply-chain"
IMG = "assets/products/china-dexterous-hand-supply-chain.webp"
DATE = "2026-12-29"
RSS = "Tue, 29 Dec 2026 16:00:00 +0000"

EN_TITLE = "China's robot hands are selling in volume. The hand makers may keep the least of it"
DE_TITLE = "Chinas Roboterhände verkaufen sich in großen Stückzahlen. Die Hersteller behalten am wenigsten davon"
KO_TITLE = "중국 로봇 손은 물량으로 팔린다. 만드는 쪽이 가장 적게 남긴다"

EN_DECK = ("China's hand makers shipped a tripled volume in 2025, but the value splits between OEM in-house "
           "take-back and catalogue component suppliers; standalone hand integrators may keep the least share.")
EN_EXCERPT = ("Unitree's March 2026 STAR response: 3,551 humanoids Jan&ndash;Sep 2026, only 27.2% carrying a hand, "
              "in-house already ahead of external purchases. GGII puts 2025 hand sales at 19,200, up 236.84%.")
EN_ALT = "Five-fingered robot hands split between an OEM assembly line and component modules under neutral studio light"
EN_NEWS = ("The dexterous hand is the fastest-rising end effector in China's humanoid build-out, and the value inside "
           "it is being re-divided. Unitree Robotics disclosed in its March 2026 STAR listing response that of the "
           "3,551 humanoids shipped between January and September 2026, only 27.2% carried a hand: 445 bought "
           "externally (12.53%) and 521 built in-house (14.67%), while 2,585 (72.80%) left without a hand; the "
           "in-house line has already overtaken external purchases. GGII counts 2025 hand sales at about 19,200 units, "
           "up 236.84% year on year, forecasting 70,200 in 2026 and above 430,000 by 2030. Independent integrators "
           "Inspire, LinkerBot, PaXini, BrainCo and Xynova sit alongside OEM in-house teams at Unitree, Agibot, "
           "UBTECH, Galbot and Fourier, and component extension makers Zhaowei, Leadshine, DH Robotics and OYMotion. "
           "Inspire shipped more than 10,000 hands in 2025, over half the domestic tally, and closed a several-hundred-"
           "million-yuan Series C3 in late December 2026; WUJI Technology disclosed confidential HKEX filing talks with "
           "CICC and Goldman Sachs. Upstream, Forlai New Materials delivered more than 30,000 tactile-skin sets to "
           "LinkerBot by end August 2026; Fiyta bought Changkong Gear for miniature hand reducers; Hanmu Electronics "
           "shipped more than 50,000 hand joint motors in H1 2026 and booked a 30,000-set European order; Lushan and "
           "Tonglian sit in sampling and small batch. The hand runs 14&ndash;18% of a humanoid's body cost; Morgan "
           "Stanley puts the Optimus hand at 17.3%, about $8,650&ndash;10,380 per hand. The 2026 shelf spans roughly "
           "$380 to $35,000, with a Shadow near $100,000 at the overseas high end. MIR puts research, education and "
           "data collection at 74.4% of 2025 domestic demand; third-party tallies put domestic yield at 60&ndash;70% "
           "against about 90% overseas.")

DE_DECK = ("Chinas Handhersteller verdreifachten 2025 das Volumen, der Wert verteilt sich aber zwischen OEM-Eigenbau "
           "und Katalog-Komponenten; eigenständige Integratoren behalten womöglich den geringsten Anteil.")
DE_EXCERPT = ("Unitrees STAR-Antwort März 2026: 3.551 Humanoide Jan&ndash;Sep 2026, nur 27,2 % mit Hand, Eigenbau "
              "bereits vor externem Bezug. GGII setzt den Hand-Absatz 2025 auf 19.200, plus 236,84 %.")
DE_ALT = "Fünffingrige Roboterhände zwischen OEM-Montagelinie und Komponentenmodulen im neutralen Studio"
DE_NEWS = ("Die dexteröse Hand ist der am schnellsten steigende Endeffektor im chinesischen Humanoid-Aufbau, und der "
           "Wert darin wird neu aufgeteilt. Unitree Robotics stellte in der STAR-Börsenantwort März 2026 dar, dass von "
           "den 3.551 zwischen Januar und September 2026 ausgelieferten Humanoiden nur 27,2 % eine Hand trugen: 445 "
           "extern bezogen (12,53 %) und 521 hausintern (14,67 %), während 2.585 (72,80 %) ohne Hand ausgingen; die "
           "interne Linie hat den externen Bezug bereits überholt. GGII zählt den Hand-Absatz 2025 auf rund 19.200 "
           "Einheiten, plus 236,84 % gegenüber dem Vorjahr, mit Prognosen von 70.200 für 2026 und über 430.000 bis "
           "2030. Unabhängige Integratoren wie Inspire, LinkerBot, PaXini, BrainCo und Xynova stehen neben OEM-Eigenbau "
           "bei Unitree, Agibot, UBTECH, Galbot und Fourier sowie Komponenten-Ausbauern wie Zhaowei, Leadshine, DH "
           "Robotics und OYMotion. Inspire lieferte 2025 mehr als 10.000 Hände, über die Hälfte des Inlands-Tallies, "
           "und schloss Ende Dezember 2026 eine Series C3 im mehrhundertmillionen Yuan-Bereich; WUJI Technology "
           "bestätigte vertrauliche HKEX-Anmeldegespräche mit CICC und Goldman Sachs. Upstream lieferte Forlai New "
           "Materials bis Ende August 2026 mehr als 30.000 Taktilhaut-Sätze an LinkerBot; Fiyta kaufte Changkong Gear "
           "für Miniatur-Handgetriebe; Hanmu Electronics verschiffte im H1 2026 mehr als 50.000 Hand-Gelenkmotoren und "
           "buchte einen 30.000-Satz-Europaauftrag; Lushan und Tonglian sitzen in Musterung und Kleinserie. Die Hand "
           "macht 14&ndash;18 % der Körperkosten eines Humanoiden; Morgan Stanley setzt die Optimus-Hand auf 17,3 %, "
           "rund $8.650&ndash;10.380 pro Hand. Das Regal 2026 spannt sich über rund $380 bis $35.000, eine Shadow "
           "nahe $100.000 am ausländischen oberen Ende. MIR sieht Forschung, Bildung und Datenerfassung bei 74,4 % der "
           "Inlandsnachfrage 2025; Dritt-Tallien setzen Inlands-Ausbeute auf 60&ndash;70 % gegen etwa 90 % im Ausland.")

KO_DECK = ("2025년 중국 핸드 물량은 세 배 넘게 늘었으나 가치는 OEM 자체 개발과 카탈로그 부품사로 나뉘고, 독립 통합사가 가장 적게 남길 수 있다.")
KO_EXCERPT = ("유니트리 2026년 3월 STAR 회신: 1~9월 휴머노이드 3,551대 중 손 탑재 27.2%, 자체 개발이 외주를 추월. GGII 2025년 핸드 1만 9,200只, +236.84%.")
KO_ALT = "중립 스튜디오 조명 아래 OEM 조립 라인과 부품 모듈로 나뉜 다섯 손가락 로봇 손"
KO_NEWS = ("덱스터러스 핸드는 중국 휴머노이드 생산에서 가장 빠르게 오르는 끝단 장치이며, 그 안의 가치가 다시 분할되고 있다. 유니트리는 2026년 3월 STAR 상장 문답에서 1~9월 출하 휴머노이드 3,551대 중 손을 단 건 27.2%뿐이라고 밝혔다. 외주 445대(12.53%), 자체 521대(14.67%), 손 없는 2,585대(72.80%)이며, 자체 개발이 외주를 이미 추월했다. GGII는 2025년 핸드 판매를 약 1만 9,200只(전년 대비 +236.84%)로 집계하고 2026년 7만 200只, 2030년 43만 只 이상으로 전망한다. 인스파이어·링커봇·파시니·브레인코·자이노바 등 독립 통합사가 유니트리·즈유바·유비테크·갈봇·푸리에의 OEM 자체 개발, 자웨이·리드샤인·다한·오이모션의 부품 출격사와 나란히 섰다. 인스파이어는 2025년 1만 只 이상을 납품해 국내 시장 절반을 차지했고 2026년 12월 말 수억 위안 C3 라운드를 마쳤다. 우지는 CICC·골드만삭스와 HKEX 비밀 신청 협의를 확인했다. 업스트림에서 포라이는 8월 말까지 링커봇에 촉각 피부 3만 세트 이상을 납품했고, 비야다는 창쿙 기어를 인수해 미세 핸드 감속기를 확보했으며, 한무는 2026 상반기 손 관절 모터 5만 대 이상을 출하하고 유럽 3만 세트 주문을 받았다. 루산·통롄은 샘플·소량 단계다. 손은 휴머노이드 몸체 비용의 14~18%이며, 모건 스탠리는 옵티머스 손을 17.3%, 한 손 약 $8,650~10,380으로 잡는다. 2026년 선반은 약 $380~$35,000, 해외 고가 한쪽 섀도우는 약 $100,000다. MIR은 연구·교육·데이터 수집을 2025년 국내 수요의 74.4%로 보고, 제3자 집계는 국산 수율 60~70%, 해외 약 90%로 본다.")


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
          <div class="tag-row"><span class="tag blue">Components</span> <span class="tag amber">Hands</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 29, 2026 &middot; Components</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">China's hand makers sell volume. The integrators may keep the least</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: Unitree inquiry response &middot; GGII &middot; MIR &middot; Inspire C3 &middot; WUJI filing talks &middot; Forlai &middot; Fiyta &middot; Hanmu IR &middot; broker notes &middot; GrabaRobot &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">29 December 2026</time><span class="meta-sep">&middot;</span><span>Components</span></p>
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
  <div class="tag-row"><span class="tag teal">Komponenten</span><span class="tag">29. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>57 Artikel auf Deutsch", "<p>58 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">29. Dez. 2026 &middot; Komponenten</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">Chinas Handhersteller verkaufen Volumen. Die Integratoren behalten womöglich am wenigsten</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: Unitree-Anfrageantwort &middot; GGII &middot; MIR &middot; Inspire C3 &middot; WUJI-Anmeldung &middot; Forlai &middot; Fiyta &middot; Hanmu-IR &middot; Broker-Notizen &middot; GrabaRobot</div>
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
            <p class="insight-meta"><time datetime="{DATE}">29. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Komponenten</span></p>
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
          <div class="tag-row"><span class="tag blue">부품</span> <span class="tag amber">2026.12.29</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("124편의 글", "125편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-29</div>
          <h3><a href="{SLUG}.html">중국 핸드 제조사는 물량을 판다. 통합사가 가장 적게 남길 수도</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: 유니트리 문답 &middot; GGII &middot; MIR &middot; 인스파이어 C3 &middot; 우지 신청 협의 &middot; 포라이 &middot; 비야다 &middot; 한무 IR &middot; 증권사 노트 &middot; GrabaRobot</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 29일</time><span class="meta-sep">&middot;</span><span>부품</span></p>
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
    <description>China's dexterous-hand volume tripled in 2025, but the value splits between OEM in-house take-back and catalogue component suppliers. Unitree's March 2026 STAR response: 3,551 humanoids Jan&ndash;Sep 2026, only 27.2% carrying a hand; in-house ahead of external purchases. GGII counts 19,200 units, up 236.84%; MIR puts research, education and data collection at 74.4% of demand.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
