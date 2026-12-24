# -*- coding: utf-8 -*-
"""Build the trilingual page: Dreame's expansion and cash crisis."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "dreame-expansion-crisis"
IMG = "assets/products/dreame-expansion-crisis.webp"
DATE = "2026-12-24"

TPL = {
    "en": "china-robotics-week-dec-21-24.html",
    "de": os.path.join("de", "china-robotics-week-dec-21-24.html"),
    "ko": os.path.join("ko", "china-robotics-week-dec-21-24.html"),
}
OUT = {
    "en": SLUG + ".html",
    "de": os.path.join("de", SLUG + ".html"),
    "ko": os.path.join("ko", SLUG + ".html"),
}

META = {
    "en": {
        "lang": "en",
        "title": "Dreame went from $10bn to $700m in six months",
        "desc": "Dreame sells one in five cleaning robots worldwide and leads Europe. Yet it owes suppliers across China. How 200 units and city funds built a cash crisis.",
        "h1": "Dreame went from $10bn to $700m in six months",
        "kicker": "Analysis &middot; December 24, 2026",
        "standfirst": "The robot vacuums kept selling. Europe still hands Dreame a third of its market. What broke was the machinery that funded everything else: 200 business units, dozens of city funds, and supplier payment terms used as capital.",
        "alt": "A robot vacuum on a dark warehouse floor surrounded by stacked cardboard boxes and a shuttered retail storefront in the background",
        "caption": "Illustration. Dreame's Suzhou campus held more than 10,000 people in spring; by December, five to six thousand.",
    },
    "de": {
        "lang": "de",
        "title": "Dreame: von 10 Milliarden auf 700 Millionen Dollar",
        "desc": "Dreame führt Europas Saugroboter-Markt und verkauft jeden fünften weltweit. Doch Lieferanten in China bleiben unbezahlt. Anatomie einer Krise aus 200 Units und Stadtkapital.",
        "h1": "Dreame: von 10 Milliarden auf 700 Millionen Dollar",
        "kicker": "Analyse &middot; 24. Dezember 2026",
        "standfirst": "Die Saugroboter verkaufen sich weiter, in Europa hält Dreame ein Drittel des Marktes. Zerbrochen ist die Maschine, die alles andere finanzierte: 200 Geschäftseinheiten, Dutzende Stadtfonds und Lieferantenkredite als Kapitalquelle.",
        "alt": "Ein Saugroboter auf dunklem Lagerboden zwischen gestapelten Kartons, im Hintergrund ein geschlossenes Ladengeschäft",
        "caption": "Illustration. Auf dem Campus in Suzhou arbeiteten im Frühjahr über 10.000 Menschen, im Dezember noch 5.000 bis 6.000.",
    },
    "ko": {
        "lang": "ko",
        "title": "드리미, 6개월 만에 기업가치 10분의 1로",
        "desc": "드리미는 세계 청소로봇 5대 중 1대를 팔고 유럽 점유율 1위다. 그런 회사가 협력사 대금을 갚지 못하고 있다. 200개 사업부와 지방정부 자금이 만든 현금 위기를 숫자로 뜯어보고, JD닷컴의 50억 위안 인수 조건까지 정리했다.",
        "h1": "드리미, 6개월 만에 기업가치 10분의 1로",
        "kicker": "분석 &middot; 2026년 12월 24일",
        "standfirst": "청소로봇은 계속 팔렸고 유럽 점유율은 3분의 1이다. 무너진 것은 나머지 전부를 먹여 살린 구조다. 200개 사업부, 수십 개 도시 펀드, 그리고 자본처럼 쓰인 협력사 외상값.",
        "alt": "어두운 창고 바닥에 놓인 청소로봇과 쌓인 종이 상자, 배경에는 셔터 내린 매장",
        "caption": "삽화. 쑤저우 캠퍼스는 봄에 1만 명이 넘었고 12월에는 5~6천 명이다.",
    },
}


def head_block(m, url, img_url):
    sub = "" if m["lang"] == "en" else (m["lang"] + "/")
    return f"""<!DOCTYPE html>
<html lang="{m['lang']}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
  <title>{m['title']}</title>
  <meta name="description" content="{m['desc']}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" type="application/rss+xml" title="China Robotics Insider — Insights" href="https://www.robotichina.com/feed.xml">
  <link rel="alternate" hreflang="en" href="https://www.robotichina.com/{SLUG}.html">
  <link rel="alternate" hreflang="de" href="https://www.robotichina.com/de/{SLUG}.html">
  <link rel="alternate" hreflang="ko" href="https://www.robotichina.com/ko/{SLUG}.html">
  <link rel="alternate" hreflang="x-default" href="https://www.robotichina.com/{SLUG}.html">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="China Robotics Insider">
  <meta property="og:title" content="{m['title']}">
  <meta property="og:description" content="{m['desc']}">
  <meta property="og:url" content="{url}">
  <meta property="article:published_time" content="{DATE}">
  <meta property="og:image" content="{img_url}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{m['title']}">
  <meta name="twitter:description" content="{m['desc']}">
  <meta name="twitter:image" content="{img_url}">
  <link rel="stylesheet" href="{'css/style.css' if m['lang']=='en' else '../css/style.css'}">
  <script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "NewsArticle",
  "headline": "{m['h1']}",
  "description": "{m['desc']}",
  "inLanguage": "{m['lang']}",
  "datePublished": "{DATE}",
  "dateModified": "{DATE}",
  "image": "{img_url}",
  "author": {{
    "@type": "Organization",
    "name": "China Robotics Insider"
  }},
  "publisher": {{
    "@type": "Organization",
    "name": "China Robotics Insider"
  }},
  "mainEntityOfPage": {{
    "@type": "WebPage",
    "@id": "{url}"
  }}
}}
  </script>
  <script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {{
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://www.robotichina.com/{sub}index.html"
    }},
    {{
      "@type": "ListItem",
      "position": 2,
      "name": "News",
      "item": "https://www.robotichina.com/{sub}news.html"
    }},
    {{
      "@type": "ListItem",
      "position": 3,
      "name": "{m['h1']}",
      "item": "{url}"
    }}
  ]
}}
  </script>
"""


def hero_block(m, lang):
    sub = "." if lang == "en" else ".."
    if lang == "en":
        share = f"""
      <div class="article-meta">
        <div class="byline">
          <span class="author">By <a href="about.html" style="color:var(--ink-800);text-decoration:underline;text-underline-offset:2px;">China Robotics Insider</a></span>
          <span class="sep">&middot;</span>
          <span class="date">Dec 24, 2026</span>
          <span class="sep">&middot;</span>
          <span class="last-upd">Updated Dec 24, 2026</span>
          <span class="sep">&middot;</span>
          <span class="read">8 min read</span>
        </div>
        <div class="interact-row">
          <a class="interact-btn" href="https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2Fwww.robotichina.com%2F{SLUG}.html" target="_blank" rel="noopener">LinkedIn</a>
          <a class="interact-btn" href="https://twitter.com/intent/tweet?url=https%3A%2F%2Fwww.robotichina.com%2F{SLUG}.html" target="_blank" rel="noopener">Share on X</a>
          <button class="interact-btn copy-btn" data-url="https://www.robotichina.com/{SLUG}.html" type="button">Copy link</button>
        </div>
      </div>"""
    else:
        share = ""
    return f"""<section class="page-hero">
    <div class="container ph-inner">
      <span class="kicker">{m['kicker']}</span>
      <h1>{m['h1']}</h1>
      <p>{m['standfirst']}</p>{share}
    </div>
    <div class="container">
      <figure class="p-figure">
        <img src="{sub}/{IMG}" alt="{m['alt']}" loading="lazy">
        <figcaption>{m['caption']}</figcaption>
      </figure>
    </div>
  </section>"""


EN_BODY = """
<p>Dreame Technology makes robot vacuums, wet-dry floor washers and cordless vacuums &mdash; the category iRobot defined with the Roomba and Chinese brands have since taken over. It was founded in 2017 in Suzhou by Yu Hao, a Tsinghua-trained aerospace engineer, grew out of Xiaomi's ecosystem of partner manufacturers, and now sells in more than 120 countries through over 10,000 retail points outside China. About 80% of its revenue comes from overseas.</p>

<p>On the numbers, it was winning. IDC counted 32.7 million cleaning robots shipped worldwide in 2025, up 20.1%. Dreame shipped 3.4 million of them: 10.5% of the market, up 101.9% year on year, third behind Roborock and Ecovacs. In the first nine months of 2026 it shipped 4.2 million units, up 82.8%, for 19.4% and second place. In Europe it is now number one on both units and revenue.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>Dreame, as reported</th><th>Figure</th></tr>
  </thead>
  <tbody>
    <tr><td>2025 shipments, global</td><td>3.4m units, 10.5% share, +101.9% (No. 3)</td></tr>
    <tr><td>Jan&ndash;Sep 2026 shipments</td><td>4.2m units, 19.4% share, +82.8% (No. 2)</td></tr>
    <tr><td>Third quarter 2026 alone</td><td>969,000 units, down about 42% on Q2; share 21.2% to 14.3%</td></tr>
    <tr><td>Europe, Jan&ndash;Sep 2026</td><td>34.1% of units, 35.8% of value (No. 1 on both)</td></tr>
    <tr><td>Revenue from overseas</td><td>About 80%, in over 120 countries</td></tr>
    <tr><td>Profit per RMB 100 of cleaning-appliance revenue</td><td>About RMB 30 abroad, about RMB 2 in China</td></tr>
    <tr><td>Headcount at the Suzhou campus</td><td>Over 10,000 in spring 2026; 5,000&ndash;6,000 in December</td></tr>
  </tbody>
</table>
</div>

<h2>The shelves were never the problem</h2>

<p>The overseas business is not only larger, it is far more profitable. After cost of goods and sales expenses, Dreame keeps close to RMB 30 of every RMB 100 of cleaning-appliance revenue abroad, and about RMB 2 in China; overseas accounts for close to 90% of its merchandise profit. That is why the company's own cost cuts kept pointing at China: direct-run stores were almost all shut, and the outsourced staff who ran them were let go.</p>

<p>The third quarter is where the two stories collide. Shipments fell from 1.672 million units in Q2 to 969,000, a quarter-on-quarter drop of about 42%, and share slid from 21.2% to 14.3% while Roborock took 27.2% and Ecovacs 17.8%. Consumers did not stop buying robot vacuums in the autumn of 2026. A factory could not get components.</p>

