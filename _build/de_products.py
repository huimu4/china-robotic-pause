# -*- coding: utf-8 -*-
"""German products page (25 products)."""
import os, re, io
import de_site as S

ROOT = S.ROOT
EN = io.open(os.path.join(ROOT, "products.html"), encoding="utf-8").read()

meta = {}
order = []
for m in re.finditer(r'(?s)<article class="card">(.*?)</article>', EN):
    b = m.group(1)
    h3 = re.search(r'<h3>(.*?)</h3>', b).group(1).strip()
    img = re.search(r'src="(.*?)"', b)
    tags = [t.group(1) for t in re.finditer(r'class="tag[^"]*">(.*?)</span>', b)]
    links = [l.group(1) for l in re.finditer(r'<a class="site-link" href="(.*?)"', b)]
    meta[h3] = dict(img=img.group(1) if img else "", tags=tags, links=links)
    order.append(h3)

DE = {
 "Unitree G1": ("Unitree G1 – erster seriengefertigter zweibeiniger Humanoid über 10.000 Einheiten",
   "Der erste seriengefertigte zweibeinige Humanoide mit über 10.000 Einheiten. Eine aggressiv bepreiste, standardisierte Plattform für Forscher, Entwickler und zunehmend gewerbliche Kunden weltweit."),
 "Unitree H1 / H2": ("Unitree H1 – der Sprint-Champion unter den Humanoiden",
   "Unitrees Geschwindigkeitsmaschine. 2026 wurde der H1 mit 10 m/s gemessen — nahe am menschlichen Rekord —, während der H2 kräftigere Arme für echte Arbeit bringt. Dazu zeigte das Unternehmen einen „Superman“-Prototyp, der zwei Meter hoch springt."),
 "Agibot Yuanzheng A2": ("Agibot Yuanzheng A2 – vollgroßes Flaggschiff",
   "Das Flaggschiff der Yuanzheng-Familie (远征) — ein vollgroßer Humanoide auf Basis von Agibots eigenen Embodied-Modellen. Agibot lieferte im ersten Halbjahr 2026 rund 8.400 Humanoide aus, weltweit die meisten."),
 "UBTECH Walker S": ("UBTECH Walker S – im echten Schichtbetrieb an Montagelinien",
   "Einer der ersten Humanoiden, der echte Schichten in echten Fabriken fährt und an Automobil-Montagelinien mitarbeitet. UBTECH hob das Walker-S-Ziel für 2026 auf 5.000 Einheiten an und treibt die großflächige Kommerzialisierung voran."),
 "Fourier GR Series": ("Fourier GR-1, GR-2, GR-3 – bis zu 54 Freiheitsgrade",
   "GR-1, GR-2 und GR-3: vollgroße Humanoide mit bis zu 54 Freiheitsgraden, entstanden aus Fouriers Reha-Aktorik. Der GR-3 zielt auf Altenpflege und Haushaltshilfe."),
 "EngineAI T800": ("EngineAI T800 – der Showman",
   "Der Showman unter den Robotern — 1,70 Meter, tanzt, spielt Fußball und kickt seinen Gründer vom Boden. Flaggschiff der Leiter T800 (Allrounder), SA02 (Gewerbe) und PM01 (Forschung)."),
 "Booster Robotics T2": ("Booster T2 – der Roboter-Fußballer",
   "Der Roboter-Fußballer — die Standardplattform bei den World Humanoid Robot Games 2026 und im RoboCup. Der T2 Pro senkte die Systemlatenz auf 4 ms, mit zehnmal mehr Rechenleistung an der Kante als der Vorgänger."),
 "Kepler K2": ("Kepler K2 – Industrie-Humanoid unter 30.000 Dollar",
   "Ein vollgroßer Humanoide für Industrieaufgaben unter 30.000 US-Dollar — Shanghais Herausforderer von Unitrees Volumenstrategie."),
 "LimX Dynamics CL-1": ("LimX CL-1 – dynamisches Treppensteigen",
   "Ein vollgroßer Humanoide auf Basis von LimX' Vierbeiner-Beintechnik — dynamisches Gehen und Treppensteigen aus Shenzhen."),
 "Unitree Go2 / B2": ("Unitree Go2 – der Roboterhund, der global wurde",
   "Der Roboterhund, der zum Weltphänomen wurde — in den USA in Flotten von 50+ für Inspektion und Unterhaltung vermietet. Ein kostengünstiger Beweis, dass chinesische Robotik Hardware in Serie liefern kann."),
 "Benmo Wheel-legged Robots": ("Benmo – Rad-Bein-Plattformen für 50+ Länder",
   "Direktangetriebene Rad-Bein-Plattformen (D1, TITA, „Xingtian“), exportiert in über 50 Länder — von Forschungsplattformen bis zu Liefertests mit JD.com. Gebaut auf Benmos eigenen Direktantriebsmodulen."),
 "LiberAI Dexterous Hands": ("LiberAI – Hände, die Bananen schälen",
   "Ein zweihändiger Fünffinger-Roboter, der Bananen schält, Flaschen öffnet und Pfannen wendet — angetrieben von einem „physischen Weltmodell“, das aus menschlichen Demonstrationen lernt. Die Demo, die im April 2026 die Branche verblüffte, vier Monate nach Gründung."),
 "OriginFlow sEMG Data Platform": ("OriginFlow – die Datenschicht der Manipulation",
   "Keine Hand, sondern das, was sie lehrt: die Erfassung neuromuskulärer Signale, die menschliche Feinmanipulation in Trainingsdaten verwandelt. Die entstehende Datenschicht des Robotik-Stacks."),
 "AlphaBot (AI² Robotics)": ("AlphaBot – Doppelarm für Fabriken",
   "Ein radgetriebener Doppelarmroboter mit Industrierekord — über 50.000 Stunden ohne Kernausfall — im Einsatz in Auto-, Halbleiter- und Biopharmafabriken. Das Vehikel für Guo Yandongs VLA-Modell."),
 "Astribot S1": ("Astribot S1 – Manipulation bei 10 m/s",
   "Der Doppelarm-Roboter mit 10 m/s — faltet Wäsche, schreibt Kalligrafie und montiert in menschenähnlichem Tempo."),
 "Estun Industrial Arms": ("Estun – Chinas Nummer eins bei Industrierobotern",
   "Sechsachser, SCARA und Cobots der Nummer eins unter Chinas Industrierobotermarken — rund 33.400 Einheiten 2025, vor den ausländischen „Big Four“. Tief in Batterie- und PV-Linien."),
 "Mech-Mind 3D Vision & AI": ("Mech-Mind – Augen und Gehirn für Roboterarme",
   "Die „Augen und das Gehirn“ der Industrieroboter: KI-gestützte 3D-Kameras und Software, mit denen Arme ungeordnete Teile greifen, aus Kisten picken und prüfen. Rund 22 % des globalen Markts für KI-3D-Vision."),
 "Tianji Force-Controlled Dual Arm": ("Tianji – kraftgesteuerter Doppelarm",
   "Einer der ersten kraftgesteuerten humanoiden Doppelarmroboter in Serienlieferung — über 2.000 Einheiten in vier Monaten — für Präzisionsaufgaben, die ein sanftes, menschliches Gefühl brauchen."),
 "Zhongding Robot Joints": ("Zhongding – Gelenke, Sensoren, Mikromotoren",
   "Harmonic-Getriebe, Kraftsensoren und Mikromotoren — die „Muskeln und Sehnen“ humanoider Roboter. Rund 300.000 Getriebeeinheiten sind bereits von EngineAI, Fourier und anderen bestellt."),
 "Gausium Cleaning Robots": ("Gausium – Reinigungsroboter in Dutzenden Ländern",
   "Gewerbliche Bodenreinigungsroboter in Dutzenden Ländern — das „langweilige“ Produkt, das still ein 14-Milliarden-Yuan-Geschäft wurde. 2026 startete eine KI-Linie mit SoftBanks US-Arm."),
 "Narwal Robot Vacuums": ("Narwal – Saugroboter mit selbstreinigendem Mopp",
   "Saugroboter mit selbstreinigendem Wischmopp, die aus einem Dongguan-Startup eine globale Marke machten — 2026 Aufträge im Ausland in dreistelliger Millionenhöhe. Aushängeschild der XbotPark-Welle."),
 "DJI Drones": ("DJI – das Referenzprodukt des chinesischen Hardware-Ökosystems",
   "Das Referenzprodukt des chinesischen Hardware-Ökosystems — Consumer-Drohnen, die eine Weltkategorie definierten und dominieren. Der Beweis, dass chinesische Robotik nicht nur aufholt, sondern erfindet."),
 "Yingkan Zhiyi Ornithopter": ("Yingkan Zhiyi – Robotervogel mit Schlagflügeln",
   "Ein Robotervogel mit Schlagflügeln, so lebensecht, dass echte Vögel mitfliegen. Leise, sicher, bionisch — das Fliegen lernte er zuerst in einer selbstgebauten Strömungssimulation."),
 "Ecovacs Deebot": ("Ecovacs Deebot – der Pionier der Haushaltsrobotik",
   "Die Marke, die 2006 die chinesische Saugroboter-Kategorie schuf — heute mit selbstreinigenden Flaggschiffen weltweit."),
 "Roborock S8": ("Roborock S8 – der Hardware-Herausforderer",
   "Der Hardware-Herausforderer — 8.000 Pa Saugkraft, zwei Gummibürsten und selbstentleerende Stationen, die das globale Premiumsegment dominieren."),
}

