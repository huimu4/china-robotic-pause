# -*- coding: utf-8 -*-
"""Wire the new trilingual page into indexes, sitemap and feed."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "openai-robot-brain-china-startups"
IMG = "assets/products/openai-robot-brain.webp"
DATE = "2026-12-22"

EN_TITLE = "OpenAI's robot brain arrives, and China's startups do the math"
DE_TITLE = "OpenAIs Robotergehirn ist da, Chinas Startups rechnen nach"
KO_TITLE = "오픈AI의 로봇 두뇌, 중국 스타트업이 셈을 시작했다"

EN_ALT = "A chrome humanoid robot in a dark lab with a glowing neural network descending into its head"
EN_DECK = ("GPT-6.3 Astra went from 45.6% to 67.8% on real hardware in ten days, and Voyager added a real-time robotics API. "
           "Chinese founders answered in public, and split over whether the robot brain is still a business.")
EN_EXCERPT = ("Ten days of releases took a general model from 45.6% to 67.8% on real hardware. In China, the launch was read "
              "as an audit of every company that builds a robot brain.")

DE_ALT = "Ein chromglänzender humanoider Roboter in einem dunklen Labor, ein leuchtendes neuronales Netz senkt sich in seinen Kopf"
DE_DECK = ("GPT-6.3 Astra stieg binnen zehn Tagen von 45,6 auf 67,8 Prozent auf echter Hardware, Voyager brachte eine Echtzeit-Robotik-API. "
           "Chinas Gründer antworteten öffentlich &mdash; und sind gespalten, ob das Robotergehirn noch ein Geschäft ist.")
DE_EXCERPT = ("Zehn Tage Releases brachten ein Generalmodell von 45,6 auf 67,8 Prozent auf echter Hardware. In China wurde der Launch "
              "als Prüfung jedes Robotergehirn-Unternehmens gelesen.")

KO_ALT = "어두운 실험실의 크롬 휴머노이드 로봇과 머리로 내려오는 발광 신경망"
KO_DECK = ("GPT-6.3 Astra는 열흘 만에 실제 하드웨어에서 45.6%에서 67.8%로 올랐고, 보이저는 실시간 로보틱스 API를 내걸었다. "
           "중국 창업자들은 공개적으로 답했고, 로봇 두뇌가 여전히 사업인지를 두고 갈렸다.")
KO_EXCERPT = ("열흘 남짓의 발표로 범용 모델은 실제 하드웨어에서 45.6%에서 67.8%로 올랐다. 중국에서는 이번 발표를 로봇 두뇌 기업 "
              "전체에 대한 감사로 읽었다.")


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
          <div class="tag-row"><span class="tag blue">Industry</span> <span class="tag amber">Frontier AI</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""
<article class="card news-item">
          <span class="news-date">Dec 22, 2026 · Frontier AI</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">OpenAI opens Voyager with GPT-Ada, and China's robot-brain startups do the math</a></h3>
          <p>GPT-6.3 Astra lifted full-task success on 18 real-robot tasks from 45.6% to 67.8%, Skydive drove arms zero-shot within a day of launch, and GPT-Ada arrived with a real-time robotics API. Chinese coverage turned on one question: what is left for a company that sells the robot brain.</p>
          <div class="news-src">Source: Southern Metropolis Daily &middot; Caixin &middot; 36Kr &middot; Current Robotics &middot; OpenAI &#8599;</div>
        </article>
"""
t, crlf = read("news.html")
assert SLUG not in t
t = insert_after(t, '<article class="card news-item">', "")  # sanity: pattern exists
i = t.index('<article class="card news-item">')
t = t[:i] + en_news.strip("\n") + "\n" + t[i:]
write("news.html", t, crlf)
print("en news ok")

# ------------------------------------------------------------------ homepage latest: EN
en_c1 = f"""        <article class="insight-card">
          <a class="insight-media" href="{SLUG}.html" tabindex="-1" aria-hidden="true">
            <img src="{IMG}" alt="{EN_ALT}" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="{DATE}">22 December 2026</time><span class="meta-sep">·</span><span>Frontier AI</span></p>
            <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
            <p class="insight-excerpt">{EN_EXCERPT}</p>
            <a class="insight-link" href="{SLUG}.html">Read the analysis <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
"""
en_c2 = """        <article class="insight-card">
          <a class="insight-media" href="zju-jepa-claim-world-model.html" tabindex="-1" aria-hidden="true">
            <img src="assets/products/zju-jepa-latent.webp" alt="A robotic hand reaching toward a lattice of blue nodes with ghosted future poses behind it" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="2026-12-17">17 December 2026</time><span class="meta-sep">·</span><span>Frontier AI</span></p>
            <h3><a href="zju-jepa-claim-world-model.html">Three sentences, 12 million views: a Zhejiang PhD claims he solved JEPA</a></h3>
            <p class="insight-excerpt">Sun Junhan says he has "completely solved" JEPA, the architecture Yann LeCun pitches as the road past large language models. There is no paper or code yet — but two strangers have already rebuilt it.</p>
            <a class="insight-link" href="zju-jepa-claim-world-model.html">Read the analysis <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
"""