<p>Which is why the standard explanation &mdash; that over-diversification killed the core business &mdash; only half works. The core business was healthy. Its cash was going somewhere else.</p>

<p>Two versions of the accounts circulated in the same year, and the gap matters more than either number. At a February 4 annual meeting staged like a stadium concert in Suzhou, the company announced 2025 revenue above RMB 40bn (about USD 5.6bn) and net profit of RMB 3bn, with six consecutive years of growth above 100%. People close to the company gave Chinese media a different sequence: revenue of about RMB 8bn in 2023, RMB 14bn in 2024, past RMB 20bn in 2025, and profit rising from roughly RMB 400m to nearly RMB 2bn.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>Year</th><th>Company's public figure</th><th>Figure given by people close to the company</th></tr>
  </thead>
  <tbody>
    <tr><td>2023</td><td>&mdash;</td><td>About RMB 8bn revenue</td></tr>
    <tr><td>2024</td><td>&mdash;</td><td>About RMB 14bn revenue</td></tr>
    <tr><td>2025</td><td>Over RMB 40bn revenue, RMB 3bn net profit</td><td>Over RMB 20bn revenue, close to RMB 2bn net profit</td></tr>
  </tbody>
</table>
</div>

<p>A factor of two is not a rounding difference, because it sets the price. Against the roughly RMB 5bn pre-money valuation JD.com accepted in December, revenue of RMB 40bn implies a price-to-sales ratio of 0.125; revenue of RMB 20bn implies 0.25. For a company with double-digit net margins and the leading position in Europe, both numbers are extraordinarily low.</p>

<p>The market was not doubting the products. It was doubting the accounts.</p>

<h2>Where the money came from: 200 startups and a map of city governments</h2>

<p>To understand the USD 700m price you have to understand how the USD 10bn one was built.</p>

<p>In 2025 Dreame announced it would become a &ldquo;borderless&rdquo; ecosystem, under a slogan of people, cars, home, sky and chips. By May 2026 it had created 15 incubators and more than 200 business units, grouped inside ten numbered incubator houses and covering robot vacuums, lawn mowers, pool cleaners, major appliances, smartphones, cars, eVTOL aircraft, smart rings, 3D printers, designer toys, coffee shops, milk-tea chains and hotpot restaurants. Yu's own framing: every unit benchmarks against an independent listed company. Corporate records show 196 affiliated entities under his control, and in April he said the group employed 50,000 people including factory staff.</p>

<p>Each unit was a separate legal entity with separate books. The stated purpose was risk isolation, so that one failed unit would not reach the parent. The practical effect was that each unit was also a separate thing to raise money against.</p>

<p>The money came through Sky Workshop Capital, the in-house investment platform originally called Zhuichuang Ventures. As of March 2026 it managed 67 funds with RMB 41.6bn in combined scale; a stricter count by Jiemian found 24 funds with RMB 25.06bn in registered capital, 31 government limited partners and about 60% of committed capital from the public sector. Early deals split 50:50 with a city. After two cities agreed to 20:80, Dreame began asking every city for the same terms: the government puts up 80%, Dreame 20%, and Dreame keeps full investment discretion as general partner. Yu has said publicly that of more than RMB 20bn raised, 20% is the company's own money and 80% is local government money.</p>

<p>Readers outside China need the translation here. These are not venture funds in the Silicon Valley sense. They are guidance funds: the vehicles Chinese city and district governments use to attract manufacturing, jobs and tax base, usually by taking equity in a company that will build a plant locally. The pitch to a city is simple &mdash; put in capital, get a factory. Dreame ran that play in Nanjing, Xiamen, Suzhou, Shaoxing, Hangzhou, Jiaxing, Taizhou, Lishui, Ningbo, Chengdu, Yibin, Dazhou, Wuhan, Qianjiang, Jiaozuo and Zaozhuang. Shaoxing alone targeted more than RMB 12bn of commitments. In Hangzhou's Qingshanhu Science City the company is building a RMB 5bn, 175-mu campus due in 2028, projected at over RMB 6bn of annual output.</p>

<p>The machine is elegant while it runs: one yuan of Dreame's own money pulls in four yuan of public money, which becomes a unit's registered capital, which pays for research, channel build-out, advertising and trade-show booths, which produces a bigger story, which raises the next round.</p>

<p>But there was a second funding channel, and it appears in none of those fund documents: supplier payment terms. Two hundred units ordering components at once, each stretching payables, turns thousands of suppliers into unsecured, interest-free lenders. That channel needs no due diligence, no disclosure and no valuation. It needs only the belief that the next shipment gets paid.</p>

<p>Its only cost is the day nobody believes it any more.</p>

<h2>The break was in June</h2>

<p>Lay out the timeline and the causality stops being mysterious. The business did not fail first. The fundraising did.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>2026</th><th>What happened</th></tr>
  </thead>
  <tbody>
    <tr><td>Feb 4</td><td>Stadium annual meeting: over RMB 40bn revenue, RMB 3bn profit, targets of RMB 100bn for 2026 and RMB 1 trillion for 2028</td></tr>
    <tr><td>March</td><td>Books a 7,378 sq m hall at AWE, China's largest appliance show; announces a plan for 2 million compute satellites</td></tr>
    <tr><td>Late April</td><td>Launches a diamond-cased smartphone line in Silicon Valley; publicly attacks Xiaohongshu, China's Instagram</td></tr>
    <tr><td>May 6&ndash;12</td><td>Posts 1,469 times across four platforms in one week</td></tr>
    <tr><td>Jun 5</td><td>Weibo account banned for violations; on Jun 24 he says at Davos that the account is now run by the company</td></tr>
    <tr><td>Jun 18</td><td>200-plus units folded into four divisions: smart home, outdoor, smart mobility, embodied AI</td></tr>
    <tr><td>Jun&ndash;Jul</td><td>Attempts a round at a RMB 70bn pre-money valuation, minimum ticket RMB 350m; the window closes in early July without closing</td></tr>
    <tr><td>Aug 25</td><td>Public statement on strategic focus</td></tr>
    <tr><td>September</td><td>Mass production of its car is scrapped; automotive folded into a research institute</td></tr>
    <tr><td>Nov 25&ndash;26</td><td>Listed supplier Chongguang Technology sues for RMB 16.52m in unpaid bills</td></tr>
    <tr><td>Nov 30</td><td>A self-media report says the business has been near-dormant for two months; MOVA, the spun-off sub-brand, announces its shopping app closes on Dec 30</td></tr>
    <tr><td>Dec 1</td><td>Dreame denies the &ldquo;dormant&rdquo; claim</td></tr>
    <tr><td>Early to mid Dec</td><td>Suppliers gather at headquarters; the company offers 24 installments plus a waiver of penalties, most refuse</td></tr>
    <tr><td>Dec 19</td><td>Withdraws from CES 2027; Roborock takes the booth</td></tr>
    <tr><td>Dec 22</td><td>JD.com announces it will inject capital</td></tr>
  </tbody>
</table>
</div>

<p>The social-media ban was not the cause, it was the smoke. The break was that RMB 70bn round &mdash; a valuation and a minimum ticket that narrowed the buyer pool to national-level strategic funds. It did not close.</p>

<p>Everything after that was cash management. Stop production, run out of parts, lose 42% of quarterly shipments, lose the receivables that fund the next production run, need cash more urgently &mdash; then start selling every other kind of asset. The direct-run stores closed and the outsourced sales staff were let go with more than RMB 3m in wages and severance unpaid since October; under the agreements some of those workers were told to expect payment on December 31, 2027. CES was dropped for the reason the company gave: a booth at that scale costs tens of millions of yuan.</p>

<p>The verifiable numbers on the debt are these. Chongguang Technology was owed less than RMB 800,000 at the end of 2025; by September 30, 2026 the balance was RMB 12.42m, adjusted to RMB 12.11m after reconciliation; principal plus interest reached RMB 16.52m when it filed in November. Separately, 12 court-ordered equity freezes totalling RMB 610m were recorded against Dreame Innovation Technology (Suzhou), a wholly owned subsidiary; by December 21 the cumulative count was 57 records involving 18 companies. A freeze is not a debt &mdash; the two get conflated constantly &mdash; but it shows how many creditors have already gone to court.</p>

<p>As for the widely circulated RMB 20bn of supplier debt, Dreame denies it. The structure explains how outsiders could estimate such a figure at all: 200 units ordering in parallel, payables used as funding, no group-level reconciliation. Nobody outside the company knows the total, including, quite possibly, some suppliers.</p>

<p>The most revealing document in the story is the repayment agreement. Overdue payables spread over 24 installments, funded by future financing and sales receipts; new materials for resumed production paid cash on delivery; and, attached, a waiver in which the supplier gives up all penalty interest and promises not to sue or arbitrate, with Dreame reserving the right to stop paying if the promise is broken. Several suppliers refused and filed suit instead.</p>

<p>Read that as a capital structure rather than a payment plan. It converts a creditor into something closer to a subordinated shareholder: a claim on an uncertain future cash flow in exchange for giving up the right to enforce today. It solves Dreame's litigation risk, not the supplier's liquidity problem.</p>

<p>The second revelation is at the consumer end. The three-year warranty is still on the website. The spare parts are not. On Black Cat Complaints, a Chinese consumer complaint platform roughly equivalent to the BBB, the December 23&ndash;24 filings all share a shape: a floor washer's clean-water tank promised on December 5, described as &ldquo;in stock, shipping soon&rdquo; on December 19, still not shipped on December 23; a robot vacuum sent for repair on November 14, promised back in 7 to 10 days, then told indefinitely that parts were unavailable; a customer asking to stop the repair and return the machine, told it was &ldquo;in process&rdquo;.</p>

<p>After-sales is the only place in this business where a customer comes back a second time. Suppliers can be paid in installments and staff can wait until 2027, but a vacuum that cannot be repaired sends its owner straight to Roborock or Ecovacs &mdash; a loss that never appears on any balance sheet.</p>

<p>On December 23 the company said it was preparing to restart core production. A factory worker told Jiemian the same day that full production had not resumed: a handful of staff making small components, no final assembly, everyone waiting for the investment money.</p>

<h2>What JD.com is actually buying</h2>

