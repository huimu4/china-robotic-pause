# -*- coding: utf-8 -*-
SLUG = "humanoids-in-factories.html"
TITLE = "The factory floor is the honest test: what China's humanoid pilots actually prove"
DESC = "Automakers have been running humanoids in body shops and assembly halls for two years. The results are less about walking and more about cycle time, uptime and whether a line worker has to rescue the robot every hour."
KICKER = "ANALYSIS · DEC 18, 2026"
LEDE = "Every Chinese humanoid company has a factory video. Very few publish the numbers that decide whether the robot stays: takt time, uptime, intervention rate and cost per station."
DATE = "2026-12-18"
READ = "9"
IMG = "assets/products/humanoid-factory.webp"
ALT = "A humanoid robot standing in an automotive welding shop with sparks falling nearby"
CAPTION = "Welding cells are dramatic but rarely the first job. Handling, inspection and machine tending come first."
TAG_EN = "Analysis"
TAG_DE = "Analyse"
TAGS = ["Analysis", "Manufacturing"]
SOURCE_EN = "Sources: automaker statements · company disclosures · industry reporting"
SOURCE_DE = "Quellen: Herstellerangaben · Unternehmensberichte · Fachpresse"
SOURCE_KO = "출처: 완성차 발표 · 회사 공시 · 업계 보도"

BODY = """
<p>Chinese automakers have been the humanoid industry's most willing customers, mostly because they can afford to be. A car plant has flat floors, stable lighting, repetitive stations and an engineering team that already integrates robots. It is the closest thing to a controlled laboratory that also pays wages.</p>

<p>Over the past two years, humanoids from UBTech, AgiBot, Galbot, Unitree and others have appeared in plants operated by NIO, Zeekr, Dongfeng, FAW-Volkswagen and others. Most of these are pilots: one or two units, a defined task, a defined period. The industry treats each announcement as a milestone. The honest reading is that they are experiments, and experiments are supposed to produce numbers, not headlines.</p>

<h2>What the robots actually do</h2>

<p>The tasks that survive contact with a real line are narrower than the videos suggest. Typical first jobs are parts handling between bins and stations, simple machine tending, label application, visual inspection and quality checks on parts that are awkward for a fixed camera.</p>

<p>Welding and heavy assembly are rarely first. They require force control, safety certification and a tolerance for sparks and heat that most humanoids do not have. A robot that can lift a 10kg box is not automatically a robot that can hold a welding torch at the right angle for eight hours.</p>

<p>The most common configuration is a humanoid on a mobile base, working one station, with a human nearby. That is not a replacement; it is an assistant with a very high hourly cost. The pilot proves the robot can operate in the space. It does not prove the economics.</p>

<h2>The four numbers that matter</h2>

<p><strong>Takt time.</strong> A car line runs on a fixed beat. If the robot needs 90 seconds where the station allows 60, the robot is not on the critical path — it is a side experiment. Companies rarely publish this, but it is the first thing a line manager asks.</p>

<p><strong>Uptime.</strong> A humanoid that runs four hours and charges for two is a 66% asset. Battery swap, as UBTech has pushed with Walker S2, is an attempt to fix the ratio. The question is whether the swap station itself is reliable at 3am.</p>

<p><strong>Intervention rate.</strong> Every time a worker has to reset, unjam or re-teach the robot, the labour saving shrinks. A rate above a few percent per shift turns the robot into a supervised tool.</p>

<p><strong>Cost per station.</strong> Robot, integration, safety, service and software, divided by the hours actually worked. Compare that with a worker's fully loaded cost, not the base wage.</p>

<h2>Why automakers keep going</h2>

<p>The strategic logic is not short-term labour savings. Automakers are buying information. A plant that has run a humanoid for a year knows more about the technology's limits than a competitor that has only watched videos. That knowledge is cheap at pilot scale and expensive to buy later.</p>

<p>There is also a supply chain motive. Chinese automakers are increasingly vertical, and several have invested in robot companies or signed joint development deals. A pilot is a way to shape the product toward their own stations.</p>

<p>And there is the labour arithmetic. Chinese manufacturing wages have risen for two decades, and young workers are less willing to do repetitive night shifts in a body shop. The demographic curve is the strongest argument for automation that does not need a fixed cell.</p>

<h2>The gap that remains</h2>

<p>Three things separate a pilot from a deployment: reliability, safety certification and service. Reliability is engineering. Safety certification is a standards problem — humanoids working alongside people without fences require new risk assessments, and the standards are still being written. Service is a network problem: a robot that fails at 2am needs a technician within hours, in every city where it is installed.</p>

<p>None of these is unsolvable. All of them are slower than a demo. The companies that win the factory will be the ones that treat service as a product, not an afterthought.</p>

<h2>What to watch</h2>

<ul>
<li><strong>Second-unit orders.</strong> A plant that buys a second robot has data. A plant that does not, has a video.</li>
<li><strong>Named stations.</strong> "Assembly" is a category. "Door harness clipping, station 14" is a deployment.</li>
<li><strong>Published uptime.</strong> Any company willing to publish monthly uptime is signalling confidence.</li>
<li><strong>Safety standard progress.</strong> Watch China's machinery safety and robotics standards bodies, not the trade shows.</li>
</ul>

<p>The factory is where the humanoid story will be settled, and it will be settled with boring numbers. The companies that understand this are already quieter than the ones that do not.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://www.ubtrobot.com/" target="_blank" rel="noopener">UBTech Robotics ↗</a></li>
<li><a href="https://www.agibot.com/" target="_blank" rel="noopener">AgiBot ↗</a></li>
<li><a href="https://www.nio.com/" target="_blank" rel="noopener">NIO ↗</a></li>
<li><a href="china-industrial-robots.html">China Robotics Insider: China's industrial robot density ↗</a></li>
</ul>
"""