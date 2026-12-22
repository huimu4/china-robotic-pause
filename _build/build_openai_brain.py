# -*- coding: utf-8 -*-
"""Build the trilingual page: OpenAI's robot brain / China's embodied startups."""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "openai-robot-brain-china-startups"
IMG = "assets/products/openai-robot-brain.webp"
DATE = "2026-12-22"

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

# ---------------------------------------------------------------- metadata
META = {
    "en": {
        "lang": "en",
        "title": "OpenAI's robot brain arrives, and China's startups do the math",
        "desc": "GPT-6.3 Astra, Skydive and GPT-Ada put a general model inside real robots. Chinese founders and media are split on whether the robot brain is a commodity.",
        "h1": "OpenAI's robot brain arrives, and China's startups do the math",
        "kicker": "Analysis &middot; December 22, 2026",
        "standfirst": "Ten days of releases took a general model from 45.6% to 67.8% on real hardware, and turned a two-year argument about robot brains into a pricing question. China's founders answered in public, and not with one voice.",
        "alt": "A chrome humanoid robot in a dark lab with a glowing neural network descending into its head",
        "caption": "Illustration. Between December 11 and 21, a general-purpose model moved from a launch note with no robotics claims to a partner programme with a real-time robotics API.",
    },
    "de": {
        "lang": "de",
        "title": "OpenAIs Robotergehirn ist da, Chinas Startups rechnen nach",
        "desc": "GPT-6.3 Astra, Skydive und GPT-Ada bringen ein Generalmodell in echte Roboter. Chinesische Gründer und Medien streiten, ob das Robotergehirn zur Ware wird.",
        "h1": "OpenAIs Robotergehirn ist da, Chinas Startups rechnen nach",
        "kicker": "Analyse &middot; 22. Dezember 2026",
        "standfirst": "Zehn Tage Produktver&ouml;ffentlichungen haben ein Generalmodell auf echter Hardware von 45,6 auf 67,8 Prozent gebracht &mdash; und aus einer Grundsatzdebatte &uuml;ber Robotergehirne eine Preisfrage gemacht. Chinas Gr&uuml;nder antworten &ouml;ffentlich, und nicht mit einer Stimme.",
        "alt": "Ein chromgl&auml;nzender humanoider Roboter in einem dunklen Labor, ein leuchtendes neuronales Netz senkt sich in seinen Kopf",
        "caption": "Illustration. Zwischen dem 11. und 21. Dezember wurde aus einem Launch-Text ohne Robotik-Behauptung ein Partnerprogramm mit Echtzeit-Robotik-API.",
    },
    "ko": {
        "lang": "ko",
        "title": "오픈AI의 로봇 두뇌, 중국 스타트업이 셈을 시작했다",
        "desc": "GPT-6.3 Astra와 Skydive, GPT-Ada가 범용 모델을 실제 로봇에 넣었다. 중국 창업자와 매체는 로봇 두뇌가 범용재가 됐는지를 두고 갈린다.",
        "h1": "오픈AI의 로봇 두뇌, 중국 스타트업이 셈을 시작했다",
        "kicker": "분석 &middot; 2026년 12월 22일",
        "standfirst": "열흘 남짓의 발표로 범용 모델은 실제 하드웨어에서 45.6%에서 67.8%로 올라섰고, 2년짜리 논쟁은 가격 문제로 바뀌었다. 중국 창업자들의 답은 공개적이었지만 한 목소리는 아니었다.",
        "alt": "어두운 실험실의 크롬 휴머노이드 로봇과 머리로 내려오는 발광 신경망",
        "caption": "삽화. 12월 11일부터 21일 사이, 로봇 언급이 없던 발표문은 실시간 로보틱스 API를 내건 파트너 프로그램이 되었다.",
    },
}

PRIMARY = {"en": "body", "de": "../body", "ko": "../body"}