<p>On the evening of December 22, JD.com &mdash; China's second-largest e-commerce group and the closest local analogue to Amazon &mdash; published a statement titled &ldquo;On supporting Dreame Technology's turnaround&rdquo;. Three hours later Yu reposted it, thanking &ldquo;Richard Liu and JD.com for their trust at Dreame's hardest moment&rdquo; and saying he had deeply reflected on his own business decisions and management style.</p>

<p>The structure matters more than the statement. According to LatePost, citing people close to the deal, JD.com is investing RMB 2bn to 3bn at a pre-money valuation of about RMB 5bn; the term sheet is signed and diligence is complete, with amount, valuation and stake still under negotiation; part of the money comes as convertible bonds and part as discounted purchases of Dreame inventory; a first convertible tranche was expected before December 31 to fund restocking; JD.com had already bought about RMB 600m of inventory at a discount; JD.com leads, a non-strategic investor is expected to follow, and Dreame is trying to raise RMB 5bn in total. Lanjing reported a figure nearer RMB 2bn, arranged through an intermediary directly with Liu Qiangdong and agreed about two weeks earlier.</p>

<p>The covenants are tight. The money is ring-fenced to supply chain and core operations and cannot plug other units or legacy debt. If Dreame fails to list or misses operating targets within the agreed window, JD.com can demand redemption, convert, or take priority over certain assets. Yu's role is unresolved: the option under discussion keeps him as chairman over product and long-term strategy while a professional management team runs the company day to day &mdash; and at this deal size, if conversion terms are triggered, he could lose control of the company he founded.</p>

<p>So this is not a bailout. It is a discounted restructuring, and JD.com said so itself: &ldquo;This money is not charity. It is a conditional choice.&rdquo; What it buys is a 34% unit share in Europe, distribution in 120 countries, more than 10,000 overseas retail points, and a consumer brand whose fulfilment needs map onto JD.com's own overseas warehousing and cross-border logistics. A RMB 5bn pre-money valuation is roughly one month of revenue.</p>

<p>Within twelve months the valuation ran from about RMB 10bn &mdash; the range at which Dreame bought shares back from investors in 2023 and 2024 &mdash; to RMB 70bn in June, to RMB 5bn in December. A 93% decline.</p>

<p>Three things are now checkable, and they will settle the question faster than commentary. First, whether the money lands and the line restarts: the December 31 convertible tranche, final assembly, and cash-on-delivery terms for new materials. An earlier restart in early December stalled on exactly that last point, with Dreame telling suppliers that funding it had counted on had not arrived. Second, whether Europe holds: shipments are down 42% quarter on quarter, and handing the CES booth to Roborock is a public discount on channel confidence. Third, whether governance changes: whether the units' independent payment authority is genuinely consolidated at headquarters, whether professional managers arrive, and whether Yu moves from what his own staff called the absolute decision-maker to chairman.</p>

<p>Dreame probably does not die. It has a core business with real cash flow, the leading share in its most profitable region, and genuine technology in high-speed digital motors, navigation algorithms and bionic mechanical structures &mdash; precisely what JD.com's statement went out of its way to acknowledge. In that respect it differs from LeEco, the 2017 Chinese conglomerate collapse it keeps being compared to: LeEco's core business never made money. Dreame's does.</p>

<p>But the Dreame universe is over. The move from RMB 70bn to RMB 5bn is the market's price for that retreat.</p>

<p>And the lesson is not &ldquo;do not diversify&rdquo;, which is too soft a phrasing. It is about what happens when growth is financed by raising money rather than by earning it: supplier payment terms become the last and least-priced source of capital on the balance sheet. They require no disclosure, no valuation, no signature &mdash; only the belief that the next shipment gets paid. They build slowly and break fast. And when they break, the people standing at the gate are not investors. They are the logistics firm, the staffing agency and the small workshop that makes the parts.</p>

<h2>Sources</h2>
<ul>
  <li><a href="https://weekly.caixin.com/2026-04-25/102437811.html" target="_blank" rel="noopener">Caixin Weekly, April 25, 2026</a> &mdash; founding, revenue trajectory, shareholder structure, Hangzhou campus, the fund model.</li>
  <li><a href="https://finance.sina.com.cn/roll/2026-06-07/doc-iniapwhu9900613.shtml" target="_blank" rel="noopener">21st Century Business Herald via Sina, June 7, 2026</a> &mdash; RMB 41.6bn across 67 funds, the 20/80 split, the RMB 70bn round and its RMB 350m minimum ticket.</li>
  <li><a href="https://m.jiemian.com/article/14475449.html" target="_blank" rel="noopener">Jiemian News, May 25, 2026</a> &mdash; 24 funds, RMB 25.06bn registered capital, 31 government LPs, the 50:50 to 20:80 shift.</li>
  <li><a href="https://eu.36kr.com/zh/p/3797890451840257" target="_blank" rel="noopener">36Kr, May 7, 2026</a> &mdash; ten incubators, 200 units, 50,000 employees, unit formation and failure rates.</li>
  <li><a href="http://fund.eastmoney.com/a/202612213960315175.html" target="_blank" rel="noopener">Eastmoney, December 21, 2026</a> &mdash; the February annual meeting figures, the AWE hall, the 1,469 posts, the June 18 restructuring.</li>
  <li><a href="https://finance.sina.com.cn/jjxw/2026-12-21/doc-inkewuys8592837.shtml" target="_blank" rel="noopener">Jiemian via Sina, December 21, 2026</a> &mdash; supplier queues, the 24-installment plan and the waiver, the equity freezes, the company's denials.</li>
  <li><a href="https://www.jiemian.com/article/15480446.html" target="_blank" rel="noopener">Jiemian News, December 23, 2026</a> &mdash; IDC quarterly shipments, Europe share, profit per RMB 100, the December 23 factory account.</li>
  <li><a href="https://www.tfcaijing.com/index.php/article/page/414c74597a77632f767a5067424372653332694577773d3d" target="_blank" rel="noopener">Time Finance, December 21, 2026</a> &mdash; CES withdrawal, store closures, RMB 3m in unpaid wages, the Suzhou plant stoppage.</li>
  <li><a href="https://cj.sina.com.cn/articles/view/7294209083/1b2c4cc3b00101yj49" target="_blank" rel="noopener">LatePost via Sina, December 23, 2026</a> &mdash; deal terms, the RMB 5bn pre-money, convertibles, covenants, control risk.</li>
  <li><a href="http://www.ctdsb.net/c1716_202612/2939242.html" target="_blank" rel="noopener">Jimu News, December 22, 2026</a> &mdash; the JD.com statement in full, the RMB 2bn figure and the intermediary.</li>
  <li><a href="https://www.huxiu.com/article/4916001.html" target="_blank" rel="noopener">Huxiu, December 23, 2026</a> &mdash; Chongguang's receivable progression, the 57 freezes, the two revenue accounts.</li>
  <li><a href="https://finance.sina.com.cn/stock/relnews/cn/2026-03-09/doc-inhqknrq7040217.shtml" target="_blank" rel="noopener">IDC data via IT Home, March 9, 2026</a> &mdash; 2025 global cleaning-robot shipments and vendor shares.</li>
  <li><a href="https://www.frandroid.com/marques/3359715_dreame-ecrase-le-marche-europeen-des-aspirateurs-robots-et-talonne-roborock-dans-le-monde" target="_blank" rel="noopener">Frandroid, December 10, 2026</a> &mdash; Europe share on units and value, global comparison with Roborock.</li>
</ul>

<h2>Related analysis</h2>
<ul>
  <li><a href="china-robotics-week-dec-21-24.html">China's robots now build robots. The money didn't follow.</a></li>
  <li><a href="openai-robot-brain-china-startups.html">OpenAI's robot brain arrives, and China's startups do the math</a></li>
  <li><a href="lingyi-meta-humanoid-odm.html">The Meta order that turned a phone-parts maker into a humanoid contractor</a></li>
  <li><a href="luxshare-robot-odm.html">Luxshare's robot ODM bet</a></li>
</ul>
"""

DE_BODY = """
<p>Dreame Technology baut Saugroboter, Nass-Trocken-Sauger und Akku-Handsauger &mdash; die Kategorie, die iRobot mit dem Roomba definiert hat und die chinesische Marken seither übernommen haben. Gegründet 2017 in Suzhou von Yu Hao, einem Luftfahrtingenieur der Tsinghua-Universität, wuchs das Unternehmen aus Xiaomis Ökosystem von Partnerherstellern heraus und verkauft heute in über 120 Ländern über mehr als 10.000 stationäre Handelspunkte außerhalb Chinas. Rund 80% des Umsatzes kommen aus dem Ausland.</p>

<p>In den Zahlen war das Unternehmen erfolgreich. IDC zählte 2025 weltweit 32,7 Millionen ausgelieferte Reinigungsroboter, ein Plus von 20,1%. Dreame lieferte davon 3,4 Millionen: 10,5% Marktanteil, plus 101,9% zum Vorjahr, Rang drei hinter Roborock und Ecovacs. In den ersten neun Monaten 2026 waren es 4,2 Millionen Einheiten, plus 82,8%, 19,4% Anteil und Rang zwei. In Europa ist Dreame inzwischen bei Stückzahlen und Umsatz die Nummer eins.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>Dreame, nach Unternehmens- und IDC-Angaben</th><th>Wert</th></tr>
  </thead>
  <tbody>
    <tr><td>Auslieferungen 2025, weltweit</td><td>3,4 Mio. Einheiten, 10,5% Anteil, +101,9% (Rang 3)</td></tr>
    <tr><td>Jan&ndash;Sep 2026</td><td>4,2 Mio. Einheiten, 19,4% Anteil, +82,8% (Rang 2)</td></tr>
    <tr><td>Nur drittes Quartal 2026</td><td>969.000 Einheiten, rund &minus;42% zum Q2; Anteil von 21,2% auf 14,3%</td></tr>
    <tr><td>Europa, Jan&ndash;Sep 2026</td><td>34,1% der Stückzahlen, 35,8% des Werts (jeweils Rang 1)</td></tr>
    <tr><td>Umsatzanteil Ausland</td><td>Rund 80%, in über 120 Ländern</td></tr>
    <tr><td>Gewinn je 100 Yuan Umsatz im Reinigungsgeschäft</td><td>Rund 30 Yuan im Ausland, rund 2 Yuan in China</td></tr>
    <tr><td>Beschäftigte am Campus Suzhou</td><td>Über 10.000 im Frühjahr 2026, 5.000 bis 6.000 im Dezember</td></tr>
  </tbody>
