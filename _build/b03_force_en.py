# -*- coding: utf-8 -*-
SLUG = "six-axis-force-sensor.html"
TITLE = "Feeling is the next bottleneck: China's six-axis force sensor problem"
DESC = "A robot that cannot feel force cannot assemble, polish or hand over an object safely. Six-axis force/torque sensors are cheap in theory and stubbornly hard in practice — calibration, crosstalk and drift decide who ships."
KICKER = "SENSORS · DEC 18, 2026"
LEDE = "Vision tells a robot where things are. Force tells it whether the thing is yielding, slipping or about to break. The sensor that measures all six components at once is the least glamorous part of embodied AI, and one of the most decisive."
DATE = "2026-12-18"
READ = "7"
IMG = "assets/products/force-torque-sensor.webp"
ALT = "A six-axis force/torque sensor disc mounted on a robot wrist, strain-gauge pockets visible under a blue ring light"
CAPTION = "A six-axis sensor measures three forces and three moments through one elastic body. The difficulty is keeping the six channels from talking to each other."
TAG_EN = "Sensors"
TAG_DE = "Sensorik"
TAGS = ["Sensors", "Components"]
SOURCE_EN = "Sources: ATI Industrial Automation · Kunwei · industry disclosures"
SOURCE_DE = "Quellen: ATI Industrial Automation · Kunwei · Unternehmensangaben"
SOURCE_KO = "출처: ATI Industrial Automation · 쿤웨이 · 기업 공개 자료"

BODY = """
<p>Pick up a phone, insert a connector, wipe a table. Each of these tasks requires a robot to know not just where its hand is but how hard it is pressing. A position-controlled arm can be accurate to a tenth of a millimetre and still crush an egg, because accuracy is not the same as sensitivity.</p>

<p>The device that supplies that sense is a six-axis force/torque sensor, usually mounted between the wrist and the gripper, sometimes in the ankle of a humanoid. It measures three linear forces and three moments in one package, typically 50–100 mm across, and it is the difference between a robot that performs a demo and one that can work next to a person.</p>

<h2>One elastic body, six channels</h2>

<p>Most sensors in production use strain gauges bonded to a machined elastic body. When force is applied, the body deforms by micrometres; the gauges change resistance; a bridge circuit converts that into voltage. Six channels come from carefully placed gauge pairs, and the geometry is designed so that each channel responds mostly to one component.</p>

<p>"Mostly" is where the engineering lives. Real elastic bodies have cross-coupling: press down and the sensor also reports a small moment. Temperature changes the gauge resistance and the stiffness of the body. Overload in one direction can permanently shift the zero point. A sensor that reads correctly on a bench can drift in a factory where the wrist heats up after an hour of motion.</p>

<p>Calibration is the other half. Each unit needs a known set of forces and moments applied in sequence, and the resulting matrix is inverted to produce the output. The calibration rig is itself a precision machine, and the procedure takes time per unit — which is exactly the cost that does not fall with volume as fast as a PCB does.</p>

<h2>Why the market was Japanese and American for so long</h2>

<p>ATI Industrial Automation, based in North Carolina, became the reference supplier for robotic force/torque sensing, with German and Japanese competitors in specific niches. Their advantage was not a secret principle. It was decades of application data: which overload kills a sensor, how to seal it against coolant, how to keep the zero stable across a temperature swing, and how to certify a calibration that a customer's quality team will accept.</p>

<p>Chinese suppliers have narrowed the gap quickly. Kunwei Technology in Beijing, SRI (Yuli Instruments), Bluepoint Touch and XJC are among the names that now appear in collaborative robot and humanoid programmes. The pitch is familiar: comparable specifications, faster delivery, a fraction of the price. The sensors are good enough for cobot polishing, assembly and medical rehabilitation, and the price collapse is real — units that once cost tens of thousands of yuan now quote in the low thousands.</p>

<p>The remaining question is the same one that hangs over reducers. A sensor that meets a datasheet at 25 °C for one hour is not the same product as one that holds zero for three years in a welding cell. The gap shows up in returns, and returns are invisible until volume arrives.</p>

<h2>The humanoid twist</h2>

<p>Humanoids change the requirement in two ways. First, they need more sensors: two wrists, two ankles, sometimes the fingertips, which multiplies unit volume. Second, they need cheaper sensors, because a 40-joint robot with a 20,000-yuan sensor in each ankle cannot compete with a human worker.</p>

<p>That combination is pulling the market toward two architectures. One keeps the mature strain-gauge design and attacks cost through automation and simplified calibration. The other moves to capacitive or optical sensing, which can be cheaper to assemble but harder to make stable over temperature. Neither has won. The strain-gauge camp has the reliability data; the newer camp has the cost curve.</p>

<p>There is also a quiet debate about whether a humanoid needs six axes at all. A wrist that only pushes and pulls might get away with three. But once the task includes inserting a peg, turning a valve or handing over a cup, the moments matter — and the six-axis unit comes back.</p>

<h2>What to watch</h2>

<ul>
<li><strong>Zero-point stability.</strong> Ask for drift over 8 hours at operating temperature, not just accuracy at 25 °C.</li>
<li><strong>Calibration time per unit.</strong> This is the hidden cost. A supplier that has automated the rig can cut price faster than one that has not.</li>
<li><strong>Overload recovery.</strong> A sensor that survives 300% overload without a permanent zero shift is a different product from one that survives on paper.</li>
<li><strong>Who is designed in.</strong> Once a humanoid programme freezes its sensor geometry, switching costs rise sharply. Early design wins matter more than catalogue share.</li>
</ul>

<p>Force sensing is where the embodied-AI story stops being about software. A model can plan a grasp; only a sensor can tell it that the grasp is slipping. China now makes the sensor. The next question is whether it can make it boringly reliable.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://www.ati-ia.com/" target="_blank" rel="noopener">ATI Industrial Automation — force/torque sensors ↗</a></li>
<li><a href="https://www.kunweitech.com/" target="_blank" rel="noopener">Kunwei Technology — official site ↗</a></li>
<li><a href="humanoid-robot-race.html">China Robotics Insider: the humanoid race ↗</a></li>
</ul>
"""