# -*- coding: utf-8 -*-
"""Build the trilingual page: DeepSeek's embodied AI investments and hiring."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "deepseek-embodied-ai-bet"
IMG = "assets/products/deepseek-embodied.webp"
DATE = "2026-12-25"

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
        "title": "DeepSeek bought a robot stack in 90 days. Then it posted job ads",
        "desc": "A RMB 141m stake in Unitree, a $400m seed at Winverse AI, an undisclosed cheque into Grid Robotics, and December job ads asking for sim-to-real work and robot-body design. What DeepSeek is assembling.",
        "h1": "DeepSeek bought a robot stack in 90 days. Then it posted job ads",
        "kicker": "Analysis &middot; December 25, 2026",
        "standfirst": "Three deals in four months: a body, a world model, a planner. In December the lab started hiring people who can run experiments on real machines. The world's cheapest frontier lab is building a way to put its models on hardware it does not own.",
        "alt": "A white humanoid robot standing in a dark data-centre aisle between server racks, seen from behind",
        "caption": "Illustration. DeepSeek's three disclosed positions cover hardware, world models and the decision layer &mdash; not a robot of its own.",
        "read": "9 min read",
    },
    "de": {
        "lang": "de",
        "title": "DeepSeek kauft sich einen Roboter-Stack &ndash; und stellt ein",
        "desc": "141 Mio. Yuan für Unitree, eine 400-Mio.-Dollar-Runde bei Winverse AI, ein stiller Anteil an Grid Robotics und im Dezember Stellenanzeigen zu Sim-to-Real und Robotermechanik. Was DeepSeek zusammenbaut.",
        "h1": "DeepSeek kauft sich einen Roboter-Stack &ndash; und stellt ein",
        "kicker": "Analyse &middot; 25. Dezember 2026",
        "standfirst": "Drei Deals in vier Monaten: ein Körper, ein Weltmodell, ein Planer. Im Dezember begann das Labor, Leute einzustellen, die Experimente an echten Maschinen fahren. Das billigste Frontier-Labor der Welt baut sich einen Weg auf Hardware, die ihm nicht gehört.",
        "alt": "Ein weißer humanoider Roboter von hinten in einem dunklen Rechenzentrumsgang zwischen Serverschränken",
        "caption": "Illustration. Die drei bekannten Positionen decken Hardware, Weltmodelle und die Entscheidungsschicht ab &ndash; nicht einen eigenen Roboter.",
        "read": "8 Min. Lesezeit",
    },
    "ko": {
        "lang": "ko",
        "title": "딥시크, 90일 만에 로봇 스택을 사들였다",
        "desc": "유니트리에 1억4100만 위안, 윈버스 AI에 4억 달러 밸류의 시드, 리거완우에 비공개 투자. 그리고 12월, 시뮬레이션과 실기체 실험을 요구하는 채용 공고. 딥시크가 조립하고 있는 것.",
        "h1": "딥시크, 90일 만에 로봇 스택을 사들였다",
        "kicker": "분석 &middot; 2026년 12월 25일",
        "standfirst": "4개월에 세 건. 몸체, 월드모델, 플래너. 12월에는 실제 로봇으로 실험할 사람을 뽑기 시작했다. 세계에서 가장 싼 프런티어 랩이, 자기가 소유하지 않은 하드웨어에 모델을 올릴 길을 만들고 있다.",
        "alt": "어두운 데이터센터 통로의 서버랙 사이에 뒤를 보이며 서 있는 흰색 휴머노이드 로봇",
        "caption": "삽화. 공개된 세 건은 하드웨어, 월드모델, 의사결정 계층을 덮는다. 딥시크가 만든 로봇은 아직 없다.",
        "read": "7분",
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
          <span class="date">Dec 25, 2026</span>
          <span class="sep">&middot;</span>
          <span class="last-upd">Updated Dec 25, 2026</span>
          <span class="sep">&middot;</span>
          <span class="read">{m['read']}</span>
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
<p>DeepSeek is the Hangzhou lab whose R1 reasoning model, released in January 2025, reset what the world expected to pay for frontier AI. It has never built a robot. Over the past four months it has become one of the most active investors in China's embodied AI sector &mdash; the local term for models that run on physical machines, from welding arms to humanoids &mdash; and in December it started advertising for the people to staff the effort.</p>

<p>Three cheques and a careers page do not add up to a robotics programme. They do show the shape of one: a body, a world model, a planner, and now a team. That matters outside China because the competitive question in humanoids is no longer only who builds the best machine. It is who supplies the brain, and at what price.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>Deal</th><th>Company and layer</th><th>DeepSeek's position</th></tr>
  </thead>
  <tbody>
    <tr><td>Aug 2026</td><td>Unitree Robotics (688836), Shanghai. Quadrupeds and humanoids. <em>Body.</em></td><td>933,399 shares in the STAR Market IPO strategic placement, about RMB 141m (roughly $20m); 2.31% of the offering; 36-month lock-up; cooperation memorandum attached</td></tr>
    <tr><td>Oct 2026</td><td>Winverse AI, registered as Shanghai Wenyu Wali. World models and model acceleration. <em>Brain.</em></td><td>Agreed to lead a seed round of tens of millions of dollars at about $400m post-money (Bloomberg, Oct 12); registry change completed Dec 3 with 1.2512% held by DeepSeek's operating entity</td></tr>
    <tr><td>Sep&ndash;Dec 2026</td><td>Grid Robotics (理格万物), Beijing. Embodied System 2 foundation model and agents. <em>Planner.</em></td><td>Participant in a first round led by Monolith, alongside Sequoia China and LimX Dynamics; amount undisclosed; registry completed mid-December</td></tr>
  </tbody>
</table>
</div>

<h2>Three cheques, three layers</h2>

<p><strong>Unitree, the body.</strong> Unitree is the Hangzhou company whose quadrupeds and humanoids became the default image of Chinese robotics abroad after its machines appeared in viral videos and on construction sites. It listed on Shanghai's STAR Market this year &mdash; the board modelled on Nasdaq for hard-technology companies &mdash; and its IPO included a strategic placement: shares set aside for corporate partners at the offer price, locked up, in exchange for a commercial relationship rather than a quick flip.</p>

<p>DeepSeek's operating company paid about RMB 141m for 933,399 shares, 2.31% of the offering and 0.23% of Unitree after listing, locked for 36 months. Attached to the shares is a memorandum: Unitree will integrate DeepSeek's models into its robots and develop embodied systems jointly; DeepSeek will buy Unitree hardware first when it needs general-purpose robots; Unitree will use DeepSeek's training services first when it tunes models; DeepSeek will support model architecture and compute clusters. This is the only one of the three deals with a purchasing clause rather than only a valuation.</p>

<p><strong>Winverse AI, the world model.</strong> Winverse was founded in 2026 by Han Hu, a co-author of the Swin Transformer paper, a Tsinghua PhD who passed through Microsoft Research Asia and Baidu, and then Tencent, where he led the vision-language and embodied foundation model team behind Hunyuan, Tencent's large model. The corporate entity is Shanghai Wenyu Wali Technology, registered in August 2026; the link between the two names only became visible when the company filed &ldquo;Winverse&rdquo; trademarks in mid-October.</p>

<p>Bloomberg reported on October 12 that DeepSeek had agreed to lead a seed round of tens of millions of dollars at a post-money valuation of about $400m, with Meituan's Long-Z fund said to be joining. The registry change on December 3 tells a smaller, more literal story: DeepSeek's entity subscribed RMB 13,789 of registered capital for 1.2512% of a company whose registered capital rose from RMB 1m to RMB 1.1m. Registered capital in China is not the cheque; the equity line is. Meituan's Long-Z was not among the new shareholders.</p>

<p>Winverse has no public product. People who have looked at the company describe work on model acceleration and embodied world models rather than a robot: the layer that lets a model predict what happens next in a physical scene before it commits to a motion.</p>

<p><strong>Grid Robotics, the planner.</strong> Grid Robotics registered in Beijing's Haidian district on September 21, 2026. Its founder, Yu Tao, was born in 1997, studied electronic information at Anhui University, took a PhD at the University of Science and Technology of China that he finished in 2023 on reinforcement learning and multimodal models, spent time at Microsoft Research Asia and as a visiting student at the National University of Singapore, then joined Tencent on its elite &ldquo;Qingyun&rdquo; track working on large-scale RL and game agents. In early 2025 he moved to LimX Dynamics, one of China's better-known legged-robot companies, to lead humanoid foundation models.</p>

<p>His argument is that the bottleneck is not the reflex layer. Embodied systems are usually split into System 2 (understanding and planning), System 1 (skill and motion generation) and System 0 (low-level control). Most Chinese effort has gone into System 1 policies and, more recently, into world models. Grid is building a System 2-centred agent that can dispatch System 1 skills, skip them and drive System 0 directly, or in some cases write code to control the machine. A November paper, &ldquo;Agentic Robotics&rdquo;, set out the case.</p>

<p>The first round closed with Monolith, the fund founded by Cao Xi, leading, and DeepSeek, Sequoia China (HongShan) and LimX Dynamics participating. The amount was not disclosed. Several team members came from the foundation-model groups at Kimi, Qwen and Tencent Hunyuan.</p>

<p>Read together, the three positions map onto the stack: hardware, world model, decision layer. None is a controlling stake. All of them buy information, and preferential access, that a lab cannot get from reading papers.</p>

<h2>Why a model lab wants hardware exposure</h2>

<p>Liang Wenfeng, DeepSeek's founder, described the destination in May 2026 at an investor meeting: language models, then chain-of-thought reasoning, then agents, then continual learning and self-improvement, then embodied intelligence. &ldquo;对我们来说，终点很可能是具身智能,&rdquo; he said &mdash; for us, the endpoint is very likely embodied intelligence. Chinese technology reporters have quoted the line ever since.</p>

<p>Money is not the constraint. Two 2026 rounds, reported by Chinese deal press and not confirmed by the company, took in roughly RMB 51bn in the first and RMB 100&ndash;105.5bn in the second, which closed in November at a post-money valuation of about RMB 615.5bn &mdash; around $86bn, against a total raise of more than RMB 150bn, or about $21bn. Yan Wentao, formerly a partner at Hillhouse Ventures, has joined as chief financial officer. A lab with that balance sheet can buy optionality in a way that a robot startup cannot.</p>

<p>The strategic argument is simple. A frontier lab's advantage is the brain: the model that reads a room, understands an instruction and decides what to do. Robot makers do not open their interfaces, and integrating someone else's stack is slow and expensive. One industry figure quoted by 36Kr put it bluntly: working with an external robot company costs a lot because many interfaces are closed, while contract manufacturing of a body has a low barrier to entry. An investor's version: if a model company wants a body, it will buy or partner.</p>

<p>Timing explains the urgency. Through 2026 OpenAI, Anthropic and Google have shown general models driving robots, and in some evaluations outperforming models trained specifically for manipulation. If generalist models close the gap, the value of a standalone robot-brain startup falls and the value of a lab with a frontier model rises. China's humanoid valuations have been priced on the opposite assumption.</p>

<p>The same logic runs in reverse inside the robot companies. Unitree is putting close to half of its IPO proceeds into model R&amp;D, with world-model-action and vision-language-action as its two routes; its UnifoLM-WLA-1.0 was upgraded and open-sourced in September. DEEP Robotics, which is filing for the STAR Market, plans to put about 90% of a RMB 2.5bn raise into robot-brain technology. Both sides are walking toward the middle. Today that is a partnership. Later it is a collision.</p>

<h2>What the job ads actually ask for</h2>

<p>Rumours of hiring surfaced in mid-November through headhunters: DeepSeek was recruiting for embodied AI, and the roles were &ldquo;not only models, also at the body level&rdquo;. The scale was small &mdash; mostly interns and strong campus candidates &mdash; and one candidate was told the team wanted people who had run large-scale training. No headcount has been confirmed.</p>

<p>By December 1 the ads were on DeepSeek's own site. The listings include an agent data strategy engineer covering chips, security, games and embodied AI; a multimodal understanding researcher across data, algorithms and embodied work; and, in later reports, an embodied AI R&amp;D engineer covering robot motion control, embodied model training, simulation environments and real-robot experiments, alongside internships in physical AI. One product role is scoped to embodied models.</p>

<p>The requirements say more than the titles. Candidates are asked to build and run general embodied agents in simulation and on real hardware; to use simulators such as MuJoCo and Isaac Sim to generate varied interaction data; to understand motion control well enough to attribute failures across the sim-to-real gap; and to build data pipelines from human video, motion capture and robot trajectories. A mechanical track asks for structural design, CAD and CAE work, and the kind of project experience RoboMaster competitors have.</p>

<p>That is not a research memo. It is a build list for a small team that has to produce data, train on it and validate on machines. It also goes further in public than DeepSeek's peers. MiniMax's embodied algorithm role, posted in early December, states that validation will happen in digital environments; Moonshot is approaching candidates through internal referrals; StepFun has advertised for embodied and robotics specialists. DeepSeek's listings are the only ones that mention robot bodies and mechanical design.</p>

<p>The caveat is the one that applies to every careers page: intent is not a product. There is no confirmed team size, no confirmed hardware programme and no named robot beyond Unitree's memorandum. What can be said is that the hiring is shaped like a systems team &mdash; data, simulation, control, hardware &mdash; rather than a model research group.</p>

<h2>What would count as proof</h2>

<p>Five things to watch, in rough order of how much they would tell you:</p>

<ul>
  <li><strong>A shipping integration.</strong> Unitree hardware running a DeepSeek model in a customer deployment, not in a demo video.</li>
  <li><strong>Action outputs.</strong> A model release that emits motor commands or vision-language-action weights, rather than text and video about robots.</li>
  <li><strong>Procurement.</strong> Arms, humanoids and motion-capture rigs bought in quantity are harder to fake than job ads. Liang has reportedly met servo-motor makers as well as robot companies.</li>
  <li><strong>A fourth cheque, this time into components</strong> &mdash; hands, reducers, actuators. That would signal an interest in cost, not only capability.</li>
  <li><strong>Price.</strong> If a frontier lab gives away a competent robot foundation model, the standalone brain startups &mdash; including two of DeepSeek's own portfolio companies &mdash; get repriced toward integration and data.</li>
</ul>

<p>The bear case is data, and it is not specific to DeepSeek. Li Wangminghui, an associate professor at Tongji University, told Caixin's science and technology outlet that internet text can be scraped at scale while data from physical interaction cannot be copied cheaply. Grasping an object or completing an assembly involves perception, decision-making, control and feedback; adding parameters or compute does not automatically produce the capability. The advantage goes to whoever builds the loop of real scenarios, training, deployment and iteration first.</p>

<p>That is an argument for owning hardware access, which is what the Unitree memorandum does, and for having a team that can run experiments on real machines, which is what the job ads describe. It is not an argument for winning. DeepSeek has now bought a body, a world model and a planner. What it has not bought, yet, is a robot that works.</p>

<h2>Sources</h2>
<ul>
  <li><a href="https://36kr.com/p/4104847300019720" target="_blank" rel="noopener">36Kr, December 9, 2026</a> &mdash; the three deals, the December 3 registry change, the 1.2512% stake, the Meituan Long-Z detail.</li>
  <li><a href="https://stcn.com/article/detail/4370387.html" target="_blank" rel="noopener">Securities Times, December 7, 2026</a> &mdash; the Unitree allocation figures and the December 1 job postings.</li>
  <li><a href="https://view.inews.qq.com/k/20261208A08P8G00?no-redirect=1" target="_blank" rel="noopener">STAR Market Daily via Tencent News, December 8, 2026</a> &mdash; Liang's meetings with robot and servo companies, the memorandum's purchasing terms.</li>
  <li><a href="https://m.36kr.com/p/4093450943382281" target="_blank" rel="noopener">36Kr, December 1, 2026</a> &mdash; headhunters, the small-scale hiring, the body-level roles.</li>
  <li><a href="https://news.qq.com/rain/a/20261204A0CCF100" target="_blank" rel="noopener">Tencent News, December 4, 2026</a> &mdash; what the job descriptions require, MiniMax's digital-only scope, Unitree and DEEP Robotics R&amp;D budgets.</li>
  <li><a href="https://news.qq.com/rain/a/20261217A0A64D00" target="_blank" rel="noopener">Investment Circle via Tencent News, December 17, 2026</a> &mdash; Grid Robotics' round, Yu Tao's background, the System 2 thesis.</li>
  <li><a href="https://finance.sina.com.cn/stock/t/2026-12-01/doc-inkarsvy7416016.shtml" target="_blank" rel="noopener">IT Home via Sina Finance, December 1, 2026</a> &mdash; the two funding rounds, the RMB 615.5bn post-money figure, the new CFO.</li>
  <li><a href="http://m.toutiao.com/group/7715926341094359578/" target="_blank" rel="noopener">Huxiu, December 6, 2026</a> &mdash; OpenAI, Anthropic and Google robot demonstrations; MiniMax and Moonshot hiring.</li>
  <li><a href="https://m.weibo.cn/detail/5379422022533993" target="_blank" rel="noopener">Financial Associated Press via Weibo, December 23, 2026</a> &mdash; the embodied R&amp;D engineer posting, physical-AI internships, the chip-design salary rumour.</li>
</ul>

<h2>Related analysis</h2>
<ul>
  <li><a href="china-winverse-ai-deepseek.html">Winverse AI: DeepSeek leads a $40m seed for an ex-Tencent scientist's robot brain</a></li>
  <li><a href="china-llm-labs-physical-ai.html">China's LLM labs are moving into physical AI</a></li>
  <li><a href="openai-robot-brain-china-startups.html">OpenAI's robot brain arrives, and China's startups do the math</a></li>
  <li><a href="unitree-cash-machine.html">Unitree, the cash machine</a></li>
</ul>
"""