</table>
</div>

<h2>Die Regale waren nie das Problem</h2>

<p>Das Auslandsgeschäft ist nicht nur größer, es ist deutlich profitabler. Nach Wareneinsatz und Vertriebskosten bleiben Dreame im Ausland von 100 Yuan Umsatz im Reinigungsgeschäft knapp 30 Yuan, in China etwa 2 Yuan; auf das Ausland entfallen fast 90% des Warengewinns. Deshalb trafen die Sparmaßnahmen vor allem das Inland: Die eigenen Ladengeschäfte wurden fast alle geschlossen, das ausgelagerte Verkaufspersonal entlassen.</p>

<p>Im dritten Quartal treffen die beiden Geschichten aufeinander. Die Auslieferungen fielen von 1,672 Millionen Einheiten im Q2 auf 969.000, ein Minus von rund 42% zum Vorquartal, der Anteil sank von 21,2% auf 14,3%, während Roborock 27,2% und Ecovacs 17,8% erreichten. Die Verbraucher haben im Herbst 2026 nicht aufgehört, Saugroboter zu kaufen. Eine Fabrik bekam keine Bauteile.</p>

<p>Deshalb greift die gängige Erklärung &mdash; die Überdehnung habe das Kerngeschäft ruiniert &mdash; nur zur Hälfte. Das Kerngeschäft war gesund. Sein Geld floss woandershin.</p>

<p>Zum selben Jahr kursieren zwei Versionen der Bilanz, und die Lücke ist wichtiger als jede der beiden Zahlen. Auf der Jahresfeier am 4. Februar, inszeniert wie ein Stadionkonzert in Suzhou, verkündete das Unternehmen für 2025 einen Umsatz von über 40 Mrd. Yuan (rund 5,6 Mrd. Dollar) und 3 Mrd. Yuan Nettogewinn, bei sechs Jahren in Folge mit mehr als 100% Wachstum. Unternehmensnahe Personen nannten chinesischen Medien eine andere Reihe: rund 8 Mrd. Yuan Umsatz 2023, 14 Mrd. 2024, über 20 Mrd. 2025, der Gewinn von etwa 400 Mio. auf knapp 2 Mrd. Yuan.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>Jahr</th><th>Öffentliche Angabe des Unternehmens</th><th>Angabe unternehmensnaher Personen</th></tr>
  </thead>
  <tbody>
    <tr><td>2023</td><td>&mdash;</td><td>Rund 8 Mrd. Yuan Umsatz</td></tr>
    <tr><td>2024</td><td>&mdash;</td><td>Rund 14 Mrd. Yuan Umsatz</td></tr>
    <tr><td>2025</td><td>Über 40 Mrd. Yuan Umsatz, 3 Mrd. Yuan Gewinn</td><td>Über 20 Mrd. Yuan Umsatz, knapp 2 Mrd. Yuan Gewinn</td></tr>
  </tbody>
</table>
</div>

<p>Ein Faktor zwei ist keine Rundungsdifferenz, weil er den Preis setzt. Gegen die rund 5 Mrd. Yuan Pre-Money-Bewertung, die JD.com im Dezember akzeptierte, ergibt ein Umsatz von 40 Mrd. Yuan ein Kurs-Umsatz-Verhältnis von 0,125, bei 20 Mrd. Yuan von 0,25. Für ein Unternehmen mit zweistelliger Nettomarge und Führungsposition in Europa sind beide Werte außergewöhnlich niedrig.</p>

<p>Der Markt zweifelte nicht an den Produkten. Er zweifelte an den Zahlen.</p>

<h2>Woher das Geld kam: 200 Start-ups und eine Landkarte der Stadtverwaltungen</h2>

<p>Um den Preis von 700 Mio. Dollar zu verstehen, muss man verstehen, wie der von 10 Mrd. Dollar entstand.</p>

<p>2025 kündigte Dreame an, ein &bdquo;grenzenloses&ldquo; Ökosystem zu werden, unter einer Parole von Mensch, Auto, Haus, Himmel und Chip. Bis Mai 2026 entstanden 15 Inkubatoren und mehr als 200 Geschäftseinheiten, gruppiert in zehn nummerierten Inkubatorhäusern, mit Saugrobotern, Mährobotern, Beckenreinigern, Großgeräten, Smartphones, Autos, eVTOL-Fluggeräten, Smart Rings, 3D-Druckern, Designspielzeug, Cafés, Milchteeketten und Hotpot-Restaurants. Yus Formulierung: Jede Einheit messe sich an einem eigenen börsennotierten Unternehmen. Im Handelsregister stehen 196 verbundene Gesellschaften unter seiner Kontrolle; im April sprach er von 50.000 Beschäftigten einschließlich Fabrikpersonal.</p>

<p>Jede Einheit war eine eigene Rechtsperson mit eigenen Büchern. Der erklärte Zweck war Risikoabschottung, damit eine gescheiterte Einheit nicht auf die Mutter durchschlägt. Der praktische Effekt war, dass jede Einheit auch ein eigener Finanzierungstitel war.</p>

<p>Das Geld kam über Sky Workshop Capital, die konzerneigene Investmentplattform, ursprünglich Zhuichuang Ventures. Im März 2026 verwaltete sie 67 Fonds mit zusammen 41,6 Mrd. Yuan; eine engere Zählung von Jiemian fand 24 Fonds mit 25,06 Mrd. Yuan Stammkapital, 31 staatliche Limited Partner und rund 60% öffentliches Kapital. Frühe Deals wurden 50:50 mit einer Stadt geteilt. Nachdem zwei Städte 20:80 akzeptiert hatten, verlangte Dreame von jeder Stadt dieselben Bedingungen: Die Regierung trägt 80%, Dreame 20% &mdash; und behält als General Partner die volle Investitionsentscheidung. Yu hat öffentlich gesagt, von über 20 Mrd. Yuan eingeworbenen Mitteln seien 20% eigenes Geld und 80% Geld lokaler Regierungen.</p>

<p>Für Leser außerhalb Chinas braucht dieser Punkt eine Übersetzung. Das sind keine Wagniskapitalfonds im Silicon-Valley-Sinn. Es sind Guidance Funds: Vehikel, mit denen chinesische Stadt- und Bezirksregierungen Industrie, Arbeitsplätze und Steuerbasis anlocken, meist indem sie Eigenkapital an einem Unternehmen halten, das vor Ort ein Werk baut. Der Pitch an eine Stadt ist einfach: Kapital hinein, Fabrik heraus. Dreame spielte das in Nanjing, Xiamen, Suzhou, Shaoxing, Hangzhou, Jiaxing, Taizhou, Lishui, Ningbo, Chengdu, Yibin, Dazhou, Wuhan, Qianjiang, Jiaozuo und Zaozhuang. Allein Shaoxing zielte auf über 12 Mrd. Yuan. Im Hangzhouer Qingshanhu Science City entsteht für 5 Mrd. Yuan ein Campus mit 175 Mu, fertig 2028, projiziert auf über 6 Mrd. Yuan Jahresproduktion.</p>

<p>Die Maschine ist elegant, solange sie läuft: Ein Yuan eigenes Geld zieht vier Yuan öffentliches Geld nach, das wird Stammkapital einer Einheit, das finanziert Forschung, Vertriebsaufbau, Werbung und Messestände, das erzeugt eine größere Geschichte, die die nächste Runde hebt.</p>

<p>Es gab aber einen zweiten Finanzierungskanal, der in keinem dieser Fondsdokumente auftaucht: Zahlungsziele gegenüber Lieferanten. Zweihundert Einheiten, die gleichzeitig bestellen und ihre Verbindlichkeiten strecken, verwandeln Tausende Zulieferer in ungesicherte, zinsfreie Kreditgeber. Dieser Kanal braucht keine Due Diligence, keine Offenlegung, keine Bewertung. Er braucht nur den Glauben, dass die nächste Lieferung bezahlt wird.</p>

<p>Seine einzige Kostenposition ist der Tag, an dem niemand mehr daran glaubt.</p>

<h2>Der Bruch kam im Juni</h2>

<p>Legt man die Chronologie offen, verschwindet das Rätsel. Nicht das Geschäft scheiterte zuerst, sondern die Finanzierung.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>2026</th><th>Was geschah</th></tr>
  </thead>
  <tbody>
    <tr><td>4. Feb.</td><td>Jahresfeier im Stadion: über 40 Mrd. Yuan Umsatz, 3 Mrd. Gewinn, Ziele von 100 Mrd. für 2026 und 1 Billion für 2028</td></tr>
    <tr><td>März</td><td>Bucht eine Halle von 7.378 m&sup2; auf der AWE, Chinas größter Hausgerätemesse; kündigt 2 Millionen Rechen-Satelliten an</td></tr>
    <tr><td>Ende April</td><td>Startet eine Smartphone-Linie mit Diamantgehäuse im Silicon Valley; greift Xiaohongshu, Chinas Instagram, öffentlich an</td></tr>
    <tr><td>6.&ndash;12. Mai</td><td>1.469 Beiträge auf vier Plattformen in einer Woche</td></tr>
    <tr><td>5. Juni</td><td>Weibo-Konto wegen Verstößen gesperrt; am 24. Juni sagt er in Davos, das Konto werde nun vom Unternehmen geführt</td></tr>
    <tr><td>18. Juni</td><td>Über 200 Einheiten in vier Sparten gebündelt: Smart Home, Außenbereich, Smart Mobility, Embodied AI</td></tr>
    <tr><td>Juni/Juli</td><td>Versuch einer Runde bei 70 Mrd. Yuan Pre-Money, Mindestticket 350 Mio. Yuan; das Fenster schließt Anfang Juli ohne Abschluss</td></tr>
    <tr><td>25. Aug.</td><td>Öffentliche Erklärung zur strategischen Fokussierung</td></tr>
    <tr><td>September</td><td>Serienfertigung des Autos wird eingestellt, Automotive geht in ein Forschungsinstitut über</td></tr>
    <tr><td>25./26. Nov.</td><td>Der börsennotierte Zulieferer Chongguang Technology klagt auf 16,52 Mio. Yuan offene Rechnungen</td></tr>
    <tr><td>30. Nov.</td><td>Ein Self-Media-Bericht spricht von zwei Monaten Stillstand; MOVA, die abgespaltene Submarke, kündigt die Schließung ihres Shopping-Apps zum 30. Dezember an</td></tr>
    <tr><td>1. Dez.</td><td>Dreame bestreitet den Stillstand</td></tr>
    <tr><td>Anfang bis Mitte Dez.</td><td>Zulieferer versammeln sich vor der Zentrale; das Unternehmen bietet 24 Raten plus Verzicht auf Verzugszinsen, die meisten lehnen ab</td></tr>
    <tr><td>19. Dez.</td><td>Rückzug von der CES 2027; Roborock übernimmt den Stand</td></tr>
    <tr><td>22. Dez.</td><td>JD.com kündigt eine Kapitalbeteiligung an</td></tr>
  </tbody>
