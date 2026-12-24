# -*- coding: utf-8 -*-
"""Build the trilingual page: robots build robots in Beijing, Dec 21-24 news roundup."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "china-robotics-week-dec-21-24"
IMG = "assets/products/robots-build-robots-beijing.webp"
DATE = "2026-12-24"

TPL = {
    "en": "china-robotics-week-dec-11-15.html",
    "de": os.path.join("de", "china-robotics-week-dec-11-15.html"),
    "ko": os.path.join("ko", "china-robotics-week-dec-11-15.html"),
}
OUT = {
    "en": SLUG + ".html",
    "de": os.path.join("de", SLUG + ".html"),
    "ko": os.path.join("ko", SLUG + ".html"),
}

META = {
    "en": {
        "lang": "en",
        "title": "China's robots now build robots. The money didn't follow.",
        "desc": "A Beijing pilot line now finishes a humanoid an hour, assembled by other humanoids. In the same week, November funding fell to a fifth of June's peak.",
        "h1": "China's robots now build robots. The money didn't follow.",
        "kicker": "Analysis &middot; December 24, 2026",
        "standfirst": "In Yizhuang, a pilot line turns out one humanoid an hour and other humanoids do the assembly. Three days of numbers around it pointed the other way: fewer deals, cheaper hands, and 4% of the demand actually on a production line.",
        "alt": "A white wheeled humanoid robot tightening parts on a second humanoid standing on an assembly line in a dark factory",
        "caption": "Illustration. The X-Humanoid pilot line in Yizhuang runs a Tianyi 2.0 wheeled robot against Tiangong 3.0 bipeds, seven operations at a time.",
    },
    "de": {
        "lang": "de",
        "title": "Chinas Roboter bauen jetzt Roboter. Das Geld folgt nicht.",
        "desc": "In Peking montieren Roboter st&uuml;ndlich einen Humanoiden. Im selben Zeitraum fiel die Finanzierung im November auf ein F&uuml;nftel des Juni-Hochs.",
        "h1": "Chinas Roboter bauen jetzt Roboter. Das Geld folgt nicht.",
        "kicker": "Analyse &middot; 24. Dezember 2026",
        "standfirst": "In Yizhuang verl&auml;sst st&uuml;ndlich ein Humanoider die Pilotlinie, montiert von anderen Humanoiden. Die Zahlen der drei Tage drumherum zeigen in die andere Richtung: weniger Deals, billigere H&auml;nde, und nur 4% der Nachfrage stehen wirklich auf einer Linie.",
        "alt": "Ein wei&szlig;er humanoider Roboter auf Radbasis montiert Teile an einem zweiten Humanoiden auf einer Fertigungslinie in einer dunklen Fabrik",
        "caption": "Illustration. Die X-Humanoid-Pilotlinie in Yizhuang f&auml;hrt den Radroboter Tianyi 2.0 gegen Tiangong-3.0-Humanoide, sieben Arbeitsschritte pro Takt.",
    },
    "ko": {
        "lang": "ko",
        "title": "중국 로봇이 로봇을 만든다, 돈은 따라오지 않는다",
        "desc": "베이징 시험라인은 한 시간에 휴머노이드 1대를 다른 로봇 손으로 조립한다. 같은 주 11월 투자액은 6월 고점의 5분의 1로 줄었고, 덱스터러스 핸드 수요의 74%는 여전히 실험실이다.",
        "h1": "중국 로봇이 로봇을 만든다, 돈은 따라오지 않는다",
        "kicker": "분석 &middot; 2026년 12월 24일",
        "standfirst": "이좌창 시험라인에서는 다른 휴머노이드가 조립한 휴머노이드가 한 시간에 한 대씩 나온다. 그 주변의 사흘 치 숫자는 반대 방향을 가리켰다. 줄어든 딜, 싸진 손, 그리고 실제 생산라인에 올라간 수요 4%.",
        "alt": "어두운 공장의 조립라인에서 다른 휴머노이드의 부품을 조이는 흰색 바퀴형 휴머노이드 로봇",
        "caption": "삽화. 이좌창의 X-Humanoid 시험라인은 바퀴형 톈이 2.0으로 톈궁 3.0을 조립하며, 한 번에 일곱 개 공정을 처리한다.",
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
          <span class="read">6 min read</span>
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
<p>For two years the line "robots building robots" was a slide. On December 19 it became a video feed from a factory floor in Yizhuang, and by December 23 the wire services had it. A white wheeled robot called Tianyi 2.0 completed seven operations on a Tiangong 3.0 humanoid hanging in an assembly jig: press-fitting the head bearing, inserting chips, fitting aviation connectors, mounting handles, placing fine screws, installing the back battery, attaching the hands.</p>

<p>The reaction in the Chinese trade press was not awe. It was arithmetic &mdash; and the arithmetic came out uneven, which is what makes these three days worth reading. The capacity arrived, and in the same window the two things that decide whether capacity means anything both moved down: the price of the parts, and the amount of money willing to fund the companies that use them.</p>

<h2>One robot an hour, in Yizhuang</h2>

<p>Tang Jian, chief technology officer of the Beijing Humanoid Robot Innovation Centre, put the pilot platform's numbers on stage at the Beijing Humanoid Global Ecosystem Partners Conference. The facility opened on January 29 in the Beijing Economic-Technological Development Area, covers 9,700 square metres, and holds 500 sets of prototyping, production and testing equipment.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>Pilot line, as stated</th><th>Figure</th></tr>
  </thead>
  <tbody>
    <tr><td>Floor area, Yizhuang</td><td>9,700 m&sup2;</td></tr>
    <tr><td>Equipment installed</td><td>500 sets (prototyping, production, test)</td></tr>
    <tr><td>Rated capacity</td><td>5,000 humanoids a year</td></tr>
    <tr><td>Actual takt</td><td>About one finished unit per hour</td></tr>
    <tr><td>Who assembles</td><td>Tianyi 2.0, wheeled, humanoid upper body</td></tr>
    <tr><td>What gets assembled</td><td>Tiangong 3.0, bipedal</td></tr>
    <tr><td>Operations shown autonomously</td><td>7 core precision steps</td></tr>
    <tr><td>Ecosystem programme</td><td>RMB 3bn over five years; 1,000 robots and 100,000 GPU hours to universities in year one</td></tr>
    <tr><td>Robots actually delivered to universities so far</td><td>Just over ten</td></tr>
  </tbody>
</table>
</div>

<p>The technical claim is not speed. It is that the line does not need dedicated tooling. A conventional assembly robot on a fixed line is welded to one process: change the part revision, and you change the fixture and rewrite the program. Tang's pitch is that the Tianyi robots adapt through force control and a self-developed embodied manipulation model that shares experience across tasks and across bodies, so a new assembly job is a prompt and a policy, not a new jig.</p>

<p>The precision claim is what makes it more than a stunt. In upper-limb bearing press-fitting the robot has to locate the part, drive the press and correct its motion from real-time contact and force feedback. The head assembly uses a lightweight plastic bushing where a one-millimetre error means scrap. Seven operations of that kind, in sequence, without a fixture change, is a different proposition from a robot arm welding the same seam 4,000 times a shift.</p>

<p>Tang was also the first to bound it. "Self-evolution does not mean unconstrained autonomy," he said: every skill update and parameter change runs inside a safety envelope that engineers define, review and lock, with process thresholds, quality criteria and emergency-stop rules owned by people. And on scaling, he was blunt &mdash; the assembly chain is long, force and tactile sensing are the weak channels, and cost control, fault tolerance and yield all still need work. "The current results mainly verify that the technical route is feasible."</p>

<p>Two things the demonstration did not settle. Business Insider, reporting the line on December 22, noted that the level of autonomy during the operations shown was not disclosed. And the comparison cuts both ways: Schaeffler ran six humanoids making parts for other humanoids at its Taicang plant in October, with some of them teleoperated, and Figure's BotQ line is built for 12,000 a year. China is not first to the idea. It is first to putting a capacity number and a takt on it in public.</p>

<h2>The demand behind that capacity is still a lab</h2>

<p>Capacity is the easy half. The pilot line is rated for 5,000 units a year; the question is who buys them, and the component data answers it less comfortably than the conference did.</p>

<p>MIR Ruindustrial's 2026 dexterous-hand white paper splits China's 2025 shipments by destination: research and education plus data collection took 74%, and the share that went onto an actual industrial line was 4%. The rest sits in exhibition, service and demonstration work. Volume itself is not in doubt &mdash; GGII counts 19,200 hands sold in China in 2025, up 236.84%, forecasts 70,200 in 2026 and 430,000 by 2030, a 58% compound rate, while IDC puts 2026 global external sales near 25,000 units with Chinese vendors above 85%. The two numbers use different denominators, since GGII includes hands that robot makers build for their own machines.</p>

<p>What the price data says is more useful. A six-degree-of-freedom hand now lists at RMB 6,000 to 8,000 on Chinese e-commerce, with entry models at 3,999; a few years ago the same class of part was quoted at RMB 20,000 to 50,000, and tendon or direct-drive designs still run above RMB 100,000.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>Component, 2026 street price</th><th>RMB</th></tr>
  </thead>
  <tbody>
    <tr><td>Entry six-DOF dexterous hand</td><td>6,000&ndash;8,000 (from 3,999)</td></tr>
    <tr><td>Unitree Dex5-S hand, 22 DOF</td><td>39,900</td></tr>
    <tr><td>Unitree R1 humanoid, from</td><td>29,900</td></tr>
    <tr><td>Tendon or direct-drive research hand</td><td>100,000 and up</td></tr>
    <tr><td>Harmonic reducer, domestic vs imported</td><td>about 1,320 vs 3,000&ndash;4,000</td></tr>
    <tr><td>Planetary roller screw (C3) / linear joint module</td><td>499 / 1,499</td></tr>
    <tr><td>Six-axis force sensor, domestic vs imported</td><td>thousands&ndash;30,000 vs 70,000&ndash;80,000</td></tr>
  </tbody>
</table>
</div>

<p>The single most informative line in that table is the first two: a 22-degree-of-freedom hand at RMB 39,900 on a humanoid that starts at RMB 29,900. Unitree's R1 carries a bill of materials under RMB 40,000, above 90% domestic content in its core parts, and still earns a gross margin near 40%, according to the company's prospectus and Wang Xingxing's public comments. The body has been cost-engineered. The hand has not.</p>

<p>The deflation underneath is real and it is what makes 5,000 units a year conceivable. Leaderdrive's harmonic reducers quote around RMB 1,320 against RMB 3,000 to 4,000 for Harmonic Drive's equivalent. Laifual's average selling price fell from RMB 802 in 2023 to RMB 573 in 2025 while unit cost dropped from RMB 482 to RMB 351 at 95.1% utilisation. Shuanglin lists a C3 planetary roller screw at RMB 499 and a linear joint module at RMB 1,499. Domestic six-axis force sensors hold 92.8% of the home market at a fraction of the imported price.</p>

<p>But a cheap hand sold into a laboratory is a sample, not a production part. At 4% industrial, the pilot line's 5,000 units have no committed buyer base yet &mdash; and the price collapse means the component makers funding that capacity are earning less per unit exactly when they need to fund more of it.</p>

<h2>The money line bent the other way</h2>

<p>The financing data for the same week is unambiguous. IT Juzi counts 322 Chinese embodied-AI deals worth RMB 93.5bn in the first half of 2026, roughly five times the same period a year earlier and more than all of 2025. June was the peak, with 55 deals and RMB 30.89bn. Then the curve turned.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>2026</th><th>Deals</th><th>Amount, RMB bn</th></tr>
  </thead>
  <tbody>
    <tr><td>June</td><td>55</td><td>30.89</td></tr>
    <tr><td>September</td><td>60</td><td>11.03</td></tr>
    <tr><td>October</td><td>33</td><td>10.11</td></tr>
    <tr><td>November</td><td>not disclosed</td><td>6.72</td></tr>
  </tbody>
</table>
</div>

<p>November was a fifth of June. Secondary stakes in leading embodied companies have been quoted at 65% to 80% of the last round's valuation, and the big generalist funds simply stopped: Sequoia China did six embodied deals in February and one in October, Hillhouse seven in April and none in October. Wang Yajun of Ruien put the year in one line at a December roundtable &mdash; "in the first half we were standing in the light; now we are standing there with nothing on."</p>

<p>The founders' forecasts have moved with the money. Wang He of Galbot calls 2027 the shakeout year and expects OEMs that do not invest in models and data to feel it first. Wang Xiaogang, chairman of Daxiao Robotics and co-founder of SenseTime, told a December 23 conference that companies that only build models in a lab, or commercialise slowly, are the ones at risk &mdash; while setting his own target of 5,000 robots in real scenes next year, and conceding that the industry's roughly 100,000 hours of teleoperated real-robot data is "far from enough".</p>

<p>One deal in the window ran against all of it. Five Ages, or Zhongke Fifth Epoch, closed an A3 round and a Pre-Series B on December 21, with UBTech investing in both; the Pre-B was co-led by CICC and UBTech, and the two rounds together carried the Shanghai company past a USD 1bn valuation. It did not sell a body. It sold two things a factory buyer can act on: FAM models that learn a task from three to five demonstrations and transfer across more than 20 robot types, and a JiLing wheeled humanoid certified to EU industrial standards for operation without safety fencing.</p>

<p>That certificate is the point. A wheeled humanoid in a European plant normally needs a cage or a light curtain; removing that requirement is a procurement document, not a benchmark result. It is also consistent with what happened after GPT-6.3 Astra: money is not flowing to "brains" as a category. It is flowing to whoever converts a model into a certificate, a signed line or a component that ships.</p>

<h2>Assembly is moving to the contract manufacturers</h2>

<p>The other thing that happened between December 21 and 24 is quieter and probably more durable. On December 23, Lingyi iTech told investors on its interactive platform that its humanoid assembly lines in Beijing, Chengdu, Zhengzhou, Dongguan and at overseas bases are formally in production, delivering humanoid core components, joint modules and complete units at volume. The company frames itself as a "three-in-one" hardware manufacturer: machined parts, core components and final assembly, one stop.</p>

<p>That is the Foxconn move, made by an Apple-chain stamper that already knows how to hold a tolerance stack across millions of units. Lens Technology is running a variant of the same play &mdash; more than 100 robot customers including Qiyuan, more than 50 strategic stakes along the chain, and a formula its chair Zhou Qunfei gave on December 18: "invest in you, give you orders, then open our factories." Robot revenue at Lens is still under 2%.</p>

<p>Local governments are building the same layer from the other end. On December 23 the Chengdu Humanoid Robot Innovation Centre signed a three-year framework with Sichuan Zigong Transport Machinery for belt-conveyor inspection robots that navigate without a network and predict equipment state from acoustic signatures &mdash; a narrow, unglamorous, high-frequency job in bulk materials handling. Beijing's economy bureau used its December 23 conference to publish the regional scorecard: robot output up 42.1% year on year in the first threequarters, about 1,000 chain companies, more than 40 humanoid OEMs, 14 categories of key components localised, and a November action plan for 2026&ndash;2028 that targets at least five internationally leading and ten domestic-leading humanoid makers by 2028, with 25% of national capacity in the Beijing-Tianjin-Hebei region and component localisation above 60%.</p>

<p>At the consumer end the volume claims are already large. Qiyuan Robotics, chaired by Tian Hua of Shangwei Xincai, said on December 23 that R&amp;D spend this year is close to RMB 600m, that monthly output has reached 10,000 units and tens of thousands have come off the line, with companionship and AI tutoring for children as the two ways into the home.</p>

<p>Three numbers to watch in the first quarter of 2027. The 4%: whether the industrial share of dexterous-hand shipments moves off the floor, which is the only figure that tests the pilot line's 5,000 units. The 1,000: whether the university robots promised for 2027 actually ship, given that just over ten have gone out so far. And the discount: whether secondary stakes in embodied companies keep clearing at 65% to 80% of the last round, or deepen.</p>

<p>The three days did not produce a new capability. They produced a number: one humanoid an hour, built by another humanoid, on a line rated for 5,000 a year and currently serving a market where 4% of the demand stands on a factory floor. Everything else this week &mdash; the funding curve, the CE certificate, four assembly bases switched on &mdash; is a bet on how fast that 4% moves.</p>

<h2>Sources</h2>
<ul>
  <li><a href="https://chinaview.cn/20261223/d7060c0d4a2443839c2e1d9a9f56c890/c.html" target="_blank" rel="noopener">Xinhua, 23 December 2026</a> &mdash; the Yizhuang pilot line, the seven operations, 500 sets of equipment, 5,000-unit capacity and Tang Jian's caveats.</li>
  <li><a href="http://www.news.cn/liangzi/20261223/330c56696f2f4751aa92224d02891f7d/c.html" target="_blank" rel="noopener">Science and Technology Daily via Xinhua, 23 December 2026</a> &mdash; "self-evolution is not unconstrained autonomy"; the human control of process thresholds and stop rules.</li>
  <li><a href="https://www.up.mk.ua/ru/articles/195639" target="_blank" rel="noopener">Business Insider reporting, summarised 22 December 2026</a> &mdash; TianYi 3.0 at 11 kg per arm, the RMB 3bn ecosystem programme, 1,000 university robots, and the undisclosed autonomy level.</li>
  <li><a href="http://k.sina.com.cn/article_5953466437_162dab0450670bkajy.html" target="_blank" rel="noopener">China News Service via Sina, 23 December 2026</a> &mdash; Figure's "The Loop": 400 humanoids, one upload every five minutes, policy pushed back over the air.</li>
  <li><a href="https://cj.sina.com.cn/articles/view/7857201856/1d45362c001908xri2" target="_blank" rel="noopener">Sina robot hourly brief, 23 December 2026</a> &mdash; Lingyi iTech's four domestic assembly bases plus overseas, and Wang Xiaogang's 5,000-robot target and data estimate.</li>
  <li><a href="https://finance.sina.com.cn/wm/2026-12-22/doc-inkeyxxw1892595.shtml" target="_blank" rel="noopener">Economic Observer via Sina Finance, 22 December 2026</a> &mdash; IT Juzi monthly funding series, secondary-stake discounts, Wang Yajun, Wang He on the 2027 shakeout.</li>
  <li><a href="https://theroboticsmedia.com/article/five-ages-ubtech-wheeled-humanoid-funding" target="_blank" rel="noopener">The Robotics Media, 23 December 2026</a> &mdash; Five Ages' A3 and Pre-Series B on 21 December, UBTech in both, the USD 1bn mark and the EU CE certification.</li>
  <li><a href="https://m.36kr.com/p/4124445382137735" target="_blank" rel="noopener">36Kr, 23 December 2026</a> &mdash; Dex5-S at RMB 39,900 against the R1 at RMB 29,900; the entry-price tier for six-DOF hands.</li>
  <li><a href="https://robot.m.ofweek.com/2026-11/ART-8321201-8420-30712959.html" target="_blank" rel="noopener">OFweek, 23 November 2026</a> &mdash; GGII volumes and the MIR white paper split: 74% research and data collection, 4% industrial lines.</li>
  <li><a href="http://ifengweekly.com/detil.php?id=28382" target="_blank" rel="noopener">Phoenix Weekly, October 2026</a> &mdash; Unitree R1 bill of materials and margin; Leaderdrive, Laifual, Shuanglin and six-axis sensor pricing.</li>
  <li><a href="http://www.xinhuanet.com/local/20261224/a6402cc9608e449eb256c86e565b333c/c.html" target="_blank" rel="noopener">Xinhua, 24 December 2026</a> &mdash; Beijing's 42.1% output growth, 1,000 chain companies, the 2026&ndash;2028 action plan targets.</li>
  <li><a href="http://k.sina.com.cn/article_6105713761_16bedcc6102002hecw.html" target="_blank" rel="noopener">Red Star News via Sina, 23 December 2026</a> &mdash; Chengdu Humanoid and Zigong Transport Machinery's three-year conveyor-inspection agreement.</li>
  <li><a href="http://finance.sina.com.cn/tech/roll/2026-12-23/doc-inkfciem6718267.shtml" target="_blank" rel="noopener">Jiemian via Sina, 23 December 2026</a> &mdash; Qiyuan's RMB 600m R&amp;D and 10,000-unit monthly output.</li>
  <li><a href="https://cj.sina.com.cn/articles/view/7857201856/1d45362c001908xtna" target="_blank" rel="noopener">Sina robot hourly brief, 24 December 2026</a> &mdash; Lens Technology's 100+ robot customers, 50+ stakes and sub-2% revenue share.</li>
</ul>

<h2>Related analysis</h2>
<ul>
  <li><a href="dexterous-hand-bom.html">The hand is now a bill of materials</a></li>
  <li><a href="openai-robot-brain-china-startups.html">OpenAI's robot brain arrives, and China's startups do the math</a></li>
  <li><a href="china-humanoid-supply-chain.html">The humanoid supply chain, layer by layer</a></li>
  <li><a href="china-robotics-week-dec-11-15.html">A car brand, a bionic face and a sub-second brain: China's robot week</a></li>
</ul>
"""

