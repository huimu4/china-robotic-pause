# -*- coding: utf-8 -*-
SLUG = "low-altitude-infrastructure.html"
TITLE = "The low-altitude economy is really an air-traffic-control problem"
DESC = "China has written the low-altitude economy into national plans and built demonstration routes in a dozen cities. The bottleneck is not aircraft. It is airspace, communications and the unglamorous business of managing thousands of simultaneous flights."
KICKER = "LOW-ALTITUDE · DEC 18, 2026"
LEDE = "Every city wants a drone delivery route. Very few want to run the radar, the spectrum and the liability that comes with a thousand of them."
DATE = "2026-12-18"
READ = "8"
IMG = "assets/products/low-altitude.webp"
ALT = "A rooftop vertiport with a white H marking at blue hour, city towers behind"
CAPTION = "A landing pad is the visible part. The invisible part is the network that decides who may use it, when, and at what altitude."
TAG_EN = "Low-altitude"
TAG_DE = "Tiefflug"
TAGS = ["Low-altitude", "Infrastructure"]
SOURCE_EN = "Sources: State Council and NDRC documents · Shenzhen regulations · industry reporting"
SOURCE_DE = "Quellen: Staatsrat und NDRC · Shenzhener Regelwerk · Fachpresse"
SOURCE_KO = "출처: 국무원·NDRC 문건 · 선전 조례 · 업계 보도"

BODY = """
<p>China's low-altitude economy moved from a niche phrase to a national priority in about two years. It appeared in the government work report in 2024, the National Development and Reform Commission set up a low-altitude economy department at the end of 2024, and local governments from Shenzhen to Hefei to Suzhou published action plans and subsidy schemes.</p>

<p>Most of the public attention goes to aircraft: eVTOLs, cargo drones, flying cars. The harder work is on the ground — and in the air — where a flight has to be deconflicted with hundreds of others, tracked, and insured.</p>

<h2>Airspace is the scarce resource</h2>

<p>China's low-altitude airspace has historically been tightly controlled, with flight approvals handled case by case. The 2024 regulation on unmanned aircraft introduced a category of "flyable airspace" below 120 metres for light drones, which sounds like open skies and is not: the rules still require registration, operator qualifications, and in many areas a filing before flight.</p>

<p>The gap between "allowed" and "easy" is where the industry lives. A delivery route that needs a manual approval every day is not a business. A route that is pre-cleared, digitised and monitored is.</p>

<p>Shenzhen has gone furthest, with a local low-altitude regulation and a plan built around four networks: physical facilities, communications, flight routes and services. That framing is useful because it names the four things that have to exist simultaneously.</p>

<h2>The communications layer</h2>

<p>Below 300 metres, cellular coverage is patchy and GPS accuracy degrades in urban canyons. China's answer is 5G-A, the advanced version of 5G, with integrated sensing and communication: base stations that both connect and detect, acting as a low-altitude radar network.</p>

<p>That is a genuinely interesting technical bet. If a telecom operator can sell "airspace as a service" — coverage, surveillance and identity for drones — the economics of low-altitude operations change, because the operator already owns the towers and the spectrum.</p>

<p>The risk is that sensing performance in rain, clutter and dense urban environments is harder than the demonstrations suggest. A radar that detects a drone at 500 metres in a lab may struggle to distinguish it from a bird or a crane in a city.</p>

<h2>The vertiport and landing-point problem</h2>

<p>Drone delivery needs landing points, not airports. A rooftop, a community locker, a hospital helipad. Each one needs power, security, a data link, and a property owner willing to accept liability.</p>

<p>Chinese cities have built thousands of drone take-off and landing points, mostly for logistics and inspection. Utilisation is low, and many are demonstration assets. The ones that work are tied to a specific use: a hospital blood bank, a courier hub, a power line inspection route.</p>

<h2>Who pays</h2>

<p>Low-altitude infrastructure is being funded by a mix of local government, telecom operators and the companies that need it. That works while the strategic value is high and the volumes are low. It becomes harder when a city has to justify an operating budget for a network that carries a few hundred flights a day.</p>

<p>The comparison is public transport. A metro is subsidised because it moves millions. A drone network that moves parcels for a logistics company is a private service with a public safety dimension, and the cost-sharing model is still unsettled.</p>

<h2>What to watch</h2>

<ul>
<li><strong>Pre-cleared routes.</strong> The number of routes that can be flown without daily approval is the real measure of reform.</li>
<li><strong>5G-A sensing coverage.</strong> Ask for detection performance in rain and clutter, not in a demo field.</li>
<li><strong>Landing-point utilisation.</strong> Flights per point per day, not points built.</li>
<li><strong>Insurance products.</strong> An actuarily priced drone liability policy is a sign the risk is being measured.</li>
</ul>

<p>China is building the low-altitude economy the way it builds other infrastructure: fast, at scale, and with the operating model figured out later. That has worked before. It has also left a lot of unused assets.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://www.ndrc.gov.cn/" target="_blank" rel="noopener">NDRC — official site ↗</a></li>
<li><a href="https://www.caac.gov.cn/" target="_blank" rel="noopener">CAAC — official site ↗</a></li>
<li><a href="evtol-certification.html">China Robotics Insider: eVTOL certification ↗</a></li>
</ul>
"""