</table>
</div>

<p>Die Social-Media-Sperre war nicht die Ursache, sie war der Rauch. Der Bruch war jene Runde über 70 Mrd. Yuan &mdash; eine Bewertung und ein Mindestticket, die den Käuferkreis auf strategische Fonds nationaler Ebene verengten. Sie kam nicht zustande.</p>

<p>Alles danach war Liquiditätsmanagement. Produktion stoppen, Teile ausgehen, 42% des Quartalsabsatzes verlieren, die Forderungen verlieren, die den nächsten Produktionslauf finanzieren, dringender Geld brauchen &mdash; und dann jede andere Art von Vermögenswert verkaufen. Die eigenen Läden schlossen, das ausgelagerte Verkaufspersonal wurde entlassen, seit Oktober blieben über 3 Mio. Yuan Löhne und Abfindungen offen; laut den Vereinbarungen sollten manche dieser Beschäftigten erst am 31. Dezember 2027 Geld sehen. Die CES wurde aus dem Grund abgesagt, den das Unternehmen nannte: Ein Stand dieser Größe kostet zweistellige Millionenbeträge.</p>

<p>Die belastbaren Schuldenzahlen sind diese. Chongguang Technology stand Ende 2025 weniger als 800.000 Yuan offen; zum 30. September 2026 waren es 12,42 Mio. Yuan, nach Abstimmung 12,11 Mio.; mit Zinsen 16,52 Mio. Yuan bei Klageerhebung im November. Separat wurden gegen Dreame Innovation Technology (Suzhou), eine hundertprozentige Tochter, zwölf gerichtliche Vermögenssperren über zusammen 610 Mio. Yuan eingetragen; bis zum 21. Dezember waren es kumuliert 57 Einträge gegen 18 Gesellschaften. Eine Sperre ist keine Schuld &mdash; beides wird ständig verwechselt &mdash; aber sie zeigt, wie viele Gläubiger bereits vor Gericht gezogen sind.</p>

<p>Die kursierenden 20 Mrd. Yuan Lieferantenschulden bestreitet Dreame. Die Struktur erklärt, wie Außenstehende überhaupt auf solche Größenordnungen kommen: 200 Einheiten bestellen parallel, Verbindlichkeiten dienen als Finanzierung, auf Konzernebene wird nicht abgestimmt. Niemand außerhalb des Unternehmens kennt die Summe &mdash; möglicherweise auch manche Zulieferer nicht.</p>

<p>Das aufschlussreichste Dokument der Geschichte ist die Rückzahlungsvereinbarung. Überfällige Verbindlichkeiten in 24 Raten, finanziert aus künftiger Finanzierung und Verkaufserlösen; neue Materialien für die wiederaufgenommene Produktion sofort zahlbar; und beigefügt ein Verzicht, in dem der Lieferant auf alle Verzugszinsen verzichtet und verspricht, nicht zu klagen oder zu schiedsrichten &mdash; andernfalls darf Dreame die Zahlung einstellen. Mehrere Zulieferer lehnten ab und klagten.</p>

<p>Das ist weniger ein Zahlungsplan als eine Kapitalstruktur. Sie verwandelt einen Gläubiger in etwas, das einem nachrangigen Gesellschafter näher steht: Anspruch auf einen ungewissen künftigen Cashflow gegen Verzicht auf heutige Durchsetzung. Sie löst Dreames Prozessrisiko, nicht das Liquiditätsproblem des Lieferanten.</p>

<p>Die zweite Offenlegung liegt am Verbraucherende. Die drei Jahre Garantie stehen noch auf der Website. Die Ersatzteile nicht. Auf Black Cat Complaints, einer chinesischen Verbraucherbeschwerdeplattform ungefähr in der Rolle der BBB, gleichen sich die Einträge vom 23. und 24. Dezember: ein Frischwassertank für einen Nasssauger, am 5. Dezember zugesagt, am 19. Dezember als &bdquo;auf Lager, Versand läuft&ldquo; beschrieben, am 23. Dezember immer noch nicht versandt; ein Saugroboter am 14. November zur Reparatur gegeben, Rückgabe in 7 bis 10 Tagen zugesagt, dann auf unbestimmte Zeit &bdquo;keine Teile verfügbar&ldquo;; ein Kunde, der die Reparatur abbrechen und das Gerät zurückhaben will, erhält die Auskunft, es sei &bdquo;in Bearbeitung&ldquo;.</p>

<p>Der Kundendienst ist die einzige Stelle in diesem Geschäft, an der ein Kunde ein zweites Mal kommt. Zulieferer lassen sich in Raten bezahlen, Beschäftigte können bis 2027 warten, aber ein Saugroboter, der nicht repariert werden kann, schickt seinen Besitzer direkt zu Roborock oder Ecovacs &mdash; ein Verlust, der auf keiner Bilanz erscheint.</p>

<p>Am 23. Dezember erklärte das Unternehmen, es bereite den Neustart der Kernproduktion vor. Ein Fabrikmitarbeiter sagte Jiemian am selben Tag, die volle Produktion sei nicht wieder angelaufen: eine Handvoll Leute für Kleinteile, keine Endmontage, alle warteten auf das Investorengeld.</p>

<h2>Was JD.com tatsächlich kauft</h2>

<p>Am Abend des 22. Dezember veröffentlichte JD.com &mdash; Chinas zweitgrößte E-Commerce-Gruppe und das nächste lokale Pendant zu Amazon &mdash; eine Erklärung mit dem Titel &bdquo;Zur Unterstützung der Sanierung von Dreame Technology&ldquo;. Drei Stunden später teilte Yu sie, dankte &bdquo;Richard Liu und JD.com für das Vertrauen in Dreames schwierigster Stunde&ldquo; und erklärte, er habe seine eigenen Geschäftsentscheidungen und seinen Führungsstil gründlich überdacht.</p>

<p>Die Struktur ist wichtiger als die Erklärung. Laut LatePost unter Berufung auf Verhandlungskreise investiert JD.com 2 bis 3 Mrd. Yuan bei einer Pre-Money-Bewertung von rund 5 Mrd. Yuan; der Term Sheet ist unterzeichnet, die Due Diligence abgeschlossen, Höhe, Bewertung und Anteil noch in Verhandlung; ein Teil des Geldes kommt als Wandelanleihe, ein Teil als Rabattkauf von Dreame-Beständen; eine erste Wandel-Tranche sollte vor dem 31. Dezember fließen, um die Wiederbevorratung zu finanzieren; JD.com hatte bereits rund 600 Mio. Yuan Bestand mit Rabatt gekauft; JD.com führt, ein nicht-strategischer Investor soll folgen, Dreame versucht insgesamt 5 Mrd. Yuan aufzunehmen. Lanjing nannte eher 2 Mrd. Yuan, über einen Mittelsmann direkt mit Liu Qiangdong vereinbart und etwa zwei Wochen zuvor fixiert.</p>

<p>Die Auflagen sind eng. Das Geld ist zweckgebunden für Lieferkette und Kerngeschäft und darf weder andere Einheiten noch Altlasten stopfen. Gelingt es Dreame nicht, innerhalb des vereinbarten Fensters an die Börse zu gehen oder Betriebsziele zu erreichen, kann JD.com Rückzahlung, Wandlung oder vorrangige Verwertung bestimmter Vermögenswerte verlangen. Yus Rolle ist offen: Diskutiert wird, ihn als Vorsitzenden für Produkt und Langfriststrategie zu behalten, während ein professionelles Management das Tagesgeschäft führt &mdash; und bei dieser Deal-Größe könnte er bei Auslösung der Wandlungsbedingungen die Kontrolle über seine eigene Firma verlieren.</p>

<p>Das ist keine Rettung, sondern eine Restrukturierung mit Abschlag &mdash; und JD.com sagt es selbst: &bdquo;Dieses Geld ist keine Wohltätigkeit. Es ist eine Entscheidung mit Bedingungen.&ldquo; Gekauft werden 34% Stückzahlanteil in Europa, Vertrieb in 120 Ländern, mehr als 10.000 stationäre Punkte im Ausland und eine Marke, deren Fulfillment-Bedarf zu JD.coms eigener Auslandslager- und Cross-Border-Logistik passt. Eine Pre-Money-Bewertung von 5 Mrd. Yuan entspricht etwa einem Monatsumsatz.</p>

<p>Binnen zwölf Monaten lief die Bewertung von rund 10 Mrd. Yuan &mdash; der Spanne, zu der Dreame 2023 und 2024 Anteile von Investoren zurückkaufte &mdash; auf 70 Mrd. im Juni und 5 Mrd. im Dezember. Ein Minus von 93%.</p>

<p>Drei Dinge sind jetzt überprüfbar, und sie entscheiden die Frage schneller als jede Kommentierung. Erstens, ob das Geld ankommt und die Linie startet: die Wandel-Tranche bis 31. Dezember, die Endmontage, und Sofortzahlung für neue Materialien. Ein früherer Neustart Anfang Dezember scheiterte genau daran, weil Dreame den Lieferanten sagte, erwartete Mittel seien nicht eingegangen. Zweitens, ob Europa hält: Die Auslieferungen liegen 42% unter dem Vorquartal, und der Stand auf der CES an Roborock ist ein öffentlicher Abschlag auf das Vertrauen des Handels. Drittens, ob sich die Governance ändert: ob die Zahlungsbefugnis der Einheiten wirklich in der Zentrale zusammengeführt wird, ob professionelle Manager kommen und ob Yu von dem, was seine eigenen Mitarbeiter den absoluten Entscheider nannten, zum Vorsitzenden wird.</p>

