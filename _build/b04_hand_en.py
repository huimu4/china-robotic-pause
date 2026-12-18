# -*- coding: utf-8 -*-
SLUG = "dexterous-hand-bom.html"
TITLE = "The hand is now a bill of materials: how China is repricing dexterous robot hands"
DESC = "A dexterous hand used to cost more than a car. Chinese suppliers have pushed prices down by redesigning the bill of materials around coreless motors, micro screws, tendons and cheap tactile arrays."
KICKER = "COMPONENTS · DEC 18, 2026"
LEDE = "For a decade the dexterous hand was a research artefact: beautiful, fragile and priced like a small car. The interesting change in the last two years is not a new mechanism. It is that the hand became a supply chain product."
DATE = "2026-12-18"
READ = "8"
IMG = "assets/products/dexterous-hand.webp"
ALT = "A multi-fingered robotic hand opened against a dark background, tendon routes and micro actuators visible under blue rim light"
CAPTION = "A modern dexterous hand is a packaging problem: motors, tendons, sensors and a controller crammed into a palm-sized volume."
TAG_EN = "Components"
TAG_DE = "Komponenten"
TAGS = ["Components", "Humanoids"]
SOURCE_EN = "Sources: Inspire Robots · Zhaowei · Linker Hand · company disclosures"
SOURCE_DE = "Quellen: Inspire Robots · Zhaowei · Linker Hand · Unternehmensangaben"
SOURCE_KO = "출처: 인스파이어로봇 · 자오웨이 · 링커핸드 · 기업 공개 자료"

BODY = """
<p>Ask a robot engineer what limits humanoid deployment and you will hear about batteries, reducers and control policies. Ask someone who has tried to make a hand and you will hear about packaging. A human hand has around 20 degrees of freedom in a volume smaller than a tennis ball, with sensors, tendons and blood supply. A robot hand gets a similar volume and has to fit motors, gears, wires and a controller.</p>

<p>That constraint is why dexterous hands stayed expensive for so long. Every additional degree of freedom adds an actuator, a transmission and a sensor, and all of them compete for the same cubic centimetres. The engineering answer has converged on three families, and each has a different cost structure.</p>

<h2>Tendons, linkages and direct drive</h2>

<p>Tendon-driven hands put the actuators in the palm or the forearm and pull the fingers with cables, the way a human muscle pulls a tendon. This moves mass away from the fingers, which makes the hand faster and safer, and allows more degrees of freedom in a smaller package. The cost is routing: cables stretch, rub and wear, and a single broken tendon can disable a finger.</p>

<p>Linkage-driven hands use rigid rods and pivots. They are stiffer, easier to model and more robust in a factory, but heavier at the finger and mechanically complex at the joints. Direct-drive hands place a small motor at every joint, which is elegant and expensive, and puts heat where you least want it.</p>

<p>Most Chinese humanoid programmes now mix the three: tendon for the fingers, linkage for the thumb, direct drive for the wrist. The choice is less ideological than it was five years ago, because the supply chain can now deliver any of them at a price.</p>

<h2>What actually got cheaper</h2>

<p>Four components explain most of the price collapse. The first is the coreless motor: a small, high-speed, low-inertia motor that used to be a Swiss or German specialty and is now made in volume in Jiangsu and Guangdong. The second is the micro planetary gearbox and the tiny ball screw, both of which became available as catalogued parts rather than custom orders. The third is the tactile sensor array, which moved from laboratory fabrication to flexible printed circuits. The fourth is the controller, which shrank onto a small board as MCUs and gate drivers commoditised.</p>

<p>The result is that a hand with six active degrees of freedom and basic tactile sensing, which quoted at tens of thousands of yuan a few years ago, now quotes in the low thousands for volume orders. A five-fingered hand with more dexterity and force sensing still costs more, but the direction is clear.</p>

<p>The companies driving this are a mix of component suppliers and hand specialists. Inspire Robots in Beijing built its business on micro linear actuators before moving into hands. Zhaowei Machinery in Shenzhen brings micro-drive manufacturing from consumer electronics. Linker Hand and BrainCo approach the problem from prosthetics, where cost and weight have always been brutal. The humanoid makers themselves, including UBTech and AgiBot, keep in-house hand teams for the top-end models.</p>

<h2>The reliability question is in the tendons</h2>

<p>A hand that works for a demo needs to work for a year. The failure modes are unglamorous: tendon creep, cable fraying at the pulley, tactile sensors delaminating after repeated contact, and motors overheating when the hand holds a load for minutes. None of these show up in a specification sheet, and all of them show up in a factory.</p>

<p>This is why the current price war is less comfortable than it looks. A hand is a wear item, and the customer who buys on price will discover the wear rate later. The suppliers that publish cycle tests — hundreds of thousands of open-close cycles, force derating curves, tendon replacement intervals — are making a different kind of claim than the ones that publish degrees of freedom.</p>

<h2>What to watch</h2>

<ul>
<li><strong>Cost per active degree of freedom.</strong> This is the number that matters for a humanoid bill of materials, not the hand's retail price.</li>
<li><strong>Tendon service life.</strong> Ask for cycles to failure under load, and whether a finger can be replaced individually.</li>
<li><strong>Tactile coverage.</strong> A single force sensor in the fingertip is not tactile sensing. Look for array density and whether the data is used in the control loop.</li>
<li><strong>Who owns the design.</strong> Hands are where humanoid makers most often claim self-development while buying modules. The bill of materials usually tells the truth.</li>
</ul>

<p>The dexterous hand is the clearest example of how Chinese manufacturing changes a technology: not by inventing the mechanism, but by turning a laboratory object into a catalogue part with a price, a lead time and a warranty. That is less romantic than a breakthrough and far more consequential.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://www.inspirerobots.com/" target="_blank" rel="noopener">Inspire Robots — dexterous hands and micro actuators ↗</a></li>
<li><a href="https://www.zhaowei.com/" target="_blank" rel="noopener">Zhaowei Machinery — micro drive systems ↗</a></li>
<li><a href="humanoid-robot-race.html">China Robotics Insider: the humanoid race ↗</a></li>
</ul>
"""