# -*- coding: utf-8 -*-
SLUG = "integrated-joint-module.html"
TITLE = "The joint is the product: why China's robot supply chain is modularising"
DESC = "Motor, reducer, encoder, brake and driver in one sealed cylinder. Integrated joint modules are turning humanoid robots from a manufacturing problem into an assembly problem — and moving the moat to alignment and thermal design."
KICKER = "MANUFACTURING · DEC 18, 2026"
LEDE = "A humanoid has twenty to forty joints. Building each one in-house means twenty to forty chances to get encoder alignment, backlash and heat wrong. A growing Chinese supply chain is selling the whole joint as a sealed part, and that changes who can build a robot."
DATE = "2026-12-18"
READ = "7"
IMG = "assets/products/joint-module.webp"
ALT = "A cutaway integrated robot joint module on a workbench, showing a frameless motor, harmonic reducer and encoder stacked on one axis"
CAPTION = "An integrated joint packs a frameless motor, reducer, dual encoder, brake and driver into one housing. The value is in the alignment, not the parts list."
TAG_EN = "Manufacturing"
TAG_DE = "Fertigung"
TAGS = ["Manufacturing", "Components"]
SOURCE_EN = "Sources: RealMan Robotics · industry disclosures"
SOURCE_DE = "Quellen: RealMan Robotics · Unternehmensangaben"
SOURCE_KO = "출처: 리얼맨 로보틱스 · 기업 공개 자료"

BODY = """
<p>Ten years ago, a Chinese robot arm was a project. You bought a servo motor, a reducer, an encoder and a drive, machined a housing, aligned everything by hand, tuned the loops and hoped the backlash stayed inside tolerance after a few hundred hours. The joint was where engineering time disappeared.</p>

<p>Today a growing number of suppliers will sell you the joint as a sealed cylinder: frameless torque motor, harmonic reducer, absolute encoder, brake, servo driver and sometimes a torque sensor, all aligned and tested. Bolt it to a link, plug in power and EtherCAT, and the joint moves. That sounds like a commodity. It is actually a quiet transfer of the hardest manufacturing knowledge in the robot.</p>

<h2>What integration actually buys</h2>

<p>The parts are not the point. A frameless motor and a harmonic reducer are catalogue items. The value is in four things that are difficult to do separately. The first is concentricity: the motor rotor, the reducer's wave generator and the output flange must share an axis to within a few microns, or the reducer wears unevenly and the joint whines.</p>

<p>The second is encoder placement. A joint needs an output-side encoder to know the true angle after the reducer, and an input-side encoder to commutate the motor. Putting both in one housing, with the right resolution and the right mounting stiffness, is a mechanical design problem that most robot teams underestimate.</p>

<p>The third is the thermal path. A joint in a humanoid knee runs at high torque at low speed, which means high current and heat exactly where the encoder and the grease are. The housing has to conduct heat to the outside without distorting the alignment.</p>

<p>The fourth is tuning. A joint module ships with current, speed and position loops already characterised, and with friction and backlash compensation baked in. That is the difference between a part that works on day one and a part that takes three months of integration.</p>

<h2>Why the supply chain moved this way</h2>

<p>The economics are straightforward. A humanoid maker designing twenty joints in-house needs twenty design teams, twenty test rigs and a supply chain for every subcomponent. Buying modules collapses that into a bill of materials and an incoming inspection. For a startup trying to ship a demo in twelve months, the module is the only sane choice.</p>

<p>The supplier side has its own logic. A company that makes joint modules sells to every humanoid maker, amortising its test lab across customers. It also captures the alignment know-how that is hard to copy and harder to document. RealMan Robotics, known for lightweight arms, is one of the Chinese companies that built a business on this layer; a cluster of Suzhou, Changzhou and Shenzhen suppliers now offers catalogues with torque, speed, voltage and communication options.</p>

<p>The result is a split in the industry. Robot companies compete on form factor, control and application. Joint companies compete on torque density, lifetime, cost and delivery. The two are no longer the same business, and the joint companies may end up with the better margins.</p>

<h2>The catch: integration hides failure</h2>

<p>A sealed module is convenient until it fails. If a joint's encoder drifts, the robot company cannot open it, cannot replace the encoder, and cannot diagnose whether the problem is thermal, mechanical or firmware. It sends the unit back and waits. For a factory running twenty robots, that is a production risk, not a warranty inconvenience.</p>

<p>This is why the more serious humanoid programmes keep a second source and a repair path. Some specify that the joint can be opened, the encoder replaced and the alignment re-established in the field. Others accept the sealed unit but demand a spare-parts pool and a documented MTBF. The purchasing decision is less about price than about what happens on the worst day.</p>

<p>There is also a performance ceiling. A module optimised for a catalogue has to work across many robots, so it is rarely optimal for any one. The best humanoid knees are still custom, because the load spectrum and the packaging are specific. Modules win the long tail; custom joints win the flagship.</p>

<h2>What to watch</h2>

<ul>
<li><strong>Torque density at the output, not the motor.</strong> Compare joint torque per kilogram including housing and driver, not peak motor torque.</li>
<li><strong>Encoder resolution after the reducer.</strong> Input-side resolution divided by the ratio is not the same as an output-side absolute encoder.</li>
<li><strong>Backlash over life.</strong> A new joint with two arc-minutes and a worn joint with twenty are different products. Ask for the end-of-life curve.</li>
<li><strong>Serviceability.</strong> Whether the module can be opened and re-aligned in the field decides the total cost of ownership.</li>
</ul>

<p>Modularisation is how the Chinese robot industry scales without every company rebuilding the same mechanical stack. It also means the robot is increasingly a system integration business, and the mechanical moat is migrating to the companies that can hold a micron over a million units.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://www.realman-robotics.com/" target="_blank" rel="noopener">RealMan Robotics — lightweight arms and joint modules ↗</a></li>
<li><a href="china-industrial-robots.html">China Robotics Insider: China's industrial robot base ↗</a></li>
<li><a href="humanoid-robot-race.html">China Robotics Insider: the humanoid race ↗</a></li>
</ul>
"""