<p>Dreame stirbt wahrscheinlich nicht. Es hat ein Kerngeschäft mit echtem Cashflow, die führende Position in seiner profitabelsten Region und echte Technologie bei Hochgeschwindigkeitsmotoren, Navigationsalgorithmen und bionischen Mechanikstrukturen &mdash; genau das, was JD.com in seiner Erklärung ausdrücklich anerkannte. Darin unterscheidet es sich von LeEco, dem Konglomeratszusammenbruch von 2017, mit dem es ständig verglichen wird: LeEcos Kerngeschäft hat nie Geld verdient. Dreames schon.</p>

<p>Aber das Dreame-Universum ist vorbei. Der Weg von 70 Mrd. auf 5 Mrd. Yuan ist der Preis, den der Markt für diesen Rückzug ansetzt.</p>

<p>Und die Lehre lautet nicht &bdquo;nicht diversifizieren&ldquo;, das ist zu weich formuliert. Sie handelt davon, was passiert, wenn Wachstum durch Kapitalaufnahme statt durch Gewinne finanziert wird: Dann werden Zahlungsziele gegenüber Lieferanten zur letzten und am schlechtesten bepreisten Kapitalquelle der Bilanz. Sie brauchen keine Offenlegung, keine Bewertung, keine Unterschrift &mdash; nur den Glauben, dass die nächste Lieferung bezahlt wird. Sie wachsen langsam und brechen schnell. Und wenn sie brechen, stehen am Tor keine Investoren. Dort stehen die Logistikfirma, die Personalagentur und die kleine Werkstatt, die die Teile macht.</p>

<h2>Quellen</h2>
<ul>
  <li><a href="https://weekly.caixin.com/2026-04-25/102437811.html" target="_blank" rel="noopener">Caixin Weekly, 25. April 2026</a> &mdash; Gründung, Umsatzverlauf, Aktionärsstruktur, Campus Hangzhou, Fondsmodell.</li>
  <li><a href="https://finance.sina.com.cn/roll/2026-06-07/doc-iniapwhu9900613.shtml" target="_blank" rel="noopener">21st Century Business Herald via Sina, 7. Juni 2026</a> &mdash; 41,6 Mrd. Yuan in 67 Fonds, 20/80-Aufteilung, die 70-Mrd.-Runde mit 350 Mio. Mindestticket.</li>
  <li><a href="https://m.jiemian.com/article/14475449.html" target="_blank" rel="noopener">Jiemian News, 25. Mai 2026</a> &mdash; 24 Fonds, 25,06 Mrd. Yuan Stammkapital, 31 staatliche LP, Wechsel von 50:50 auf 20:80.</li>
  <li><a href="https://eu.36kr.com/zh/p/3797890451840257" target="_blank" rel="noopener">36Kr, 7. Mai 2026</a> &mdash; zehn Inkubatoren, 200 Einheiten, 50.000 Beschäftigte.</li>
  <li><a href="http://fund.eastmoney.com/a/202612213960315175.html" target="_blank" rel="noopener">Eastmoney, 21. Dezember 2026</a> &mdash; Zahlen der Jahresfeier, AWE-Halle, 1.469 Beiträge, Umbau vom 18. Juni.</li>
  <li><a href="https://finance.sina.com.cn/jjxw/2026-12-21/doc-inkewuys8592837.shtml" target="_blank" rel="noopener">Jiemian via Sina, 21. Dezember 2026</a> &mdash; Lieferantenschlangen, 24-Raten-Plan und Verzicht, Vermögenssperren, Dementis.</li>
  <li><a href="https://www.jiemian.com/article/15480446.html" target="_blank" rel="noopener">Jiemian News, 23. Dezember 2026</a> &mdash; IDC-Quartalszahlen, Europaanteil, Gewinn je 100 Yuan, Fabrikbericht vom 23. Dezember.</li>
  <li><a href="https://www.tfcaijing.com/index.php/article/page/414c74597a77632f767a5067424372653332694577773d3d" target="_blank" rel="noopener">Time Finance, 21. Dezember 2026</a> &mdash; CES-Rückzug, Ladenschließungen, 3 Mio. Yuan offene Löhne, Produktionsstopp in Suzhou.</li>
  <li><a href="https://cj.sina.com.cn/articles/view/7294209083/1b2c4cc3b00101yj49" target="_blank" rel="noopener">LatePost via Sina, 23. Dezember 2026</a> &mdash; Deal-Konditionen, 5 Mrd. Pre-Money, Wandelanleihen, Covenants, Kontrollrisiko.</li>
  <li><a href="http://www.ctdsb.net/c1716_202612/2939242.html" target="_blank" rel="noopener">Jimu News, 22. Dezember 2026</a> &mdash; JD.com-Erklärung im Wortlaut, 2-Mrd.-Angabe.</li>
  <li><a href="https://www.huxiu.com/article/4916001.html" target="_blank" rel="noopener">Huxiu, 23. Dezember 2026</a> &mdash; Forderungsverlauf Chongguang, 57 Sperren, die zwei Umsatzreihen.</li>
  <li><a href="https://finance.sina.com.cn/stock/relnews/cn/2026-03-09/doc-inhqknrq7040217.shtml" target="_blank" rel="noopener">IDC-Daten via IT Home, 9. März 2026</a> &mdash; weltweite Auslieferungen 2025 und Herstelleranteile.</li>
  <li><a href="https://www.frandroid.com/marques/3359715_dreame-ecrase-le-marche-europeen-des-aspirateurs-robots-et-talonne-roborock-dans-le-monde" target="_blank" rel="noopener">Frandroid, 10. Dezember 2026</a> &mdash; Europaanteil nach Stück und Wert, Vergleich mit Roborock.</li>
</ul>

<h2>Verwandte Analysen</h2>
<ul>
  <li><a href="china-robotics-week-dec-21-24.html">Chinas Roboter bauen jetzt Roboter. Das Geld folgt nicht.</a></li>
  <li><a href="openai-robot-brain-china-startups.html">OpenAIs Robotergehirn ist da, Chinas Startups rechnen nach</a></li>
  <li><a href="lingyi-meta-humanoid-odm.html">Der Meta-Auftrag, der einen Handyteile-Hersteller zum Humanoiden-Fertiger machte</a></li>
  <li><a href="luxshare-robot-odm.html">Luxshares Wette auf das Roboter-ODM</a></li>
</ul>
"""

KO_BODY = """
<p>드리미(Dreame)는 청소로봇과 물걸레청소기, 무선청소기를 만드는 회사다. 아이로봇이 룸바로 열어젖힌 시장을 중국 브랜드가 가져간 흐름의 한가운데 있다. 2017년 쑤저우에서 칭화대 항공우주공학 출신 위하오가 세웠고, 샤오미 생태계 협력사에서 출발해 지금은 120여 개국, 해외 오프라인 거점 1만 곳 이상에서 판다. 매출의 약 80%가 해외다.</p>

<p>숫자만 보면 이기고 있었다. IDC 기준 2025년 전 세계 청소로봇 출하는 3,272만 대로 20.1% 늘었고, 드리미는 340만 대(10.5%, 전년 대비 +101.9%)로 3위다. 2026년 1~3분기에는 420만 대(+82.8%), 점유율 19.4%로 2위다. 유럽에서는 물량과 매출 모두 1위다.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>드리미, 공개 수치</th><th>값</th></tr>
  </thead>
  <tbody>
    <tr><td>2025년 세계 출하</td><td>340만 대, 점유율 10.5%, +101.9% (3위)</td></tr>
    <tr><td>2026년 1~3분기</td><td>420만 대, 점유율 19.4%, +82.8% (2위)</td></tr>
    <tr><td>2026년 3분기만</td><td>96.9만 대, 전분기 대비 약 &minus;42%, 점유율 21.2%→14.3%</td></tr>
    <tr><td>유럽, 2026년 1~3분기</td><td>물량 34.1%, 매출 35.8% (모두 1위)</td></tr>
    <tr><td>해외 매출 비중</td><td>약 80%, 120여 개국</td></tr>
    <tr><td>청소가전 매출 100위안당 이익</td><td>해외 약 30위안, 중국 약 2위안</td></tr>
    <tr><td>쑤저우 캠퍼스 인원</td><td>2026년 봄 1만 명 이상, 12월 5~6천 명</td></tr>
  </tbody>
</table>
</div>

<h2>선반은 문제가 아니었다</h2>

<p>해외 사업은 규모만 큰 게 아니라 훨씬 남는다. 청소가전 매출 100위안에서 원가와 판매비를 빼면 해외는 30위안 가까이, 중국은 2위안가량이 남는다. 상품이익의 90%에 가까운 몫이 해외에서 나온다. 그래서 구조조정의 칼날은 중국을 향했다. 직영점은 사실상 모두 닫혔고, 외주 판매 인력은 정리됐다.</p>

<p>두 이야기가 부딪히는 지점은 3분기다. 출하는 2분기 167.2만 대에서 96.9만 대로 약 42% 줄었고, 점유율은 21.2%에서 14.3%로 내려앉았다. 같은 기간 스톤테크놀로지 27.2%, 에코백스 17.8%다. 2026년 가을 소비자가 청소로봇을 안 산 게 아니다. 공장이 부품을 못 받았다.</p>

<p>그래서 &ldquo;과잉 다각화가 본업을 죽였다&rdquo;는 통상 해석은 절반만 맞다. 본업은 건강했다. 본업의 현금이 다른 곳으로 새고 있었다.</p>

<p>같은 해에 두 가지 성적표가 돌았다. 2월 4일 쑤저우 올림픽체육관에서 콘서트처럼 연 연차 행사에서 회사는 2025년 매출 400억 위안(약 56억 달러) 초과, 순이익 30억 위안, 6년 연속 100% 성장을 발표했다. 회사에 가까운 관계자들은 다른 숫자를 언론에 줬다. 2023년 약 80억, 2024년 약 140억, 2025년 200억 위안을 넘겼고 이익은 4억에서 20억 위안 가까이로 늘었다는 것이다.</p>

