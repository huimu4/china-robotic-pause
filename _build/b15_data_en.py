# -*- coding: utf-8 -*-
SLUG = "embodied-data-factory.html"
TITLE = "Inside China's robot data factories, where humans teach machines by hand"
DESC = "Teleoperation rooms in Beijing, Shanghai and Shenzhen pay workers to move robot arms through everyday tasks, all day. The output is a dataset. Whether it is the right dataset is the most expensive open question in embodied AI."
KICKER = "ANALYSIS · DEC 18, 2026"
LEDE = "A data factory looks like a call centre with robot arms. Workers wear motion-capture rigs or hold controllers, repeating pick-and-place motions thousands of times, while cameras record every angle. China is building these at a scale no other country has attempted."
DATE = "2026-12-18"
READ = "8"
IMG = "assets/products/data-factory.webp"
ALT = "A motion-capture performer in a suit with markers, a humanoid robot standing nearby under blue light"
CAPTION = "Motion capture and teleoperation generate the demonstrations. The robot learns from replay, not from watching a person."
TAG_EN = "Embodied AI"
TAG_DE = "Embodied AI"
TAGS = ["Embodied AI", "Data"]
SOURCE_EN = "Sources: AgiBot World dataset paper · innovation centre disclosures · industry reporting"
SOURCE_DE = "Quellen: AgiBot-World-Datensatz · Angaben der Innovationszentren · Fachpresse"
SOURCE_KO = "출처: AgiBot World 데이터셋 논문 · 혁신센터 공시 · 업계 보도"

BODY = """
<p>China's advantage in humanoids is usually described as supply chain. There is a second, less visible advantage: data collection at industrial scale. In Beijing's Yizhuang district, Shanghai's Zhangjiang and several Shenzhen parks, facilities have been built specifically to record humans and robots performing mundane tasks — folding clothes, sorting parcels, wiping tables, plugging cables.</p>

<p>The economics are simple and brutal. A foundation model for manipulation needs demonstrations, and demonstrations are expensive. A single teleoperated hour produces a few hundred episodes. A dataset with a million trajectories requires hundreds of robot-years of recording, or a clever way to multiply what one human does.</p>

<h2>Three ways to make data</h2>

<p><strong>Teleoperation.</strong> A human wears a controller or an exoskeleton and moves the robot's arms. The robot records joint positions, camera images and force. This is the highest-fidelity method and the slowest. It also captures the operator's mistakes, which is useful: a policy trained only on perfect demonstrations fails on the messy real world.</p>

<p><strong>Motion capture.</strong> A human performs the task in a suit, and the motion is retargeted to the robot's kinematics. This is faster and cheaper, because no robot is occupied, but the retargeting loses contact information. The robot sees what the human did, not what the objects felt.</p>

<p><strong>Simulation.</strong> Scenes are generated in physics engines, and policies are trained on synthetic images. This scales infinitely and transfers imperfectly, especially for deformable objects and contact-rich tasks.</p>

<p>Most Chinese companies use all three, weighted by task. AgiBot published a dataset, AgiBot World, built from real robot trajectories across more than a hundred scenes, and framed it as an attempt to give the field a common benchmark rather than a proprietary asset.</p>

<h2>Why a factory, not a lab</h2>

<p>A lab produces a thousand clean demonstrations and a paper. A factory produces a hundred thousand messy ones and a dataset. The difference is throughput, and throughput is what foundation models respond to.</p>

<p>The factory model also creates a labour market. Data collection centres hire workers for repetitive physical tasks, often at wages comparable to light manufacturing. The work is boring, physically tiring and sometimes injured by repetitive strain. It is, for now, cheaper than paying engineers to teleoperate.</p>

<p>The Chinese state has supported this through innovation centres that share equipment and publish standards. That is a coordination function that private companies struggle to provide, because a dataset is only valuable if others adopt the same schema.</p>

<h2>The hard question: is the data right?</h2>

<p>The uncomfortable possibility is that the industry is collecting the wrong data very efficiently. A dataset of table-top pick-and-place teaches a robot about table-top pick-and-place. It does not teach it to open a door, climb a step or recover from a fall.</p>

<p>The second problem is embodiment mismatch. Data collected on one robot's arm does not transfer cleanly to another with different link lengths, gear ratios and compliance. The field's answer is to collect on many embodiments, which multiplies cost.</p>

<p>The third is evaluation. There is no standard test for a manipulation policy the way there is for image recognition. Without one, datasets grow and claims are hard to compare. Several Chinese groups are pushing benchmarks for this reason, and the winner may be the one with the most adopted test, not the most data.</p>

<h2>What to watch</h2>

<ul>
<li><strong>Dataset adoption.</strong> Downloads and third-party citations matter more than terabytes.</li>
<li><strong>Cost per usable hour.</strong> The number that determines whether scaling data is a business or a subsidy.</li>
<li><strong>Cross-embodiment transfer.</strong> A policy trained on one robot working on another is the real test of generality.</li>
<li><strong>Benchmark convergence.</strong> Watch which evaluation suite Chinese labs standardise on; it will shape the next two years of claims.</li>
</ul>

<p>Data is the least glamorous input in embodied AI and the one most likely to decide the outcome. China is betting that volume plus standardisation beats elegance. It is a bet the country has won before in other industries.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://agibot-world.com/" target="_blank" rel="noopener">AgiBot World — dataset ↗</a></li>
<li><a href="https://www.agibot.com/" target="_blank" rel="noopener">AgiBot ↗</a></li>
<li><a href="galbot-synthetic-data.html">China Robotics Insider: Galbot and synthetic data ↗</a></li>
</ul>
"""