SECTIONS = [
 ("Kategorie 01", "Humanoide Roboter",
  "Die Paradefigur — und die Kategorie, in der China bei ausgelieferten Einheiten weltweit führt.",
  order[0:8]),
 ("Kategorie 02", "Vierbeiner und Rad-Bein-Roboter",
  "Chinas Roboterhunde sind Exportschlager — und Rad-Bein-Designs verwischen die Grenze zwischen Rad und Fuß.",
  order[8:10]),
 ("Kategorie 03", "Manipulation und filigrane Hände",
  "Die letzte Meile der Robotik: Hände, die können, was menschliche Hände können.",
  order[10:15]),
 ("Kategorie 04", "Industrieroboter und Machine Vision",
  "Das Rückgrat der Branche: Arme, die schweißen, montieren und im Industrietempo greifen.",
  order[15:19]),
 ("Kategorie 05", "Service- und Flugroboter",
  "Von den Robotern, die schon in unserem Alltag sind, zu denen in der Luft.",
  order[19:]),
]


def card(h3):
    m = meta[h3]
    cap, desc = DE[h3]
    img = f'<img class="product-photo" src="../{m["img"]}" alt="{h3}" loading="lazy">' if m["img"] else ""
    tags = "".join(f'<span class="tag">{t}</span>' for t in m["tags"])
    links = []
    for l in m["links"]:
        if l.startswith("database/"):
            continue
        links.append(f'<a class="site-link" href="{l}" target="_blank" rel="noopener">Website ↗</a>')
    return f"""<article class="card">
  {img}
  <p class="product-caption">{cap}</p>
  <h3>{h3}</h3>
  <p>{desc}</p>
  <div class="tag-row">{tags}</div>
  <div class="card-actions">{''.join(links)}</div>
</article>"""