DE_BODY = """
<p>Zwei Jahre lang war "Roboter bauen Roboter" eine Folie. Am 19. Dezember wurde daraus ein Videobild aus einer Fabrikhalle in Yizhuang, und bis zum 23. Dezember hatten es die Nachrichtenagenturen. Ein wei&szlig;er Radroboter namens Tianyi 2.0 erledigte sieben Arbeitsschritte an einem Tiangong-3.0-Humanoiden, der in einer Montagevorrichtung hing: Kopf-Lager einpressen, Chips einsetzen, Luftfahrtstecker f&uuml;gen, Griffe montieren, Feinschrauben setzen, R&uuml;ckenakku einbauen, H&auml;nde ansetzen.</p>

<p>Die Reaktion in der chinesischen Fachpresse war keine Ehrfurcht. Es war Arithmetik &mdash; und die Arithmetik ging ungleich auf, weshalb diese drei Tage lesenswert sind. Die Kapazit&auml;t ist da, und im selben Fenster bewegten sich die beiden Gr&ouml;&szlig;en nach unten, die entscheiden, ob Kapazit&auml;t etwas bedeutet: der Preis der Teile und das Geld, das bereit ist, die Firmen zu finanzieren, die sie verbauen.</p>

<h2>Ein Roboter pro Stunde, in Yizhuang</h2>

<p>Tang Jian, CTO des Beijing Humanoid Robot Innovation Centre, legte die Zahlen der Pilotplattform auf der Beijing Humanoid Global Ecosystem Partners Conference vor. Die Anlage ging am 29. Januar im Wirtschaftsentwicklungsgebiet Beijing auf 9.700 Quadratmetern in Betrieb und umfasst 500 S&auml;tze Prototypen-, Produktions- und Pr&uuml;fausr&uuml;stung.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>Pilotlinie, wie angegeben</th><th>Wert</th></tr>
  </thead>
  <tbody>
    <tr><td>Fl&auml;che, Yizhuang</td><td>9.700 m&sup2;</td></tr>
    <tr><td>Installierte Ausr&uuml;stung</td><td>500 S&auml;tze (Prototyp, Produktion, Test)</td></tr>
    <tr><td>Ausgelegte Kapazit&auml;t</td><td>5.000 Humanoide pro Jahr</td></tr>
    <tr><td>Tats&auml;chlicher Takt</td><td>etwa ein fertiges Ger&auml;t pro Stunde</td></tr>
    <tr><td>Wer montiert</td><td>Tianyi 2.0, Radbasis, humanoider Oberk&ouml;rper</td></tr>
    <tr><td>Was montiert wird</td><td>Tiangong 3.0, zweibeinig</td></tr>
    <tr><td>Autonom gezeigte Schritte</td><td>7 pr&auml;zise Kernoperationen</td></tr>
    <tr><td>&Ouml;kosystemprogramm</td><td>3 Mrd. Yuan &uuml;ber f&uuml;nf Jahre; 1.000 Roboter und 100.000 GPU-Stunden an Universit&auml;ten im ersten Jahr</td></tr>
    <tr><td>Bislang an Universit&auml;ten geliefert</td><td>knapp &uuml;ber zehn</td></tr>
  </tbody>
</table>
</div>

<p>Der technische Anspruch ist nicht Tempo. Er lautet, dass die Linie keine eigenen Vorrichtungen braucht. Ein konventioneller Montageroboter an einer Festlinie h&auml;ngt an einem Prozess: &auml;ndert sich die Teileversion, &auml;ndern sich Werkzeug und Programm. Tangs Argument ist, dass die Tianyi-Roboter &uuml;ber Kraftregelung und ein selbst entwickeltes Manipulationsmodell adaptieren, das Erfahrung aufgaben- und k&ouml;rper&uuml;bergreifend teilt &mdash; eine neue Montageaufgabe ist dann ein Prompt und eine Policy, keine neue Vorrichtung.</p>

<p>Der Pr&auml;zisionsanspruch macht daraus mehr als eine Vorf&uuml;hrung. Beim Einpressen des Oberarm-Lagers muss der Roboter das Teil lokalisieren, die Presse fahren und die Bewegung aus realer Kontakt- und Kraftr&uuml;ckmeldung korrigieren. In der Kopfgruppe sitzt eine leichte Kunststoffbuchse, bei der ein Millimeter Abweichung Ausschuss bedeutet. Sieben solcher Schritte hintereinander, ohne Vorrichtungswechsel &mdash; das ist eine andere Aussage als ein Arm, der acht Stunden lang dieselbe Naht schwei&szlig;t.</p>

<p>Tang hat die Grenzen selbst zuerst benannt. "Selbstevolution bedeutet nicht unbegrenzte Autonomie", sagte er: jede Aktualisierung von F&auml;higkeiten und Parametern l&auml;uft in einem Sicherheitsrahmen, den Ingenieure definieren, pr&uuml;fen und sperren &mdash; Prozessschwellen, Qualit&auml;tskriterien und Not-Aus-Regeln bleiben in Menschenhand. Und zur Skalierung war er deutlich: die Montagekette ist lang, Kraft- und Taktilsensorik sind die schwachen Kan&auml;le, und Kostenkontrolle, Fehlertoleranz sowie Ausbeute brauchen weiter Arbeit. "Die aktuellen Ergebnisse belegen vor allem, dass der technische Weg machbar ist."</p>

<p>Zwei Dinge hat die Demonstration nicht gekl&auml;rt. Business Insider wies am 22. Dezember darauf hin, dass der Autonomiegrad der gezeigten Operationen nicht offengelegt wurde. Und der Vergleich geht in beide Richtungen: Schaeffler lie&szlig; im Oktober im Werk Taicang sechs Humanoide Teile f&uuml;r andere Humanoide fertigen, teils ferngesteuert, und Figures BotQ-Linie ist auf 12.000 Einheiten pro Jahr ausgelegt. China ist nicht Erster bei der Idee. Es ist Erster mit einer &ouml;ffentlichen Kapazit&auml;tszahl und einem Takt.</p>

<h2>Die Nachfrage hinter dieser Kapazit&auml;t ist noch ein Labor</h2>

<p>Kapazit&auml;t ist die leichte H&auml;lfte. Die Pilotlinie ist auf 5.000 Einheiten pro Jahr ausgelegt; die Frage ist, wer sie kauft, und die Komponentendaten beantworten das weniger bequem als die Konferenz.</p>

<p>Das Whitepaper von MIR Ruindustrial zu Greifh&auml;nden 2026 teilt Chinas Lieferungen 2025 nach Zielen: Forschung und Lehre plus Datenerfassung machten 74% aus, auf eine echte Industrieline kamen 4%. Der Rest verteilt sich auf Messe, Service und Demonstration. Die Menge selbst ist unstrittig &mdash; GGII z&auml;hlt 2025 in China 19.200 verkaufte H&auml;nde, plus 236,84%, prognostiziert 70.200 f&uuml;r 2026 und 430.000 bis 2030, 58% j&auml;hrlich, w&auml;hrend IDC f&uuml;r 2026 weltweit rund 25.000 extern verkaufte Einheiten sieht, mit &uuml;ber 85% chinesischem Anteil. Die beiden Zahlen haben verschiedene Nenner, weil GGII auch H&auml;nde z&auml;hlt, die Robotikfirmen f&uuml;r die eigenen Maschinen bauen.</p>

<p>Aussagekr&auml;ftiger sind die Preise. Eine Hand mit sechs Freiheitsgraden listet im chinesischen Onlinehandel heute bei 6.000 bis 8.000 Yuan, Einstiegsmodelle bei 3.999; vor wenigen Jahren lag dieselbe Klasse bei 20.000 bis 50.000 Yuan, und Sehnen- oder Direktantriebsausf&uuml;hrungen kosten weiter &uuml;ber 100.000 Yuan.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>Komponente, Stra&szlig;enpreis 2026</th><th>Yuan</th></tr>
  </thead>
  <tbody>
    <tr><td>Einstiegs-Greifhand, sechs DOF</td><td>6.000&ndash;8.000 (ab 3.999)</td></tr>
    <tr><td>Unitree Dex5-S, 22 DOF</td><td>39.900</td></tr>
    <tr><td>Unitree R1 Humanoid, ab</td><td>29.900</td></tr>
    <tr><td>Sehnen- oder Direktantrieb, Forschungsklasse</td><td>ab 100.000</td></tr>
    <tr><td>Harmonic-Reduzierer, heimisch vs. importiert</td><td>etwa 1.320 vs. 3.000&ndash;4.000</td></tr>
    <tr><td>Planetenrollgewindetrieb (C3) / Lineargelenkmodul</td><td>499 / 1.499</td></tr>
    <tr><td>Sechs-Achsen-Kraftsensor, heimisch vs. importiert</td><td>mehrere Tausend&ndash;30.000 vs. 70.000&ndash;80.000</td></tr>
  </tbody>
</table>
</div>

<p>Die aussagekr&auml;ftigste Zeile sind die ersten beiden: eine Hand mit 22 Freiheitsgraden f&uuml;r 39.900 Yuan an einem Humanoiden, der bei 29.900 Yuan beginnt. Unitrees R1 hat eine Materialliste unter 40.000 Yuan, &uuml;ber 90% lokale Fertigungstiefe in den Kernteilen und erwirtschaftet laut Prospekt und &ouml;ffentlichen Aussagen von Wang Xingxing weiter rund 40% Bruttomarge. Der K&ouml;rper ist durchkalkuliert. Die Hand nicht.</p>

<p>Die Deflation darunter ist real, und sie macht 5.000 Einheiten pro Jahr &uuml;berhaupt denkbar. Leaderdrive bietet Harmonic-Reduzierer zu rund 1.320 Yuan gegen 3.000 bis 4.000 Yuan f&uuml;r das &Auml;quivalent von Harmonic Drive. Laifuals Durchschnittspreis fiel von 802 Yuan (2023) auf 573 Yuan (2025), die St&uuml;ckkosten von 482 auf 351 Yuan bei 95,1% Auslastung. Shuanglin listet einen C3-Planetenrollgewindetrieb zu 499 Yuan und ein Lineargelenkmodul zu 1.499 Yuan. Heimische Sechs-Achsen-Kraftsensoren halten 92,8% des Inlandsmarkts zu einem Bruchteil des Importpreises.</p>

<p>Aber eine billige Hand, die in ein Labor geht, ist ein Muster, kein Serienteil. Bei 4% Industrieanteil haben die 5.000 Einheiten der Pilotlinie noch keine gesicherte K&auml;uferschaft &mdash; und der Preisverfall bedeutet, dass die Komponentenhersteller, die diese Kapazit&auml;t finanzieren, pro St&uuml;ck weniger verdienen, genau als sie mehr davon finanzieren m&uuml;ssten.</p>

<h2>Die Geldkurve bog in die andere Richtung</h2>

<p>Die Finanzierungsdaten derselben Woche sind eindeutig. IT Juzi z&auml;hlt im ersten Halbjahr 2026 in China 322 Deals im Bereich Embodied AI &uuml;ber 93,5 Mrd. Yuan, etwa f&uuml;nfmal so viel wie im Vorjahreszeitraum und mehr als im gesamten Jahr 2025. Juni war der H&ouml;hepunkt mit 55 Deals und 30,89 Mrd. Yuan. Danach drehte die Kurve.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>2026</th><th>Deals</th><th>Volumen, Mrd. Yuan</th></tr>
  </thead>
  <tbody>
    <tr><td>Juni</td><td>55</td><td>30,89</td></tr>
    <tr><td>September</td><td>60</td><td>11,03</td></tr>
    <tr><td>Oktober</td><td>33</td><td>10,11</td></tr>
    <tr><td>November</td><td>nicht ausgewiesen</td><td>6,72</td></tr>
  </tbody>
</table>
</div>

<p>November lag bei einem F&uuml;nftel des Juni. Sekund&auml;ranteile an f&uuml;hrenden Embodied-Firmen werden zu 65% bis 80% der letzten Bewertung gehandelt, und die gro&szlig;en Generalisten h&ouml;rten einfach auf: Sequoia China machte im Februar sechs Embodied-Deals und im Oktober einen, Hillhouse im April sieben und im Oktober keinen. Wang Yajun von Ruien fasste das Jahr auf einem Podium im Dezember zusammen: "Im ersten Halbjahr standen wir im Licht, jetzt stehen wir mit nichts an."</p>

<p>Die Prognosen der Gr&uuml;nder sind dem Geld gefolgt. Wang He von Galbot nennt 2027 das Jahr der Bereinigung und erwartet, dass OEMs ohne Investitionen in Modelle und Daten es zuerst sp&uuml;ren. Wang Xiaogang, Chairman von Daxiao Robotics und Mitgr&uuml;nder von SenseTime, sagte am 23. Dezember, gef&auml;hrdet seien Firmen, die Modelle nur im Labor bauen oder langsam kommerzialisieren &mdash; bei einem eigenen Ziel von 5.000 Robotern in echten Szenen im n&auml;chsten Jahr, und mit dem Zugest&auml;ndnis, dass die rund 100.000 Stunden teleoperierter Echtdaten der Branche "bei weitem nicht reichen".</p>

<p>Ein Deal im Fenster lief gegen all das. Five Ages, chinesisch Zhongke Fifth Epoch, schloss am 21. Dezember eine A3-Runde und eine Pre-Series-B; UBTech investierte in beide, die Pre-B wurde von CICC und UBTech gemeinsam gef&uuml;hrt, und zusammen trugen die Runden das Shanghaier Unternehmen &uuml;ber eine Milliarde Dollar Bewertung. Verkauft wurde kein K&ouml;rper, sondern zwei Dinge, mit denen ein Werkseink&auml;ufer arbeiten kann: FAM-Modelle, die eine Aufgabe aus drei bis f&uuml;nf Vorf&uuml;hrungen lernen und auf &uuml;ber 20 Robotertypen &uuml;bertragen, und ein Radhumanoid JiLing mit EU-Industrie-CE f&uuml;r den Betrieb ohne Schutzz&auml;une.</p>

<p>Das Zertifikat ist der Punkt. Ein Radhumanoid in einem europ&auml;ischen Werk braucht normalerweise K&auml;fig oder Lichtvorhang; f&auml;llt diese Anforderung weg, ist das ein Beschaffungsdokument, kein Benchmark-Ergebnis. Es passt auch zu dem, was nach GPT-6.3 Astra passierte: Geld flie&szlig;t nicht in "Gehirne" als Kategorie. Es flie&szlig;t zu denen, die ein Modell in ein Zertifikat, eine unterschriebene Linie oder ein lieferbares Bauteil verwandeln.</p>

<h2>Die Montage wandert zu den Auftragsfertigern</h2>

<p>Das andere, was zwischen dem 21. und 24. Dezember passierte, ist leiser und wahrscheinlich haltbarer. Am 23. Dezember teilte Lingyi iTech auf seiner Investorenplattform mit, die Humanoid-Montagelinien in Peking, Chengdu, Zhengzhou, Dongguan und an &Uuml;berseestandorten seien offiziell in Produktion und lieferten Kernteile, Gelenkmodule und komplette Einheiten in Serie. Das Unternehmen positioniert sich als "Drei-in-einem"-Hardwarefertiger: spanende Teile, Kernkomponenten und Endmontage aus einer Hand.</p>

<p>Das ist der Foxconn-Schritt, gemacht von einem Zulieferer aus der Apple-Kette, der Toleranzketten &uuml;ber Millionen Einheiten beherrscht. Lens Technology f&auml;hrt eine Variante desselben Spiels &mdash; &uuml;ber 100 Roboterkunden inklusive Qiyuan, mehr als 50 strategische Beteiligungen entlang der Kette und eine Formel, die Chair Zhou Qunfei am 18. Dezember formulierte: "Wir investieren in dich, geben dir Auftr&auml;ge und &ouml;ffnen unsere Werke." Der Roboterumsatz von Lens liegt weiter unter 2%.</p>

<p>Die Kommunen bauen dieselbe Schicht von der anderen Seite. Am 23. Dezember unterzeichnete das Chengdu Humanoid Robot Innovation Centre einen Dreijahresrahmen mit Sichuan Zigong Transport Machinery f&uuml;r Inspektionsroboter an Gurtf&ouml;rderern, die ohne Netz navigieren und den Anlagenzustand aus Schallsignaturen vorhersagen &mdash; eine enge, unspektakul&auml;re, hochfrequente Aufgabe in der Sch&uuml;ttgutlogistik. Pekings Wirtschaftsamt nutzte seine Konferenz am 23. Dezember f&uuml;r die regionale Bilanz: Roboterproduktion in den ersten drei Quartalen plus 42,1% zum Vorjahr, rund 1.000 Unternehmen der Kette, &uuml;ber 40 Humanoid-OEMs, 14 Kategorien von Schl&uuml;sselkomponenten lokalisiert, dazu ein im November ver&ouml;ffentlichter Aktionsplan 2026&ndash;2028 mit dem Ziel, bis 2028 mindestens f&uuml;nf international f&uuml;hrende und zehn national f&uuml;hrende Humanoid-Hersteller zu haben, 25% der nationalen Kapazit&auml;t in der Region Peking-Tianjin-Hebei und eine Lokalisierungsquote der Komponenten &uuml;ber 60%.</p>

<p>Am Consumermarkt sind die Mengenangaben schon gro&szlig;. Qiyuan Robotics, gef&uuml;hrt von Tian Hua von Shangwei Xincai, erkl&auml;rte am 23. Dezember, die F&amp;E-Ausgaben l&auml;gen dieses Jahr bei knapp 600 Mio. Yuan, die Monatsproduktion habe 10.000 Einheiten erreicht, Zehntausende seien vom Band gelaufen; Begleitung und KI-Nachhilfe f&uuml;r Kinder seien die zwei Wege ins Wohnzimmer.</p>

<p>Drei Zahlen, die im ersten Quartal 2027 z&auml;hlen. Die 4%: ob der Industrieanteil der Greifhand-Lieferungen den Boden verl&auml;sst &mdash; die einzige Zahl, die die 5.000 Einheiten der Pilotlinie pr&uuml;ft. Die 1.000: ob die f&uuml;r 2027 versprochenen Universit&auml;tsroboter wirklich ausgeliefert werden, nach gut zehn bis heute. Und der Abschlag: ob Sekund&auml;ranteile weiter zu 65% bis 80% der letzten Runde ger&auml;umt werden oder tiefer fallen.</p>

<p>Die drei Tage haben keine neue F&auml;higkeit gebracht. Sie haben eine Zahl gebracht: ein Humanoider pro Stunde, gebaut von einem anderen Humanoiden, auf einer Linie, die auf 5.000 pro Jahr ausgelegt ist und derzeit einen Markt bedient, in dem 4% der Nachfrage auf einem Werksboden stehen. Alles andere dieser Woche &mdash; die Finanzierungskurve, das CE-Zertifikat, vier eingeschaltete Montagebasen &mdash; ist eine Wette darauf, wie schnell sich diese 4% bewegen.</p>

<h2>Quellen</h2>
<ul>
  <li><a href="https://chinaview.cn/20261223/d7060c0d4a2443839c2e1d9a9f56c890/c.html" target="_blank" rel="noopener">Xinhua, 23. Dezember 2026</a> &mdash; die Pilotlinie in Yizhuang, die sieben Schritte, 500 Ausr&uuml;stungss&auml;tze, 5.000 Einheiten Kapazit&auml;t, Tang Jians Einschr&auml;nkungen.</li>
  <li><a href="http://www.news.cn/liangzi/20261223/330c56696f2f4751aa92224d02891f7d/c.html" target="_blank" rel="noopener">Science and Technology Daily via Xinhua, 23. Dezember 2026</a> &mdash; "Selbstevolution ist keine unbegrenzte Autonomie"; menschliche Kontrolle &uuml;ber Schwellen und Stoppregeln.</li>
  <li><a href="https://www.up.mk.ua/ru/articles/195639" target="_blank" rel="noopener">Business Insider, zusammengefasst am 22. Dezember 2026</a> &mdash; TianYi 3.0 mit 11 kg pro Arm, das 3-Mrd.-Yuan-&Ouml;kosystemprogramm, 1.000 Universit&auml;tsroboter, nicht offengelegter Autonomiegrad.</li>
  <li><a href="http://k.sina.com.cn/article_5953466437_162dab0450670bkajy.html" target="_blank" rel="noopener">China News Service via Sina, 23. Dezember 2026</a> &mdash; Figures "The Loop": 400 Humanoide, alle f&uuml;nf Minuten ein Upload, Policy per Funk zur&uuml;ckgespielt.</li>
  <li><a href="https://cj.sina.com.cn/articles/view/7857201856/1d45362c001908xri2" target="_blank" rel="noopener">Sina-Roboterbrief, 23. Dezember 2026</a> &mdash; Lingyi iTechs vier Montagebasen plus &Uuml;bersee; Wang Xiaogang zu 5.000 Robotern und Datenmenge.</li>
  <li><a href="https://finance.sina.com.cn/wm/2026-12-22/doc-inkeyxxw1892595.shtml" target="_blank" rel="noopener">Economic Observer via Sina Finance, 22. Dezember 2026</a> &mdash; IT-Juzi-Monatsreihe, Abschl&auml;ge bei Sekund&auml;ranteilen, Wang Yajun, Wang He zur Bereinigung 2027.</li>
  <li><a href="https://theroboticsmedia.com/article/five-ages-ubtech-wheeled-humanoid-funding" target="_blank" rel="noopener">The Robotics Media, 23. Dezember 2026</a> &mdash; Five Ages' A3 und Pre-B am 21. Dezember, UBTech in beiden, Milliardenmarke und EU-CE.</li>
  <li><a href="https://m.36kr.com/p/4124445382137735" target="_blank" rel="noopener">36Kr, 23. Dezember 2026</a> &mdash; Dex5-S zu 39.900 gegen R1 zu 29.900 Yuan; Einstiegspreise bei Sechs-DOF-H&auml;nden.</li>
  <li><a href="https://robot.m.ofweek.com/2026-11/ART-8321201-8420-30712959.html" target="_blank" rel="noopener">OFweek, 23. November 2026</a> &mdash; GGII-Mengen und die MIR-Aufteilung: 74% Forschung und Datenerfassung, 4% Industrieline.</li>
  <li><a href="http://ifengweekly.com/detil.php?id=28382" target="_blank" rel="noopener">Phoenix Weekly, Oktober 2026</a> &mdash; Unitree R1 Materialkosten und Marge; Preise von Leaderdrive, Laifual, Shuanglin, Kraftsensoren.</li>
  <li><a href="http://www.xinhuanet.com/local/20261224/a6402cc9608e449eb256c86e565b333c/c.html" target="_blank" rel="noopener">Xinhua, 24. Dezember 2026</a> &mdash; Pekings 42,1% Produktionswachstum, 1.000 Unternehmen, Ziele des Aktionsplans 2026&ndash;2028.</li>
  <li><a href="http://k.sina.com.cn/article_6105713761_16bedcc6102002hecw.html" target="_blank" rel="noopener">Red Star News via Sina, 23. Dezember 2026</a> &mdash; Chengdu Humanoid und Zigong Transport Machinery: Dreijahresvertrag zur F&ouml;rderbandinspektion.</li>
  <li><a href="http://finance.sina.com.cn/tech/roll/2026-12-23/doc-inkfciem6718267.shtml" target="_blank" rel="noopener">Jiemian via Sina, 23. Dezember 2026</a> &mdash; Qiyuans 600 Mio. Yuan F&amp;E und 10.000 Einheiten pro Monat.</li>
  <li><a href="https://cj.sina.com.cn/articles/view/7857201856/1d45362c001908xtna" target="_blank" rel="noopener">Sina-Roboterbrief, 24. Dezember 2026</a> &mdash; Lens Technology: &uuml;ber 100 Roboterkunden, 50+ Beteiligungen, unter 2% Umsatzanteil.</li>
</ul>

<h2>Verwandte Analysen</h2>
<ul>
  <li><a href="dexterous-hand-bom.html">Die Hand ist heute eine St&uuml;ckliste</a></li>
  <li><a href="openai-robot-brain-china-startups.html">OpenAIs Robotergehirn ist da, Chinas Startups rechnen nach</a></li>
  <li><a href="china-humanoid-supply-chain.html">Die humanoide Lieferkette, Schicht f&uuml;r Schicht</a></li>
  <li><a href="china-robotics-week-dec-11-15.html">Automarke, bionisches Gesicht, Sub-Sekunden-Gehirn: Chinas Roboterwoche</a></li>
</ul>
"""

