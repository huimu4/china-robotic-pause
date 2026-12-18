# -*- coding: utf-8 -*-
SLUG = "dji-supply-chain.html"
TITLE = "The drone supply chain is why Shenzhen can build a humanoid in a month"
DESC = "DJI did not just sell drones. It built a network of motor, gimbal, lens, battery and LiDAR suppliers around Shenzhen that now serves robot companies. The cheapest route to a working humanoid prototype runs through that network."
KICKER = "SUPPLY CHAIN · DEC 18, 2026"
LEDE = "A robot startup in Shenzhen can source brushless motors, harmonic drives, IMUs, depth cameras and battery packs within a 50-kilometre radius, with samples in a week. That geography is a bigger advantage than any single component."
DATE = "2026-12-18"
READ = "8"
IMG = "assets/products/dji.webp"
ALT = "Disassembled drone gimbal camera parts arranged on black velvet"
CAPTION = "A drone gimbal is a three-axis precision actuator with a control loop. The suppliers that learned to make it cheap now sell into robotics."
TAG_EN = "Supply chain"
TAG_DE = "Lieferkette"
TAGS = ["Supply chain", "Shenzhen"]
SOURCE_EN = "Sources: company disclosures · industry reporting · supplier interviews"
SOURCE_DE = "Quellen: Unternehmensangaben · Fachpresse · Lieferantengespräche"
SOURCE_KO = "출처: 회사 공시 · 업계 보도 · 공급사 인터뷰"

BODY = """
<p>DJI was founded in Shenzhen in 2006 and came to dominate consumer drones, with a global share that competitors have never seriously threatened. The usual explanation is flight-control software and camera quality. The more useful explanation is manufacturing: DJI brought motor, ESC, gimbal, lens, battery and radio design in-house and drove its suppliers to consumer-electronics cost curves.</p>

<p>Those suppliers are still there. The companies that learned to make a brushless motor with low cogging for a drone gimbal now make the same motor for a robot joint. The companies that built compact LiDAR for obstacle avoidance now sell depth sensors to humanoid makers. The companies that assembled battery packs for a drone now assemble packs for a quadruped.</p>

<h2>The 50-kilometre prototype</h2>

<p>This is the practical advantage. A robot startup in Shenzhen or Dongguan can get a machined housing in three days, a custom harness in five, a motor sample in a week, and a small batch of PCBs in ten days. In Europe or the US, the same sequence takes months and involves international shipping.</p>

<p>The result is iteration speed. A team can build ten versions of a joint in the time a competitor builds two. Most of those versions will be worse. The one that works arrives earlier, and the cost of finding it is lower.</p>

<p>This is also why Chinese humanoid companies can announce a new model every few months. The announcements are partly marketing, but the underlying cadence is real, and it comes from proximity.</p>

<h2>What DJI actually transferred</h2>

<p>Three things. First, the discipline of designing for a cost target rather than designing and then costing. Second, the habit of integrating optics, mechanics and control in one team. Third, a supplier management culture that treats a 2% cost reduction as a serious engineering project.</p>

<p>There is also a talent effect. DJI alumni have founded companies in power stations, cleaning robots, e-bikes and robotics. Each one carries the same playbook: define the cost, design to it, own the critical module, outsource the rest.</p>

<p>The humanoid industry benefits from this without paying for it. The motors, the encoders, the cameras and the battery management systems were developed for other products and are now repurposed. That is why a Chinese humanoid bill of materials is cheaper than a Western one at the same specification.</p>

<h2>The limit of the analogy</h2>

<p>A drone is a light, fast, aerodynamically constrained machine. A humanoid is a heavy, slow, contact-rich machine. The supply chain that makes a drone cheap does not automatically make a knee actuator reliable for 10 million cycles.</p>

<p>Drones do not need high torque at low speed, back-drivability, or the safety certification that comes with working next to people. Those requirements push humanoids toward automotive and industrial suppliers — the Tuopus and Sanhuas — rather than consumer-electronics ones.</p>

<p>So the Shenzhen ecosystem is best at the parts of a humanoid that resemble consumer electronics: perception, compute, battery, harness, structure. It is weaker at the parts that resemble industrial machinery: reducers, screws, force sensors, brakes.</p>

<h2>What to watch</h2>

<ul>
<li><strong>Supplier crossover announcements.</strong> When a drone supplier names a robot customer, the cost curve is about to move.</li>
<li><strong>Prototype cycle times.</strong> Ask a startup how long a new joint revision takes. The answer is a proxy for the whole ecosystem.</li>
<li><strong>Module consolidation.</strong> The companies that sell a complete joint or hand, not a component, capture more value.</li>
<li><strong>Export controls.</strong> Drone supply chains are already politically exposed; robot ones will be too.</li>
</ul>

<p>Shenzhen's advantage is not a secret technology. It is a dense, competitive, fast-moving set of small factories that will try anything for a price. That is hard to copy and easy to waste.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://www.dji.com/" target="_blank" rel="noopener">DJI — official site ↗</a></li>
<li><a href="https://www.livoxtech.com/" target="_blank" rel="noopener">Livox — LiDAR ↗</a></li>
<li><a href="china-robot-exports.html">China Robotics Insider: China's robot export machine ↗</a></li>
</ul>
"""