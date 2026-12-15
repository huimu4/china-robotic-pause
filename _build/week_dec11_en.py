# -*- coding: utf-8 -*-
"""English body for the Dec 11-15, 2026 weekly dispatch."""

SLUG = "china-robotics-week-dec-11-15.html"
TITLE = "A car brand, a bionic face and a sub-second brain: China's robot week"
DESC = ("Seres launched AIROB, Songyan shipped a full-body bionic human, Striding AI open-sourced a "
        "0.89-second control loop and Ti5 put ten joint lines into production — five days that moved "
        "China's humanoid race from demos to delivery.")
KICKER = "Weekly dispatch · Dec 11–15, 2026"
LEDE = ("Five days, four different bets on the same question: what does a robot company need before it "
        "can be treated as a supplier rather than a demo? A carmaker answered with a brand, a bionic maker "
        "with a body, a Tsinghua spin-out with open weights, and a joint supplier with a takt time.")

BODY = r"""
<p>Between December 11 and 15, Seres put a vehicle-grade badge on a robot programme, Songyan Dynamics stopped selling heads and shipped a full body, Striding AI released a control stack that closes the loop on a real arm in 0.89 seconds, and Ti5 Robot said all ten of its automated joint lines are running at one module every 90 seconds. None of these is a humanoid walking into a factory at scale. Together they show where the bottleneck has moved: from whether the robot can move, to whether the company can supply it.</p>

<h2>A carmaker launches a robot brand before it has a product</h2>

<p>On December 14 in Chongqing, Seres unveiled <strong>AIROB</strong> — AI plus ROBOT — as a physical-AI brand. The first consumer product, a quadruped, is scheduled for December 17. The more consequential detail is what is already running: a humanoid from the same programme is working inside Seres' super factory on real production tasks, according to the company, not in a staged demonstration cell.</p>

<p>The brand inherits whole-vehicle engineering, perception and control, and is meant to run across industrial, service and consumer lines on an open platform. That is the carmaker's advantage in one sentence: the first customer is its own factory, and the quality system, end-of-line testing and supplier base already exist. It also means AIROB can launch a brand before it publishes a price, a payload or a volume target — none of which were disclosed for the quadruped.</p>

<p>The market read it as a sector signal rather than a product event. On December 15 the CSI Robot Index rose 1.53% by late morning and came close to 2% intraday, with Huachangda up 20.06%, Julun Intelligent 9.91% and Veichi Electric 9.70%. Goldman Sachs' mid-December supply-chain call puts global humanoid shipments at roughly 200,000 units in 2027. For a brand with no shipped consumer product, that is a lot of expectation packed into five days.</p>

<h2>Songyan stops shipping heads and ships a body</h2>

<p>Also on December 14, Songyan Dynamics (松延动力) released the full-body version of <strong>X-Head 1</strong> and an original character, “Moyuan”, built on it. The head and neck carry 30 active degrees of freedom; the limbs are posed by hand and the frame stands without an external support. A bionic interaction model coordinates speech, lip movement, facial expression, gaze and head motion.</p>

<p>Songyan says the bionic line is already in volume delivery, with research and education institutions and integrators as the main customers, and deployments in elderly care, culture and tourism, and research. The company's route here has been unusually consistent: a Cai Ming replica on the CCTV Spring Festival Gala in February 2026, the compact X-Head 1 head “Xiaoyue” in April, the W0 and W1 wheeled bionic platforms, and now a complete body.</p>

<p>It is worth being precise about what this is. Thirty degrees of freedom in the head and neck, with manually posed limbs, makes X-Head 1 an animatronic platform for presence and interaction — not a mobile manipulator and not a labour substitute. That is not a criticism. Reception, museum guides, care-home companionship and stage work are real markets with paying customers, and they reward appearance, latency of expression and cost, not payload or takt time. It is simply a different business from the industrial humanoids that dominate the shipment statistics.</p>

<h2>The control loop drops under a second, and the weights are open</h2>

<p>On December 15, Striding AI (正行创新), with Tsinghua University and Infinigence, open-sourced <strong>Lento 1.0</strong>, a real-time embodied System 2 model, together with RUAInfer, the inference stack built for it. The numbers are the story: 0.57 seconds median end-to-end latency in simulation, 0.89 seconds for the closed loop on a real arm, which the team says is 18.1 times and 12.5 times faster than GPT-6 Astra on the same tasks.</p>

<p>The model was fine-tuned on 6,584 closed-loop simulation trajectories, with no teleoperated real-robot data. Across eight simulation benchmarks and ten test splits, its unified score rose from 7.04 for the base model to 52.44, against 54.40 for GPT-6 Astra. The same weights then ran without real-robot fine-tuning on three different bodies — a single Franka arm, a dual-arm ARX X5 and a dual-arm YAM — completing 11 open-world tasks including whiteboard drawing, physical Sudoku and gesture interaction, with an average success rate of 82.5% over 40 trials on the Franka.</p>

<p>The architectural bet is an agent–robot interface, ARI, built from five primitives: visual grounding, target reaching, 3D fine-tuning, gripper control and task termination. If that interface holds across bodies, the System 2 layer becomes portable and the value moves to data and hardware. The caveat is equally clear: 40 trials is a lab sample, the training data is simulation-only, and no factory acceptance test has been published. Sub-second latency is necessary for contact-rich work; it is not sufficient.</p>

<h2>The parts line and the clock</h2>

<p>On December 11, Ti5 Robot said all ten of its automated joint-module assembly lines are in production, each completing a module every 90 seconds, at a plant of 80,000 square metres with more than 1,000 machining and assembly machines. Precision parts and motors are made in-house; the company says a custom bearing turns around in about two weeks and that bringing core components inside cuts the cost of a complete module by more than 60% against sourcing. Every module is tested before it ships and can be traced down to its bolts. Lite-1 covers five sizes from 40 to 80 mm and is 22.5% shorter axially than the previous generation; Core-1 covers six models from 40 to 120 mm at 60% lower cost and price than the Pro-2 series, with an optional torque-sensor version.</p>

<p>That is the supply side answering the demand side. The policy clock is running in the other direction. MOFCOM and Customs Announcement No. 63 of 2026, published on November 30, takes effect on December 29 and puts export licensing on certain legged robots and on core components, software and technology. Unitree fell 8.04% on the first trading day after the announcement. The exposure is not theoretical: 41.07% of its biped shipments went abroad in January–September — roughly 4,600 of about 11,200 units — and overseas revenue was 43.65% of its main business in 2025.</p>

<p>The volume data explains why both sides are moving. Counterpoint counted more than 16,000 humanoid shipments worldwide in the third quarter and more than 38,000 in the first nine months, with AGIBOT at 28.8%, Unitree at 26.1% and UBTECH at 19.8%. For 2027, Smart Analytics Global expects about 86,000 units; Goldman's supply-chain work points to 200,000. A 2.3-times spread on the same year is not a rounding error — it is the difference between a component shortage and a price war.</p>

<p>Three dates settle more than any forecast: December 17, when AIROB's quadruped gets a specification and a price; December 29, when the export-licence regime starts; and the January shipment prints, which will show whether the fourth quarter's production went to customers or into inventory.</p>

<h2>Sources</h2>
<ul class="source-list">
  <li><a href="https://finance.sina.com.cn/tech/digi/2026-12-14/doc-inkeasum3069053.shtml" target="_blank" rel="noopener">Sina Tech, Seres launches physical-AI brand AIROB, 14 December 2026</a> — brand composition, December 17 quadruped, humanoid in the super factory, three business directions.</li>
  <li><a href="https://news.pconline.com.cn/2187/21875010.html" target="_blank" rel="noopener">PConline, Seres unveils AIROB, 14 December 2026</a> — open technology platform, vehicle engineering transfer, industrial/service/consumer plan.</li>
  <li><a href="https://c.m.163.com/news/a/LE6G8LFN0534A4SC.html" target="_blank" rel="noopener">Jiemian via NetEase, robot index rises on AIROB news, 15 December 2026</a> — CSI Robot Index +1.53%, intraday near 2%, Huachangda +20.06%, Julun +9.91%, Veichi +9.70%; Goldman's 2027 estimate of about 200,000 units.</li>
  <li><a href="https://m.weibo.cn/detail/5376353308248310" target="_blank" rel="noopener">Songyan Dynamics via Weibo, X-Head 1 full-body launch, 14 December 2026</a> — 30 active degrees of freedom in head and neck, manual limb posing, bionic interaction model, volume delivery and customer segments.</li>
  <li><a href="http://m.toutiao.com/group/7719367170899067433/" target="_blank" rel="noopener">Striding AI via Toutiao, Lento 1.0 and RUAInfer open-sourced, 15 December 2026</a> — 0.57 s simulation and 0.89 s real-arm latency, 18.1x and 12.5x speed-ups, 6,584 simulation trajectories, 82.5% success over 40 Franka trials, ARI primitives.</li>
  <li><a href="https://enmobile.prnasia.com/releases/apac/ti5-robot-brings-all-10-automated-joint-module-assembly-lines-into-production-560206.shtml" target="_blank" rel="noopener">PR Newswire, Ti5 Robot brings all 10 joint-module lines into production, 11 December 2026</a> — 90-second takt, 80,000 m², in-house parts and motors, 60% cost reduction, Lite-1 and Core-1 specifications.</li>
  <li><a href="https://tech.ifeng.com/c/8yqh1Od8O9p" target="_blank" rel="noopener">Phoenix Tech, export controls on legged robots take effect 29 December, 14 December 2026</a> — Announcement No. 63, licensing scope, Unitree's 8.04% fall, 41.07% export share of biped shipments, 43.65% overseas revenue.</li>
  <li><a href="https://www.ainvest.com/news/chinas-humanoid-robot-factories-are-ready-the-robots-are-still-in-training-2612/" target="_blank" rel="noopener">AInvest, China's humanoid factories are ready, the robots are still in training, 12 December 2026</a> — Counterpoint Q3 shipments above 16,000 and nine-month total above 38,000; vendor shares; SAG 2027 forecast of 86,000 units.</li>
</ul>

<h2>Related analysis</h2>
<ul>
  <li><a href="china-automakers-humanoid-robots.html">Why China's carmakers are the humanoid industry's real backers</a></li>
  <li><a href="china-llm-labs-physical-ai.html">From tokens to torque: China's model labs enter physical AI</a></li>
  <li><a href="china-humanoid-supply-chain.html">The humanoid supply chain, layer by layer</a></li>
  <li><a href="china-robot-exports.html">China's robot exports: who buys, and at what price</a></li>
</ul>
"""