KO_BODY = """
<p>"로봇이 로봇을 만든다"는 2년 동안 슬라이드 한 장이었다. 12월 19일 베이징 이좌창의 공장 영상으로 바뀌었고, 23일에는 통신사 기사가 됐다. 바퀴형 로봇 톈이 2.0이 조립 지그에 매달린 톈궁 3.0의 머리 베어링 압입, 칩 삽입, 항공 커넥터 결합, 손잡이 장착, 미세 나사 체결, 등 배터리 장착, 손 조립까지 일곱 공정을 해냈다.</p>

<p>중국 업계의 반응은 감탄이 아니라 산수였다. 그리고 그 산수는 고르지 않게 나왔다. 설비는 도착했는데, 그 설비가 의미를 가지려면 필요한 두 가지, 즉 부품 가격과 그 부품을 쓰는 회사에 들어갈 돈이 같은 기간에 함께 내려갔다.</p>

<h2>한 시간에 한 대, 이좌창</h2>

<p>베이징휴머노이드로봇혁신센터 CTO 탕젠은 12월 19일 생태계 파트너 콘퍼런스에서 시험 플랫폼 수치를 공개했다. 1월 29일 베이징경제기술개발구에 문을 연 이 시설은 9,700㎡, 시제품·생산·시험 장비 500세트를 갖췄다.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>시험라인 (발표 기준)</th><th>수치</th></tr>
  </thead>
  <tbody>
    <tr><td>면적</td><td>9,700㎡</td></tr>
    <tr><td>설치 장비</td><td>500세트</td></tr>
    <tr><td>설계 능력</td><td>연 5,000대</td></tr>
    <tr><td>실제 택트</td><td>약 1시간에 1대 완성</td></tr>
    <tr><td>조립 주체</td><td>바퀴형 톈이 2.0</td></tr>
    <tr><td>조립 대상</td><td>이족보행 톈궁 3.0</td></tr>
    <tr><td>자율 수행 공정</td><td>핵심 정밀 7단계</td></tr>
    <tr><td>생태계 프로그램</td><td>5년 30억 위안, 1년차에 대학에 1,000대와 GPU 10만 시간</td></tr>
    <tr><td>지금까지 대학에 실제 인도</td><td>10대 남짓</td></tr>
  </tbody>
</table>
</div>

<p>기술적 주장은 속도가 아니다. 전용 지그가 필요 없다는 것이다. 기존 고정 라인의 조립 로봇은 한 공정에 묶여 있어 부품 리비전이 바뀌면 치공구와 프로그램을 다시 짜야 한다. 탕젠의 주장은 톈이가 힘제어와 자체 조작 파운데이션 모델로 적응한다는 것이고, 이 모델은 과제와 몸체를 넘어 경험을 공유한다. 새 조립 작업이 새 지그가 아니라 프롬프트와 정책이 된다는 뜻이다.</p>

<p>정밀도 주장이 이것을 시연 이상으로 만든다. 상완 베어링 압입에서는 부품을 찾고 프레스를 구동하며 실시간 접촉·힘 피드백으로 동작을 보정해야 한다. 머리 조립에는 1mm 오차면 폐기되는 경량 플라스틱 부시가 들어간다. 그런 공정 일곱 개를 지그 교체 없이 연속으로 해낸다는 것은 같은 용접선을 8시간 반복하는 로봇팔과 다른 얘기다.</p>

<p>탕젠은 한계를 먼저 말했다. "자기 진화는 무제한 자율이 아니다." 모든 기술 갱신과 파라미터 변경은 엔지니어가 정의하고 검토하고 잠그는 안전 프레임 안에서 돌아가며, 공정 임계값과 품질 기준, 비상 정지 규칙은 사람이 쥔다. 확장에 대해서도 분명했다. 조립 체인은 길고, 힘·촉각 센싱이 약한 고리이며, 원가 관리와 오차 허용, 수율은 여전히 과제다. "지금 결과는 기술 경로가 실행 가능하다는 것을 검증한 수준이다."</p>

<p>시연이 해결하지 않은 것도 있다. 비즈니스인사이더는 12월 22일 보도에서 공개된 공정의 자율성 수준이 밝혀지지 않았다고 지적했다. 비교도 양방향이다. 섀플러는 10월 타이창 공장에서 휴머노이드 6대가 다른 휴머노이드 부품을 만들게 했고 일부는 원격 조작이었다. 피규어의 BotQ 라인은 연 1만2,000대 규모다. 중국이 이 아이디어의 첫 사례는 아니다. 다만 능력치와 택트를 공개적으로 내건 첫 사례다.</p>

<h2>그 능력 뒤의 수요는 아직 실험실</h2>

<p>능력은 쉬운 절반이다. 시험라인은 연 5,000대다. 문제는 누가 사는가이고, 부품 데이터는 콘퍼런스보다 불편한 답을 준다.</p>

<p>MIR루이공업의 2026년 덱스터러스 핸드 백서는 2025년 중국 출하를 용도별로 나눈다. 연구·교육과 데이터 수집이 74%, 실제 산업 라인에 올라간 비중은 4%다. 나머지는 전시와 서비스, 시연이다. 물량 자체는 의심할 여지가 없다. GGII는 2025년 중국 판매 1만9,200대로 전년 대비 236.84% 증가, 2026년 7만200대, 2030년 43만대, 연평균 58%를 전망한다. IDC는 2026년 세계 외판 약 2만5,000대, 중국 업체 비중 85% 이상으로 본다. 두 수치는 분모가 다르다. GGII는 로봇 회사가 자사 기기에 쓰는 물량까지 포함한다.</p>

<p>더 유용한 것은 가격이다. 6자유도 손은 중국 이커머스에서 6,000~8,000위안, 입문형은 3,999위안이다. 몇 년 전 같은 등급이 2만~5만 위안이었고, 건·직구동 방식은 여전히 10만 위안을 넘는다.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>부품, 2026년 시장가</th><th>위안</th></tr>
  </thead>
  <tbody>
    <tr><td>입문형 6자유도 덱스터러스 핸드</td><td>6,000~8,000 (최저 3,999)</td></tr>
    <tr><td>유니트리 Dex5-S, 22자유도</td><td>39,900</td></tr>
    <tr><td>유니트리 R1 휴머노이드 시작가</td><td>29,900</td></tr>
    <tr><td>건·직구동 연구용 핸드</td><td>10만 이상</td></tr>
    <tr><td>하모닉 감속기, 국산 대 수입</td><td>약 1,320 대 3,000~4,000</td></tr>
    <tr><td>유성롤러나사(C3) / 리니어 관절 모듈</td><td>499 / 1,499</td></tr>
    <tr><td>6축 힘센서, 국산 대 수입</td><td>수천~3만 대 7만~8만</td></tr>
  </tbody>
</table>
</div>

<p>가장 많은 것을 말하는 줄은 첫 두 개다. 22자유도 손이 3만9,900위안, 그 손이 올라가는 휴머노이드 시작가가 2만9,900위안이다. 유니트리 R1은 자재비 4만 위안 이하, 핵심 부품 국산화율 90% 이상, 매출총이익률 약 40%다. 몸체는 원가 설계가 끝났다. 손은 아니다.</p>

<p>그 아래의 디플레이션은 실재하고, 연 5,000대를 상상 가능하게 만든다. 리더드라이브 하모닉 감속기는 약 1,320위안, 하모닉드라이브 동급은 3,000~4,000위안이다. 라이푸얼 평균 판가는 2023년 802위안에서 2025년 573위안으로, 원가는 482위안에서 351위안으로 내렸고 가동률은 95.1%다. 솽린은 C3 유성롤러나사를 499위안, 리니어 관절 모듈을 1,499위안에 내걸었다. 국산 6축 힘센서는 수입가의 일부 가격으로 국내 시장 92.8%를 차지한다.</p>

<p>그러나 실험실로 팔린 싼 손은 양산 부품이 아니라 샘플이다. 산업 비중 4%에서 시험라인의 5,000대에는 아직 확정된 고객 기반이 없다. 가격 붕괴는 그 능력을 재무로 대는 부품 회사들이, 더 많이 대야 할 시점에 대당 덜 버는 구조라는 뜻이기도 하다.</p>

<h2>돈의 곡선은 반대로 휘었다</h2>

<p>같은 주의 자금 데이터는 명확하다. IT주쯔 기준 2026년 상반기 중국 체화 지능 투자 322건, 935억 위안으로 전년 동기의 약 5배, 2025년 전체보다 많다. 6월이 정점으로 55건 308.9억 위안. 이후 곡선이 꺾였다.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>2026년</th><th>건수</th><th>금액 (억 위안)</th></tr>
  </thead>
  <tbody>
    <tr><td>6월</td><td>55</td><td>308.9</td></tr>
    <tr><td>9월</td><td>60</td><td>110.3</td></tr>
    <tr><td>10월</td><td>33</td><td>101.1</td></tr>
    <tr><td>11월</td><td>미공개</td><td>67.2</td></tr>
  </tbody>
</table>
</div>

<p>11월은 6월의 5분의 1이다. 주요 체화 기업 구주 거래는 직전 라운드 밸류에이션의 65~80%에 형성되고, 대형 범용 펀드는 발을 뺐다. 세쿼이아차이나는 2월 6건에서 10월 1건, 하이랜드는 4월 7건에서 10월 0건이다. 뤼언의 왕야쥔은 12월 라운드테이블에서 한 해를 이렇게 요약했다. "상반기엔 빛 속에 서 있었고, 지금은 아무것도 걸치지 않고 서 있다."</p>

<p>창업자들의 전망도 돈을 따라 움직였다. 갤럿의 왕허는 2027년을 구조조정의 해로 보고, 모델과 데이터에 투자하지 않는 완성품 회사가 먼저 아프다고 본다. 다샤오로보틱스 회장이자 센스타임 공동창업자인 왕샤오강은 12월 23일 실험실에서만 모델을 만들거나 상용화가 느린 회사가 위험하다고 말하면서, 내년 실제 현장에 5,000대를 넣겠다는 목표와 함께 업계가 쌓은 원격조작 실기 데이터 약 10만 시간이 "훨씬 부족하다"고 인정했다.</p>

<p>이 구간에서 반대로 간 딜이 하나 있다. 파이브 에이지스(중커디우지위안)는 12월 21일 A3 라운드와 프리B 라운드를 연달아 마감했고 유비테크가 두 라운드 모두 참여했다. 프리B는 중진공사와 유비테크가 공동 리드했고, 합산 밸류에이션은 10억 달러를 넘겼다. 판 것은 몸체가 아니라 공장 구매자가 바로 쓸 수 있는 두 가지다. 시연 3~5회로 과제를 학습해 20종 이상 로봇에 전이하는 FAM 모델, 그리고 안전 펜스 없이 운용 가능한 EU 산업 CE를 받은 바퀴형 휴머노이드 지링이다.</p>

<p>핵심은 그 인증서다. 유럽 공장의 바퀴형 휴머노이드는 보통 케이지나 라이트커튼이 필요하다. 그 요건을 없앤 것은 벤치마크 점수가 아니라 구매 문서다. GPT-6.3 Astra 이후의 흐름과도 맞는다. 돈은 '두뇌'라는 범주로 가지 않는다. 모델을 인증서, 서명된 라인, 혹은 출하되는 부품으로 바꾸는 쪽으로 간다.</p>

<h2>조립은 위탁 생산으로 넘어간다</h2>

<p>12월 21일에서 24일 사이의 다른 사건은 더 조용하고 아마 더 오래간다. 12월 23일 링이즈짜오는 투자자 플랫폼에서 베이징, 청두, 정저우, 둥관과 해외 거점의 휴머노이드 조립 라인이 공식 가동에 들어가 핵심 부품과 관절 모듈, 완성품을 양산 납품한다고 밝혔다. 기계 가공품부터 핵심 부품, 최종 조립까지 한 곳에서 처리하는 '삼위일체' 하드웨어 제조사라는 포지셔닝이다.</p>

<p>폭스콘의 자리다. 애플 체인에서 수백만 대의 공차 누적을 관리해 온 정밀 스탬핑 회사가 그 자리를 잡는다. 란쓰커지는 변형을 한다. 치위안 등 100곳 이상의 로봇 고객, 체인 전반 50곳 이상 전략 투자, 그리고 12월 18일 저우췬페이 회장이 말한 공식이다. "당신에게 투자하고, 주문을 주고, 우리 공장을 열어준다." 로봇 매출 비중은 아직 2% 미만이다.</p>

<p>지방정부는 같은 층을 반대편에서 짓는다. 12월 23일 청두휴머노이드로봇혁신센터는 쓰촨쯔궁운수기계와 3년 프레임워크를 맺고 벨트컨베이어 점검 로봇을 함께 만들기로 했다. 네트워크 없이 자율 주행하고 음향 특징으로 설비 상태를 예측한다. 좁고 화려하지 않지만 빈도가 높은 벌크 자재 작업이다. 베이징시 경제정보국은 23일 콘퍼런스에서 지역 성적표를 냈다. 1~3분기 로봇 산업 생산액 전년 대비 42.1% 증가, 체인 기업 약 1,000곳, 휴머노이드 완성품 기업 40곳 이상, 핵심 부품 14개 분류 국산화. 11월 발표한 2026~2028 액션플랜은 2028년까지 국제 일류 5곳, 국내 선도 10곳 육성, 징진지 지역에 전국 생산능력의 25%, 부품 국산화율 60% 이상을 목표로 한다.</p>

<p>소비자 쪽 물량 주장은 이미 크다. 상웨이신차이 티엔화가 이끄는 치위안로보틱스는 12월 23일 올해 연구개발비가 약 6억 위안, 월 생산 1만대, 누적 수만대 출하라고 밝혔다. 가정 진입점은 반려와 아이 AI 교육이다.</p>

<p>2027년 1분기에 볼 숫자 세 개. 4%가 바닥을 벗어나는지, 그것이 시험라인 5,000대를 검증하는 유일한 지표다. 2027년 대학에 보내겠다는 1,000대가 실제로 나가는지, 지금까지 10대 남짓이다. 그리고 할인율이 65~80%에서 더 깊어지는지.</p>

<p>사흘은 새로운 능력을 만들지 않았다. 숫자를 만들었다. 다른 휴머노이드가 조립한 휴머노이드가 한 시간에 한 대, 연 5,000대 설비에서 나오고, 그 수요의 4%만 공장 바닥에 서 있다. 이번 주의 나머지, 즉 자금 곡선과 CE 인증서, 네 곳의 조립 거점은 그 4%가 얼마나 빨리 움직이는지에 대한 베팅이다.</p>

<h2>출처</h2>
<ul>
  <li><a href="https://chinaview.cn/20261223/d7060c0d4a2443839c2e1d9a9f56c890/c.html" target="_blank" rel="noopener">신화사, 2026년 12월 23일</a> &mdash; 이좌창 시험라인, 일곱 공정, 장비 500세트, 연 5,000대, 탕젠의 단서.</li>
  <li><a href="http://www.news.cn/liangzi/20261223/330c56696f2f4751aa92224d02891f7d/c.html" target="_blank" rel="noopener">과기일보 (신화사), 2026년 12월 23일</a> &mdash; "자기 진화는 무제한 자율이 아니다", 임계값과 정지 규칙의 인간 통제.</li>
  <li><a href="https://www.up.mk.ua/ru/articles/195639" target="_blank" rel="noopener">비즈니스인사이더 보도 정리, 2026년 12월 22일</a> &mdash; 톈이 3.0 팔당 11kg, 30억 위안 생태계 프로그램, 대학 1,000대, 미공개 자율성 수준.</li>
  <li><a href="https://theroboticsmedia.com/article/five-ages-ubtech-wheeled-humanoid-funding" target="_blank" rel="noopener">The Robotics Media, 2026년 12월 23일</a> &mdash; 파이브 에이지스 A3·프리B, 유비테크 중복 참여, 10억 달러, EU CE.</li>
  <li><a href="https://finance.sina.com.cn/wm/2026-12-22/doc-inkeyxxw1892595.shtml" target="_blank" rel="noopener">경제관찰보 (신랑재경), 2026년 12월 22일</a> &mdash; IT주쯔 월별 투자, 구주 할인, 왕야쥔·왕허 발언.</li>
  <li><a href="https://m.36kr.com/p/4124445382137735" target="_blank" rel="noopener">36Kr, 2026년 12월 23일</a> &mdash; Dex5-S 3만9,900위안 대 R1 2만9,900위안, 6자유도 입문가.</li>
  <li><a href="https://robot.m.ofweek.com/2026-11/ART-8321201-8420-30712959.html" target="_blank" rel="noopener">OFweek, 2026년 11월 23일</a> &mdash; GGII 물량과 MIR 백서 (연구·교육 74%, 산업 라인 4%).</li>
  <li><a href="http://ifengweekly.com/detil.php?id=28382" target="_blank" rel="noopener">펑황주간, 2026년 10월</a> &mdash; 유니트리 R1 자재비와 마진, 리더드라이브·라이푸얼·솽린·힘센서 가격.</li>
  <li><a href="http://www.xinhuanet.com/local/20261224/a6402cc9608e449eb256c86e565b333c/c.html" target="_blank" rel="noopener">신화사, 2026년 12월 24일</a> &mdash; 베이징 42.1% 성장, 기업 1,000곳, 2026~2028 액션플랜.</li>
  <li><a href="https://cj.sina.com.cn/articles/view/7857201856/1d45362c001908xri2" target="_blank" rel="noopener">신랑 로봇 시간별 브리핑, 2026년 12월 23일</a> &mdash; 링이즈짜오 네 곳 조립 기지와 해외, 왕샤오강의 5,000대 목표.</li>
</ul>

<h2>관련 분석</h2>
<ul>
  <li><a href="dexterous-hand-bom.html">손은 이제 자재명세서다</a></li>
  <li><a href="openai-robot-brain-china-startups.html">오픈AI의 로봇 두뇌, 중국 스타트업이 셈을 시작했다</a></li>
  <li><a href="china-humanoid-supply-chain.html">휴머노이드 공급망, 층별 해부</a></li>
  <li><a href="china-robotics-week-dec-11-15.html">자동차 브랜드, 바이오닉 얼굴, 1초 미만의 두뇌: 중국 로봇의 한 주</a></li>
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