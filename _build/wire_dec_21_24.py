# -*- coding: utf-8 -*-
"""Wire china-robotics-week-dec-21-24 into indexes, sitemap and feed."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-robotics-week-dec-21-24"
IMG = "assets/products/robots-build-robots-beijing.webp"
DATE = "2026-12-24"
RSS = "Thu, 24 Dec 2026 09:00:00 +0000"

EN_TITLE = "China's robots now build robots. The money didn't follow."
DE_TITLE = "Chinas Roboter bauen jetzt Roboter. Das Geld folgt nicht."
KO_TITLE = "중국 로봇이 로봇을 만든다, 돈은 따라오지 않는다"

EN_DECK = ("A humanoid comes off the line in Yizhuang every hour, assembled by another humanoid. In the same three days, "
           "November funding fell to a fifth of June's peak and 74% of dexterous-hand demand still landed in laboratories.")
EN_EXCERPT = ("One robot an hour, built by another robot, on a line rated for 5,000 a year. The demand underneath it is still 4% industrial.")
EN_ALT = "A white wheeled humanoid robot tightening parts on a second humanoid standing on an assembly line in a dark factory"

DE_DECK = ("In Yizhuang verl&auml;sst st&uuml;ndlich ein Humanoider die Linie, montiert von einem anderen Humanoiden. In denselben drei Tagen "
           "fiel die November-Finanzierung auf ein F&uuml;nftel des Juni-Hochs, und 74% der Greifhand-Nachfrage gingen weiter an Labore.")
DE_EXCERPT = ("Ein Roboter pro Stunde, gebaut von einem anderen, auf einer Linie f&uuml;r 5.000 pro Jahr. Die Nachfrage darunter ist zu 4% industriell.")
DE_ALT = "Ein wei&szlig;er humanoider Roboter auf Radbasis montiert Teile an einem zweiten Humanoiden auf einer Fertigungslinie in einer dunklen Fabrik"

KO_DECK = ("이좌창에서는 다른 휴머노이드가 조립한 휴머노이드가 한 시간에 한 대씩 나온다. 같은 사흘 동안 11월 투자액은 6월 고점의 5분의 1로 줄고, "
           "덱스터러스 핸드 수요의 74%는 여전히 실험실로 갔다.")
KO_EXCERPT = ("한 시간에 한 대, 다른 로봇이 만든 로봇. 연 5,000대 설비이고, 그 아래 수요의 4%만 공장에 있다.")
KO_ALT = "어두운 공장의 조립라인에서 다른 휴머노이드의 부품을 조이는 흰색 바퀴형 휴머노이드 로봇"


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


# ------------------------------------------------------------------ EN articles.html
en_card = f"""
<article class="card">
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
          <p>{EN_DECK}</p>
          <div class="tag-row"><span class="tag blue">Industry</span> <span class="tag amber">Supply chain</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 24, 2026 &middot; Industry</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">Beijing puts a humanoid on a one-hour takt, and the funding curve goes the other way</a></h3>
          <p>The Yizhuang pilot line assembled a Tiangong 3.0 with a Tianyi 2.0 across seven operations, at a rated 5,000 units a year. MIR puts only 4% of China's dexterous-hand shipments on an industrial line; November embodied-AI funding came in at RMB 6.72bn, a fifth of June. Lingyi iTech's four assembly bases entered production, and Five Ages closed two rounds past USD 1bn on an EU CE certificate.</p>
          <div class="news-src">Source: Xinhua &middot; Business Insider &middot; Economic Observer &middot; 36Kr &middot; MIR &middot; GGII &#8599;</div>
        </article>
"""
t, crlf = read("news.html")
assert SLUG not in t
i = t.index('<article class="card news-item">')
t = t[:i] + en_news + "\n        " + t[i:]
write("news.html", t, crlf)
print("en news ok")

# ------------------------------------------------------------------ homepage latest
en_c1 = f"""        <article class="insight-card">
          <a class="insight-media" href="{SLUG}.html" tabindex="-1" aria-hidden="true">
            <img src="{IMG}" alt="{EN_ALT}" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="{DATE}">24 December 2026</time><span class="meta-sep">&middot;</span><span>Industry</span></p>
            <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
            <p class="insight-excerpt">{EN_EXCERPT}</p>
            <a class="insight-link" href="{SLUG}.html">Read the analysis <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
