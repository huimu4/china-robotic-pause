# -*- coding: utf-8 -*-
"""Wire china-surgical-robots-price-war into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-surgical-robots-price-war"
IMG = "assets/products/china-surgical-robots.webp"
DATE = "2026-12-27"
RSS = "Sun, 27 Dec 2026 10:20:00 +0000"

EN_TITLE = "China's surgical robots won the tender. The margin is still in the consumable"
DE_TITLE = "Chinas Operationsroboter gewinnen die Ausschreibung &ndash; die Marge bleibt beim Verbrauchsmaterial"
KO_TITLE = "중국 수술로봇은 입찰에서 이겼다. 마진은 아직 소모품에 있다"

EN_DECK = ("A national fee code, provincial bulk buying and a 143.6% permit increase turned robot surgery "
           "into a billable service. Domestic brands now take 63% of laparoscopic awards at a quarter off last year's price.")
EN_EXCERPT = ("Beijing wrote a price for robot surgery, forced provinces to bulk-buy the machines and lifted the permit cap. "
              "The install base is compounding. The consumable revenue meant to pay for it is still one-sixth of the business.")
EN_ALT = ("A white multi-arm surgical robot on a trolley beside an operating table under a surgical lamp")
EN_NEWS = ("China's robot-surgery market flipped in 2026. A January national fee catalogue gave robot-assisted operations 37 priced items; "
           "July rules put laparoscopic systems into compulsory provincial bulk buying; the 15th five-year plan lifted the laparoscopic permit "
           "allocation by 143.6% to 1,362 units. Domestic brands won 17 of 27 public laparoscopic awards in the first half, 63% against 38% a year "
           "earlier, while the average award price fell 25% to RMB 13.32m. TINAVI's procedures rose 27% and its revenue fell 16%; MicroPort MedBot "
           "guided to a first-half profit but has been suspended in Hong Kong since September; Jifeng Medical earned 69.8% of revenue abroad.")

DE_DECK = ("Eine nationale Geb&uuml;hrenposition, provinziale Mengenvergaben und 143,6% mehr Genehmigungen haben Roboterchirurgie "
           "zu einer abrechenbaren Leistung gemacht. Chinesische Marken holen 63% der Laparoskopie-Zuschl&auml;ge, ein Viertel billiger als im Vorjahr.")
DE_EXCERPT = ("Peking hat einen Preis f&uuml;r Roboterchirurgie geschrieben, die Provinzen zum Mengeneinkauf verpflichtet und die Quote angehoben. "
              "Der installierte Bestand w&auml;chst. Der wiederkehrende Umsatz, der ihn bezahlen soll, bleibt ein Sechstel des Gesch&auml;fts.")
DE_ALT = "Ein wei&szlig;er Operationsroboter mit mehreren Armen auf einem Wagen neben einem Operationstisch"
DE_NEWS = ("Der chinesische Markt f&uuml;r Roboterchirurgie hat sich 2026 gedreht. Ein nationaler Geb&uuml;hrenkatalog im Januar gab robotergest&uuml;tzten "
           "Eingriffen 37 Positionen; Juliregeln stellten laparoskopische Systeme unter provinziale Mengenvergabe; der 15. F&uuml;nfjahresplan hob die "
           "Genehmigungsquote um 143,6% auf 1.362 Einheiten. Chinesische Marken gewannen im ersten Halbjahr 17 von 27 &ouml;ffentlichen Zuschl&auml;gen "
           "(63% gegen 38%), der durchschnittliche Zuschlagspreis fiel um 25% auf 13,32 Mio. Yuan. Bei TINAVI stiegen die Eingriffe um 27%, der Umsatz "
           "fiel um 16%. MicroPort MedBot stellte einen Halbjahresgewinn in Aussicht, ist aber seit September in Hongkong ausgesetzt. Jifeng Medical "
           "erzielte 69,8% des Umsatzes im Ausland.")

KO_DECK = ("국가 수가 코드, 성 단위 대량구매, 143.6% 늘어난 허가 쿼터가 수술로봇을 '청구 가능한 서비스'로 바꿨다. "
           "복강경 입찰 63%를 자국 브랜드가 가져갔고 값은 1년 만에 25% 내렸다.")
KO_EXCERPT = ("중국은 수술로봇에 가격을 붙이고, 성에 대량구매를 강제하고, 허가 상한을 열었다. 설치 기반은 늘고 있다. "
              "그 기반을 먹여 살릴 반복 매출은 아직 사업의 6분의 1이다.")
KO_ALT = "수술등 아래 수술대 옆에 서 있는 흰색 다관절 수술로봇"
KO_NEWS = ("2026년 중국 수술로봇 시장의 방향이 뒤집혔다. 1월 국가 가격 지침이 로봇 보조 수술에 37개 항목을 붙였고, 7월 규정이 복강경 시스템을 "
           "성 단위 의무 대량구매에 넣었으며, 15차 5개년 계획이 복강경 허가 쿼터를 143.6% 늘려 1,362대로 올렸다. 상반기 공립병원 복강경 입찰 "
           "27대 중 17대(63%)를 자국 브랜드가 가져갔다. 1년 전은 38%였다. 평균 낙찰가는 25% 내린 1,332만 위안이다. 천지항은 수술이 27% 늘고 "
           "매출이 16% 줄었고, 미크로포트 메드봇은 상반기 흑자 전환을 예고했지만 9월부터 홍콩 거래가 정지됐다. 징펑의료는 매출의 69.8%를 해외에서 벌었다.")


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
          <div class="tag-row"><span class="tag blue">Medtech</span> <span class="tag amber">Prices</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 27, 2026 &middot; Medtech</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">China's robot-surgery market flipped in 2026. Prices fell by a quarter and the annuity has not caught up</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: Robotsci &middot; New Express &middot; HKEX filings &middot; Intuitive 10-Q &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">27 December 2026</time><span class="meta-sep">&middot;</span><span>Medtech</span></p>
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
  <div class="tag-row"><span class="tag teal">Medizintechnik</span><span class="tag">27. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>53 Artikel auf Deutsch", "<p>54 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">27. Dez. 2026 &middot; Medizintechnik</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">Chinas Markt f&uuml;r Roboterchirurgie hat sich 2026 gedreht &ndash; Preise ein Viertel tiefer, die Rente fehlt</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: Robotsci &middot; New Express &middot; HKEX-Unterlagen &middot; Intuitive 10-Q</div>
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
            <p class="insight-meta"><time datetime="{DATE}">27. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Medizintechnik</span></p>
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
          <div class="tag-row"><span class="tag blue">의료</span> <span class="tag amber">2026.12.27</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("120편의 글", "121편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-27</div>
          <h3><a href="{SLUG}.html">중국 수술로봇 시장이 뒤집혔다 &ndash; 값은 25% 내리고 반복 매출은 아직</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: 로봇과학망 &middot; 신쾌보 &middot; HKEX 공시 &middot; 인튜이티브 10-Q</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 27일</time><span class="meta-sep">&middot;</span><span>의료</span></p>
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
    <description>A January national fee catalogue gave robot-assisted surgery 37 priced items; July rules put laparoscopic systems into compulsory provincial bulk buying; the permit allocation rose 143.6%. Domestic brands won 63% of first-half laparoscopic awards while the average price fell 25%. What the install base costs to run.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
