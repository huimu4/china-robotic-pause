# -*- coding: utf-8 -*-
"""German companies page (25 profiles, 5 sectors)."""
import os, re, io
import de_site as S

ROOT = S.ROOT
EN = io.open(os.path.join(ROOT, "companies.html"), encoding="utf-8").read()

# pull image + site link per card from the English page
meta = {}
for m in re.finditer(r'(?s)<article class="profile-card">(.*?)</article>', EN):
    b = m.group(1)
    name = re.search(r'class="pname">(.*?)<span', b).group(1).strip()
    img = re.search(r'src="(.*?)"', b).group(1)
    site_m = re.search(r'site-link" href="(.*?)"', b)
    meta[name] = (img, site_m.group(1) if site_m else "")

DATA = {
 "Humanoid & Embodied AI": ("Sektor 01", "Humanoide & Embodied AI",
   "Der dichteste und am besten finanzierte Teil der Branche. China lieferte 2025 rund 18.000 Humanoide aus — die Mehrheit der Weltproduktion. Die Rechnung bestimmen Aktoren, und die Aktoren die Motoren.",
   [
    ("Unitree Robotics", "宇树科技", "Hangzhou · gegründet 2016",
     "Die Kostenmaschine. Begann mit Vierbeinern und ist heute der größte Humanoid-Auslieferer der Welt (5.500+ Einheiten 2025, G1 über 10.000). Bekannt für aggressive Preise, vollständig selbst entwickelte Aktorik und virale Testvideos. Der Star-Market-Antrag war in Rekordzeit von 73 Tagen durch.",
     "Der H1 lief 2026 10 m/s; Ziel für 2026: 10.000–20.000 Einheiten."),
    ("Agibot", "智元机器人", "Shanghai · gegründet 2023",
     "Von Huaweis „Genie“ Peng Zhihui und Ex-Huawei-VP Deng Taihua gegründet. In drei Jahren 15 Mrd. Yuan Bewertung, zehn Finanzierungsrunden, über 50 Investoren. Überholte Unitree im ersten Halbjahr 2026 bei Humanoid-Auslieferungen (~8.400 Einheiten, ~44 % Anteil) und strebt an die Hongkonger Börse.",
     "Produktfamilien Yuanzheng (远征) und Lingxi (灵犀)."),
    ("UBTECH", "优必选", "Shenzhen · gegründet 2012",
     "Das erste börsennotierte Humanoid-Unternehmen der Welt (HKEX 09880, Dezember 2023). Bekannt für die Walker-Serie und den ersten Humanoiden, der eine Börsenglocke läutete. 2026 ist das Jahr der großflächigen Kommerzialisierung: Das Walker-S-Ziel wurde auf 5.000 Einheiten erhöht, die Kapazität auf 10.000 geplant.",
     "Gründer Zhou Jian verkaufte dreimal sein Haus, um das Unternehmen am Leben zu halten."),
    ("Fourier Intelligence", "傅利叶智能", "Shanghai · gegründet 2015",
     "Ein Veteran der Reha-Robotik, der in vollgroße Humanoide wechselte. Der GR-1 (2023) gehörte zu den ersten seriengefertigten Vollformat-Humanoiden, GR-2 und GR-3 folgten. Unterstützt von SoftBank Vision Fund 2 und Saudi Aramcos Prosperity7; insgesamt rund 190 Mio. US-Dollar eingesammelt.",
     "Fourier ActionNet, ein großer Trainingsdatensatz für Humanoide, ist quelloffen."),
    ("EngineAI", "众擎机器人", "Shenzhen · gegründet 2023",
     "Von Zhao Tongyang (früher Robotikchef bei XPeng) gegründet. Mit dem T800 erreichte EngineAI 10 Mrd. Yuan Bewertung — jener Humanoide, der seinen Gründer durch den Showroom kickte. Produktleiter: T800 (Allrounder), SA02 (Gewerbe), PM01 (Forschung). Auf dem Weg nach Hongkong.",
     "200 Mio. US-Dollar Series B 2026, geführt von Hennan Fund und Luxshare."),
    ("AI² Robotics", "智平方", "Shenzhen · gegründet 2023",
     "Gründer Guo Yandong setzt auf End-to-End-VLA-Modelle. Die AlphaBot-Roboter (爱宝) arbeiten bereits in Auto-, Halbleiter- und Biopharmafabriken. Zuletzt über 20 Mrd. Yuan bewertet — laut Berichten das erste Embodied-AI-Unicorn der Greater Bay Area.",
     "Eigenes GOVLA-Foundation-Modell über den gesamten Stack."),
    ("LiberAI", "将闲科技", "gegründet 2025",
     "Das Weltmodell-Startup des Tsinghua-Doktoranden Liu Songming. In vier Monaten zeigte es einen Zweihandroboter, der Bananen schält, Deckel dreht und Pfannen wendet — feine Manipulation gilt als die letzte Meile der Robotik. Fast 500 Mio. Yuan in sechs Monaten von Sequoia China, Meituan, Shunwei und ZhenFund.",
     "Einziges chinesisches Team, das die UMI-Datenschleife durchgängig schließt."),
    ("Booster Robotics", "加速进化", "Peking · gegründet 2023",
     "Gegründet von Cheng Hao, dem früheren Kapitän von Tsinghuas „Huoshen“-Roboterfußballteam. Booster setzt auf Entwickler-Ökosysteme und Bildung; die T-Serie war 2026 der Standard-Roboter bei den World Humanoid Robot Games und im RoboCup. 2026 kamen fast 1 Mrd. Yuan zusammen.",
     "Rund 92 % der Teams bei den World Humanoid Games 2026 nutzten die Plattform."),
    ("OriginFlow", "渊澈太初", "gegründet 2025",
     "Kein Roboterhersteller, sondern eine Datenschicht: Über neuromuskuläre Signale (sEMG) erfasst OriginFlow, wie menschliche Hände feine Aufgaben lösen, und macht daraus Trainingsdaten — mit Aufträgen aus Industrie und Haushaltsservice. Über 500 Mio. Yuan in fünf Monaten von Monolith, 58 und anderen.",
     "Gründer Qin Shentao, 26, Tsinghua-Doktorand aus einem abgelegenen Dorf."),
   ]),
 "Industrial Robots": ("Sektor 02", "Industrieroboter",
   "2025 überholten Inlandsmarken bei Industrierobotern erstmals die ausländischen Anbieter. Das sind die Führer.",
   [
    ("SIASUN", "新松机器人", "Shenyang · gegründet 2000",
     "Chinas erstes Robotikunternehmen, benannt nach dem „Vater der chinesischen Robotik“, Jiang Xinsong. Der Altmeister der Branche deckt Industrieroboter, mobile Roboter und zuletzt humanoide Forschungsplattformen ab. Notiert in Shenzhen und Hongkong.",
     "2000 aus dem Shenyang Institute of Automation ausgegründet."),
    ("Estun", "埃斯顿", "Nanjing · gegründet 1993",
     "Die neue Nummer eins. 2025 lieferte Estun rund 33.400 Industrieroboter (~10,6 % Anteil) — erstmals führte eine chinesische Marke den Inlandsmarkt vor den ausländischen „Big Four“. Vertikal integriert: über 80 % Eigenanteil, inklusive Servoantrieben und Steuerungen. A- und H-Aktie (2026).",
     "Seit acht Jahren die Nummer eins unter chinesischen Marken."),
    ("Inovance", "汇川技术", "Shenzhen · börsennotiert seit 2010",
     "SCARA-Führer und Chinas größtes Unternehmen für Motion Control und Antriebe, entstanden aus Huaweis Elektrik-Team. Inovance ging einen anderen Weg als Estun: aus der großen Servo- und PLC-Basis heraus in komplette Roboterarme. Rund 9–12 % des heimischen Industrierobotermarkts.",
     "Ein Gigant der Fabrikautomation — nicht nur der Roboterarme."),
   ]),
 "Service & Cleaning Robots": ("Sektor 03", "Service- und Reinigungsroboter",
   "China ist der größte Markt für Saugroboter — und seine gewerblichen Reinigungsroboter wischen heute auf fünf Kontinenten.",
   [
    ("Gausium", "高仙机器人", "Shanghai · gegründet 2013",
     "Der „langweilige“ Gewinner: 13 Jahre Reinigungsroboter für Gewerbe statt Humanoiden-Hype. 14 Mrd. Yuan Bewertung, Geräte in Dutzenden Ländern, Hongkong-IPO in Vorbereitung. 2026 startete eine neue KI-Reinigungslinie mit SoftBanks US-Arm.",
     "Über 1 Mrd. Yuan Bestellungen am Starttag des Nordamerika-Launches 2026."),
    ("Narwal", "云鲸智能", "Dongguan · gegründet 2016",
     "Der Saugroboter-Liebling aus Dongguan, gegründet von Zhang Junbin, einem Schüler von Li Zexiang und XbotPark. Berühmt für selbstreinigende Wischmopps. Stark im Ausland: Hunderte Millionen Yuan Auslandsaufträge 2026 und eine Partnerschaft mit der europäischen Sebo-Gruppe. Bewertung über 10 Mrd. Yuan.",
     "Aushängeschild des XbotPark-Netzwerks."),
    ("Roborock", "石头科技", "Peking · börsennotiert seit 2020",
     "Von Xiaomi-unterstützten Ingenieuren um Chang Jing gegründet, machte Roborock Saugroboter zur globalen Konsumentenmarke. 2020 am STAR Market notiert; nach Umsatz konstant unter den weltweit führenden Herstellern.",
     "Eines der profitabelsten Consumer-Robotik-Unternehmen Chinas."),
    ("Ecovacs", "科沃斯", "Suzhou · gegründet 1998",
     "Pionier der chinesischen Haushaltsrobotik — 1998 als Staubsauger-OEM gestartet, dann unter Deebot auf autonome Bodenreiniger umgestellt. Börsengang 2018. Das Unternehmen, das die chinesische Saugroboter-Kategorie praktisch geschaffen hat.",
     "Gegründet von Qian Dongqi, einem früheren Werkstattleiter aus Suzhou."),
   ]),
 "Aerial & Special Robots": ("Sektor 04", "Flug- und Spezialroboter",
   "Jenseits der Bodenroboter: der Drohnenkönig der Welt und eine neue Generation bionischer Flieger.",
   [
    ("DJI", "大疆创新", "Shenzhen · gegründet 2006",
     "Der globale Drohnen-Champion, von Wang Tao in einer 20-Quadratmeter-Garage gegründet. DJI dominiert Consumer-Drohnen weltweit und setzt den Referenzpunkt für Chinas Hardware-Ökosystem: eine Kategorie, die es erfunden hat, und eine Marke, die die Welt kennt.",
     "Der Beweis für Li Zexiangs Modell der Studentengründer."),
    ("Yingkan Zhiyi", "鹰瞰智翼", "Shenzhen · gegründet 2025",
     "Das weltweit erste Unternehmen für Ornithopter-Roboter mit Embodied Intelligence. Gegründet von Post-00-Doktoranden der Shanghai Jiao Tong University um Chen Hao, mit eigener Strömungssimulation („Vortrix“) für den Flug. Drei Finanzierungsrunden in drei Monaten.",
     "In Flugtests folgten echte Vögel den Robotervögeln."),
   ]),
 "Components, Data & the Ecosystem": ("Sektor 05", "Komponenten, Daten und Ökosystem",
   "Die Schaufeln und Hacken des Roboterbooms — und der Inkubator, der sie hervorbringt.",
   [
    ("Mech-Mind", "梅卡曼德", "Peking · gegründet 2016",
     "KI plus 3D-Vision als „Augen und Gehirn“ für Industrieroboter. Gründer Shao Tianlan brachte deutsche Ingenieursdisziplin zurück und verband sie mit chinesischer KI und Fertigungskosten. Rund 22 % des globalen Markts für KI-3D-Vision-Komponenten; etwa die Hälfte des Umsatzes kommt aus dem Ausland.",
     "Lieferungen in rund 50 Länder; Börsengang in Hongkong 2026."),
    ("Zhongding Co.", "中鼎股份", "Anhui · börsennotiert seit 2006",
     "Vom Gummidichtungshersteller zum Roboter-Gelenk-Imperium. Nach einem Jahrzehnt europäischer Zukäufe — darunter ein französisches Unternehmen für 1 Euro — ist Zhongding heute Top-Zulieferer von Harmonic-Getrieben, Kraftsensoren und Mikromotoren für Humanoide, mit rund 300.000 Getriebebestellungen von EngineAI, Fourier und anderen.",
     "Ziel 2026: 320 Mio. Yuan Robotikumsatz, 2027 Verdopplung auf 900 Mio."),
    ("Lingyi iTech", "领益智造", "Shenzhen · HK-Notierung 2026",
     "Die „Apple-Lieferkettenkönigin“, die Roboterhardware baut. Nach dem Hongkong-Börsengang im Juni 2026 (8,3 Mrd. HKD eingesammelt) investiert Lingyi in KI-Server, E-Autos sowie Humanoiden-Gelenke und -Skelette — Ziel: Top 3 der globalen Robotik-Hardware.",
     "Vorsitzende Zeng Fangqin: von der Mietwerkstatt auf über 100 Mrd. Yuan Marktwert."),
    ("Tianji Intelligent", "天机智能", "Dongguan · gegründet 2015",
     "Der Kraftsteuerungs-Spezialist für humanoide Doppelarme aus Songshan Lake — einer der ersten Anbieter, die kraftgesteuerte Zweiarmer-Humanoide in Stückzahlen lieferten: über 2.000 Einheiten in vier Monaten. 2026 von Hillhouse, Meituan und Tencent unterstützt, Unicorn-Status.",
     "Von der „Werkbank der Welt“ zum Roboterexporteur, gebaut in Dongguan."),
    ("Topstar", "拓斯达", "Dongguan · börsennotiert seit 2017",
     "Der Leitbetrieb der Dongguaner Roboter-Kette, aufgebaut auf Spritzguss-Automation. 2025 rund 12.000 Roboter ausgeliefert und mit „Xiaotuo“ den ersten Humanoiden für die Spritzgusszelle vorgestellt. Hongkong-Antrag im Januar 2026.",
     "Umsatz 2025: 2,51 Mrd. Yuan, zurück in der Gewinnzone."),
    ("Benmo", "本末科技", "Dongguan · gegründet 2018",
     "Spezialist für Direktantriebsmodule mit über 60 % Inlandsanteil in seiner Nische, dazu rad-beinige Roboter (D1, TITA, „Xingtian“), exportiert in über 50 Länder. Partnerschaft mit JD für Lieferungen der letzten Meile. Auf dem Weg nach Hongkong.",
     "Ein XbotPark-Unternehmen aus Dongguan."),
    ("XbotPark", "松山湖机器人基地", "Dongguan · gegründet 2014",
     "Li Zexiangs Hardware-Inkubator in Songshan Lake — die „Hogwarts der Robotik“. Über 80 Firmen ausgebrütet, mehrere Unicorns, DJI als Gründungslegende. Das Modell läuft heute in Ningbo, Changzhou, Chongqing, Shenzhen und Hongkong.",
     "6+ Unicorns; zu den Alumni zählen DJI, Narwal und weitere."),
   ]),
}


