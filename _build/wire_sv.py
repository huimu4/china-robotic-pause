# -*- coding: utf-8 -*-
"""Wire china-robot-vacuum-window-cleaner-subsidy-2027 into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-robot-vacuum-window-cleaner-subsidy-2027"
IMG = "assets/products/china-robot-vacuum-window-cleaner-subsidy-2027.webp"
DATE = "2026-12-30"
RSS = "Wed, 30 Dec 2026 13:56:01 +0000"

EN_TITLE = "The 2027 subsidy backs cheap robot vacuums, not the premium window-cleaner"
DE_TITLE = "Die Förderung 2027 begünstigt günstige Sauger, nicht den Premium-Fensterroboter"
KO_TITLE = "2027 보조금은 저가 로봇 청소기를 뒷받침하고, 고가 창문 로봇은 아니다"

EN_DECK = ("China's 2027 trade-in rebate lists robot vacuums and window cleaners at 15%, "
           "capped RMB 500/unit, no efficiency gate. The ceiling lifts entry machines more than "
           "flagships; domestic vacuums consolidate after a 2026 pull-forward while window cleaners grow fast.")
EN_EXCERPT = ("The 2027 rebate pays 15% on robot vacuums and window cleaners, capped RMB 500 (about "
              "USD 70) per unit, one per category per person, with no efficiency-grade requirement. The "
              "ceiling bites hardest on RMB 800-2,000 entry and mid-range machines; on a flagship it is a "
              "rounding concession. Read the NDRC/MoF notice against AVC, RUNTO and IDC data.")
EN_ALT = "A price-tag comparison of a robot vacuum and a window-cleaning robot with a 15% rebate badge on a neutral studio background"
EN_NEWS = ("On December 29, 2026 the NDRC and the finance ministry issued the 2027 consumer trade-in "
           "notice (Fagai Huanzi [2026] No. 1897). Robot vacuums and window cleaners sit inside the "
           "second supported group, home safety, energy and elder-friendly upgrades plus home cleaning "
           "robots, rather than as a stand-alone special program. The published rebate is 15% of the "
           "price, RMB 500 maximum per item, one subsidized unit per category per person, with no "
           "efficiency-grade requirement in the notice. By contrast, gas cookers and toilets in the "
           "same package require a Grade-1 efficiency or water-efficiency rating; the cleaning robots do "
           "not. The rebate is applied at the point of sale: the dealer verifies eligibility and deducts "
           "the amount from the checkout price, with provinces able to add matching local funds. On "
           "market, the domestic vacuum business is consolidating after a 2026 pull-forward: H1 2026 "
           "retail value RMB 9.8bn on 3.09m units, -4.0% and -4.6% (AVC); Q3 online average price RMB "
           "2,965, -10.9%; Roborock and Ecovacs hold 65.9% of online value. Roborock Q3 net profit rose "
           "33.0% to RMB 479m while Ecovacs' fell 72.4% to RMB 121m. Window cleaners are the fast-"
           "growing, low-penetration side: China units went from 270k in 2020 to 1.55m in 2025 (~RMB "
           "1.7bn, doubling YoY); global shipments 2.373m in 2025, +70.4%, with Ecovacs at 50.3%, 57.6% "
           "H1 2026 and 69.1% Q3 2026. The RMB 500 ceiling is the pricing point: an RMB 800 entry model "
           "saves about RMB 120, an RMB 2,000 mid-range RMB 300, a 3,000-plus flagship the full RMB 500, "
           "after which the effective rate falls. The rebate does not touch the bill of materials or "
           "vendor margin; it changes the terminal price one transaction at a time. Sources: NDRC/MoF "
           "notice, AVC, RUNTO, IDC, company filings and trade press; RMB 7.1 to the dollar; not "
           "investment advice.")

DE_DECK = ("Chinas 2027 Austausch-Rabatt führt Saug- und Fensterroboter zu 15%, gedeckelt RMB 500/"
           "Gerät, ohne Effizienzschwelle. Die Decke hebt Einstiegsgeräte stärker als Flaggschiffe; "
           "Inlands-Sauger konsolidieren nach Vorziehen 2026, Fensterroboter wachsen schnell.")
DE_EXCERPT = ("Der 2027er Rabatt zahlt 15% auf Saug- und Fensterroboter, maximal RMB 500 (ca. 70 USD) "
              "je Gerät, ein je Kategorie und Person, ohne Effizienzklasse. Die Decke wirkt am stärksten "
              "bei 800-2.000-RMB-Einstiegs- und Mittelklasse; am Flaggschiff ist sie eine Rundung. "
              "NDRC-/Finanzministerium-Beschluss gegen AVC-, RUNTO-, IDC-Daten.")
DE_ALT = "Preisschild-Vergleich eines Saugroboters und eines Fensterroboters mit 15%-Rabatt-Abzeichen vor neutralem Studiohintergrund"
DE_NEWS = ("Am 29. Dezember 2026 gaben NDRC und Finanzministerium den 2027er Verbraucher-Austauschbeschluss "
           "heraus (Fagai Huanzi [2026] Nr. 1897). Saug- und Fensterroboter liegen in der zweiten "
           "Fördergruppe, Haushalts-Sicherheits-, Energie- und Altersfreundlich-Modernisierung plus "
           "Haushaltsreinigungsroboter, nicht in einem eigenen Sonderprogramm. Der veröffentlichte "
           "Rabatt beträgt 15% des Preises, maximal RMB 500 je Gerät, ein gefördertes Gerät je Kategorie "
           "und Person, ohne Effizienzschwelle im Beschluss. Gaskocher und Toiletten derselben Paketstufe "
           "verlangen hingegen eine Klasse-1-Effizienz- oder Wassereffizienzklasse, die Reinigungsroboter "
           "nicht. Der Rabatt wird an der Kasse abgezogen: der Händler prüft die Berechtigung und zieht "
           "den Betrag vom Kaufpreis ab, Provinzen können eigene Mittel ergänzen. Am Markt konsolidiert "
           "das Inlands-Saugroboter-Geschäft nach einem Vorziehen 2026: H1 2026 Umsatz RMB 9,8 Mrd. auf "
           "3,09 Mio. Geräten, -4,0% und -4,6% (AVC); Q3 Online-Durchschnittspreis RMB 2.965, -10,9%; "
           "Roborock und Ecovacs halten 65,9% des Online-Umsatzes. Roborock-Q3-Nettogewinn stieg 33,0% "
           "auf RMB 479 Mio., Ecovacs' fiel 72,4% auf RMB 121 Mio. Fensterroboter sind die schnell "
           "wachsende Niedrig-Penetrations-Seite: die Inlandsmenge stieg von 270k 2020 auf 1,55 Mio. "
           "2025 (~RMB 1,7 Mrd., Verdopplung zum Vorjahr); Weltauslieferungen 2,373 Mio. 2025, +70,4%, "
           "Ecovacs bei 50,3%, 57,6% H1 2026 und 69,1% Q3 2026. Die RMB-500-Decke ist der Preispunkt: "
           "ein RMB-800-Einstiegsmodell spart rund RMB 120, ein RMB-2.000-Mittelklassemodell RMB 300, "
           "ein 3.000-plus-Flaggschiff die vollen RMB 500, danach sinkt der effektive Satz. Der Rabatt "
           "rührt BOM oder Herstellermarge nicht an; er verändert den Terminalpreis Transaktion für "
           "Transaktion. Quellen: NDRC-/Finanzministerium-Beschluss, AVC, RUNTO, IDC, Firmenfilings und "
           "Fachpresse; 7,1 Yuan je Dollar; keine Anlageberatung.")

KO_DECK = ("중국 2027 이신환 리베이트는 로봇 청소기·창문 로봇 15%, 1대당 500위안 상한, 효율 등급 문턱 없습니다. 상한은 플래그십보다 입문기를 더 올리고, 내수 청소기는 2026 앞당김 뒤 집중, 창문 로봇은 고성장입니다.")
KO_EXCERPT = ("2027 리베이트는 로봇 청소기와 창문 로봇에 15%, 1대당 500위안(약 70달러) 상한, 인당·카테고리당 1대, 효율 등급 요건 없습니다. 상한은 800~2,000위안 입문·중급에 가장 세게 물리고, 플래그십에서는 단수 조정입니다. NDRC·재정부 문건을 AVC·RUNTO·IDC와 대조합니다.")
KO_ALT = "중립 스튜디오 배경에 로봇 청소기와 창문 로봇의 가격표 비교, 15% 리베이트 배지"
KO_NEWS = ("2026년 12월 29일 NDRC와 재정부는 2027 소비재 이신환 통지를 발표했습니다(발전개혁환자〔2026〕1897호). 로봇 청소기와 창문 로봇은 안전·에너지·고령친화 개조와 함께 하는 가정용 청소 로봇이라는 두 번째 지원 그룹 안에 있으며, 독립된 특별 프로그램이 아닙니다. 공개 리베이트는 가격의 15%, 1대당 최대 500위안, 인당·카테고리당 1대, 통지에 효율 등급 요건은 없습니다. 같은 묶음의 가스레인지·변기는 1등급 효율·수효율을 요구하지만 청소 로봇은 그렇지 않습니다. 리베이트는 판매점에서 차감되며 판매업체가 자격을 확인하고, 지방은 자체 자금을 얹을 수 있습니다. 시장에서 내수 청소기 사업은 2026 앞당김 뒤 집중됩니다. 상반기 소매 매출 98억위안, 309만대, -4.0%/-4.6%(AVC); 3분기 온라인 단가 2,965위안(-10.9%); Roborock·Ecovacs가 온라인 매출 65.9%를 차지합니다. Roborock 3분기 순이익은 +33.0% 4.79억위안, Ecovacs는 -72.4% 1.21억위안입니다. 창문 로봇은 저보급 고성장 쪽입니다. 국내 2020년 27만대 → 2025년 155만대(약 17억위안, 전년比 두 배); 세계 출하 2025년 237.3만대(+70.4%), Ecovacs 50.3%, 2026 H1 57.6%, Q3 69.1%입니다. 500위안 상한이 가격대입니다. 800위안 입문기는 약 120위안, 2,000위안 중급기는 300위안, 3,000위안 이상 플래그십은 전액 500위안을 받고 실질 비율은 떨어집니다. 리베이트는 BOM이나 제조 마진을 건드리지 않고 최종 가격을 거래 단위로 바꿉니다. 출처: NDRC·재정부 통지, AVC, RUNTO, IDC, 기업 공시, 업계 보도; 환율 7.1위안=1달러; 투자 자문이 아닙니다.")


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
          <div class="tag-row"><span class="tag blue">Cleaning</span> <span class="tag amber">Subsidy</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Dec 30, 2026 &middot; Cleaning robots</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: NDRC/MoF notice &middot; AVC &middot; RUNTO &middot; IDC &middot; company filings &middot; trade press &#8599;</div>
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
            <p class="insight-meta"><time datetime="{DATE}">30 December 2026</time><span class="meta-sep">&middot;</span><span>Cleaning</span></p>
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
  <div class="tag-row"><span class="tag teal">Reinigungsroboter</span><span class="tag">30. Dez. 2026</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>62 Artikel auf Deutsch", "<p>63 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">30. Dez. 2026 &middot; Reinigungsroboter</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: NDRC-/Finanzministerium-Beschluss &middot; AVC &middot; RUNTO &middot; IDC &middot; Firmenfilings &middot; Fachpresse</div>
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
            <p class="insight-meta"><time datetime="{DATE}">30. Dezember 2026</time><span class="meta-sep">&middot;</span><span>Reinigungsroboter</span></p>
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
          <div class="tag-row"><span class="tag blue">청소로봇</span> <span class="tag amber">2026.12.30</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("129편의 글", "130편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2026-12-30</div>
          <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: NDRC·재정부 통지 · AVC · RUNTO · IDC · 기업 공시 · 업계 보도</div>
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
            <p class="insight-meta"><time datetime="{DATE}">2026년 12월 30일</time><span class="meta-sep">&middot;</span><span>청소로봇</span></p>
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
    <description>China's 2027 trade-in rebate covers robot vacuums and window cleaners at 15%, capped RMB 500/unit (about USD 70), no efficiency gate. The RMB 500 ceiling lifts entry and mid-range machines more than flagships; domestic vacuums consolidate after a 2026 pull-forward while window cleaners grow fast. NDRC/MoF notice read against AVC, RUNTO, IDC data.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
