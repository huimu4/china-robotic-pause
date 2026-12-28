# -*- coding: utf-8 -*-
"""Wire china-humanoid-order-book into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-humanoid-order-book"
IMG = "assets/products/china-humanoid-invoices.webp"
DATE = "2026-12-28"
RSS = "Mon, 28 Dec 2026 03:30:00 +0000"

EN_TITLE = "China built 40,000 humanoids in six months. The invoices are another matter"
DE_TITLE = "China baute in sechs Monaten 40.000 Humanoide. Die Rechnungen sind etwas anderes"
KO_TITLE = "중국은 6개월에 휴머노이드 4만 대를 만들었다. 청구서는 다른 문제다"

EN_DECK = ("Production, shipments and revenue are three numbers, not one. Public procurement contracts show who buys: "
           "vocational universities, provincial labs and local state platforms, paying after acceptance and after the treasury releases the money.")
EN_EXCERPT = ("More than 40,000 humanoids came off Chinese lines in the first half of 2026; about 25,000 were sold to outside customers worldwide. "
              "The gap is inventory, and the invoice is addressed to a school.")
EN_ALT = "A humanoid robot standing in a bright university training hall beside workbenches and spare joints"
EN_NEWS = ("China's humanoid industry closed 2026 with four numbers that do not reconcile: over 40,000 units produced in the first half according to the "
           "industry ministry, about 25,000 shipped to outside customers worldwide according to IDC, 49,000 shipped over nine months in the CCID survey "
           "and 38,000 in Counterpoint's. Public procurement records explain the buyer mix. A vocational university in Harbin paid Unitree RMB 9.8m for a "
           "teaching and data-collection centre, half of it due after acceptance and after the finance bureau released the budget. Tianjin Vocational "
           "University bought three Leju Kuavo 4 Pro units at RMB 390,800 each; Dalian University of Technology tendered for 12 sets with a RMB 9.96m "
           "budget and no imported products allowed. UBTech's mid-year filing shows the cost of that model: receivable days of 216, 34.5% of receivables "
           "past one year, inventory days of 200, and contract liabilities of only RMB 133m against more than RMB 1bn of new orders.")

DE_DECK = ("Produktion, Auslieferung und Umsatz sind drei Zahlen, nicht eine. &Ouml;ffentliche Beschaffungsvertr&auml;ge zeigen, wer kauft: "
           "Berufsuniversit&auml;ten, Provinzlabore und kommunale Staatsplattformen, die nach der Abnahme und nach Freigabe der Haushaltsmittel zahlen.")
DE_EXCERPT = ("&Uuml;ber 40.000 Humanoide liefen im ersten Halbjahr 2026 in China vom Band, rund 25.000 wurden weltweit an externe Kunden verkauft. "
              "Die L&uuml;cke ist Lagerbestand, und die Rechnung ist an eine Schule adressiert.")
DE_ALT = "Ein humanoider Roboter in einer hellen Lehrhalle einer Universit&auml;t, neben Werkb&auml;nken und Ersatzgelenken"
DE_NEWS = ("Chinas Humanoidenindustrie beendet 2026 mit vier Zahlen, die nicht zusammenpassen: &uuml;ber 40.000 produzierte Einheiten im ersten Halbjahr "
           "laut Industrieministerium, rund 25.000 an externe Kunden weltweit ausgeliefert laut IDC, 49.000 &uuml;ber neun Monate in der CCID-Erhebung und "
           "38.000 bei Counterpoint. Die &ouml;ffentlichen Beschaffungsdaten erkl&auml;ren die K&auml;uferstruktur. Eine Berufsuniversit&auml;t in Harbin zahlte "
           "9,8 Mio. Yuan an Unitree f&uuml;r ein Lehr- und Datensammelzentrum, die H&auml;lfte nach Abnahme und nach Freigabe durch die Finanzbeh&ouml;rde. "
           "Die Berufsuniversit&auml;t Tianjin kaufte drei Leju Kuavo 4 Pro zu je 390.800 Yuan; die Technische Universit&auml;t Dalian schrieb zw&ouml;lf Sets "
           "mit 9,96 Mio. Yuan Budget aus, Importware ausgeschlossen. UBTechs Halbjahresbericht zeigt die Kosten dieses Modells: 216 Tage Forderungslaufzeit, "
           "34,5% der Forderungen &auml;lter als ein Jahr, 200 Tage Lagerdauer und nur 133 Mio. Yuan vertragliche Verbindlichkeiten gegen &uuml;ber 1 Mrd. Yuan "
           "neuer Auftr&auml;ge.")

KO_DECK = ("생산, 출하, 매출은 하나가 아니라 세 개의 숫자다. 공공조달 계약서는 누가 사는지 보여준다. 직업대학, 성급 연구소, 지방 국유 플랫폼이며 "
           "이들은 검수 후, 그리고 재정 당국이 예산을 방출한 뒤에 지급한다.")
KO_EXCERPT = ("2026년 상반기 중국 라인에서 휴머노이드 4만 대 이상이 나왔고, 세계 외부 고객에게 약 2만 5천 대가 팔렸다. "
              "그 격차는 재고이고, 청구서는 학교 앞으로 발행됐다.")
KO_ALT = "대학의 밝은 실습장에 서 있는 휴머노이드 로봇, 작업대와 예비 관절 부품"
KO_NEWS = ("중국 휴머노이드 산업은 2026년을 서로 맞지 않는 네 숫자로 마감했다. 공업정보화부 기준 상반기 생산 4만 대 이상, IDC 기준 세계 외부 고객 "
           "출하 약 2만 5천 대, CCID 조사 9개월 4만 9천 대, Counterpoint 3만 8천 대다. 공공조달 기록이 구매자 구성을 설명한다. 하얼빈의 한 직업대학은 "
           "위수에 교육·데이터 수집 센터 대금 980만 위안을 지급하며 절반은 검수 후, 재정 당국 예산 방출 후로 걸었다. 톈진 직업대학은 레쥐 Kuavo 4 Pro "
           "3대를 각 39만 800위안에 샀고, 다롄이공대학은 996만 위안 예산으로 12세트를 입찰에 붙이며 수입품을 배제했다. 유비테크노지 반기 보고서는 그 모델의 "
           "비용을 보여준다. 매출채권 회수 216일, 1년 초과 채권 34.5%, 재고 회전 200일, 신규 수주 10억 위안 초과에 계약부채는 1억 3,300만 위안뿐이다.")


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
          <div class="tag-row"><span class="tag blue">Humanoids</span> <span class="tag amber">Procurement</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 28, 2026 &middot; Humanoids</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">China made 40,000 humanoids in six months. The buyers were schools, labs and local state platforms</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: MIIT &middot; IDC &middot; CCID &middot; public procurement portals &middot; UBTech interim report &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">28 December 2026</time><span class="meta-sep">&middot;</span><span>Humanoids</span></p>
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
  <div class="tag-row"><span class="tag teal">Humanoide</span><span class="tag">28. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>54 Artikel auf Deutsch", "<p>55 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">28. Dez. 2026 &middot; Humanoide</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">40.000 Humanoide in sechs Monaten &ndash; die K&auml;ufer waren Schulen, Labore und kommunale Staatsplattformen</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: Industrieministerium &middot; IDC &middot; CCID &middot; Beschaffungsportale &middot; UBTech-Halbjahresbericht</div>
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
            <p class="insight-meta"><time datetime="{DATE}">28. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Humanoide</span></p>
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
          <div class="tag-row"><span class="tag blue">휴머노이드</span> <span class="tag amber">2026.12.28</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("121편의 글", "122편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-28</div>
          <h3><a href="{SLUG}.html">6개월에 4만 대 생산 &ndash; 구매자는 학교와 연구소, 지방 국유 플랫폼이었다</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: 공업정보화부 &middot; IDC &middot; CCID &middot; 조달 포털 &middot; 유비테크노지 반기 보고서</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 28일</time><span class="meta-sep">&middot;</span><span>휴머노이드</span></p>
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
    <description>China produced more than 40,000 humanoids in the first half of 2026 and shipped about 25,000 worldwide. Procurement contracts show the buyers: vocational universities, provincial labs and local state platforms, paying after acceptance and after the treasury releases funds. UBTech's mid-year filing shows the working capital cost: 216 receivable days and 133m yuan of customer prepayments against more than 1bn yuan of orders.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