def card(name, cn, role, bio, fact):
    img, site = meta.get(name, ("", ""))
    imgtag = f'<img class="product-photo" src="../{img}" alt="{name}" loading="lazy">' if img else ""
    sitetag = f'<a class="site-link" href="{site}" target="_blank" rel="noopener">Website ↗</a>' if site else ""
    return f"""<article class="profile-card">
  {imgtag}
  <div class="profile-top">
    <div class="avatar">{cn[0] if cn else name[0]}</div>
    <div><div class="pname">{name} <span class="cn">{cn}</span></div><div class="prole">{role}</div></div>
  </div>
  <p class="bio">{bio}</p>
  <div class="fact"><strong>Fakt:</strong> {fact}</div>
  {sitetag}
</article>"""


sections = []
for _, (eyebrow, h2, intro, comps) in DATA.items():
    cards = "\n".join(card(*c) for c in comps)
    sections.append(f"""  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">{eyebrow}</span>
        <h2>{h2}</h2>
        <p>{intro}</p>
      </div>
      <div class="profile-grid">
{cards}
      </div>
    </div>
  </section>""")

body = f"""
<p>Mehr als 47 Humanoid-Startups, ein Industrierobotermarkt unter den weltweit größten und eines der aggressivsten Hardware-Ökosysteme überhaupt. Hier ist die Landschaft, Sparte für Sparte.</p>
<p><a class="btn-primary" href="database/companies-directory.html">Alle Firmenprofile in der Datenbank →</a></p>
"""

page = S.head("companies.html",
              "Chinas Robotik-Unternehmen und Startups | China Robotics Insider",
              "Die Landschaft der chinesischen Robotik: humanoide Unicorns, Industriegiganten, Reinigungsrobotik und Zulieferer — 25 Profile in fünf Sparten.",
              published="2026-08-20", modified="2026-12-13", schema="CollectionPage", bc_name="companies") + f"""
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
      <span class="kicker">Unternehmen</span>
      <h1>Unternehmen und Startups</h1>
      <p>Mehr als 47 Humanoid-Startups, ein Industrierobotermarkt unter den Top drei und eines der aggressivsten Hardware-Ökosysteme der Welt.</p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="prose" style="max-width:860px;">
{body}
      </div>
    </div>
  </section>

{chr(10).join(sections)}
""" + S.FOOT
io.open(os.path.join(S.DE, "companies.html"), "w", encoding="utf-8", newline="\n").write(page)
print("companies written", len(meta))