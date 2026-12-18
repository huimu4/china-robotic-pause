# -*- coding: utf-8 -*-
SLUG = "planetary-roller-screw.html"
TITLE = "The part that decides whether a humanoid can lift: inside planetary roller screws"
DESC = "Linear joints need a screw that survives millions of cycles under load. Planetary roller screws do the job, but the thread grinding behind them is one of the least substitutable processes in the supply chain."
KICKER = "COMPONENTS · DEC 18, 2026"
LEDE = "Rotary joints get the attention. The legs and torsos of most humanoids are moved by linear actuators, and the screw inside them is where load capacity, backlash and service life are decided."
DATE = "2026-12-18"
READ = "7"
IMG = "assets/products/roller-screw-precision.webp"
ALT = "A long planetary roller screw on a grinding machine, several threaded rollers arranged around the central shaft under blue light"
CAPTION = "A planetary roller screw spreads load across six to twelve threaded rollers. Grinding those threads to a consistent lead is the bottleneck."
TAG_EN = "Components"
TAG_DE = "Komponenten"
TAGS = ["Components", "Actuators"]
SOURCE_EN = "Sources: Ewellix · Hengli Hydraulic · industry disclosures"
SOURCE_DE = "Quellen: Ewellix · Hengli Hydraulic · Unternehmensangaben"
SOURCE_KO = "출처: Ewellix · 헝리하이드롤릭 · 기업 공개 자료"

BODY = """
<p>There are two ways to move a robot joint. You can rotate it with a motor and a reducer, or you can push it with a linear actuator: a motor, a screw and a nut. Rotary joints dominate the arms. Linear actuators dominate the legs, the spine and the heavy lifting, because they convert torque into force with far less structural mass.</p>

<p>The screw inside that actuator is the quiet constraint. Ball screws, the default in machine tools, transfer load through recirculating balls and wear out under shock. Planetary roller screws replace the balls with threaded rollers that stay in mesh with the shaft, spreading load across six to twelve contact lines. The result is higher load capacity, longer life and better resistance to impact — exactly what a walking robot needs.</p>

<h2>Why the thread is the whole problem</h2>

<p>A roller screw looks like a shaft with a cage of small threaded rods around it. The geometry is deceptively simple: every roller must maintain the same lead as the central screw, the nut must distribute load evenly, and the whole assembly has to run with minimal axial play for millions of cycles. Any variation in thread lead shows up as uneven load, and uneven load shows up as a roller that fails first.</p>

<p>Grinding those threads is the hard part. The thread profile is deep, the lead is long, and the tolerance is measured in microns over a metre of shaft. The grinding machines that can do this at production speed come from a small group of European and Japanese builders, and the process knowledge — wheel dressing, thermal control, in-process gauging — is not in the machine manual.</p>

<p>This is why roller screws are one of the few components where a Chinese supplier cannot simply buy the same equipment and undercut the incumbent within two years. The installed base of grinding capacity is limited worldwide. Order books for the machines stretch out. And the yield curve is steep: the first hundred screws are a triumph, the first hundred thousand decide whether the business exists.</p>

<h2>Who is actually building capacity</h2>

<p>Europe remains the reference. Ewellix, formerly SKF Motion Technologies, and the Swiss group Rollvis are the names engineers write into a first prototype. Japanese and Taiwanese suppliers fill the next tier. Chinese entrants come from three directions: hydraulic and bearing companies extending into precision transmission, automotive parts suppliers looking for a second curve, and new ventures built around a single customer programme.</p>

<p>Hengli Hydraulic, the Changzhou-based hydraulic equipment group, has publicly discussed roller-screw capacity as part of its move into linear actuators. Bearing and automotive suppliers in Jiangsu and Zhejiang have announced similar projects. Most of these lines are aimed at the specifications a humanoid needs, which are looser than a machine tool's but tighter than an automotive seat adjuster's.</p>

<p>The honest state of play is that China can make a roller screw that works in a demo. Making one that survives 10 million cycles in a knee, across a production batch, with a warranty attached, is a different industrial claim. The gap is not in the drawing. It is in the grinding wheel, the fixture and the metallurgy.</p>

<h2>The Tesla effect, and its limits</h2>

<p>Much of the current interest traces back to reported design choices in Tesla's Optimus programme, which pushed linear actuators into the public conversation about humanoid cost. Whether or not those reports are exact, they changed how Chinese humanoid makers think about the leg: a rotary-knee design with a big reducer is simpler, but a linear leg can be lighter and cheaper at the same force.</p>

<p>The catch is that linear actuators move the cost from the reducer to the screw and the nut. A high-load roller screw is not a cheap part, and the actuator housing, force sensor and guidance add their own bill. The trade only pays off if the screw's life is long enough to avoid service — which returns the argument to grinding quality.</p>

<h2>What to watch</h2>

<ul>
<li><strong>Grinding machine orders.</strong> Capacity announcements mean little without the machines. Watch import data and equipment orders, not press releases.</li>
<li><strong>Life test disclosure.</strong> Million-cycle data under rated load is the only credible claim. Catalogue static load ratings are not.</li>
<li><strong>Backlash after wear.</strong> A screw that starts at 10 microns and ends at 100 is not a precision part. Ask for the end-of-life number.</li>
<li><strong>Who is qualified.</strong> A Tier-1 automotive qualification is a useful proxy for process control, even if the specs differ.</li>
</ul>

<p>The roller screw will not decide which humanoid company wins. It will decide which ones can ship a robot that walks for five years without a knee replacement — and that is a much narrower group.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://www.ewellix.com/" target="_blank" rel="noopener">Ewellix — linear motion and roller screws ↗</a></li>
<li><a href="https://www.hengli.com/" target="_blank" rel="noopener">Hengli Hydraulic — official site ↗</a></li>
<li><a href="humanoid-robot-race.html">China Robotics Insider: the humanoid race ↗</a></li>
</ul>
"""