blocks = []
for eye, h2, intro, names in SECTIONS:
    cs = "\n".join(card(n) for n in names if n in DE)
    blocks.append(f"""  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">{eye}</span>
        <h2>{h2}</h2>
        <p>{intro}</p>
      </div>
      <div class="card-grid">
{cs}
      </div>
    </div>
  </section>""")

page = S.head("products.html",
              "Chinesische Robotik-Produkte im Überblick | China Robotics Insider",
              "Die Hardware, die heute wirklich ausgeliefert wird: humanoide Sprinter, filigrane Hände, Industrieroboter, Reinigungs- und Flugroboter — 25 Produkte.",
              published="2026-08-20", modified="2026-12-13", schema="CollectionPage", bc_name="products") + f"""
<body>
<header class="site-header">
  <div class="container nav-wrap">
    <a class="brand" href="index.html" aria-label="China Robotics Insider Startseite">{S.LOGO}<span>China Robotics <b>Insider</b></span></a>
    <button class="nav-toggle" aria-label="Navigation umschalten" aria-expanded="false"><span></span><span></span><span></span></button>
    {S.NAV_HTML}
  </div>
</header>
<main>
  <section class="page-hero">
    <div class="container ph-inner">
      <span class="kicker">Produkte</span>
      <h1>Produkte an der Front</h1>
      <p>Chinas Roboter sind keine Demo-Requisiten mehr. Das sind die Maschinen, die heute ausgeliefert werden — vom Humanoiden mit 10 m/s bis zur Hand, die eine Banane schält.</p>
    </div>
  </section>

{chr(10).join(blocks)}
""" + S.FOOT
io.open(os.path.join(S.DE, "products.html"), "w", encoding="utf-8", newline="\n").write(page)
print("products written", len(order))