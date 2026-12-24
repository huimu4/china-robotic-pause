# -*- coding: utf-8 -*-
"""Wire dreame-expansion-crisis into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "dreame-expansion-crisis"
IMG = "assets/products/dreame-expansion-crisis.webp"
DATE = "2026-12-24"
RSS = "Thu, 24 Dec 2026 11:30:00 +0000"

EN_TITLE = "Dreame went from $10bn to $700m in six months"
DE_TITLE = "Dreame: von 10 Milliarden auf 700 Millionen Dollar"
KO_TITLE = "드리미, 6개월 만에 기업가치 10분의 1로"

EN_DECK = ("It still ships one in five cleaning robots sold worldwide and leads Europe. It also stretches supplier "
           "payables across 200 business units and a map of city funds. The anatomy of a cash crisis.")
EN_EXCERPT = ("A 42% quarterly drop in shipments, a RMB 70bn round that never closed, and a RMB 5bn rescue from JD.com. "
              "What the end of the Dreame universe actually prices.")
EN_ALT = "A robot vacuum on a dark warehouse floor between stacked cartons, with a lit doorway behind"

DE_DECK = ("Weiter jeder f&uuml;nfte Reinigungsroboter weltweit, weiter Platz eins in Europa. Zugleich gestundete "
           "Lieferantenrechnungen &uuml;ber 200 Gesch&auml;ftseinheiten und eine Landkarte der Stadtfonds. Anatomie einer Krise.")
DE_EXCERPT = ("&minus;42% Auslieferungen zum Vorquartal, eine 70-Mrd.-Runde ohne Abschluss, eine 5-Mrd.-Rettung von "
              "JD.com. Was das Ende des Dreame-Universums tats&auml;chlich bepreist.")
DE_ALT = "Ein Saugroboter auf dunklem Lagerboden zwischen gestapelten Kartons, dahinter eine beleuchtete T&uuml;r"

KO_DECK = ("세계 청소로봇 5대 중 1대, 유럽 1위는 그대로다. 동시에 200개 사업부와 도시 펀드 지도 위에서 협력사 외상값을 "
           "늘렸다. 현금 위기의 해부.")
KO_EXCERPT = ("분기 출하 42% 감소, 끝내 닫힌 700억 위안 라운드, JD닷컴의 50억 위안 구제. 드리미 유니버스의 종말이 "
              "실제로 매긴 가격.")
KO_ALT = "어두운 창고 바닥의 청소로봇과 쌓인 종이 상자, 뒤편의 불 켜진 출입구"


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
          <div class="tag-row"><span class="tag blue">Company</span> <span class="tag amber">Supply chain</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 24, 2026 &middot; Company</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">Dreame's valuation falls 93% in twelve months as JD.com moves in</a></h3>
          <p>JD.com is putting RMB 2&ndash;3bn in at a pre-money valuation of about RMB 5bn, against the RMB 70bn Dreame was seeking in June. The company is still the number two cleaning-robot maker worldwide with 19.4% of shipments and number one in Europe. Suppliers in Suzhou have been offered 24 installments and asked to waive penalties and their right to sue.</p>
          <div class="news-src">Source: LatePost &middot; Jiemian &middot; Caixin &middot; Chongguang Technology filing &#8599;</div>
        </article>
"""
t, crlf = read("news.html")
assert SLUG not in t
i = t.index('<article class="card news-item">')
t = t[:i] + en_news + "\n        " + t[i:]
write("news.html", t, crlf)
print("en news ok")

# ------------------------------------------------------------------ homepage
en_c1 = f"""        <article class="insight-card">
          <a class="insight-media" href="{SLUG}.html" tabindex="-1" aria-hidden="true">
            <img src="{IMG}" alt="{EN_ALT}" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="{DATE}">24 December 2026</time><span class="meta-sep">&middot;</span><span>Company</span></p>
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
  <div class="tag-row"><span class="tag teal">Unternehmen</span><span class="tag">24. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>51 Artikel auf Deutsch", "<p>52 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">24. Dez. 2026 &middot; Unternehmen</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">Dreames Bewertung f&auml;llt in zw&ouml;lf Monaten um 93%, JD.com steigt ein</a></h3>
  <p>JD.com investiert 2 bis 3 Mrd. Yuan bei einer Pre-Money-Bewertung von rund 5 Mrd. Yuan &mdash; nachdem Dreame im Juni 70 Mrd. Yuan gesucht hatte. Das Unternehmen ist weiter die Nummer zwei bei Reinigungsrobotern mit 19,4% der Auslieferungen und die Nummer eins in Europa. Lieferanten in Suzhou wurden 24 Raten angeboten, verbunden mit dem Verzicht auf Verzugszinsen und auf Klagen.</p>
  <div class="news-src">Quellen: LatePost &middot; Jiemian &middot; Caixin &middot; Pflichtmitteilung Chongguang Technology</div>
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
            <p class="insight-meta"><time datetime="{DATE}">24. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Unternehmen</span></p>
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
          <div class="tag-row"><span class="tag blue">기업 분석</span> <span class="tag amber">2026.12.24</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("118편의 글", "119편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-24</div>
          <h3><a href="{SLUG}.html">드리미 기업가치 1년 만에 93% 하락, JD닷컴이 들어온다</a></h3>
          <p>JD닷컴이 약 50억 위안 프리머니에 20억~30억 위안을 투자한다. 드리미가 6월에 찾던 700억 위안의 14분의 1이다. 회사는 여전히 세계 2위(점유율 19.4%)이고 유럽 1위다. 쑤저우 협력사에는 24회 분할상환과 함께 위약금·소송권 포기 각서가 제시됐다.</p>
          <div class="news-src">출처: 레이트포스트 &middot; 지엔미엔 &middot; 차이신 &middot; 춘광커지 공시</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 24일</time><span class="meta-sep">&middot;</span><span>기업</span></p>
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
    <description>Dreame still ships one in five cleaning robots sold worldwide and leads Europe on both units and revenue. It is also spreading supplier payables across 200 business units and a map of city guidance funds. Shipments fell 42% in the third quarter, a RMB 70bn round never closed, and JD.com is now investing RMB 2-3bn at a pre-money valuation of about RMB 5bn.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")