def replace_cards(rel, new_two, expect=2):
    t, crlf = read(rel)
    marker = '      <div class="insight-grid">\n'
    gi = t.index(marker) + len(marker)
    # find the matching close of the grid by counting <article ...> blocks
    start = gi
    pos = gi
    for _ in range(expect):
        a = t.index("<article", pos)
        b = t.index("</article>", a) + len("</article>")
        pos = b
    end = pos
    while t[end] in "\n ":
        end += 1
    t = t[:start] + new_two + t[end:]
    write(rel, t, crlf)
    print(rel, "ok")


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
  <div class="tag-row"><span class="tag teal">Analyse</span><span class="tag">22. Dez. 2026</span></div>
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
de_news = f"""
<article class="card news-item">
  <span class="news-date">22. Dez. 2026 · Frontier-KI</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">OpenAI öffnet Voyager mit GPT-Ada, und Chinas Robotergehirn-Startups rechnen nach</a></h3>
  <p>GPT-6.3 Astra hebt die Erfolgsquote auf 18 echten Roboteraufgaben von 45,6 auf 67,8 Prozent, Skydive steuert Arme einen Tag nach dem Start ohne Vortraining, und GPT-Ada kommt mit Echtzeit-Robotik-API. Die chinesische Berichterstattung dreht sich um eine Frage: Was bleibt einem Unternehmen, das das Robotergehirn verkauft.</p>
  <div class="news-src">Quellen: Southern Metropolis Daily &middot; Caixin &middot; 36Kr &middot; Current Robotics &middot; OpenAI</div>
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
            <p class="insight-meta"><time datetime="{DATE}">22. Dezember 2026</time><span class="meta-sep">·</span><span>Frontier-KI</span></p>
            <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
            <p class="insight-excerpt">{DE_EXCERPT}</p>
            <a class="insight-link" href="{SLUG}.html">Zur Analyse <span aria-hidden="true">→</span></a>
          </div>
        </article>
"""
de_c2 = """        <article class="insight-card">
          <a class="insight-media" href="china-robotics-week-dec-11-15.html" tabindex="-1" aria-hidden="true">
            <img src="../assets/products/china-robotics-week-dec11.webp" alt="Ein silberner Humanoide an einem Montageband neben einem bionischen Kopf und einer Steuerkurve" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="2026-12-15">15. Dezember 2026</time><span class="meta-sep">·</span><span>Wochenreport</span></p>
            <h3><a href="china-robotics-week-dec-11-15.html">Automarke, bionisches Gesicht, Sub-Sekunden-Gehirn: Chinas Roboterwoche</a></h3>
            <p class="insight-excerpt">Seres startet AIROB, Songyan liefert einen bionischen Ganzkörper, Striding AI open-sourct eine 0,89-s-Regelschleife, Ti5 fährt zehn Gelenklinien hoch: fünf Tage von der Demo zur Lieferung.</p>
            <a class="insight-link" href="china-robotics-week-dec-11-15.html">Zur Analyse <span aria-hidden="true">→</span></a>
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
          <div class="tag-row"><span class="tag blue">산업 분석 · 프런티어 AI</span> <span class="tag amber">2026.12.22</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""
        <article class="news-item">
          <div class="news-date">2026-12-22</div>
          <h3><a href="{SLUG}.html">오픈AI가 GPT-Ada로 보이저를 열었다, 중국 로봇 두뇌 기업은 셈을 시작했다</a></h3>
          <p>GPT-6.3 Astra는 실제 로봇 18개 과제 성공률을 45.6%에서 67.8%로 끌어올렸고, Skydive는 출시 하루 만에 로봇 팔을 zero-shot으로 움직였으며, GPT-Ada는 실시간 로보틱스 API와 함께 나왔다. 중국 보도의 질문은 하나로 모인다. 로봇 두뇌를 파는 회사에 무엇이 남는가.</p>
          <div class="news-src">출처: 난두도시보 · 차이신 · 36Kr · Current Robotics · 오픈AI</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 22일</time><span class="meta-sep">·</span><span>프런티어 AI</span></p>
            <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
            <p class="insight-excerpt">{KO_EXCERPT}</p>
            <a class="insight-link" href="{SLUG}.html">분석 읽기 <span aria-hidden="true">→</span></a>
          </div>
        </article>
"""
ko_c2 = """        <article class="insight-card">
          <a class="insight-media" href="china-robotics-week-dec-11-15.html" tabindex="-1" aria-hidden="true">
            <img src="../assets/products/china-robotics-week-dec11.webp" alt="자동차 조립 라인 옆의 휴머노이드와 바이오닉 얼굴, 제어 신호 파형" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="2026-12-15">2026년 12월 15일</time><span class="meta-sep">·</span><span>주간 브리핑</span></p>
            <h3><a href="china-robotics-week-dec-11-15.html">자동차 브랜드, 바이오닉 얼굴, 1초 미만의 두뇌: 중국 로봇의 한 주</a></h3>
            <p class="insight-excerpt">세레스가 AIROB를 출범시키고, 송옌둥리가 전신 바이오닉 로봇을 출하했으며, 스트라이딩AI가 0.89초 제어 루프를 공개하고, Ti5가 10개 관절 라인을 가동했다.</p>
            <a class="insight-link" href="china-robotics-week-dec-11-15.html">분석 읽기 <span aria-hidden="true">→</span></a>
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
    <pubDate>Tue, 22 Dec 2026 09:00:00 +0000</pubDate>
    <description>GPT-6.3 Astra lifted full-task success on 18 real-robot tasks from 45.6% to 67.8%, and OpenAI's Voyager programme added a real-time robotics API. Chinese founders and media answered in public: what is left for a company that sells the robot brain.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = t.replace("<lastBuildDate>Thu, 17 Dec 2026 09:00:00 +0000</lastBuildDate>",
              "<lastBuildDate>Tue, 22 Dec 2026 09:00:00 +0000</lastBuildDate>")
write("feed.xml", t, crlf)
print("feed ok")