# ---------------------------------------------------------------- body: EN
EN_BODY = """
<p>OpenAI spent three months saying that GPT-6 Astra was not a robotics model. On December 21 it stopped saying it. The Voyager programme opened with GPT-Ada &mdash; a model presented as a chip-design and engineering system &mdash; and one line that mattered more than any benchmark: partners that build or use robots get a real-time robotics API.</p>

<p>By then the argument had already been had in public, in Chinese. Between December 11 and 21, GPT-6.3 Astra, the Skydive desktop tool, GPT-Live-1.2 and finally GPT-Ada turned a two-year dispute &mdash; can a general model drive a robot body &mdash; into a spreadsheet of success rates. Southern Metropolis Daily, Caixin, 36Kr, Sina Finance and at least five brokerage research desks ran the same exercise in the same week: score the model on real hardware, then reprice every company whose pitch began with "we build the robot brain".</p>

<h2>What OpenAI actually put on the table</h2>

<p>OpenAI's launch note for GPT-6.3 Astra makes no robotics claim at all. The headline feature is native audio and video: video enters the model as tokens rather than as extracted frames, and it can re-read short segments at a higher frame rate. That happens to be exactly the input a camera-driven arm produces, which is why three outside labs had it on hardware within 48 hours.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>Date</th><th>Release</th><th>What changed for robots</th></tr>
  </thead>
  <tbody>
    <tr><td>Sep 3</td><td>GPT-6 Astra</td><td>Launch note never mentions robots; XDOF's Ember-0 scores it at 19.6% on 16 two-arm tasks</td></tr>
    <tr><td>Nov 17</td><td>GPT-6.2 Astra</td><td>Ember-0 rises to 41.2%; mean prediction latency falls from 15 s to 10.2 s</td></tr>
    <tr><td>Dec 11</td><td>GPT-6.3 Astra</td><td>Native audio and video as tokens; 67.8% full-task success on CurrentDojo, 96 on AA-Robotics</td></tr>
    <tr><td>Dec 14</td><td>Skydive</td><td>Desktop control at up to 26&times; previous response speed; developers wire it to robot arms within a day</td></tr>
    <tr><td>Dec 18</td><td>GPT-Live-1.2</td><td>Full-duplex audio and video, so the model watches while it talks</td></tr>
    <tr><td>Dec 21</td><td>Voyager / GPT-Ada</td><td>Partner-only access, 50 internal robot tasks, a real-time robotics API</td></tr>
  </tbody>
</table>
</div>

<p>The most quoted result is CurrentDojo, published by Current Robotics, because it spans four bodies and 18 tasks and reports per-body scores instead of a single headline number.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>Body (tasks)</th><th>GPT-6.3 Astra</th><th>GPT-6.2 Astra</th><th>Gemini 4 Neon</th><th>Claude Fable 5.2</th></tr>
  </thead>
  <tbody>
    <tr><td>Unitree G1 humanoid (3)</td><td>66.7%</td><td>60.0%</td><td>13.3%</td><td>6.7%</td></tr>
    <tr><td>Wuji hand, 20 joints (3)</td><td>86.7%</td><td>66.7%</td><td>33.3%</td><td>20.0%</td></tr>
    <tr><td>Mobile two-arm YAM (4)</td><td>75.0%</td><td>60.0%</td><td>45.0%</td><td>50.0%</td></tr>
    <tr><td>Fixed two-arm YAM (8)</td><td>57.5%</td><td>25.0%</td><td>37.5%</td><td>26.3%</td></tr>
    <tr><td>All 18 tasks</td><td>67.8%</td><td>45.6%</td><td>34.4%</td><td>27.2%</td></tr>
  </tbody>
</table>
</div>

<p><em>Full-task success, zero-shot, no robot-specific fine-tuning. Source: Current Robotics, December 2026.</em></p>

<p>Read the rows, not the total. On the Unitree G1 the new model added 6.7 points over its predecessor; on the fixed two-arm rig it more than doubled. Almost all of the gain sits in the part of the stack that plans, not the part that touches: Current Robotics found pick-up success on the G1 ranged from 100% for Astra 6.3 to 25% for Claude Fable 5.2, while on the fixed arms the best and worst models were 7.7 points apart. Two legs are where general models currently separate from one another.</p>

<p>Two numbers decide whether this is a product or a demo, and Chinese operators quote both. Average time per model call fell from 13.08 to 8.17 seconds, and on the dexterous hand from 42.5 to 6.35 seconds. Cost per trial rose from $4.03 to $7.27 &mdash; faster, and more expensive. At $8 per million input tokens and $40 per million output tokens, unchanged from the previous release, a plant running thousands of attempts a day is buying inference by the hour, not a licence.</p>

<p>Mecka's WetLabs suite supplies the caveat. On a two-arm rig with parallel grippers Astra 6.3 reached 66.7%, up from 46.1%. On a Dexmate Vega humanoid with Sharpa hands, run on vision alone with touch sensing switched off, it reached 20%, up from 14.4% &mdash; and refused 13 of 20 attempts at a tube-transfer task on biosecurity grounds. The distance between 67% and 20% is the distance between a benchmark and a production line.</p>

<h2>In China the launch was read as an audit</h2>

<p>The first reaction came from people whose job is to ship. Tang Jian, chief technology officer of the Beijing Humanoid Robot Innovation Centre, told Southern Metropolis Daily on December 21 that watching Astra 6.3 improve was "a mix of joy and worry": a small version bump, and the pressure was visible. His bill of particulars: a simple tabletop task costs the model $2 to $16; long-horizon and object-moving tasks still fail often; and the model has no force or tactile channel, so it stops when the camera says the task is done, even when it is not.</p>

<p>Xiong Youjun, the centre's chief executive, named the fear directly &mdash; that Astra will "eat" the companies building robot brains &mdash; and then argued it down: Astra "represents one approach, and its results are not that good". Asked whether his own team should wait for the frontier labs to finish the job, he gave the line that best summarises the Chinese position: "We have no choice but to go all in."</p>

<p>The sceptics are just as specific. Wang He of Galbot says the Astra path is not how embodied AI should land, because a model without a fast system runs slowly and expensively and ends up as a scheduler rather than a controller &mdash; "you cannot ask Einstein to reason his way through pouring someone a glass of water". Lv Yao of Guangxiang Technology argues general models will never reach the bottom layer, because that layer is defined by real-time deadline, takt, precision, safety and cost. Shang Yangxing of Bridge Numerics expects a middle layer to survive: vertical skills that the big model calls the way it calls an app.</p>

<p>The most honest data point came from the company with the most to lose. AgiBot's Peng Zhihui told Caixin that the agent his team demonstrated in October &mdash; a robot that re-plans after losing a joint, writes its own code and retrains &mdash; is built on top of Astra-class general models. AgiBot then moved its public argument away from the brain and toward the body and the deployment, with 30% of R&amp;D on hardware and 70% on intelligence. The company most exposed to a commoditised brain is also the one shipping the most units.</p>

<p>Unitree's Wang Xingxing has been the loudest optimist, moving his "GPT moment" forecast earlier all year and telling a partner event in October that GPT-7 could "pierce physical AI" outright. It is worth remembering what Unitree sells: the body that Astra drove in his demo. Its incentive is not a brain startup's incentive.</p>

<h2>If the brain becomes an API, where does the money go?</h2>

<p>Sell-side research reached the same conclusion from the numbers. Longhua Securities wrote on December 15 that general models are converging on the role of the robot brain, that standardisation compresses the premium previously earned by algorithm companies, and that value is migrating toward physical execution and sensing &mdash; dexterous hands first, then force and tactile sensing, then integrated joints. CITIC reads the same evidence more narrowly: the upgrade mainly strengthens the slow, deliberative layer of scene understanding and task planning, while contact events such as a slipping grip still depend on tactile data from external sensors.</p>

<p>That reading explains the odd shape of the week's trading. The same notes that declared the brain layer commoditised recommended buying harmonic drives, ball screws, joint modules and force sensors &mdash; Sanhua, Tuopu, Leaderdrive, Hengli, Wuzhou Xinchun and a dozen others. If intelligence converges onto a handful of APIs, the differentiator becomes the body, the bill of materials and the takt time, which is the part of the stack China already owns.</p>

<p>The counter-bet is alive and expensive. On December 16 Physical Intelligence closed more than $1.5 billion at a $20.6 billion valuation &mdash; with OpenAI among its early investors &mdash; on the premise that the physical world needs a foundation model of its own. Figure dropped OpenAI in early 2025 to build one internally. Both are wagers that the brain does not commoditise, and both now compete against the lab that supplies the alternative.</p>

<h2>The test that survives the argument</h2>

<p>In the primary market the question changed before the models did. Wang Sheng, a partner at Inno Angel Fund, told Southern Metropolis Daily that since the second half of 2026 investors stopped buying the size-of-the-opportunity story and started asking whether a robot holds takt time on a real line: "Stop telling me about a thousand industries. Land one. Can it work? Can it create value?"</p>

<p>The deployments that answer him are unglamorous and measurable. AgiBot's G2 works inside Longqi's handset factory as what the company calls a regular employee, matching a 20-second line takt at better than 99.5% success and 310 units an hour. State Grid's April 2026 plan covers roughly 8,500 embodied devices and about RMB 6.8 billion. Unitree's inspection robots replace more than 120 manual rounds a year at a single substation. On volume, Counterpoint puts Q3 2026 humanoids above 16,000 units and the nine-month total above 38,000, led by AgiBot, Unitree and UBTech; IDC counts close to 25,000 units in the first half, up 432% year on year, with Chinese vendors above 95% of the total.</p>

<p>Three things to watch from here. The price of Voyager: OpenAI has published none, and Axios reports discussions of nine-figure partnerships, more than most humanoid startups have raised in total. The independence of the benchmarks: every GPT-Ada robotics result so far is OpenAI's own. And the Chinese response: DeepSeek, MiniMax, Moonshot, Zhipu and StepFun are all hiring for embodied roles, per 36Kr, and DeepSeek has reportedly taken stakes in Unitree and in a world-model startup.</p>

<p>The strategic question for a Chinese embodied startup is no longer whether a general model can drive its hardware. It can, at 67.8% across 18 tasks, for $7.27 a try. The question is what the company sells once the thing that used to be its moat arrives as an API with a price list &mdash; and whether that answer survives a line running at a 20-second takt.</p>

<h2>Sources</h2>
<ul>
  <li><a href="http://news.qq.com/rain/a/20261221A04OT700" target="_blank" rel="noopener">Southern Metropolis Daily via Tencent News, 21 December 2026</a> &mdash; Tang Jian's 96 vs 79 comparison and $2&ndash;16 per-task cost; Xiong Youjun's "all in"; Wang Sheng on what investors now ask.</li>
  <li><a href="https://finance.sina.com.cn/roll/2026-12-17/doc-inkemupz0367627.shtml" target="_blank" rel="noopener">Sina Finance, 17 December 2026</a> &mdash; Wang He and Lv Yao on the limits of the general-model path; the robotics team reorganisation; DeepSeek's stakes.</li>
  <li><a href="https://36kr.com/p/4113028133754504" target="_blank" rel="noopener">36Kr, 15 December 2026</a> &mdash; the two 100-day windows around 3 September; the embodied hiring race across Chinese model labs.</li>
  <li><a href="https://weekly.caixin.com/2026-11-14/102504772.html" target="_blank" rel="noopener">Caixin Weekly, 14 November 2026</a> &mdash; Peng Zhihui on building an agent on Astra-class models; Shang Yangxing on the middle layer.</li>
  <li><a href="https://www.humanoidsdaily.com/news/gpt-6-3-astra-robotics-currentdojo-humanoid-dexterous-hands" target="_blank" rel="noopener">Humanoids Daily, 15 December 2026</a> &mdash; CurrentDojo per-body results, Mecka's WetLabs run, Artificial Analysis AA-Robotics v0.1.</li>
  <li><a href="https://www.humanoidmegahub.com/news/openai-voyager-robotics" target="_blank" rel="noopener">HumanoidMegaHub, 21 December 2026</a> &mdash; the Voyager programme, the real-time robotics API, Axios reporting on nine-figure deals.</li>
  <li><a href="https://finance.sina.com.cn/roll/2026-12-22/doc-inkeypit7277916.shtml" target="_blank" rel="noopener">21st Century Business Herald via Sina, 22 December 2026</a> &mdash; GPT-Ada's piano and 64-bit RISC-V demonstrations.</li>
  <li><a href="https://wap.hibor.com.cn/data/ee0315e9b4c1fecb461853c24a0dfe24.html" target="_blank" rel="noopener">Longhua Securities note, 16 December 2026</a> &mdash; "brain" convergence and the migration of value to hands, force sensing and joints.</li>
  <li><a href="https://www.sfccn.com/2026/12-16/1MMDE1MjBfMjM0MDY1Mg.html" target="_blank" rel="noopener">Southern Finance / 21 Caijing, 16 December 2026</a> &mdash; CITIC's System 2 reading; shipment forecasts; State Grid and Longqi deployment data.</li>
</ul>

<h2>Related analysis</h2>
<ul>
  <li><a href="china-llm-labs-physical-ai.html">From tokens to torque: China's model labs enter physical AI</a></li>
  <li><a href="china-humanoid-supply-chain.html">The humanoid supply chain, layer by layer</a></li>
  <li><a href="agibot-vs-unitree-humanoid-showdown.html">AgiBot vs Unitree: the shipment fight behind the hype</a></li>
  <li><a href="china-robotics-week-dec-11-15.html">A car brand, a bionic face and a sub-second brain: China's robot week</a></li>
</ul>
"""