<p>두 배 차이는 반올림 문제가 아니다. 가격을 정하기 때문이다. 12월 JD닷컴이 받아들인 약 50억 위안 프리머니 밸류에이션에 대면, 매출 400억은 PSR 0.125배, 200억은 0.25배다. 두 자릿수 순이익률에 유럽 1위인 회사로는 둘 다 지나치게 낮다.</p>

<p>시장이 의심한 것은 제품이 아니라 숫자였다.</p>

<h2>200개 스타트업과 도시 정부의 지도</h2>

<p>50억 위안, 약 7억 달러라는 가격을 이해하려면 100억 달러 가격이 어떻게 만들어졌는지 봐야 한다. 2025년 드리미는 &ldquo;경계 없는&rdquo; 생태계를 선언했다. 사람과 자동차, 집, 하늘, 칩이다. 2026년 5월까지 인큐베이터 15개와 200개 넘는 사업부(BU)를 만들었다. 청소로봇, 예초로봇, 수영장 청소기, 대형가전, 스마트폰, 자동차, eVTOL, 스마트링, 3D 프린터, 디자이너 토이, 카페, 밀크티, 훠궈까지다. 위하오의 표현은 &ldquo;모든 사업부가 각각 하나의 상장사와 비교된다&rdquo;였다. 그가 지배하는 계열사는 196개, 4월 기준 임직원은 공장 포함 5만 명이라고 밝혔다.</p>

<p>사업부는 각각 별도 법인이고 장부도 따로였다. 표면적 목적은 위험 격리, 즉 한 사업부의 실패가 모회사로 번지지 않게 하는 것이다. 실제 효과는 각 사업부가 따로 돈을 끌어올 수 있는 그릇이 된다는 점이었다.</p>

<p>돈은 사내 투자 플랫폼인 스카이워크숍캐피털(옛 추이촹창투)을 통해 들어왔다. 2026년 3월 기준 67개 펀드, 규모 416억 위안이다. 24개 펀드, 등록자본 250.6억 위안, 정부 LP 31곳, 출자 약 60%가 공공자금이라는 더 엄격한 집계도 있다. 초기에는 도시와 5대5로 냈지만 두 곳이 2대8을 받아들인 뒤로는 모든 도시에 같은 조건을 요구했다. 정부 80%, 드리미 20%, 그리고 운용사(GP)로서 투자 결정권은 드리미가 전부 가진다. 위하오는 200억 위안 넘게 모금했고 그중 20%는 자기 돈, 80%는 지방정부 돈이라고 공개적으로 말했다.</p>

<p>해외 독자에게 이 구조는 번역이 필요하다. 실리콘밸리식 벤처펀드가 아니다. 중국의 시·구 정부가 공장과 일자리, 세수를 끌어오려고 쓰는 &ldquo;가이던스 펀드&rdquo;다. 보통 그 지역에 공장을 지을 기업의 지분을 갖는 방식이다. 도시에 대한 제안은 단순하다. 자본을 넣으면 공장이 온다. 드리미는 난징, 샤먼, 쑤저우, 사오싱, 항저우, 자싱, 타이저우, 리수이, 닝보, 청두, 이빈, 다저우, 우한, 첸장, 자오쭤, 짜오좡에서 이 카드를 썼다. 사오싱 한 곳의 목표만 120억 위안이 넘었다. 항저우 칭산후에는 50억 위안, 175무 규모 캠퍼스를 2028년 준공 목표로 짓고 있고, 연간 생산액 60억 위안을 전망한다.</p>

<p>돌아갈 때는 정교한 기계다. 드리미 돈 1위안이 공공자금 4위안을 끌어오고, 그것이 사업부의 등록자본이 되고, 연구와 유통, 광고, 전시회 부스로 나가고, 더 큰 이야기를 만들고, 다음 라운드를 띄운다.</p>

<p>그런데 펀드 서류 어디에도 없는 두 번째 조달 채널이 있었다. 협력사 외상값이다. 200개 사업부가 동시에 발주하고 동시에 결제를 미루면 수천 개 협력사가 무담보·무이자 채권자가 된다. 이 채널은 실사도, 공시도, 밸류에이션도 필요 없다. 다음 납품 대금이 들어온다는 믿음 하나면 된다.</p>

<p>비용은 그 믿음이 사라지는 날 한 번 발생한다.</p>

<h2>균열은 6월에 왔다</h2>

<p>시간선을 펴 놓으면 인과는 미스터리가 아니다. 사업이 먼저 무너진 게 아니라 조달이 먼저 끊겼다.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>2026년</th><th>무슨 일이 있었나</th></tr>
  </thead>
  <tbody>
    <tr><td>2월 4일</td><td>체육관 연차 행사: 매출 400억 위안 초과, 이익 30억, 2026년 1,000억·2028년 1조 위안 목표</td></tr>
    <tr><td>3월</td><td>AWE에서 7,378㎡ 관 전체 임차, 연산위성 200만 기 계획 발표</td></tr>
    <tr><td>4월 말</td><td>실리콘밸리에서 다이아몬드 케이스 스마트폰 공개, 샤오홍슈 공개 비판</td></tr>
    <tr><td>5월 6~12일</td><td>일주일 동안 네 개 플랫폼에 1,469건 게시</td></tr>
    <tr><td>6월 5일</td><td>웨이보 계정 제재; 6월 24일 다보스에서 계정을 회사가 관리한다고 밝힘</td></tr>
    <tr><td>6월 18일</td><td>200여 개 사업부를 스마트홈·아웃도어·스마트모빌리티·체화지능 네 개로 통합</td></tr>
    <tr><td>6~7월</td><td>700억 위안 프리머니, 최소 청약 3.5억 위안 라운드 추진, 7월 초 창구 닫힘</td></tr>
    <tr><td>8월 25일</td><td>전략 집중 관련 공식 입장문</td></tr>
    <tr><td>9월</td><td>자동차 양산 계획 철회, 산업연구원으로 이관</td></tr>
    <tr><td>11월 25~26일</td><td>상장 협력사 춘광커지, 미지급 대금 1,651.9만 위안 소송</td></tr>
    <tr><td>11월 30일</td><td>&ldquo;두 달째 정지&rdquo; 보도, 분사 브랜드 MOVA 쇼핑앱 12월 30일 종료 공지</td></tr>
    <tr><td>12월 1일</td><td>회사가 &ldquo;정지&rdquo; 보도 부인</td></tr>
    <tr><td>12월 초중순</td><td>협력사 본사 집결, 24회 분할상환 + 위약금 포기 각서 제시, 대부분 거부</td></tr>
    <tr><td>12월 19일</td><td>CES 2027 불참, 부스는 스톤테크놀로지가 인수</td></tr>
    <tr><td>12월 22일</td><td>JD닷컴 투자 발표</td></tr>
  </tbody>
</table>
</div>

<p>계정 제재는 원인이 아니라 신호였다. 진짜 균열은 700억 위안 라운드다. 그 밸류에이션과 3.5억 위안 최소 청약은 매수자를 국가급 전략자금으로 좁혔고, 창구는 닫혔다.</p>

<p>그 뒤는 전부 현금 관리였다. 생산 중단, 부품 고갈, 분기 출하 42% 감소, 다음 생산을 돌릴 외상채권 실종, 현금은 더 급해짐, 그리고 남은 자산을 하나씩 매각. 직영점이 닫히고 외주 판매 인력이 정리되면서 10월 이후 임금·퇴직보상 300만 위안 넘게 밀렸고, 일부는 합의서상 2027년 12월 31일에야 지급된다. CES 철회 이유도 같다. 그 규모의 부스는 수천만 위안이 든다.</p>

<p>확인 가능한 채무 수치는 이렇다. 춘광커지에 대한 미수금은 2025년 말 80만 위안이 안 됐고, 2026년 9월 30일 1,241.9만 위안(조정 후 1,211.3만), 11월 소송 시점 원리금 1,651.9만 위안이 됐다. 별도로 완전자회사 드리미이노베이션테크놀로지(쑤저우)에는 12건, 합계 6.1억 위안의 지분 동결이 등재됐고, 12월 21일까지 누적 57건, 18개 법인에 걸쳐 있다. 동결액은 채무가 아니다. 자주 혼용되지만 같지 않다. 다만 얼마나 많은 채권자가 이미 법원으로 갔는지는 보여준다.</p>

<p>200억 위안 채무설은 회사가 부인한다. 구조를 보면 그런 규모의 추정이 왜 나오는지는 설명된다. 사업부 200개가 동시에 발주하고, 외상값이 조달이 되고, 그룹 차원의 대사가 없다. 회사 밖에서는 총액을 아무도 모른다. 어쩌면 일부 협력사도 모른다.</p>

<p>이 사건에서 가장 많은 것을 말해주는 문서는 상환 합의서다. 연체 대금 24회 분할, 재원은 향후 조달과 판매 대금, 재가동용 신규 자재는 현금 결제. 여기에 협력사가 위약금 전액을 포기하고 소송·중재를 제기하지 않겠다고 약속하며, 어기면 회사가 지급을 중단할 수 있다는 각서가 붙는다. 여러 협력사가 거부하고 소송에 들어갔다.</p>

<p>이건 상환 계획이 아니라 자본구조다. 채권자를 후순위 주주에 가깝게 바꾼다. 불확실한 미래 현금흐름에 대한 청구권을 오늘의 강제집행권과 맞바꾸는 것이다. 드리미의 소송 리스크를 풀 뿐, 협력사의 유동성 문제를 풀지 않는다.</p>

<p>두 번째 균열은 소비자 쪽이다. 홈페이지에는 3년 무상보증이 그대로 걸려 있고, 부품은 없다. 중국의 소비자 민원 플랫폼인 헤이마오투수에 12월 23~24일 올라온 글은 모양이 같다. 물걸레청소기 청정수조는 12월 5일 보내준다더니 19일 &ldquo;재고 들어와 발송 중&rdquo;, 23일에도 미발송. 11월 14일 수리 접수한 청소로봇은 7~10일이면 된다더니 부품이 없다며 기한 없이 대기. 수리를 포기하고 기기만 돌려달라는 요청에는 &ldquo;절차 진행 중&rdquo;이라는 답만 온다.</p>

<p>애프터서비스는 이 사업에서 고객이 두 번째로 돌아오는 유일한 접점이다. 협력사는 분할로 받고 직원은 2027년까지 기다릴 수 있지만, 고칠 수 없는 청소로봇은 주인을 스톤테크놀로지와 에코백스로 보낸다. 어느 재무제표에도 안 잡히는 손실이다.</p>

