# -*- coding: utf-8 -*-
"""Wire china-harmonic-margin-compression into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-harmonic-margin-compression"
IMG = "assets/products/china-harmonic-margin.webp"
DATE = "2026-12-28"
RSS = "Mon, 28 Dec 2026 08:00:00 +0000"

EN_TITLE = "China's reducer boom is volume. The margin is a different story"
DE_TITLE = "Chinas Getriebeboom ist das Volumen. Die Marge ist eine andere Geschichte"
KO_TITLE = "중국 감속기 출하량은 기록 경신인데, 마진은 다른 이야기"

EN_DECK = ("The leader grew revenue 45% in nine months of 2026 while gross margin fell to 32.7% from 52.5% in 2021. "
           "The price war started in standard industrial units and is now moving into humanoid-size reducers.")
EN_EXCERPT = ("Leaderdrive's gross margin dropped from 52.5% in 2021 to 32.71% in the first three quarters of 2026. "
              "Volume grew 72% in 2025; average selling price fell about 14.6%.")
EN_ALT = "A row of compact harmonic reducers on a machinist's workbench beside a robotic arm joint"
EN_NEWS = ("China's largest harmonic reducer maker, Leaderdrive (688017.SH), reported nine-month 2026 revenue of RMB 590.9m, "
           "up 45.30%, but gross margin of 32.71%, down 3.89 percentage points; the margin series runs from 52.52% in 2021 "
           "to the lowest level since 2021. In 2025 unit volume rose 72.48% while revenue rose 47.31%, implying an ASP about "
           "14.6% lower year on year. The second tier is pricing to share: Laifual (03952.HK) posted H1 revenue RMB 142.2m, "
           "up 80.1%, at a 27.3% gross margin, with an adjusted loss of RMB 4.1m after listing costs; private Tongchuan was "
           "near break-even on H1 figures. Incumbent Harmonic Drive Systems booked China sales of JPY 4.046bn for its fiscal "
           "year ending March 2026, down 28.0%. The price ladder in H1 2026 splits into standard industrial units at "
           "RMB 700&ndash;2,000, humanoid-size at RMB 1,500&ndash;3,000 and micro hand units at RMB 1,000&ndash;2,000. "
           "Third-party estimates put the 2026 Chinese reducer market at about RMB 4.8bn on 2.0m units, price down 11.6%.")

DE_DECK = ("Der Marktführer steigerte in den ersten neun Monaten 2026 den Umsatz um 45%, die Bruttomarge fiel von 52,5% (2021) "
           "auf 32,7%. Der Preiskampf begann im Standardsegment und erreicht jetzt die Humanoide-Größe.")
DE_EXCERPT = ("Leaderdrives Bruttomarge sank von 52,5% (2021) auf 32,71% in den ersten drei Quartalen 2026. "
              "2025 wuchs das Volumen um 72%, der Durchschnittspreis fiel um etwa 14,6%.")
DE_ALT = "Eine Reihe kompakter Harmonic-Getriebe auf einem Werkbanktisch neben einem Roboterarm-Gelenk"
DE_NEWS = ("Chinas größter Harmonic-Getriebehersteller Leaderdrive (688017.SH) meldete für neun Monate 2026 einen Umsatz von "
           "590,9 Mio. Yuan, plus 45,30%, bei einer Bruttomarge von 32,71%, minus 3,89 Prozentpunkte; die Marginreihe reicht "
           "von 52,52% (2021) bis zum niedrigsten Stand seit 2021. 2025 stieg das Volumen um 72,48%, der Umsatz um 47,31%, "
           "was einen ASP-Rückgang von etwa 14,6% impliziert. Die zweite Klasse preist auf Marktanteil: Laifual (03952.HK) "
           "erzielte H1-Umsatz 142,2 Mio. Yuan, plus 80,1%, bei 27,3% Bruttomarge, angepasstem Verlust von 4,1 Mio. Yuan "
           "nach Börsenkosten; das private Tongchuan lag im Halbjahr nahe am Gleichgewicht. Der Incumbent Harmonic Drive "
           "Systems verbuchte China-Umsätze von JPY 4,046 Mrd. für das Geschäftsjahr bis März 2026, minus 28,0%. Die "
           "Preisleiter im H1 2026 teilt sich in Standard-Industriegetriebe 700&ndash;2.000 Yuan, Humanoide-Größe "
           "1.500&ndash;3.000 Yuan und Mikro-Handeinheiten 1.000&ndash;2.000 Yuan. Drittschätzungen beziffern den "
           "chinesischen Getriebemarkt 2026 auf etwa 4,8 Mrd. Yuan bei 2,0 Mio. Einheiten, Preis minus 11,6%.")

KO_DECK = ("리더 업체는 2026년 9개월 매출을 45% 늘렸으나 매출총이익률은 2021년 52.5%에서 32.7%로 떨어졌다. "
           "가격 전쟁은 표준 산업용에서 시작해 휴머노이드 소형급으로 번지는 중이다.")
KO_EXCERPT = ("녹의협파 마진은 2021년 52.52%에서 2026년 3분기 32.71%로 하락했다. 2025년 물량 72% 증가, "
              "평균 단가는 약 14.6% 하락했다.")
KO_ALT = "로봇 팔 관절 옆 작업대에 놓인 소형 하모닉 감속기 여러 대"
KO_NEWS = ("중국 최대 하모닉 감속기 업체 녹의협파(688017.SH)는 2026년 9개월 매출 5억 9,090만 위안, 45.30% 증가, "
           "매출총이익률 32.71%, 3.89%포인트 하락을 공시했다. 마진 시리즈는 2021년 52.52%에서 2021년 이후 최저치다. "
           "2025년 판매량 72.48% 증가, 매출 47.31% 증가로 ASP는 약 14.6% 하락한 것으로 역산된다. 2위권은 점유율을 "
           "걸고 가격을 맞추고 있다. 래푸(03952.HK) H1 매출 1억 4,220만 위안, 80.1% 증가, 마진 27.3%, 상장 비용 "
           "제외 조정 손실 410만 위안; 비상장 톽촨은 반기 기준 근손익분기 근처였다. 기존 강자 HD Systems는 2026년 3월 "
           "마감 회계연도 중국 매출 JPY 40.46억, 28.0% 감소를 기록했다. 2026 상반기 가격 사다리는 표준 산업용 "
           "700&ndash;2,000위안, 휴머노이드 소형급 1,500&ndash;3,000위안, 핸드 마이크로 1,000&ndash;2,000위안으로 "
           "나뉜다. 제3자 추정 2026년 중국 감속기 시장은 약 48억 위안, 200만 대, 가격 11.6% 하락이다.")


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
          <div class="tag-row"><span class="tag blue">Components</span> <span class="tag amber">Margins</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 28, 2026 &middot; Components</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">Record reducer volume in China. The gross margin is sliding the other way</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: Leaderdrive filings &middot; Laifual interim report &middot; HD Systems filing &middot; GGII &middot; Dongwu Securities &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">28 December 2026</time><span class="meta-sep">&middot;</span><span>Components</span></p>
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
  <div class="tag-row"><span class="tag teal">Komponenten</span><span class="tag">28. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>55 Artikel auf Deutsch", "<p>56 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">28. Dez. 2026 &middot; Komponenten</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">Rekord-Absatz von Getrieben in China &ndash; die Bruttomarge läuft davon</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: Leaderdrive-Berichte &middot; Laifual-Halbjahresbericht &middot; HD Systems-Bericht &middot; GGII &middot; Dongwu Securities</div>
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
            <p class="insight-meta"><time datetime="{DATE}">28. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Komponenten</span></p>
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
          <div class="tag-row"><span class="tag blue">부품</span> <span class="tag amber">2026.12.28</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("122편의 글", "123편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-28</div>
          <h3><a href="{SLUG}.html">중국 감속기 물량은 기록 경신, 마진은 반대로 미끄러지는 중</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: 녹의협파 공시 &middot; 래푸 중간 실적 &middot; HD Systems 공시 &middot; GGII &middot; 동우증권</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 28일</time><span class="meta-sep">&middot;</span><span>부품</span></p>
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
    <description>Leaderdrive grew revenue 45% in the first nine months of 2026 while gross margin fell to 32.71%, down from 52.52% in 2021. The second tier prices to share: Laifual posted H1 revenue up 80.1% at a 27.3% margin, near break-even on an adjusted basis. The incumbent's China sales fell 28% year on year. The price war has moved from standard industrial units into humanoid-size reducers.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