DE_BODY = """
<p>DeepSeek ist das Hangzhouer Labor, dessen Reasoning-Modell R1 im Januar 2025 neu definierte, was die Welt für Frontier-KI zu zahlen bereit war. Roboter hat es nie gebaut. In den vergangenen vier Monaten ist es zu einem der aktivsten Investoren in Chinas Segment für verkörperte KI geworden &mdash; gemeint sind Modelle, die auf physischen Maschinen laufen, vom Schweißarm bis zum Humanoiden &mdash; und im Dezember begann es, Stellen für dieses Vorhaben auszuschreiben.</p>

<p>Drei Schecks und eine Karriereseite ergeben noch kein Robotikprogramm. Sie zeigen aber dessen Form: ein Körper, ein Weltmodell, ein Planer &mdash; und jetzt ein Team. Für Leser außerhalb Chinas ist das relevant, weil die Wettbewerbsfrage bei Humanoiden nicht mehr nur lautet, wer die beste Maschine baut. Sondern wer das Gehirn liefert, und zu welchem Preis.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>Deal</th><th>Firma und Ebene</th><th>Position von DeepSeek</th></tr>
  </thead>
  <tbody>
    <tr><td>Aug. 2026</td><td>Unitree Robotics (688836), Shanghai. Vierbeiner und Humanoide. <em>Körper.</em></td><td>933.399 Aktien aus der strategischen Platzierung zum STAR-Market-IPO, rund 141 Mio. Yuan (etwa 20 Mio. Dollar); 2,31% des Angebots; 36 Monate Lock-up; Kooperationsmemorandum</td></tr>
    <tr><td>Okt. 2026</td><td>Winverse AI, registriert als Shanghai Wenyu Wali. Weltmodelle und Modellbeschleunigung. <em>Gehirn.</em></td><td>Führung einer Seed-Runde über mehrere zehn Millionen Dollar bei etwa 400 Mio. Dollar Post-Money (Bloomberg, 12. Okt.); Handelsregistereintrag am 3. Dez. mit 1,2512% für die DeepSeek-Betriebsgesellschaft</td></tr>
    <tr><td>Sept.&ndash;Dez. 2026</td><td>Grid Robotics (理格万物), Peking. Verkörpertes System-2-Modell und Agenten. <em>Planer.</em></td><td>Beteiligung an einer ersten Runde unter Führung von Monolith, neben Sequoia China und LimX Dynamics; Summe nicht bekannt; Eintrag Mitte Dezember</td></tr>
  </tbody>
</table>
</div>

<h2>Drei Schecks, drei Ebenen</h2>

<p><strong>Unitree, der Körper.</strong> Unitree ist die Hangzhouer Firma, deren Vierbeiner und Humanoide nach viralen Videos und Auftritten auf Baustellen zum Standardbild chinesischer Robotik im Ausland wurden. In diesem Jahr ging sie an den STAR-Markt in Shanghai &mdash; das an die Nasdaq angelehnte Board für Hightech-Firmen &mdash; und der Börsengang enthielt eine strategische Platzierung: Aktien, die zum Ausgabepreis für Unternehmenspartner reserviert werden, mit Sperrfrist, im Tausch gegen eine Geschäftsbeziehung statt eines schnellen Weiterverkaufs.</p>

<p>Die Betriebsgesellschaft von DeepSeek zahlte rund 141 Mio. Yuan für 933.399 Aktien, 2,31% des Angebots und 0,23% von Unitree nach der Notierung, gesperrt für 36 Monate. Daran hängt ein Memorandum: Unitree integriert DeepSeeks Modelle in seine Roboter und entwickelt verkörperte Systeme gemeinsam; DeepSeek kauft bevorzugt Unitree-Hardware, wenn es Allzweckroboter braucht; Unitree nutzt bevorzugt DeepSeeks Trainingsdienste, wenn es Modelle abstimmt; DeepSeek unterstützt Modellarchitektur und Rechencluster. Dies ist der einzige der drei Deals mit einer Einkaufsklausel und nicht nur einer Bewertung.</p>

<p><strong>Winverse AI, das Weltmodell.</strong> Winverse wurde 2026 von Han Hu gegründet, einem Mitautor des Swin-Transformer-Papers, Tsinghua-Promovierten mit Stationen bei Microsoft Research Asia und Baidu und danach bei Tencent, wo er das Team für Vision-Sprache- und verkörperte Fundamentmodelle hinter Hunyuan leitete. Die Gesellschaft heißt Shanghai Wenyu Wali Technology und wurde im August 2026 registriert; der Zusammenhang zwischen beiden Namen wurde erst sichtbar, als die Firma Mitte Oktober &bdquo;Winverse&ldquo;-Marken anmeldete.</p>

<p>Bloomberg meldete am 12. Oktober, DeepSeek habe zugesagt, eine Seed-Runde über mehrere zehn Millionen Dollar bei einer Post-Money-Bewertung von rund 400 Mio. Dollar zu führen; der Long-Z-Fonds von Meituan sollte sich anschließen. Die Registeränderung vom 3. Dezember erzählt eine kleinere, wörtlichere Geschichte: Die DeepSeek-Gesellschaft zeichnete 13.789 Yuan Stammkapital für 1,2512% an einer Firma, deren Stammkapital von 1 Mio. auf 1,1 Mio. Yuan stieg. Stammkapital ist in China nicht der Scheck; die Beteiligungsquote ist es. Meituans Long-Z war unter den neuen Gesellschaftern nicht dabei.</p>

<p>Winverse hat kein öffentliches Produkt. Wer die Firma ansieht, beschreibt Arbeit an Modellbeschleunigung und verkörperten Weltmodellen statt an einem Roboter: die Schicht, die ein Modell vorhersagen lässt, was in einer physischen Szene als Nächstes passiert, bevor es sich auf eine Bewegung festlegt.</p>

<p><strong>Grid Robotics, der Planer.</strong> Grid Robotics wurde am 21. September 2026 im Pekinger Bezirk Haidian registriert. Gründer Yu Tao, Jahrgang 1997, studierte Elektronik an der Anhui-Universität, promovierte 2023 an der University of Science and Technology of China über Reinforcement Learning und multimodale Modelle, war bei Microsoft Research Asia und als Gaststudent in Singapur und ging dann zu Tencent, wo er im Eliteprogramm &bdquo;Qingyun&ldquo; an großskaligem RL und Spielagenten arbeitete. Anfang 2025 wechselte er zu LimX Dynamics, einem der bekannteren Laufroboter-Unternehmen Chinas, und leitete dort die humanoiden Fundamentmodelle.</p>

<p>Sein Argument: Der Engpass liegt nicht in der Reflexschicht. Verkörperte Systeme werden üblicherweise in System 2 (Verstehen und Planen), System 1 (Fähigkeiten und Bewegungsgenerierung) und System 0 (niedrige Regelung) geteilt. Der Großteil der chinesischen Arbeit steckte in System-1-Policies und zuletzt in Weltmodellen. Grid baut einen Agenten um System 2, der System-1-Fähigkeiten ansteuern, überspringen und direkt System 0 bedienen oder in manchen Fällen Code zur Steuerung der Maschine schreiben kann. Ein Paper vom November, &bdquo;Agentic Robotics&ldquo;, legt die Argumentation dar.</p>

<p>Die erste Runde schloss mit Monolith, dem Fonds von Cao Xi, als Lead; DeepSeek, Sequoia China (HongShan) und LimX Dynamics beteiligten sich. Die Summe wurde nicht genannt. Mehrere Teammitglieder kamen aus den Fundamentmodell-Gruppen von Kimi, Qwen und Tencent Hunyuan.</p>

<p>Zusammengelesen bilden die drei Positionen den Stack ab: Hardware, Weltmodell, Entscheidungsschicht. Keine ist eine Mehrheitsbeteiligung. Alle kaufen Informationen und bevorzugten Zugang, die ein Labor nicht aus Papers bekommt.</p>

<h2>Warum ein Modelllabor Hardwareexposure will</h2>

<p>Liang Wenfeng, Gründer von DeepSeek, beschrieb das Ziel im Mai 2026 bei einem Investorentreffen: Sprachmodelle, dann Chain-of-Thought-Reasoning, dann Agenten, dann kontinuierliches Lernen und Selbstverbesserung, dann verkörperte Intelligenz. &bdquo;Für uns ist der Endpunkt sehr wahrscheinlich die verkörperte Intelligenz&ldquo;, sagte er. Chinesische Technikmedien zitieren den Satz seither.</p>

<p>Geld ist nicht die Schranke. Zwei Runden 2026, von der chinesischen Deal-Presse berichtet und vom Unternehmen nicht bestätigt, brachten rund 51 Mrd. Yuan in der ersten und 100 bis 105,5 Mrd. Yuan in der zweiten, die im November bei einer Post-Money-Bewertung von etwa 615,5 Mrd. Yuan schloss &mdash; rund 86 Mrd. Dollar, bei einer Gesamtsumme von mehr als 150 Mrd. Yuan, etwa 21 Mrd. Dollar. Yan Wentao, zuvor Partner bei Hillhouse Ventures, ist als Finanzchef eingestiegen. Ein Labor mit dieser Bilanz kann Optionalität kaufen, wie es ein Robotikstartup nicht kann.</p>

<p>Das strategische Argument ist einfach. Der Vorteil eines Frontier-Labors ist das Gehirn: das Modell, das einen Raum liest, eine Anweisung versteht und entscheidet, was zu tun ist. Roboterkonzerne öffnen ihre Schnittstellen nicht, und die Integration eines fremden Stacks ist langsam und teuer. Ein von 36Kr zitierter Branchenkenner sagte es deutlich: Die Zusammenarbeit mit einem externen Roboterunternehmen koste viel, weil viele Schnittstellen geschlossen seien, während die Auftragsfertigung eines Körpers eine niedrige Eintrittsbarriere habe. Die Investorenvariante: Wenn ein Modellunternehmen einen Körper will, kauft oder kooperiert es.</p>

<p>Das Timing erklärt die Eile. 2026 haben OpenAI, Anthropic und Google gezeigt, wie allgemeine Modelle Roboter steuern, und in einigen Evaluationen speziell für Manipulation trainierte Modelle übertroffen. Schließt die generalistische Modellklasse die Lücke, sinkt der Wert eigenständiger Robotergehirn-Startups und steigt der Wert eines Labors mit Frontier-Modell. Chinas Humanoide sind auf der umgekehrten Annahme bewertet.</p>

<p>Dieselbe Logik läuft in den Roboterfirmen rückwärts. Unitree steckt knapp die Hälfte des IPO-Erlöses in Modellforschung, mit World-Model-Action und Vision-Language-Action als zwei Routen; UnifoLM-WLA-1.0 wurde im September aktualisiert und als Open Source veröffentlicht. DEEP Robotics, das den STAR-Markt anstrebt, will rund 90% einer 2,5-Mrd.-Yuan-Runde in Robotergehirn-Technologie stecken. Beide Seiten laufen auf die Mitte zu. Heute ist das eine Partnerschaft. Später ein Zusammenstoß.</p>

<h2>Was in den Stellenanzeigen wirklich steht</h2>

<p>Gerüchte über Einstellungen tauchten Mitte November über Headhunter auf: DeepSeek rekrutiere für verkörperte KI, und die Rollen seien &bdquo;nicht nur Modelle, auch auf Körperebene&ldquo;. Der Umfang war klein &mdash; überwiegend Praktikanten und starke Campus-Kandidaten &mdash;, und einem Bewerber wurde gesagt, das Team wolle Leute, die großskaliges Training gefahren haben. Eine Headcount-Bestätigung gibt es nicht.</p>

<p>Zum 1. Dezember standen die Anzeigen auf der eigenen Seite. Zu finden sind ein Agent-Data-Strategy-Engineer für Chips, Sicherheit, Spiele und verkörperte KI; ein Multimodal-Understanding-Researcher über Daten, Algorithmen und verkörperte Arbeit; und, laut späteren Berichten, ein Embodied-AI-R&amp;D-Engineer für Bewegungssteuerung, verkörpertes Modelltraining, Simulationsumgebungen und Experimente am realen Roboter, dazu Praktika im Bereich Physical AI. Eine Produktrolle ist auf verkörperte Modelle zugeschnitten.</p>

<p>Die Anforderungen sagen mehr als die Titel. Bewerber sollen allgemeine verkörperte Agenten in Simulation und auf echter Hardware bauen und betreiben; Simulatoren wie MuJoCo und Isaac Sim nutzen, um vielfältige Interaktionsdaten zu erzeugen; Bewegungssteuerung so weit verstehen, dass sich Fehler über die Sim-to-Real-Lücke hinweg zuordnen lassen; und Datenpipelines aus menschlichem Video, Motion Capture und Roboterbahnen bauen. Eine mechanische Spur verlangt Strukturdesign, CAD- und CAE-Arbeit sowie Projekterfahrung, wie sie RoboMaster-Teilnehmer mitbringen.</p>

<p>Das ist kein Forschungsmemorandum. Es ist eine Bauliste für ein kleines Team, das Daten erzeugen, darauf trainieren und an Maschinen validieren muss. Es geht öffentlich auch weiter als die Wettbewerber. Die verkörperte Algorithmus-Rolle von MiniMax, Anfang Dezember veröffentlicht, sagt, die Validierung finde in digitalen Umgebungen statt; Moonshot spricht Kandidaten über interne Empfehlungen an; StepFun hat Stellen für verkörperte KI und Robotik ausgeschrieben. Nur bei DeepSeek werden Roboter Körper und mechanisches Design genannt.</p>

<p>Die Einschränkung gilt wie für jede Karriereseite: Absicht ist kein Produkt. Es gibt keine bestätigte Teamgröße, kein bestätigtes Hardwareprogramm und keinen namentlich genannten Roboter außer dem Memorandum mit Unitree. Sagbar ist, dass die Einstellungen wie ein Systemteam aussehen &mdash; Daten, Simulation, Regelung, Hardware &mdash; und nicht wie eine Modellforschungsgruppe.</p>

<h2>Was als Beweis zählen würde</h2>

<p>Fünf Dinge, grob nach Aussagekraft geordnet:</p>

<ul>
  <li><strong>Eine Integration im Feld.</strong> Unitree-Hardware, die ein DeepSeek-Modell beim Kunden fährt &mdash; kein Demovideo.</li>
  <li><strong>Aktionsausgaben.</strong> Ein Modellrelease, das Motorikbefehle oder VLA-Gewichte ausgibt, nicht Text und Video über Roboter.</li>
  <li><strong>Beschaffung.</strong> Arme, Humanoide und Motion-Capture-Rigs in Stückzahl sind schwerer zu fälschen als Anzeigen. Liang hat sich Berichten zufolge auch mit Servomotorenherstellern getroffen.</li>
  <li><strong>Ein vierter Scheck, diesmal in Komponenten</strong> &mdash; Hände, Getriebe, Aktuatoren. Das würde Interesse an Kosten signalisieren, nicht nur an Fähigkeit.</li>
  <li><strong>Der Preis.</strong> Verschenkt ein Frontier-Labor ein kompetentes Roboter-Fundamentmodell, werden eigenständige Gehirn-Startups neu bewertet &mdash; auch zwei aus DeepSeeks eigenem Portfolio.</li>
</ul>

<p>Das Bärenargument sind die Daten, und es ist nicht DeepSeek-spezifisch. Li Wangminghui, außerordentliche Professorin an der Tongji-Universität, sagte dem Wissenschaftsportal von Caixin, Internettext lasse sich massenhaft abgreifen, Daten aus physischer Interaktion nicht billig kopieren. Greifen oder Montieren umfasse Wahrnehmung, Entscheidung, Regelung und Rückkopplung; mehr Parameter oder Rechenleistung erzeugten die Fähigkeit nicht automatisch. Der Vorteil liegt bei dem, der zuerst die Schleife aus realen Szenarien, Training, Einsatz und Iteration baut.</p>

<p>Das spricht dafür, Hardwarezugang zu besitzen &mdash; was das Unitree-Memorandum tut &mdash; und ein Team zu haben, das an echten Maschinen experimentiert, was die Anzeigen beschreiben. Es spricht nicht fürs Gewinnen. DeepSeek hat jetzt einen Körper, ein Weltmodell und einen Planer gekauft. Was es noch nicht gekauft hat, ist ein Roboter, der funktioniert.</p>

<h2>Quellen</h2>
<ul>
  <li><a href="https://36kr.com/p/4104847300019720" target="_blank" rel="noopener">36Kr, 9. Dezember 2026</a> &mdash; die drei Deals, die Registeränderung vom 3. Dezember, die 1,2512%-Beteiligung, das Detail zu Meituan Long-Z.</li>
  <li><a href="https://stcn.com/article/detail/4370387.html" target="_blank" rel="noopener">Securities Times, 7. Dezember 2026</a> &mdash; die Unitree-Zuteilung und die Stellenanzeigen vom 1. Dezember.</li>
  <li><a href="https://view.inews.qq.com/k/20261208A08P8G00?no-redirect=1" target="_blank" rel="noopener">STAR Market Daily via Tencent News, 8. Dezember 2026</a> &mdash; Liangs Treffen mit Roboter- und Servofirmen, die Einkaufsklauseln des Memorandums.</li>
  <li><a href="https://m.36kr.com/p/4093450943382281" target="_blank" rel="noopener">36Kr, 1. Dezember 2026</a> &mdash; Headhunter, die kleine Rekrutierung, die Rollen auf Körperebene.</li>
  <li><a href="https://news.qq.com/rain/a/20261204A0CCF100" target="_blank" rel="noopener">Tencent News, 4. Dezember 2026</a> &mdash; die Anforderungen der Stellen, MiniMax' rein digitalen Zuschnitt, die F&amp;E-Budgets von Unitree und DEEP Robotics.</li>
  <li><a href="https://news.qq.com/rain/a/20261217A0A64D00" target="_blank" rel="noopener">Investment Circle via Tencent News, 17. Dezember 2026</a> &mdash; die Grid-Runde, Yu Taos Werdegang, die System-2-These.</li>
  <li><a href="https://finance.sina.com.cn/stock/t/2026-12-01/doc-inkarsvy7416016.shtml" target="_blank" rel="noopener">IT Home via Sina Finance, 1. Dezember 2026</a> &mdash; die beiden Finanzierungsrunden, die 615,5 Mrd. Yuan Post-Money, der neue Finanzchef.</li>
  <li><a href="http://m.toutiao.com/group/7715926341094359578/" target="_blank" rel="noopener">Huxiu, 6. Dezember 2026</a> &mdash; Roboterdemos von OpenAI, Anthropic und Google; Rekrutierung bei MiniMax und Moonshot.</li>
</ul>

<h2>Weitere Analysen</h2>
<ul>
  <li><a href="../china-winverse-ai-deepseek.html">Winverse AI: DeepSeek führt eine 40-Mio.-Seed für das Robotergehirn eines Ex-Tencent-Forschers (englisch)</a></li>
  <li><a href="china-llm-labs-physical-ai.html">Chinas LLM-Labore drängen in Physical AI</a></li>
  <li><a href="openai-robot-brain-china-startups.html">OpenAIs Robotergehirn kommt, Chinas Startups rechnen nach</a></li>
  <li><a href="unitree-cash-machine.html">Unitree, die Geldmaschine</a></li>
</ul>
"""