<p>12월 23일 회사는 핵심 사업 재가동을 준비 중이라고 했다. 같은 날 공장 관계자는 지엔미엔에 전면 생산은 아직이라고 말했다. 소수 인원이 소형 부품만 만들고, 완제품 조립은 시작하지 못했으며, 모두 투자금을 기다린다.</p>

<h2>JD닷컴이 사는 것</h2>

<p>12월 22일 저녁, 중국 2위 이커머스 그룹이자 아마존에 가장 가까운 JD닷컴이 &ldquo;드리미 테크놀로지 지원에 관한 성명&rdquo;을 냈다. 세 시간 뒤 위하오가 이를 공유하며 류창둥과 JD닷컴에 감사를 표했고, &ldquo;자신의 경영 판단과 관리 방식에 대해 깊이 반성했다&rdquo;고 적었다.</p>

<p>성명보다 구조가 중요하다. 레이트포스트에 따르면 JD닷컴은 약 50억 위안 프리머니에 20억~30억 위안을 넣는다. 텀시트는 서명됐고 실사는 끝났으며 금액과 지분은 협상 중이다. 일부는 전환사채, 일부는 재고 할인 매입이다. 12월 31일 전 첫 전환사채 tranche가 재고 확보 자금으로 들어간다. JD닷컴은 이미 약 6억 위안어치 재고를 할인 매입했고, 주도 투자자로 나서며 비산업 투자자 한 곳이 후속 참여한다. 드리미는 총 50억 위안을 목표로 한다. 란징은 약 20억 위안, 중간인을 통해 류창둥과 직접 연결됐고 보름 전에 확정됐다고 전했다.</p>

<p>조건은 빡빡하다. 자금은 공급망과 핵심 사업에만 쓰고, 다른 사업부나 과거 채무를 메우는 데 쓸 수 없다. 약정 기한 안에 상장하지 못하거나 경영 목표를 못 맞추면 JD닷컴은 상환, 전환, 또는 특정 자산의 우선 처분을 요구할 수 있다. 위하오의 자리도 미정이다. 그를 회장으로 남겨 제품과 장기 전략을 맡기고 일상 경영은 전문경영진에 넘기는 안이 논의된다. 현재 딜 규모에서 전환 조건이 발동하면 그가 창업한 회사의 지배권을 잃을 수 있다.</p>

<p>구제가 아니라 할인 재구조화다. JD닷컴도 &ldquo;이 돈은 자선이 아니라 조건부 선택&rdquo;이라고 명시했다. 사는 것은 유럽 물량 점유율 34%, 120개국 유통, 해외 오프라인 1만 곳, 그리고 자사 해외 물류·풀필먼트와 맞물리는 소비자 브랜드다. 50억 위안 프리머니는 한 달 매출 규모다.</p>

<p>12개월 사이 밸류에이션은 2023~2024년 자사주 매입 구간인 약 100억 위안에서 6월 700억, 12월 50억 위안으로 내려왔다. 93% 하락이다.</p>

<p>지금 검증할 수 있는 것은 세 가지다. 첫째, 돈이 들어오고 라인이 다시 도는지. 12월 31일 전 전환사채, 완제품 조립 재개, 신규 자재 현금 결제다. 12월 초 재가동 시도가 바로 이 지점에서 멈췄다. 둘째, 유럽을 지키는지. 출하는 전분기 대비 42% 줄었고 CES 부스를 스톤에 넘긴 것은 유통 신뢰의 공개적 할인이다. 셋째, 지배구조가 바뀌는지. 사업부의 독립 결제 권한이 본사로 실제 회수되는지, 전문경영진이 오는지, 위하오가 직원들이 말한 &ldquo;절대적 결정권자&rdquo;에서 회장으로 물러나는지다.</p>

<p>드리미가 죽을 가능성은 낮다. 현금을 만드는 본업, 가장 수익성 높은 지역의 1위, 고속 디지털 모터와 항법 알고리즘, 생체모방 기계구조라는 실제 기술이 있다. JD닷컴 성명이 굳이 짚은 것도 그것이다. 2017년 중국 대기업 몰락 사례인 러스와 비교되는데, 러스의 본업은 돈을 번 적이 없고 드리미의 본업은 번다는 점이 다르다.</p>

<p>다만 &ldquo;드리미 유니버스&rdquo;는 끝났다. 700억에서 50억 위안으로의 이동이 그 후퇴에 붙은 시장의 가격표다.</p>

<p>교훈은 &ldquo;다각화하지 마라&rdquo;가 아니다. 그 표현은 너무 무르다. 성장을 벌어들인 이익이 아니라 끌어온 자금으로 조달하는 순간, 협력사 외상값이 재무제표의 마지막이자 가장 싸게 매겨진 자본이 된다는 것이다. 공시도, 밸류에이션도, 서명도 필요 없다. 다음 납품 대금이 들어온다는 믿음만 있으면 된다. 천천히 쌓이고 빠르게 끊긴다. 끊기는 날 문 앞에 서 있는 사람은 투자자가 아니다. 물류회사, 인력회사, 부품을 만드는 작은 공장이다.</p>

<h2>출처</h2>
<ul>
  <li><a href="https://weekly.caixin.com/2026-04-25/102437811.html" target="_blank" rel="noopener">차이신주간, 2026년 4월 25일</a> &mdash; 창업, 매출 추이, 지분 구조, 항저우 캠퍼스, 펀드 모델.</li>
  <li><a href="https://finance.sina.com.cn/roll/2026-06-07/doc-iniapwhu9900613.shtml" target="_blank" rel="noopener">21세기경제보도 (신랑), 2026년 6월 7일</a> &mdash; 67개 펀드 416억 위안, 20대80 구조, 700억 라운드와 3.5억 최소 청약.</li>
  <li><a href="https://m.jiemian.com/article/14475449.html" target="_blank" rel="noopener">지엔미엔, 2026년 5월 25일</a> &mdash; 24개 펀드, 등록자본 250.6억 위안, 정부 LP 31곳.</li>
  <li><a href="http://fund.eastmoney.com/a/202612213960315175.html" target="_blank" rel="noopener">둥팡차이푸, 2026년 12월 21일</a> &mdash; 연차 행사 수치, AWE 관, 1,469건 게시, 6월 18일 개편.</li>
  <li><a href="https://finance.sina.com.cn/jjxw/2026-12-21/doc-inkewuys8592837.shtml" target="_blank" rel="noopener">지엔미엔 (신랑), 2026년 12월 21일</a> &mdash; 협력사 대기, 24회 분할과 각서, 지분 동결, 회사 해명.</li>
  <li><a href="https://www.jiemian.com/article/15480446.html" target="_blank" rel="noopener">지엔미엔, 2026년 12월 23일</a> &mdash; IDC 분기 출하, 유럽 점유율, 100위안당 이익, 12월 23일 공장.</li>
  <li><a href="https://www.tfcaijing.com/index.php/article/page/414c74597a77632f767a5067424372653332694577773d3d" target="_blank" rel="noopener">스다이차이징, 2026년 12월 21일</a> &mdash; CES 철회, 매장 폐쇄, 300만 위안 체불, 쑤저우 공장 중단.</li>
  <li><a href="https://cj.sina.com.cn/articles/view/7294209083/1b2c4cc3b00101yj49" target="_blank" rel="noopener">레이트포스트 (신랑), 2026년 12월 23일</a> &mdash; 딜 조건, 50억 프리머니, 전환사채, 약정, 지배권 리스크.</li>
  <li><a href="https://www.huxiu.com/article/4916001.html" target="_blank" rel="noopener">후슈, 2026년 12월 23일</a> &mdash; 춘광커지 미수금 추이, 동결 57건, 두 가지 매출 계열.</li>
  <li><a href="https://www.frandroid.com/marques/3359715_dreame-ecrase-le-marche-europeen-des-aspirateurs-robots-et-talonne-roborock-dans-le-monde" target="_blank" rel="noopener">Frandroid, 2026년 12월 10일</a> &mdash; 유럽 물량·매출 점유율, 스톤과의 비교.</li>
</ul>

<h2>관련 분석</h2>
<ul>
  <li><a href="china-robotics-week-dec-21-24.html">중국 로봇이 로봇을 만든다, 돈은 따라오지 않는다</a></li>
  <li><a href="openai-robot-brain-china-startups.html">오픈AI의 로봇 두뇌, 중국 스타트업이 셈을 시작했다</a></li>
  <li><a href="lingyi-meta-humanoid-odm.html">메타 수주가 휴대폰 부품사를 휴머노이드 위탁생산사로 바꾼 과정</a></li>
  <li><a href="luxshare-robot-odm.html">룩스셰어의 로봇 ODM 베팅</a></li>
</ul>
"""

BODIES = {"en": EN_BODY, "de": DE_BODY, "ko": KO_BODY}


def build(lang):
    tpl_path = os.path.join(ROOT, TPL[lang])
    with open(tpl_path, "rb") as f:
        raw = f.read()
    crlf = b"\r\n" in raw
    t = raw.decode("utf-8-sig").replace("\r\n", "\n")

    url = f"https://www.robotichina.com/{'' if lang=='en' else lang + '/'}{SLUG}.html"
    img_url = f"https://www.robotichina.com/{IMG}"

    i_icon = t.index('<link rel="icon"')
    i_headend = t.index("</head>")
    head_tail = t[i_icon:i_headend]

    i_hero = t.index('<section class="page-hero">')
    body_open = t[i_headend + len("</head>"):i_hero]

    i_main_end = t.index("</main>")
    tail = t[i_main_end:]

    out = (
        head_block(META[lang], url, img_url)
        + head_tail
        + "</head>"
        + body_open
        + hero_block(META[lang], lang)
        + '\n  <section class="section">\n    <div class="container">\n      <div class="prose" style="max-width:860px;">\n'
        + BODIES[lang]
        + "\n      </div>\n    </div>\n  </section>\n"
        + tail
    )

    data = out.encode("utf-8")
    if crlf:
        data = data.replace(b"\n", b"\r\n")
    with open(os.path.join(ROOT, OUT[lang]), "wb") as f:
        f.write(data)
    print(lang, OUT[lang], len(data), "crlf" if crlf else "lf")


for lg in ("en", "de", "ko"):
    build(lg)