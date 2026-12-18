# -*- coding: utf-8 -*-
SLUG = "cxmt-hbm.html"
TITLE = "ChangXin's HBM problem is not the DRAM. It is the stacking"
DESC = "China's leading DRAM maker has closed much of the gap on commodity memory. High-bandwidth memory is a different problem: through-silicon vias, thin-die handling and advanced packaging, where the bottleneck is equipment and yield, not design."
KICKER = "SEMICONDUCTOR · DEC 18, 2026"
LEDE = "HBM is often described as faster DRAM. It is really a packaging product: eight or twelve dies stacked, drilled, bonded and tested as one. China can make the dies. The stacking is the hard part."
DATE = "2026-12-18"
READ = "8"
IMG = "assets/products/cxmt-hbm.webp"
ALT = "A 12-inch DRAM wafer next to a stacked HBM module on a dark surface"
CAPTION = "HBM stacks eight to twelve DRAM dies with through-silicon vias. Yield falls with each die added, and the equipment to do it is export-controlled."
TAG_EN = "Semiconductor"
TAG_DE = "Halbleiter"
TAGS = ["Semiconductor", "Memory"]
SOURCE_EN = "Sources: company disclosures · industry reporting · analyst estimates"
SOURCE_DE = "Quellen: Unternehmensangaben · Fachpresse · Analystenschätzungen"
SOURCE_KO = "출처: 회사 공시 · 업계 보도 · 애널리스트 추정"

BODY = """
<p>ChangXin Memory Technologies was founded in Hefei in 2016 with a mandate that China had failed at for two decades: build a competitive DRAM business. It shipped its first DDR4 in 2019, moved to DDR5 and LPDDR5 in the following years, and became the country's leading memory maker by volume.</p>

<p>That is a real achievement. DRAM is a commodity with brutal cycle economics, and entering it requires not just a fab but a process recipe, a yield curve and a customer qualification process that takes years. ChangXin did it under export controls that limited its access to the most advanced lithography.</p>

<p>High-bandwidth memory is the next test, and it is a different kind of test. HBM is not a faster DRAM chip. It is a stack of eight or twelve DRAM dies connected vertically by through-silicon vias, mounted on a silicon interposer next to a GPU or accelerator. The product is defined by its packaging as much as its process.</p>

<h2>Why stacking is hard</h2>

<p>Each die in a stack must be thinned to tens of microns, drilled with thousands of vias, filled with copper, bonded to the next die and tested. A single bad die ruins the stack, and the stack is expensive because it contains eight good dies plus the packaging yield loss.</p>

<p>The equipment is specialised: wafer thinners, via etchers, bonders, inspection tools. Much of it is subject to export controls, and the most advanced hybrid bonding tools are effectively unavailable to Chinese fabs. That constrains the roadmap regardless of how good the DRAM process is.</p>

<p>There is also a design problem. HBM requires a base die with a logic interface, and the timing and power delivery across a stack are unforgiving. Memory makers work with GPU designers years in advance to co-optimise. China's GPU ecosystem is young, which makes the co-design loop slower.</p>

<h2>What ChangXin has and has not said</h2>

<p>The company has confirmed advanced DRAM development and has been reported to be working on HBM. It has not published a detailed HBM roadmap with volumes and customers, and reports of sample shipments should be treated as unconfirmed until a customer names the product.</p>

<p>That caution matters because the gap between "HBM samples" and "HBM in a shipping accelerator" is measured in years of qualification. A GPU maker will not design a product around a memory stack that has not run for thousands of hours in a test lab.</p>

<h2>The demand pull</h2>

<p>China's AI accelerator industry needs HBM and cannot buy enough of it. Export controls limit access to advanced memory from the leading suppliers, and domestic accelerators are being designed with whatever memory is available. That creates a captive demand that is unusual in semiconductors.</p>

<p>Captive demand accelerates development and distorts it. A memory maker with a guaranteed domestic customer can iterate faster and accept lower initial yields. It can also ship a product that is adequate for a domestic accelerator but not competitive globally, and never learn the difference until it tries to export.</p>

<h2>The capital question</h2>

<p>HBM capacity is expensive: advanced packaging lines, TSV equipment, test capacity. Chinese memory makers are backed by state funds, which means the investment decision is not purely commercial. That is an advantage in a downturn and a risk in a glut.</p>

<p>The global HBM market is currently sold out and expanding. If Chinese supply arrives in 2027 or 2028, it may meet a market that has already been served by three Korean and American suppliers plus their expansions. The window matters.</p>

<h2>What to watch</h2>

<ul>
<li><strong>Named customers.</strong> An HBM stack qualified by a named Chinese GPU company is the only credible milestone.</li>
<li><strong>Packaging capacity.</strong> Watch investments in TSV and advanced packaging lines, not DRAM wafer starts.</li>
<li><strong>Stack height.</strong> 8-high versus 12-high is a proxy for bonding yield maturity.</li>
<li><strong>Export-control changes.</strong> Every new restriction on bonding or TSV equipment resets the timeline.</li>
</ul>

<p>ChangXin proved that China can build DRAM. HBM will test whether it can build a packaging business, which is a harder and more equipment-dependent thing.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://www.cxmt.com/" target="_blank" rel="noopener">ChangXin Memory — official site ↗</a></li>
<li><a href="semi-equipment-parts.html">China Robotics Insider: the parts inside the tool ↗</a></li>
<li><a href="china-eda.html">China Robotics Insider: China's EDA gap ↗</a></li>
</ul>
"""