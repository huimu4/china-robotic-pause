# -*- coding: utf-8 -*-
"""Wire deepseek-embodied-ai-bet into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "deepseek-embodied-ai-bet"
IMG = "assets/products/deepseek-embodied.webp"
DATE = "2026-12-25"
RSS = "Fri, 25 Dec 2026 11:40:00 +0000"

EN_TITLE = "DeepSeek bought a robot stack in 90 days. Then it posted job ads"
DE_TITLE = "DeepSeek kauft sich einen Roboter-Stack &ndash; und stellt ein"
KO_TITLE = "딥시크, 90일 만에 로봇 스택을 사들였다"

EN_DECK = ("A RMB 141m stake in Unitree, a $400m seed at Winverse AI, an undisclosed cheque into Grid Robotics, "
           "and December job ads asking for sim-to-real work and robot-body design.")
EN_EXCERPT = ("Three deals in four months: a body, a world model, a planner. In December the lab began hiring people "
              "who can run experiments on real machines. What the cheapest frontier lab in the world is assembling.")
EN_ALT = "A white humanoid robot standing in a dark data-centre aisle between server racks, seen from behind"

DE_DECK = ("141 Mio. Yuan f&uuml;r Unitree, eine 400-Mio.-Dollar-Runde bei Winverse AI, ein stiller Anteil an Grid "
           "Robotics &ndash; und im Dezember Stellenanzeigen zu Sim-to-Real und Robotermechanik.")
DE_EXCERPT = ("Drei Deals in vier Monaten: ein K&ouml;rper, ein Weltmodell, ein Planer. Im Dezember begann das Labor, "
              "Leute einzustellen, die Experimente an echten Maschinen fahren.")
DE_ALT = "Ein wei&szlig;er humanoider Roboter von hinten in einem dunklen Rechenzentrumsgang zwischen Serverschr&auml;nken"

KO_DECK = ("유니트리에 1억4100만 위안, 윈버스 AI에 4억 달러 밸류의 시드, 리거완우에 비공개 투자. 그리고 12월, "
           "시뮬레이션과 실기체 실험을 요구하는 채용 공고.")
KO_EXCERPT = ("4개월에 세 건. 몸체, 월드모델, 플래너. 12월에는 실제 로봇으로 실험할 사람을 뽑기 시작했다. "
              "세계에서 가장 싼 프런티어 랩이 조립하고 있는 것.")
KO_ALT = "어두운 데이터센터 통로의 서버랙 사이에 뒤를 보이며 서 있는 흰색 휴머노이드 로봇"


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
          <div class="tag-row"><span class="tag blue">Capital</span> <span class="tag amber">Embodied AI</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 25, 2026 &middot; Capital</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">DeepSeek has taken three embodied-AI positions and started hiring robot engineers</a></h3>
          <p>DeepSeek paid about RMB 141m for 933,399 Unitree shares in the August IPO placement, agreed to lead a tens-of-millions-dollar seed at Winverse AI at about $400m post-money, and joined Grid Robotics' first round. On December 1 it posted roles covering embodied data, simulation and robot motion control, and headhunters say body-level positions are open too. No headcount has been disclosed.</p>
          <div class="news-src">Source: 36Kr &middot; Securities Times &middot; STAR Market Daily &middot; Bloomberg &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">25 December 2026</time><span class="meta-sep">&middot;</span><span>Capital</span></p>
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
  <div class="tag-row"><span class="tag teal">Kapital</span><span class="tag">25. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>52 Artikel auf Deutsch", "<p>53 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">25. Dez. 2026 &middot; Kapital</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">DeepSeek h&auml;lt drei Positionen im Bereich verk&ouml;rperte KI &ndash; und stellt Roboterentwickler ein</a></h3>
  <p>DeepSeek zahlte rund 141 Mio. Yuan f&uuml;r 933.399 Unitree-Aktien aus der IPO-Platzierung im August, sagte die F&uuml;hrung einer Seed-Runde &uuml;ber mehrere zehn Millionen Dollar bei Winverse AI zu rund 400 Mio. Dollar Post-Money zu und beteiligte sich an der ersten Runde von Grid Robotics. Am 1. Dezember schrieb das Labor Stellen aus, die verk&ouml;rperte Daten, Simulation und Bewegungssteuerung abdecken; Headhunter berichten zudem von Rollen auf K&ouml;rperebene. Eine Headcount-Zahl nennt das Unternehmen nicht.</p>
  <div class="news-src">Quellen: 36Kr &middot; Securities Times &middot; STAR Market Daily &middot; Bloomberg</div>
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
            <p class="insight-meta"><time datetime="{DATE}">25. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Kapital</span></p>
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
          <div class="tag-row"><span class="tag blue">자본</span> <span class="tag amber">2026.12.25</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("119편의 글", "120편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-25</div>
          <h3><a href="{SLUG}.html">딥시크, 임바디드 AI에 세 건 투자하고 로봇 엔지니어 채용 시작</a></h3>
          <p>딥시크는 8월 유니트리 IPO 전략배정에 약 1억4100만 위안을 넣고 93만3399주를 받았다. 10월에는 윈버스 AI의 수천만 달러 시드를 대표 투자하기로 했고 투자 후 밸류는 약 4억 달러다. 리거완우 1차 라운드에도 참여했다. 12월 1일에는 임바디드 데이터, 시뮬레이션, 로봇 운동제어를 다루는 직무를 공고했고, 헤드헌터들은 몸체 레벨 직무도 열려 있다고 전한다. 채용 인원은 공개되지 않았다.</p>
          <div class="news-src">출처: 36Kr &middot; 증권시보 &middot; STAR마켓일보 &middot; 블룸버그</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 25일</time><span class="meta-sep">&middot;</span><span>자본</span></p>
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
    <description>DeepSeek paid about RMB 141m for 933,399 Unitree shares in the August IPO placement, agreed to lead a tens-of-millions-dollar seed at Winverse AI at about $400m post-money, and joined Grid Robotics' first round. On December 1 it posted roles covering embodied data, simulation and robot motion control; headhunters say body-level positions are open too. What the three positions cover, and what would count as proof.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")