# ---------------------------------------------------------------- body: DE
DE_BODY = """
<p>Drei Monate lang hat OpenAI betont, GPT-6 Astra sei kein Robotikmodell. Am 21. Dezember hat das Unternehmen damit aufgeh&ouml;rt. Das Programm Voyager startete mit GPT-Ada &mdash; pr&auml;sentiert als System f&uuml;r Chipdesign und Engineering &mdash; und mit einem Satz, der mehr z&auml;hlt als jeder Benchmark: Partner, die Roboter bauen oder einsetzen, erhalten eine Echtzeit-Robotik-API.</p>

<p>Zu diesem Zeitpunkt war die Debatte l&auml;ngst &ouml;ffentlich gef&uuml;hrt worden, auf Chinesisch. Zwischen dem 11. und dem 21. Dezember verwandelten GPT-6.3 Astra, das Desktop-Werkzeug Skydive, GPT-Live-1.2 und schlie&szlig;lich GPT-Ada einen zwei Jahre alten Streit &mdash; kann ein Generalmodell einen Roboterk&ouml;rper steuern &mdash; in eine Tabelle mit Erfolgsquoten. Southern Metropolis Daily, Caixin, 36Kr, Sina Finance und mindestens f&uuml;nf Research-Abteilungen von Brokern fuhren in derselben Woche dieselbe &Uuml;bung: das Modell auf echter Hardware bewerten und dann jedes Unternehmen neu bepreisen, dessen Pitch mit "wir bauen das Robotergehirn" begann.</p>

<h2>Was OpenAI tats&auml;chlich auf den Tisch gelegt hat</h2>

<p>Der Launch-Text zu GPT-6.3 Astra erhebt keinerlei Robotik-Anspruch. Das Kernmerkmal ist natives Audio und Video: Videomaterial geht als Token ins Modell, nicht als extrahierte Einzelbilder, und kurze Abschnitte lassen sich mit h&ouml;herer Bildrate erneut lesen. Genau das ist der Input, den ein kameragef&uuml;hrter Arm produziert &mdash; weshalb drei externe Labore das Modell innerhalb von 48 Stunden auf Hardware laufen lie&szlig;en.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>Datum</th><th>Release</th><th>Was sich f&uuml;r Roboter &auml;nderte</th></tr>
  </thead>
  <tbody>
    <tr><td>3. Sep.</td><td>GPT-6 Astra</td><td>Launch-Text erw&auml;hnt Roboter nicht; Ember-0 von XDOF misst 19,6% bei 16 Zweiarm-Aufgaben</td></tr>
    <tr><td>17. Nov.</td><td>GPT-6.2 Astra</td><td>Ember-0 steigt auf 41,2%; mittlere Latenz f&auml;llt von 15 auf 10,2 Sekunden</td></tr>
    <tr><td>11. Dez.</td><td>GPT-6.3 Astra</td><td>Natives Audio und Video als Token; 67,8% volle Task-Erfolge in CurrentDojo, 96 in AA-Robotics</td></tr>
    <tr><td>14. Dez.</td><td>Skydive</td><td>Desktop-Steuerung mit bis zu 26-facher Antwortgeschwindigkeit; Entwickler h&auml;ngen sie binnen eines Tages an Roboterarme</td></tr>
    <tr><td>18. Dez.</td><td>GPT-Live-1.2</td><td>Voll-duplexf&auml;higes Audio und Video &mdash; das Modell sieht zu, w&auml;hrend es spricht</td></tr>
    <tr><td>21. Dez.</td><td>Voyager / GPT-Ada</td><td>Zugang nur f&uuml;r Partner, 50 interne Roboteraufgaben, eine Echtzeit-Robotik-API</td></tr>
  </tbody>
</table>
</div>

<p>Das meistzitierte Ergebnis ist CurrentDojo von Current Robotics, weil es vier K&ouml;rper und 18 Aufgaben abdeckt und pro K&ouml;rper ausweist statt einer Kopfzahl.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>K&ouml;rper (Aufgaben)</th><th>GPT-6.3 Astra</th><th>GPT-6.2 Astra</th><th>Gemini 4 Neon</th><th>Claude Fable 5.2</th></tr>
  </thead>
  <tbody>
    <tr><td>Unitree G1, humanoide Basis (3)</td><td>66,7%</td><td>60,0%</td><td>13,3%</td><td>6,7%</td></tr>
    <tr><td>Wuji-Hand, 20 Gelenke (3)</td><td>86,7%</td><td>66,7%</td><td>33,3%</td><td>20,0%</td></tr>
    <tr><td>Mobile Zweiarm-YAM (4)</td><td>75,0%</td><td>60,0%</td><td>45,0%</td><td>50,0%</td></tr>
    <tr><td>Station&auml;res Zweiarm-YAM (8)</td><td>57,5%</td><td>25,0%</td><td>37,5%</td><td>26,3%</td></tr>
    <tr><td>Alle 18 Aufgaben</td><td>67,8%</td><td>45,6%</td><td>34,4%</td><td>27,2%</td></tr>
  </tbody>
</table>
</div>

<p><em>Volle Task-Erfolge, Zero-Shot, ohne robotterspezifisches Finetuning. Quelle: Current Robotics, Dezember 2026.</em></p>

<p>Man muss die Zeilen lesen, nicht die Summe. Auf dem Unitree G1 legte das neue Modell 6,7 Punkte zu, auf dem station&auml;ren Zweiarm-Pr&uuml;fstand mehr als das Doppelte. Fast der gesamte Gewinn liegt in dem Teil des Stacks, der plant, nicht in dem, der ber&uuml;hrt: Current Robotics fand beim Greifen auf dem G1 eine Spanne von 100% f&uuml;r Astra 6.3 bis 25% f&uuml;r Claude Fable 5.2, w&auml;hrend auf den festen Armen zwischen bestem und schlechtestem Modell nur 7,7 Punkte lagen. Auf zwei Beinen trennt sich derzeit, wer vorn liegt.</p>

<p>Zwei Zahlen entscheiden, ob das Produkt oder Demo ist, und chinesische Betreiber zitieren beide. Die mittlere Zeit pro Modellaufruf fiel von 13,08 auf 8,17 Sekunden, bei der taktilen Hand von 42,5 auf 6,35 Sekunden. Die Kosten pro Versuch stiegen von 4,03 auf 7,27 Dollar &mdash; schneller, aber teurer. Bei 8 Dollar pro Million Input-Token und 40 Dollar pro Million Output-Token, unver&auml;ndert zur Vorversion, kauft ein Werk mit Tausenden Versuchen pro Tag Inferenz nach Stunden, keine Lizenz.</p>

<p>Meckas WetLabs-Suite liefert den Vorbehalt. Auf einem Zweiarm-Aufbau mit Parallelgreifern erreichte Astra 6.3 66,7%, vorher 46,1%. Auf einem Dexmate-Vega-Humanoiden mit Sharpa-H&auml;nden, nur mit Vision und abgeschalteter Taktilsensorik, waren es 20% statt 14,4% &mdash; und das Modell verweigerte 13 von 20 Versuchen einer Rohrtransfer-Aufgabe aus Biosicherheitsgr&uuml;nden. Zwischen 67% und 20% liegt die Strecke zwischen Benchmark und Fertigungslinie.</p>

<h2>In China wurde der Launch als Pr&uuml;fung gelesen</h2>

<p>Die erste Reaktion kam von Leuten, deren Aufgabe Lieferung ist. Tang Jian, CTO des Beijing Humanoid Robot Innovation Centre, sagte am 21. Dezember der Southern Metropolis Daily, der Blick auf Astra 6.3 sei "eine Mischung aus Freude und Sorge": ein kleines Versionsupdate, und der Druck ist sichtbar. Seine Einw&auml;nde: eine einfache Tischaufgabe kostet das Modell 2 bis 16 Dollar; langhorizontige Aufgaben und das Bewegen von Objekten scheitern weiterhin oft; und dem Modell fehlt ein Kraft- und Taktilkanal, also h&ouml;rt es auf, wenn die Kamera den Erfolg meldet &mdash; auch wenn keiner vorliegt.</p>

<p>Xiong Youjun, CEO des Zentrums, benannte die Angst direkt &mdash; Astra k&ouml;nne die Firmen "auffressen", die Robotergehirne bauen &mdash; und widersprach dann: Astra "steht f&uuml;r einen Ansatz, und die Ergebnisse sind nicht so gut". Auf die Frage, ob sein Team auf die Frontier-Labore warten solle, sagte er den Satz, der die chinesische Position am besten zusammenfasst: "Wir haben keine Wahl, wir gehen All in."</p>

<p>Die Skeptiker sind ebenso konkret. Wang He von Galbot h&auml;lt den Astra-Pfad f&uuml;r den falschen Weg, weil ein Modell ohne schnelles System langsam und teuer l&auml;uft und am Ende ein Disponent bleibt, kein Regler &mdash; "man kann Einstein nicht durch Denken beibringen, jemandem ein Glas Wasser einzugie&szlig;en". Lv Yao von Guangxiang Technology argumentiert, Generalmodelle w&uuml;rden die unterste Ebene nie erreichen, weil diese Ebene durch Echtzeit-Deadline, Takt, Pr&auml;zision, Sicherheit und Kosten definiert ist. Shang Yangxing von Bridge Numerics erwartet eine &uuml;berlebende Mittelschicht: vertikale F&auml;higkeiten, die das gro&szlig;e Modell aufruft wie eine App.</p>

<p>Der ehrlichste Datenpunkt kam von dem Unternehmen mit dem gr&ouml;&szlig;ten Risiko. AgiBots Peng Zhihui sagte Caixin, der im Oktober gezeigte Agent &mdash; ein Roboter, der nach dem Verlust eines Gelenks neu plant, eigenen Code schreibt und nachtrainiert &mdash; stehe auf Generalmodellen der Astra-Klasse. AgiBot verlagerte seine &ouml;ffentliche Argumentation danach vom Gehirn auf den K&ouml;rper und den Einsatz: 30% der F&amp;E arbeiten an der Hardware, 70% an der Intelligenz. Das Unternehmen, das am st&auml;rksten von einem zur Ware gewordenen Gehirn betroffen w&auml;re, liefert gleichzeitig die meisten Einheiten.</p>

<p>Unitrees Wang Xingxing ist der lauteste Optimist und hat seine Prognose eines "GPT-Moments" das ganze Jahr nach vorn geschoben; im Oktober sagte er vor Partnern, GPT-7 k&ouml;nne die physische KI "durchschlagen". Man sollte im Kopf behalten, was Unitree verkauft: den K&ouml;rper, den Astra in seiner Demo gesteuert hat. Seine Anreize sind nicht die eines Gehirn-Startups.</p>

<h2>Wenn das Gehirn zur API wird, wohin wandert das Geld?</h2>

<p>Die Research-H&auml;user kamen aus den Zahlen zum selben Schluss. Longhua Securities schrieb am 15. Dezember, Generalmodelle konvergierten auf die Rolle des Robotergehirns, die Standardisierung dr&uuml;cke die Pr&auml;mie, die Algorithmusfirmen zuvor verdienten, und der Wert wandere zur physischen Ausf&uuml;hrung und Sensorik &mdash; zuerst taktile H&auml;nde, dann Kraft- und Taktilsensorik, dann integrierte Gelenke. CITIC liest dieselbe Evidenz enger: das Update st&auml;rke vor allem die langsame, abw&auml;gende Ebene aus Szenenverst&auml;ndnis und Aufgabenplanung, w&auml;hrend Kontaktereignisse wie ein rutschender Griff weiter taktile Daten externer Sensoren brauchen.</p>

<p>Diese Lesart erkl&auml;rt die seltsame Form des Handels in dieser Woche. Dieselben Notizen, die das Gehirn zur Ware erkl&auml;rten, empfahlen Harmonic-Drive-Getriebe, Kugelgewindetriebe, Gelenkmodule und Kraftsensoren &mdash; Sanhua, Tuopu, Leaderdrive, Hengli, Wuzhou Xinchun und ein Dutzend weitere. Konvergiert die Intelligenz auf eine Handvoll APIs, entscheiden K&ouml;rper, St&uuml;ckliste und Taktzeit &mdash; also der Teil des Stacks, den China bereits besitzt.</p>

<p>Die Gegenwette lebt und ist teuer. Am 16. Dezember schloss Physical Intelligence mehr als 1,5 Milliarden Dollar bei 20,6 Milliarden Bewertung &mdash; mit OpenAI unter den Fr&uuml;hinvestoren &mdash; auf der These, die physische Welt brauche ihr eigenes Fundamentmodell. Figure trennte sich Anfang 2025 von OpenAI, um eines intern zu bauen. Beides sind Wetten darauf, dass das Gehirn nicht zur Ware wird, und beide treten nun gegen das Labor an, das die Alternative liefert.</p>

<h2>Der Test, der die Debatte &uuml;berlebt</h2>

<p>Im Prim&auml;rmarkt &auml;nderte sich die Frage fr&uuml;her als die Modelle. Wang Sheng, Partner bei Inno Angel Fund, sagte der Southern Metropolis Daily, seit der zweiten Jahresh&auml;lfte 2026 kauften Investoren die Geschichte von der Gr&ouml;&szlig;e des Marktes nicht mehr; sie fragten, ob ein Roboter die Taktzeit einer echten Linie h&auml;lt: "Erz&auml;hl mir nicht von tausend Branchen. Lande eine. Funktioniert es? Schafft es Wert?"</p>

<p>Die Eins&auml;tze, die ihm antworten, sind unspektakul&auml;r und messbar. AgiBots G2 arbeitet im Handywerk von Longqi als "regul&auml;rer Mitarbeiter", h&auml;lt einen 20-Sekunden-Takt bei mehr als 99,5% Erfolg und 310 Einheiten pro Stunde. Der Plan von State Grid vom April 2026 umfasst rund 8.500 verk&ouml;rperte Ger&auml;te und etwa 6,8 Milliarden Yuan. Unitrees Inspektionsroboter ersetzen an einer einzigen Umspannstation &uuml;ber 120 manuelle Runden pro Jahr. Zum Volumen: Counterpoint z&auml;hlt im dritten Quartal 2026 mehr als 16.000 Humanoide und &uuml;ber 38.000 in neun Monaten, angef&uuml;hrt von AgiBot, Unitree und UBTech; IDC kommt im ersten Halbjahr auf knapp 25.000 Einheiten, plus 432% zum Vorjahr, mit &uuml;ber 95% chinesischem Anteil.</p>

<p>Drei Dinge bleiben zu beobachten. Der Preis von Voyager: OpenAI nennt keinen, und Axios berichtet &uuml;ber Gespr&auml;che im neunstelligen Bereich &mdash; mehr, als die meisten Humanoid-Startups insgesamt eingesammelt haben. Die Unabh&auml;ngigkeit der Benchmarks: jedes Robotikergebnis zu GPT-Ada stammt bislang von OpenAI selbst. Und die chinesische Antwort: DeepSeek, MiniMax, Moonshot, Zhipu und StepFun stellen laut 36Kr alle f&uuml;r Embodied-Rollen ein, und DeepSeek hat Berichten zufolge Beteiligungen an Unitree und einem World-Model-Startup erworben.</p>

<p>Die strategische Frage f&uuml;r ein chinesisches Embodied-Startup lautet nicht mehr, ob ein Generalmodell seine Hardware steuern kann. Es kann es, mit 67,8% &uuml;ber 18 Aufgaben, f&uuml;r 7,27 Dollar pro Versuch. Die Frage ist, was das Unternehmen verkauft, wenn das, was einmal sein Graben war, als API mit Preisliste ankommt &mdash; und ob diese Antwort eine Linie im 20-Sekunden-Takt &uuml;berlebt.</p>

<h2>Quellen</h2>
<ul>
  <li><a href="http://news.qq.com/rain/a/20261221A04OT700" target="_blank" rel="noopener">Southern Metropolis Daily via Tencent News, 21. Dezember 2026</a> &mdash; Tang Jians Vergleich 96 zu 79 und 2&ndash;16 Dollar pro Aufgabe; Xiong Youjuns "All in"; Wang Sheng zu den neuen Investorenfragen.</li>
  <li><a href="https://finance.sina.com.cn/roll/2026-12-17/doc-inkemupz0367627.shtml" target="_blank" rel="noopener">Sina Finance, 17. Dezember 2026</a> &mdash; Wang He und Lv Yao zu den Grenzen des Generalmodell-Pfads; Neuordnung des Robotikteams; DeepSeeks Beteiligungen.</li>
  <li><a href="https://36kr.com/p/4113028133754504" target="_blank" rel="noopener">36Kr, 15. Dezember 2026</a> &mdash; die zwei 100-Tage-Fenster um den 3. September; das Embodied-Wettrennen um Personal.</li>
  <li><a href="https://weekly.caixin.com/2026-11-14/102504772.html" target="_blank" rel="noopener">Caixin Weekly, 14. November 2026</a> &mdash; Peng Zhihui &uuml;ber den Agenten auf Astra-Basis; Shang Yangxing zur Mittelschicht.</li>
  <li><a href="https://www.humanoidsdaily.com/news/gpt-6-3-astra-robotics-currentdojo-humanoid-dexterous-hands" target="_blank" rel="noopener">Humanoids Daily, 15. Dezember 2026</a> &mdash; CurrentDojo pro K&ouml;rper, Meckas WetLabs, AA-Robotics v0.1.</li>
  <li><a href="https://www.humanoidmegahub.com/news/openai-voyager-robotics" target="_blank" rel="noopener">HumanoidMegaHub, 21. Dezember 2026</a> &mdash; Voyager, die Echtzeit-Robotik-API, Axios zu neunstelligen Deals.</li>
  <li><a href="https://finance.sina.com.cn/roll/2026-12-22/doc-inkeypit7277916.shtml" target="_blank" rel="noopener">21st Century Business Herald via Sina, 22. Dezember 2026</a> &mdash; GPT-Adas Klavier- und RISC-V-Demonstrationen.</li>
  <li><a href="https://wap.hibor.com.cn/data/ee0315e9b4c1fecb461853c24a0dfe24.html" target="_blank" rel="noopener">Longhua-Securities-Notiz, 16. Dezember 2026</a> &mdash; Konvergenz des "Gehirns" und Wertwanderung zu H&auml;nden, Kraftsensorik und Gelenken.</li>
  <li><a href="https://www.sfccn.com/2026/12-16/1MMDE1MjBfMjM0MDY1Mg.html" target="_blank" rel="noopener">Southern Finance / 21 Caijing, 16. Dezember 2026</a> &mdash; CITICs System-2-Lesart; Auslieferungsprognosen; State-Grid- und Longqi-Daten.</li>
</ul>

<h2>Verwandte Analysen</h2>
<ul>
  <li><a href="china-llm-labs-physical-ai.html">Von Token zu Drehmoment: Chinas Modelllabore betreten die physische KI</a></li>
  <li><a href="china-humanoid-supply-chain.html">Die humanoide Lieferkette, Schicht f&uuml;r Schicht</a></li>
  <li><a href="../agibot-vs-unitree-humanoid-showdown.html">AgiBot gegen Unitree: der Auslieferungskampf hinter der Erz&auml;hlung</a></li>
  <li><a href="china-robotics-week-dec-11-15.html">Automarke, bionisches Gesicht, Sub-Sekunden-Gehirn: Chinas Roboterwoche</a></li>
</ul>
"""

