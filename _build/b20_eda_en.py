# -*- coding: utf-8 -*-
SLUG = "china-eda.html"
TITLE = "China's EDA industry is winning the point tools and losing the flow"
DESC = "Empyrean, Primarius and X-Epic have credible products in simulation, device modelling, verification and yield. The gap is the integrated digital flow that a chip team runs from RTL to GDS — and the ecosystem habits built around it."
KICKER = "SEMICONDUCTOR · DEC 18, 2026"
LEDE = "EDA looks like software. It is really an accumulated agreement about how a chip is designed. China can write the tools. Replacing the agreement is the harder project."
DATE = "2026-12-18"
READ = "8"
IMG = "assets/products/eda.webp"
ALT = "An engineer reviewing chip layout routing on two monitors, blue light on their face"
CAPTION = "The value of EDA is not one tool. It is the handoff between tools, where a decade of corner cases is encoded."
TAG_EN = "Semiconductor"
TAG_DE = "Halbleiter"
TAGS = ["Semiconductor", "EDA"]
SOURCE_EN = "Sources: company disclosures · industry reporting · analyst estimates"
SOURCE_DE = "Quellen: Unternehmensangaben · Fachpresse · Analystenschätzungen"
SOURCE_KO = "출처: 회사 공시 · 업계 보도 · 애널리스트 추정"

BODY = """
<p>China's EDA industry has real companies with real products. Empyrean Technology, spun out of a state research institute, sells analog and display design tools and has expanded into digital implementation. Primarius focuses on device modelling and SPICE simulation. Semitronix works on yield and test chip design. X-Epic and Univista build verification tools.</p>

<p>In specific niches these tools are competitive. Analog design, where the flow is less standardised and engineers value a good schematic editor, is a genuine Chinese strength. Display panel design, a market the global majors under-served, is another.</p>

<p>The gap is the digital flow: synthesis, place and route, timing signoff, physical verification, all integrated and validated against the same process design kits that the foundries support. That is where most advanced chip design happens, and where the three American vendors are entrenched.</p>

<h2>Why the flow is sticky</h2>

<p>A chip team does not buy a tool. It buys a methodology. The scripts, the corner cases, the waiver database and the engineer's muscle memory are all built around a specific flow. Changing one step means revalidating the whole chain, and a failed tape-out costs tens of millions of dollars.</p>

<p>EDA vendors reinforce this with integrated platforms, where a tool from the same family hands off cleanly to the next. A point tool can be better than the incumbent and still lose, because it does not fit the handoff.</p>

<p>The foundries reinforce it again. A process design kit is validated against specific tools. If a Chinese EDA vendor is not certified for a given node, its users cannot tape out there, no matter how good the tool is.</p>

<h2>The export-control shock</h2>

<p>In 2025 the United States restricted EDA exports to China for advanced nodes, then partially relaxed the measure. The episode did more for Chinese EDA adoption than years of subsidy, because it showed customers that the alternative could disappear.</p>

<p>The effect is uneven. A large chip company with a mature flow will not switch overnight; it will qualify a second tool in parallel and keep it as a hedge. A startup designing a mature-node chip has less to lose and may start domestic.</p>

<p>The restriction also revealed a dependency that is easy to miss: many Chinese EDA products are built on open-source foundations or licensed kernels. A restriction on those layers would be more damaging than one on the finished tool.</p>

<h2>The talent and the method</h2>

<p>EDA is a field where a small number of engineers with twenty years of corner-case experience determine quality. China has few of them, and the global vendors pay well to keep them. Hiring is the binding constraint, not capital.</p>

<p>The method matters too. A modern EDA tool is validated on thousands of designs, and the bugs are found by customers at the leading edge. A domestic vendor with domestic customers on mature nodes accumulates experience more slowly.</p>

<h2>What success would look like</h2>

<p>Not a full replacement of the American flow. More likely a bifurcation: Chinese chips at mature and specialty nodes designed on a domestic flow, and advanced chips still designed on foreign tools where legally available. That is a workable outcome for most of China's chip demand, which is not leading-edge.</p>

<p>The strategic risk is the opposite of failure. A protected domestic EDA market could produce tools that are adequate at home and uncompetitive abroad, and a generation of engineers who never learn the global flow. That would be a self-inflicted ceiling.</p>

<h2>What to watch</h2>

<ul>
<li><strong>Foundry certification.</strong> A tool certified by a leading Chinese foundry for a named node is worth more than a benchmark.</li>
<li><strong>Full-flow claims.</strong> "Digital full flow" is a marketing phrase until a customer tapes out a complex chip on it.</li>
<li><strong>Revenue mix.</strong> License revenue from repeat customers signals stickiness; project revenue does not.</li>
<li><strong>Open-source dependency.</strong> Watch for disclosures about licensed kernels and upstream projects.</li>
</ul>

<p>China will probably build a working domestic EDA flow for the nodes it can manufacture. The question is whether that flow becomes a platform that exports, or a walled garden that limits the companies inside it.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://www.empyrean.com.cn/" target="_blank" rel="noopener">Empyrean Technology — official site ↗</a></li>
<li><a href="https://www.primarius-tech.com/" target="_blank" rel="noopener">Primarius — official site ↗</a></li>
<li><a href="https://www.semitronix.com/" target="_blank" rel="noopener">Semitronix — official site ↗</a></li>
</ul>
"""