"""
en_c2 = """        <article class="insight-card">
          <a class="insight-media" href="openai-robot-brain-china-startups.html" tabindex="-1" aria-hidden="true">
            <img src="assets/products/openai-robot-brain.webp" alt="A chrome humanoid robot in a dark lab with a glowing neural network descending into its head" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="2026-12-22">22 December 2026</time><span class="meta-sep">&middot;</span><span>Frontier AI</span></p>
            <h3><a href="openai-robot-brain-china-startups.html">OpenAI's robot brain arrives, and China's startups do the math</a></h3>
            <p class="insight-excerpt">Ten days of releases took a general model from 45.6% to 67.8% on real hardware. In China, the launch was read as an audit of every company that builds a robot brain.</p>
            <a class="insight-link" href="openai-robot-brain-china-startups.html">Read the analysis <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
"""
t, crlf = read("index.html")
i = t.index('      <div class="insight-grid">\n')
gi = i + len('      <div class="insight-grid">\n')
a1 = t.index("<article", gi)
a2 = t.index("<article", t.index("</article>", a1))
end = t.index("</article>", a2) + len("</article>")
t = t[:gi] + en_c1 + en_c2 + t[end:]
write("index.html", t, crlf)
print("en homepage ok")

# ------------------------------------------------------------------ DE articles.html
de_card = f"""
<article class="card">
  <div class="tag-row"><span class="tag teal">Analyse</span><span class="tag">24. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">24. Dez. 2026 &middot; Industrie</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">Peking setzt Humanoiden auf Einstundentakt, die Finanzierungskurve dreht gegenl&auml;ufig</a></h3>
  <p>Die Pilotlinie in Yizhuang montierte einen Tiangong 3.0 mit einem Tianyi 2.0 in sieben Arbeitsschritten, ausgelegt auf 5.000 Einheiten pro Jahr. MIR zufolge gehen nur 4% der chinesischen Greifhand-Lieferungen an eine Industrieline; die Embodied-Finanzierung im November lag bei 6,72 Mrd. Yuan, einem F&uuml;nftel des Juni. Lingyi iTech nahm vier Montagebasen in Betrieb, Five Ages schloss zwei Runden &uuml;ber einer Milliarde Dollar auf ein EU-CE-Zertifikat.</p>
  <div class="news-src">Quellen: Xinhua &middot; Business Insider &middot; Economic Observer &middot; 36Kr &middot; MIR &middot; GGII</div>
</article>
"""
t, crlf = read("de/news.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', de_news)
write("de/news.html", t, crlf)
print("de news ok")

# ------------------------------------------------------------------ DE homepage latest
de_c1 = f"""        <article class="insight-card">
          <a class="insight-media" href="{SLUG}.html" tabindex="-1" aria-hidden="true">
            <img src="../{IMG}" alt="{DE_ALT}" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="{DATE}">24. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Industrie</span></p>
            <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
            <p class="insight-excerpt">{DE_EXCERPT}</p>
            <a class="insight-link" href="{SLUG}.html">Zur Analyse <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
"""
de_c2 = """        <article class="insight-card">
          <a class="insight-media" href="openai-robot-brain-china-startups.html" tabindex="-1" aria-hidden="true">
            <img src="../assets/products/openai-robot-brain.webp" alt="Ein chromgl&auml;nzender humanoider Roboter in einem dunklen Labor, ein leuchtendes neuronales Netz senkt sich in seinen Kopf" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="2026-12-22">22. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Frontier-KI</span></p>
            <h3><a href="openai-robot-brain-china-startups.html">OpenAIs Robotergehirn ist da, Chinas Startups rechnen nach</a></h3>
            <p class="insight-excerpt">GPT-6.3 Astra, Skydive und GPT-Ada bringen ein Generalmodell in echte Roboter. Chinesische Gr&uuml;nder und Medien streiten, ob das Robotergehirn zur Ware wird.</p>
            <a class="insight-link" href="openai-robot-brain-china-startups.html">Zur Analyse <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