# ---------------------------------------------------------------- body: KO
KO_BODY = """
<p>오픈AI는 석 달 동안 GPT-6 Astra가 로보틱스 모델이 아니라고 말해 왔다. 12월 21일, 그 말을 그만두었다. 보이저(Voyager) 프로그램의 첫 모델 GPT-Ada는 칩 설계와 엔지니어링용 시스템으로 소개됐지만, 벤치마크보다 중요한 문장이 하나 붙었다. 로봇을 만들거나 쓰는 파트너에게 실시간 로보틱스 API를 준다는 것이다.</p>

<p>그때 중국에서는 이미 공개 토론이 끝나 있었다. 12월 11일부터 21일까지 GPT-6.3 Astra, 데스크톱 도구 Skydive, GPT-Live-1.2, 그리고 GPT-Ada가 "범용 모델이 로봇 몸체를 몰 수 있는가"라는 2년짜리 논쟁을 성공률 표로 바꿔 놓았다. 난두도시보, 차이신, 36Kr, 신랑재경과 최소 다섯 곳의 증권사 리서치가 같은 주에 같은 작업을 했다. 실제 하드웨어에서 모델을 채점하고, "로봇 두뇌를 만든다"로 시작하던 모든 회사의 값을 다시 매기는 일이었다.</p>

<h2>오픈AI가 실제로 내놓은 것</h2>

<p>GPT-6.3 Astra 발표문에는 로봇 관련 주장이 전혀 없다. 핵심은 네이티브 오디오·비디오다. 영상이 추출된 프레임이 아니라 토큰으로 들어가고, 짧은 구간을 더 높은 프레임레이트로 다시 읽을 수 있다. 카메라로 움직이는 로봇 팔이 내놓는 입력과 정확히 같은 형태다. 그래서 세 곳의 외부 lab이 48시간 안에 실제 하드웨어에 올렸다.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>날짜</th><th>릴리스</th><th>로봇에 의미한 변화</th></tr>
  </thead>
  <tbody>
    <tr><td>9월 3일</td><td>GPT-6 Astra</td><td>발표문에 로봇 언급 없음. XDOF의 Ember-0에서 19.6%</td></tr>
    <tr><td>11월 17일</td><td>GPT-6.2 Astra</td><td>Ember-0 41.2%, 평균 지연 15초 → 10.2초</td></tr>
    <tr><td>12월 11일</td><td>GPT-6.3 Astra</td><td>네이티브 오디오·비디오, CurrentDojo 67.8%, AA-Robotics 96점</td></tr>
    <tr><td>12월 14일</td><td>Skydive</td><td>데스크톱 제어 응답 속도 최대 26배. 하루 만에 로봇 팔에 연결</td></tr>
    <tr><td>12월 18일</td><td>GPT-Live-1.2</td><td>양방향 오디오·비디오, 말하면서 동시에 본다</td></tr>
    <tr><td>12월 21일</td><td>Voyager / GPT-Ada</td><td>파트너 전용, 내부 로봇 과제 50개, 실시간 로보틱스 API</td></tr>
  </tbody>
</table>
</div>

<p>가장 많이 인용된 결과는 Current Robotics의 CurrentDojo다. 네 가지 몸체, 18개 과제를 몸체별로 나눠 공개했기 때문이다.</p>

<div class="table-wrap">
<table class="spec-table">
  <thead>
    <tr><th>몸체 (과제 수)</th><th>GPT-6.3 Astra</th><th>GPT-6.2 Astra</th><th>Gemini 4 Neon</th><th>Claude Fable 5.2</th></tr>
  </thead>
  <tbody>
    <tr><td>유니트리 G1 휴머노이드 (3)</td><td>66.7%</td><td>60.0%</td><td>13.3%</td><td>6.7%</td></tr>
    <tr><td>우지 덱스터러스 핸드, 20관절 (3)</td><td>86.7%</td><td>66.7%</td><td>33.3%</td><td>20.0%</td></tr>
    <tr><td>이동형 양팔 YAM (4)</td><td>75.0%</td><td>60.0%</td><td>45.0%</td><td>50.0%</td></tr>
    <tr><td>고정형 양팔 YAM (8)</td><td>57.5%</td><td>25.0%</td><td>37.5%</td><td>26.3%</td></tr>
    <tr><td>18개 과제 전체</td><td>67.8%</td><td>45.6%</td><td>34.4%</td><td>27.2%</td></tr>
  </tbody>
</table>
</div>

<p><em>Zero-shot 전체 과제 성공률, 로봇별 미세조정 없음. 출처: Current Robotics, 2026년 12월.</em></p>

<p>합계가 아니라 행을 봐야 한다. 유니트리 G1에서는 6.7%p 올랐고, 고정형 양팔에서는 두 배 이상이 됐다. 개선의 대부분은 만지는 부분이 아니라 계획하는 부분에 있다. Current Robotics는 G1의 집기 성공률이 Astra 6.3의 100%에서 Claude Fable 5.2의 25%까지 벌어졌지만, 고정형 팔에서는 최고와 최저 차이가 7.7%p에 그쳤다고 밝혔다. 두 발로 서는 쪽에서 범용 모델의 격차가 드러난다.</p>

<p>제품인지 데모인지는 두 숫자가 가른다. 모델 호출 1회 평균 시간은 13.08초에서 8.17초로, 덱스터러스 핸드에서는 42.5초에서 6.35초로 줄었다. 반대로 시도 1회 비용은 4.03달러에서 7.27달러로 올랐다. 더 빠르고 더 비싸졌다. 입력 100만 토큰 8달러, 출력 100만 토큰 40달러라는 가격은 전작과 같다. 하루 수천 번 시도하는 공장은 라이선스가 아니라 시간 단위 추론을 사는 셈이다.</p>

<p>Mecka의 WetLabs가 단서를 붙인다. 평행 그리퍼를 단 양팔 장비에서는 66.7%(이전 46.1%)였지만, 촉각을 끄고 비전만 쓴 Dexmate Vega 휴머노이드에서는 20%(이전 14.4%)였다. 생물안전을 이유로 시험관 이송 과제 20회 중 13회를 거부하기도 했다. 67%와 20% 사이가 벤치마크와 생산라인 사이의 거리다.</p>

<h2>중국의 반응은 발표가 아니라 감사였다</h2>

<p>베이징휴머노이드로봇혁신센터 CTO 탕젠은 12월 21일 난두도시보에 "기쁨과 걱정이 반반"이라고 말했다. 작은 버전 업그레이드인데 압박이 느껴진다는 것이다. 그의 지적은 구체적이다. 간단한 탁상 과제 하나에 2~16달러가 들고, 장기 과제와 물체 이동은 여전히 자주 실패하며, 힘·촉각 채널이 없어 카메라가 성공으로 보이면 실제로 끝나지 않았어도 멈춘다.</p>

<p>CEO 슝유쥔은 두려움을 먼저 인정했다. Astra가 로봇 두뇌 기업을 "먹어버릴" 수 있다는 것이다. 그러나 곧 반박했다. Astra는 "하나의 방식일 뿐이고 성과도 그렇게 좋지 않다"는 것이다. 가만히 있을 것이냐는 질문에는 "선택지가 없다. 올인밖에 없다"고 답했다.</p>

<p>회의론도 만만치 않다. 갤럿의 왕허는 빠른 시스템이 없는 경로는 느리고 비싸며 결국 스케줄러로 끝난다고 본다. "아인슈타인에게 공식을 쥐여 주고 물 한 잔 따르게 할 수는 없다"는 표현을 썼다. 광샹커지의 뤼야오는 실시간 마감, 택트, 정밀도, 안전, 비용으로 정의되는 최하층에는 범용 모델이 닿지 못한다고 말한다. 차오제수우의 상양싱은 거대 모델이 앱을 부르듯 호출하는 수직 스킬의 중간층이 살아남는다고 본다.</p>

<p>가장 정직한 데이터는 가장 위험한 회사에서 나왔다. 즈위안의 펑즈후이는 차이신에 10월 시연한 에이전트가 Astra급 범용 모델 위에 올라가 있다고 밝혔다. 관절 하나를 잃은 뒤 스스로 자료를 찾고 코드를 써서 재학습하는 로봇이다. 즈위안은 이후 홍보의 무게를 두뇌에서 몸체와 현장 적용으로 옮겼고, 연구개발 인력의 30%를 하드웨어, 70%를 지능에 배치했다. 두뇌의 범용화에 가장 노출된 회사가 동시에 가장 많이 출하하는 회사다.</p>

<h2>두뇌가 API가 되면 돈은 어디로 가나</h2>

<p>증권가는 숫자에서 같은 결론에 도달했다. 화룽증권은 12월 15일 범용 모델이 로봇 두뇌 역할로 수렴하고 있다며, 표준화가 알고리즘 기업의 프리미엄을 압축하고 가치가 물리적 실행과 센싱, 즉 덱스터러스 핸드와 힘·촉각 센서, 일체형 관절로 이동한다고 썼다. 중신증권은 해석을 좁힌다. 이번 업그레이드는 장면 이해와 과제 계획이라는 느린 층을 강화했고, 미끄러지는 그립 같은 접촉 상태는 여전히 외부 촉각 센서에 의존한다는 것이다.</p>

<p>이 해석이 그 주 거래의 이상한 모양을 설명한다. 두뇌층이 범용화됐다고 선언한 같은 보고서가 하모닉 감속기, 볼스크루, 관절 모듈, 힘 센서를 사라고 권했다. 싼화, 투오푸, 리더드라이브, 헝리, 우저우신춘 등이다. 지능이 몇 개의 API로 수렴하면 차이는 몸체와 부품표, 택트타임에서 갈린다. 중국이 이미 가진 부분이다.</p>

<p>반대 베팅도 살아 있고 비싸다. 12월 16일 피지컬 인텔리전스는 20억 6,000만 달러 밸류에이션으로 15억 달러 이상을 조달했다. 오픈AI가 초기 투자자다. 물리 세계에는 자기만의 파운데이션 모델이 필요하다는 전제다. 피규어는 2025년 초 오픈AI와 결별하고 자체 모델을 택했다. 둘 다 두뇌가 범용재가 되지 않는다는 베팅이며, 이제 대안을 파는 lab과 경쟁한다.</p>

<h2>논쟁이 끝나도 남는 시험</h2>

<p>1차 시장에서는 질문이 먼저 바뀌었다. 인노에인젤펀드 파트너 왕성은 2026년 하반기부터 투자자들이 시장 규모 이야기를 사지 않고, 실제 라인에서 택트를 맞추는지를 묻는다고 전했다. "천 개 산업 이야기 그만하고, 하나에 착지하라. 돌아가는가. 가치를 만드는가."</p>

<p>그 질문에 답하는 사례는 화려하지 않고 측정 가능하다. 즈위안 G2는 룽치 공장에서 20초 택트를 맞추며 성공률 99.5% 이상, 시간당 310개를 처리한다. 국가전망의 2026년 4월 계획은 약 8,500대의 체화 지능 장비와 약 68억 위안 규모다. 유니트리 순찰 로봇은 변전소 한 곳에서 연간 120회 이상의 수동 점검을 대체한다. 출하량은 Counterpoint 기준 2026년 3분기 1만6,000대, 9개월 누적 3만8,000대이며 즈위안, 유니트리, 유비테크가 선두다. IDC는 상반기 약 2만5,000대, 전년 대비 432% 증가, 중국 업체 비중 95% 이상으로 집계한다.</p>

<p>앞으로 볼 것은 세 가지다. 보이저의 가격은 공개되지 않았고, Axios는 9자릿수 규모 논의가 있었다고 전한다. 대부분의 휴머노이드 스타트업이 총조달한 금액보다 크다. GPT-Ada의 로봇 성과는 아직 모두 오픈AI 자체 측정이다. 그리고 중국의 대응이다. 36Kr에 따르면 딥시크, 미니맥스, 문샷, 지푸, 스텝펀 모두 체화 지능 인력을 뽑고 있고, 딥시크는 유니트리와 월드모델 스타트업에 지분을 투자한 것으로 알려졌다.</p>

<p>중국 체화 지능 스타트업의 질문은 더 이상 "범용 모델이 우리 하드웨어를 몰 수 있는가"가 아니다. 18개 과제 67.8%, 시도당 7.27달러로 이미 몰 수 있다. 남은 질문은 해자였던 것이 가격표가 붙은 API로 도착했을 때 무엇을 파는가, 그리고 그 답이 20초 택트 라인에서 살아남는가다.</p>

<h2>출처</h2>
<ul>
  <li><a href="http://news.qq.com/rain/a/20261221A04OT700" target="_blank" rel="noopener">난두도시보 (텐센트뉴스), 2026년 12월 21일</a> &mdash; 탕젠의 96 대 79 비교와 과제당 2~16달러 비용, 슝유쥔의 "올인", 왕성의 투자 기준.</li>
  <li><a href="https://finance.sina.com.cn/roll/2026-12-17/doc-inkemupz0367627.shtml" target="_blank" rel="noopener">신랑재경, 2026년 12월 17일</a> &mdash; 왕허와 뤼야오의 반론, 로봇팀 개편, 딥시크 투자.</li>
  <li><a href="https://36kr.com/p/4113028133754504" target="_blank" rel="noopener">36Kr, 2026년 12월 15일</a> &mdash; 9월 3일 전후 두 개의 100일 구간, 체화 지능 인재 경쟁.</li>
  <li><a href="https://weekly.caixin.com/2026-11-14/102504772.html" target="_blank" rel="noopener">차이신주간, 2026년 11월 14일</a> &mdash; 펑즈후이의 Astra 기반 에이전트, 상양싱의 중간층론.</li>
  <li><a href="https://www.humanoidsdaily.com/news/gpt-6-3-astra-robotics-currentdojo-humanoid-dexterous-hands" target="_blank" rel="noopener">Humanoids Daily, 2026년 12월 15일</a> &mdash; CurrentDojo 몸체별 결과, Mecka WetLabs, AA-Robotics.</li>
  <li><a href="https://www.humanoidmegahub.com/news/openai-voyager-robotics" target="_blank" rel="noopener">HumanoidMegaHub, 2026년 12월 21일</a> &mdash; 보이저 프로그램, 실시간 로보틱스 API, 9자릿수 논의.</li>
  <li><a href="https://finance.sina.com.cn/roll/2026-12-22/doc-inkeypit7277916.shtml" target="_blank" rel="noopener">21세기경제보도 (신랑), 2026년 12월 22일</a> &mdash; GPT-Ada의 피아노와 64비트 RISC-V 시연.</li>
  <li><a href="https://wap.hibor.com.cn/data/ee0315e9b4c1fecb461853c24a0dfe24.html" target="_blank" rel="noopener">화룽증권 리포트, 2026년 12월 16일</a> &mdash; 두뇌 수렴과 가치 이동.</li>
  <li><a href="https://www.sfccn.com/2026/12-16/1MMDE1MjBfMjM0MDY1Mg.html" target="_blank" rel="noopener">남방재경 / 21차이징, 2026년 12월 16일</a> &mdash; 중신증권의 시스템2 해석, 출하 전망, 국가전망·룽치 사례.</li>
</ul>

<h2>관련 분석</h2>
<ul>
  <li><a href="china-llm-labs-physical-ai.html">토큰에서 토크로: 중국 모델 lab의 물리 AI 진입</a></li>
  <li><a href="china-humanoid-supply-chain.html">휴머노이드 공급망, 층별 해부</a></li>
  <li><a href="agibot-vs-unitree-humanoid-showdown.html">즈위안 대 유니트리: 출하량 경쟁</a></li>
  <li><a href="china-robotics-week-dec-11-15.html">자동차 브랜드, 바이오닉 얼굴, 1초 미만의 두뇌: 중국 로봇의 한 주</a></li>
</ul>
"""

BODIES = {"en": EN_BODY, "de": DE_BODY, "ko": KO_BODY}


def head_block(m, url, img_url):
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
  <link rel="stylesheet" href="{PRIMARY[m['lang']] and ('css/style.css' if m['lang']=='en' else '../css/style.css')}">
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
      "item": "https://www.robotichina.com/{'de/' if m['lang']=='de' else ('ko/' if m['lang']=='ko' else '')}index.html"
    }},
    {{
      "@type": "ListItem",
      "position": 2,
      "name": "News",
      "item": "https://www.robotichina.com/{'de/' if m['lang']=='de' else ('ko/' if m['lang']=='ko' else '')}news.html"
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
          <span class="date">Dec 22, 2026</span>
          <span class="sep">&middot;</span>
          <span class="last-upd">Updated Dec 22, 2026</span>
          <span class="sep">&middot;</span>
          <span class="read">7 min read</span>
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


def build(lang):
    tpl_path = os.path.join(ROOT, TPL[lang])
    with open(tpl_path, "rb") as f:
        raw = f.read()
    crlf = b"\r\n" in raw
    t = raw.decode("utf-8-sig").replace("\r\n", "\n")

    i_title = t.index("  <title>")
    sep = "?" if lang == "en" else "/"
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