KO_BODY = """
<p>딥시크는 2025년 1월 R1 추론 모델로 프런티어 AI의 가격 기준을 다시 쓴 항저우 연구소다. 로봇을 만든 적은 없다. 지난 4개월 동안 중국 임바디드 AI(체화형 AI) 분야에서 가장 활발한 투자자 중 하나가 됐고, 12월에는 그 일을 할 사람을 뽑기 시작했다. 임바디드 AI는 용접 로봇팔부터 휴머노이드까지, 실제 기계 위에서 도는 모델을 가리키는 중국식 표현이다.</p>

<p>수표 세 장과 채용 페이지가 로봇 사업은 아니다. 다만 그 형태는 보여준다. 몸체, 월드모델, 플래너, 그리고 이제 팀. 중국 밖에서 이게 중요한 이유는 휴머노이드의 경쟁 질문이 "누가 더 좋은 기계를 만드나"에서 "누가 두뇌를 얼마에 공급하나"로 옮겨가고 있기 때문이다.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>시점</th><th>대상과 계층</th><th>딥시크의 위치</th></tr>
  </thead>
  <tbody>
    <tr><td>2026년 8월</td><td>유니트리(688836). 4족보행·휴머노이드. <em>몸체</em></td><td>상하이 STAR마켓 IPO 전략배정 93만3399주, 약 1억4100만 위안(약 2000만 달러). 공모 물량의 2.31%, 상장 후 0.23%, 36개월 보호예수</td></tr>
    <tr><td>2026년 10월</td><td>윈버스 AI(상하이 원위왈리). 월드모델·모델 가속. <em>두뇌</em></td><td>수천만 달러 시드 라운드 대표 투자, 투자 후 밸류 약 4억 달러(블룸버그 10월 12일). 12월 3일 공상변경 완료, 지분 1.2512%</td></tr>
    <tr><td>2026년 9~12월</td><td>리거완우(Grid Robotics, 베이징). 임바디드 System 2 파운데이션 모델·에이전트. <em>플래너</em></td><td>모노리스가 대표 투자한 1차 라운드에 세쿼이아차이나, 리미트다이내믹스와 함께 참여. 금액 비공개</td></tr>
  </tbody>
</table>
</div>

<h2>수표 세 장, 세 개의 계층</h2>

<p><strong>유니트리, 몸체.</strong> 유니트리는 4족보행과 휴머노이드로 중국 로봇의 대표 이미지가 된 항저우 기업이다. 올해 상하이 STAR마켓(나스닥을 모델로 한 하드테크 전문 게시판)에 상장했고, IPO에는 전략배정이 포함됐다. 공모가로 기업 파트너에게 떼어주는 물량으로, 단기 차익이 아니라 사업 관계를 전제로 36개월 보호예수가 붙는다.</p>

<p>딥시크 운영법인은 약 1억4100만 위안을 내고 93만3399주를 받았다. 공모 물량의 2.31%, 상장 후 지분 0.23%다. 여기에는 양해각서가 따라붙는다. 유니트리는 딥시크 모델을 자사 로봇에 통합하고 임바디드 시스템을 공동 개발한다. 딥시크는 범용 로봇이 필요할 때 유니트리 하드웨어를 우선 구매하고, 유니트리는 모델을 튜닝할 때 딥시크의 학습 서비스를 우선 쓴다. 딥시크는 모델 아키텍처와 학습 클러스터도 지원한다. 세 건 중 구매 조항이 붙은 유일한 계약이다.</p>

<p><strong>윈버스 AI, 월드모델.</strong> 2026년 후한이 세웠다. 스윈 트랜스포머 논문 공저자이자 칭화대 박사로, MSRA와 바이두를 거쳐 텐센트에서 훈위안의 비전-언어·임바디드 파운데이션 모델 팀을 이끌었다. 법인명은 상하이 원위왈리테크놀로지, 등록은 2026년 8월이다. 두 이름이 연결된 것은 10월 중순 회사가 'Winverse' 상표를 출원하면서다.</p>

<p>블룸버그는 10월 12일 딥시크가 수천만 달러 시드를 대표 투자하기로 했고 투자 후 밸류가 약 4억 달러이며 메이투안 룽주도 합류한다고 보도했다. 12월 3일 공상변경은 더 작고 문자적인 이야기를 남긴다. 딥시크 법인이 자본금 1억3789위안을 넣어 1.2512%를 가져갔고, 회사 자본금은 100만 위안에서 110만2000위안으로 늘었다. 중국의 자본금은 수표 금액이 아니다. 지분율이 수표다. 메이투안 룽주는 신규 주주 명단에 없었다.</p>

<p>윈버스는 공개 제품이 없다. 회사를 들여다본 사람들은 로봇이 아니라 모델 가속과 임바디드 월드모델, 즉 행동을 정하기 전에 물리적 장면의 다음 상태를 예측하는 계층을 만든다고 말한다.</p>

<p><strong>리거완우, 플래너.</strong> 2026년 9월 21일 베이징 하이뎬에 등록됐다. 창업자 위타오는 1997년생으로 안후이대 전자정보를 전공하고 2023년 중국과학기술대에서 강화학습과 멀티모달 모델로 박사 학위를 받았다. MSRA 인턴, 싱가포르국립대 방문을 거쳐 텐센트 '칭윈' 트랙에서 대규모 RL과 게임 에이전트를 했고, 2025년 초 리미트다이내믹스로 옮겨 휴머노이드 파운데이션 모델을 이끌었다.</p>

<p>그의 주장은 병목이 반사 계층이 아니라는 것이다. 임바디드 시스템은 보통 System 2(이해·계획), System 1(기술·동작 생성), System 0(저수준 제어)으로 나뉜다. 중국의 연구는 대부분 System 1 정책과 최근의 월드모델에 몰려 있었다. 리거완우는 System 2 중심 에이전트를 만든다. System 1 기술을 호출하거나 건너뛰고 System 0을 직접 구동하며, 경우에 따라 코드를 써서 기계를 제어한다. 11월 'Agentic Robotics' 논문이 이 논리를 정리했다.</p>

<p>1차 라운드는 차오시가 세운 모노리스가 대표 투자했고 딥시크, 세쿼이아차이나(홍산), 리미트다이내믹스가 참여했다. 금액은 공개되지 않았다. 팀 상당수는 키미, 큐원, 텐센트 훈위안의 파운데이션 모델 조직 출신이다.</p>

<p>세 건을 겹쳐 보면 하드웨어, 월드모델, 의사결정 계층이 된다. 어느 것도 경영권 지분은 아니다. 모두 논문으로는 얻을 수 없는 정보와 우선 접근권을 사는 것이다.</p>

<h2>모델 연구소가 하드웨어에 손을 대는 이유</h2>

<p>량원펑 딥시크 창업자는 2026년 5월 투자자 간담회에서 도착점을 이렇게 그렸다. 언어모델, 사고사슬(CoT), 에이전트, 지속 학습과 자기 개선, 그리고 임바디드 AI. "우리에게 종착점은 아마 임바디드일 것"이라고 말했다. 중국 매체가 그 뒤로 계속 인용하는 문장이다.</p>

<p>돈이 걸림돌은 아니다. 2026년 두 차례 라운드로 1차 약 510억 위안, 2차 1000억~1055억 위안을 조달해 11월 투자 후 밸류가 약 6155억 위안(약 860억 달러)에 이르렀다는 보도가 있다. 누적 조달은 1500억 위안(약 210억 달러)을 넘는다. 하이라이트캐피탈 파트너 출신 옌원타오가 CFO로 합류했다. 회사가 확인한 수치는 아니다.</p>

<p>전략은 단순하다. 프런티어 연구소의 강점은 두뇌다. 방을 읽고 지시를 이해해 다음 행동을 정하는 모델. 로봇 회사들은 인터페이스를 열지 않고, 남의 스택을 통합하는 일은 느리고 비싸다. 36Kr가 인용한 업계 관계자는 "외부 로봇사와 협업하면 많은 인터페이스가 닫혀 있어 비용이 크고, 몸체 위탁생산은 진입장벽이 낮다"고 말했다. 투자자의 표현은 "모델 회사가 몸체를 원하면 사거나 제휴한다"다.</p>

<p>시점이 급함을 설명한다. 2026년 OpenAI, Anthropic, 구글은 범용 모델이 로봇을 조작하는 장면을 보여줬고 일부 평가에서는 조작용으로 따로 학습한 모델을 앞섰다. 범용 모델이 격차를 좁히면 독립 '로봇 두뇌' 스타트업의 가치는 내려가고 프런티어 모델을 가진 연구소의 가치는 올라간다. 중국 휴머노이드 밸류에이션은 반대 가정 위에 서 있다.</p>

<p>로봇 회사 안에서도 같은 논리가 반대로 작동한다. 유니트리는 IPO 자금의 절반 가까이를 모델 연구에 넣고 WMA(월드-행동)와 VLA(비전-언어-행동) 두 노선을 간다. 9월에는 UnifoLM-WLA-1.0을 업그레이드해 오픈소스로 공개했다. STAR마켓 상장을 추진하는 딥로보틱스는 25억 위안 조달액의 약 90%를 로봇 두뇌 기술에 투입할 계획이다. 양쪽이 가운데로 걸어오고 있다. 오늘은 파트너십, 나중에는 충돌이다.</p>

<h2>채용 공고가 실제로 요구하는 것</h2>

<p>11월 중순 헤드헌터를 통해 소문이 돌았다. 딥시크가 임바디드 AI 인재를 뽑고 있고, "모델뿐 아니라 몸체 레벨 직무도 있다"는 것이었다. 규모는 작았다. 인턴과 배경이 좋은 신입·캠퍼스 채용이 중심이었고, 한 지원자는 "대규모 학습을 돌려본 사람을 원한다"는 말을 들었다. 정확한 채용 인원은 확인되지 않았다.</p>

<p>12월 1일 공고는 회사 자체 사이트에 올라왔다. 칩·보안·게임·임바디드를 아우르는 '에이전트 데이터 전략 엔지니어', 데이터·알고리즘·임바디드를 맡는 '멀티모달 이해 연구원', 그리고 이후 보도에 따르면 로봇 운동제어, 임바디드 모델 학습, 시뮬레이션 환경, 실기체 실험을 맡는 '임바디드 AI R&amp;D 엔지니어'와 피지컬 AI 인턴십이 포함됐다. 제품 직무 하나는 임바디드 모델이 범위다.</p>

<p>직함보다 요건이 더 많은 것을 말해준다. 지원자는 시뮬레이션과 실제 하드웨어에서 범용 임바디드 에이전트를 만들고 운영해야 한다. MuJoCo, Isaac Sim 같은 시뮬레이터로 다양한 상호작용 데이터를 생성하고, 운동제어를 이해해 시뮬레이션과 실기의 실패 원인을 구분하며, 사람 영상과 모션캡처, 로봇 궤적에서 데이터 파이프라인을 만들어야 한다. 기계 트랙은 구조 설계와 CAD·CAE, 그리고 RoboMaster 같은 대회 경험을 요구한다.</p>

<p>연구 메모가 아니다. 데이터를 만들고, 학습하고, 기계에서 검증해야 하는 작은 팀의 구축 목록이다. 공개된 범위에서는 동종사보다 앞선다. 12월 초 미니맥스의 임바디드 알고리즘 직무는 검증을 디지털 환경에서 한다고 명시했고, 문샷은 내부 추천으로 후보자를 접촉하고 있으며, 제푸(스텝펀)는 임바디드·로봇 전문가를 공고했다. 로봇 몸체와 기계 설계를 언급한 곳은 딥시크뿐이다.</p>

<p>단서는 모든 채용 페이지에 붙는 것이다. 의도는 제품이 아니다. 확정된 팀 규모도, 하드웨어 계획도, 유니트리 양해각서 외에 이름이 붙은 로봇도 없다. 다만 채용의 모양은 모델 연구팀이 아니라 데이터·시뮬레이션·제어·하드웨어를 묶은 시스템 팀에 가깝다.</p>

<h2>무엇이 증거가 될까</h2>

<ul>
  <li><strong>현장 통합.</strong> 데모 영상이 아니라 고객 현장에서 딥시크 모델을 돌리는 유니트리 하드웨어.</li>
  <li><strong>행동 출력.</strong> 로봇에 관한 텍스트나 영상이 아니라 모터 명령 또는 VLA 가중치를 내놓는 모델 공개.</li>
  <li><strong>조달.</strong> 로봇팔, 휴머노이드, 모션캡처 장비를 수량으로 사는 것은 공고보다 위조하기 어렵다. 량원펑은 로봇 회사뿐 아니라 서보모터 업체도 만난 것으로 전해졌다.</li>
  <li><strong>네 번째 수표, 이번엔 부품.</strong> 손, 감속기, 액추에이터. 능력이 아니라 원가에 관심이 있다는 신호다.</li>
  <li><strong>가격.</strong> 프런티어 연구소가 쓸 만한 로봇 파운데이션 모델을 무료로 풀면 독립 두뇌 스타트업, 그중 딥시크 포트폴리오 두 곳의 가치도 통합과 데이터 쪽으로 다시 매겨진다.</li>
</ul>

<p>약세 논리는 데이터이고, 딥시크만의 문제가 아니다. 퉁지대 리왕밍후이 부교수는 차이신 과학기술 매체에 인터넷 텍스트는 대규모로 긁을 수 있지만 물리적 상호작용 데이터는 싸게 복제할 수 없다고 말했다. 물건을 집거나 조립하는 일에는 인지, 판단, 제어, 피드백이 얽혀 있고 파라미터와 연산을 늘린다고 능력이 자동으로 생기지 않는다. 실제 시나리오와 학습, 배포, 반복의 루프를 먼저 만드는 쪽이 이긴다.</p>

<p>그것은 하드웨어 접근권을 갖는 것, 즉 유니트리 양해각서의 논리이고, 실제 기계로 실험할 팀을 갖는 것, 즉 채용 공고의 논리다. 이기는 논리는 아니다. 딥시크는 이제 몸체와 월드모델과 플래너를 샀다. 아직 사지 않은 것은 작동하는 로봇이다.</p>

<h2>출처</h2>
<ul>
  <li><a href="https://36kr.com/p/4104847300019720" target="_blank" rel="noopener">36Kr, 2026년 12월 9일</a> &mdash; 세 건의 딜, 12월 3일 공상변경, 1.2512% 지분, 메이투안 룽주 관련.</li>
  <li><a href="https://stcn.com/article/detail/4370387.html" target="_blank" rel="noopener">증권시보, 2026년 12월 7일</a> &mdash; 유니트리 배정 수치와 12월 1일 채용 공고.</li>
  <li><a href="https://m.36kr.com/p/4093450943382281" target="_blank" rel="noopener">36Kr, 2026년 12월 1일</a> &mdash; 헤드헌터, 소규모 채용, 몸체 레벨 직무.</li>
  <li><a href="https://news.qq.com/rain/a/20261204A0CCF100" target="_blank" rel="noopener">텐센트뉴스, 2026년 12월 4일</a> &mdash; 직무 요건, 미니맥스의 디지털 환경 한정, 유니트리·딥로보틱스 연구개발 예산.</li>
  <li><a href="https://news.qq.com/rain/a/20261217A0A64D00" target="_blank" rel="noopener">투자계 via 텐센트뉴스, 2026년 12월 17일</a> &mdash; 리거완우 라운드, 위타오 이력, System 2 논리.</li>
  <li><a href="https://finance.sina.com.cn/stock/t/2026-12-01/doc-inkarsvy7416016.shtml" target="_blank" rel="noopener">IT즈자 via 신랑재경, 2026년 12월 1일</a> &mdash; 두 차례 라운드, 6155억 위안 밸류, 새 CFO.</li>
  <li><a href="http://m.toutiao.com/group/7715926341094359578/" target="_blank" rel="noopener">후슈, 2026년 12월 6일</a> &mdash; OpenAI·Anthropic·구글의 로봇 시연, 미니맥스·문샷 채용.</li>
</ul>

<h2>관련 분석</h2>
<ul>
  <li><a href="china-winverse-ai-deepseek.html">윈버스 AI: 딥시크, 전 텐센트 과학자의 로봇 두뇌에 4000만 달러 시드 주도</a></li>
  <li><a href="china-llm-labs-physical-ai.html">중국 LLM 연구소들이 피지컬 AI로 이동한다</a></li>
  <li><a href="openai-robot-brain-china-startups.html">오픈AI의 로봇 두뇌, 중국 스타트업이 셈을 시작했다</a></li>
  <li><a href="unitree-cash-machine.html">유니트리, 현금 기계</a></li>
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