"""
t, crlf = read("de/index.html")
i = t.index('      <div class="insight-grid">\n')
gi = i + len('      <div class="insight-grid">\n')
a1 = t.index("<article", gi)
a2 = t.index("<article", t.index("</article>", a1))
end = t.index("</article>", a2) + len("</article>")
t = t[:gi] + de_c1 + de_c2 + t[end:]
write("de/index.html", t, crlf)
print("de homepage ok")

# ------------------------------------------------------------------ KO articles.html
ko_card = f"""
<article class="card">
          <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
          <p>{KO_DECK}</p>
          <div class="tag-row"><span class="tag blue">산업 분석</span> <span class="tag amber">2026.12.24</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-24</div>
          <h3><a href="{SLUG}.html">베이징이 휴머노이드를 1시간 택트에 올렸다, 투자 곡선은 반대로 갔다</a></h3>
          <p>이좌창 시험라인은 톈이 2.0으로 톈궁 3.0을 일곱 공정에 걸쳐 조립했고, 설계 능력은 연 5,000대다. MIR 기준 중국 덱스터러스 핸드 출하의 산업 라인 비중은 4%에 그쳤고, 11월 체화 지능 투자는 67.2억 위안으로 6월의 5분의 1이다. 링이즈짜오는 네 곳 조립 기지를 가동했고, 파이브 에이지스는 EU CE 인증을 앞세워 두 라운드로 10억 달러를 넘겼다.</p>
          <div class="news-src">출처: 신화사 &middot; 비즈니스인사이더 &middot; 경제관찰보 &middot; 36Kr &middot; MIR &middot; GGII</div>
        </article>
"""
t, crlf = read("ko/news.html")
assert SLUG not in t
anchor = '      <div class="news-list">\n'
t = insert_after(t, anchor, ko_news)
write("ko/news.html", t, crlf)
print("ko news ok")

# ------------------------------------------------------------------ KO homepage latest
ko_c1 = f"""        <article class="insight-card">
          <a class="insight-media" href="{SLUG}.html" tabindex="-1" aria-hidden="true">
            <img src="../{IMG}" alt="{KO_ALT}" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 24일</time><span class="meta-sep">&middot;</span><span>산업</span></p>
            <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
            <p class="insight-excerpt">{KO_EXCERPT}</p>
            <a class="insight-link" href="{SLUG}.html">분석 읽기 <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
"""
ko_c2 = """        <article class="insight-card">
          <a class="insight-media" href="openai-robot-brain-china-startups.html" tabindex="-1" aria-hidden="true">
            <img src="../assets/products/openai-robot-brain.webp" alt="어두운 실험실의 크롬 휴머노이드 로봇과 머리로 내려오는 발광 신경망" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="2026-12-22">2026년 12월 22일</time><span class="meta-sep">&middot;</span><span>프런티어 AI</span></p>
            <h3><a href="openai-robot-brain-china-startups.html">오픈AI의 로봇 두뇌, 중국 스타트업이 셈을 시작했다</a></h3>
            <p class="insight-excerpt">GPT-6.3 Astra와 Skydive, GPT-Ada가 범용 모델을 실제 로봇에 넣었다. 중국 창업자와 매체는 로봇 두뇌가 범용재가 됐는지를 두고 갈린다.</p>
            <a class="insight-link" href="openai-robot-brain-china-startups.html">분석 읽기 <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
"""
t, crlf = read("ko/index.html")
i = t.index('      <div class="insight-grid">\n')
gi = i + len('      <div class="insight-grid">\n')
a1 = t.index("<article", gi)
a2 = t.index("<article", t.index("</article>", a1))
end = t.index("</article>", a2) + len("</article>")
t = t[:gi] + ko_c1 + ko_c2 + t[end:]
write("ko/index.html", t, crlf)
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
    <description>A Beijing pilot line now finishes a humanoid an hour, assembled by another humanoid, at a rated 5,000 units a year. In the same three days MIR put only 4% of dexterous-hand shipments on an industrial line, November embodied-AI funding fell to a fifth of June's peak, and Lingyi iTech's four assembly bases went into production.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = t.replace("<lastBuildDate>Tue, 22 Dec 2026 09:00:00 +0000</lastBuildDate>",
              f"<lastBuildDate>{RSS}</lastBuildDate>")
write("feed.xml", t, crlf)
print("feed ok")