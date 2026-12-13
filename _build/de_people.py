# -*- coding: utf-8 -*-
"""German people overview + 21 person pages."""
import os, io, re
import de_site as S

ROOT = S.ROOT
EN = io.open(os.path.join(ROOT, "people.html"), encoding="utf-8").read()
imgmap = {}
for m in re.finditer(r'(?s)<article class="profile-card">(.*?)</article>', EN):
    b = m.group(1)
    nm = re.search(r'class="pname">(.*?)</div>', b).group(1).strip()
    im = re.search(r'src="(.*?)"', b)
    imgmap[nm] = im.group(1) if im else "assets/og-default.jpg"

P = [
 ("person-jiang-xinsong", "Jiang Xinsong", "蒋新松", "Der Vater der chinesischen Robotik · 1931–1997",
  "Die Gründungsfigur der ganzen Branche. 1972, als kaum jemand in China Robotik ernst nahm, schlug er den Bau von Robotern vor; 1980 stellte sein Team den ersten chinesischen Industrieroboter fertig. Später kam das erste unverkabelte Unterwasserfahrzeug für 6.000 Meter Tiefe hinzu. Er war leitender Wissenschaftler der Automatisierung im 863-Programm und starb 1997 an Überarbeitung — drei Jahre bevor das nach ihm benannte Unternehmen gegründet wurde.",
  ["1972: Vorschlag, in China Roboter zu bauen", "1980: erster chinesischer Industrieroboter (Teach-and-Playback)", "1986: leitender Wissenschaftler im 863-Programm", "Posthum Namensgeber von SIASUN (新松)"],
  "Pionier", "1931–1997"),
 ("person-qu-daokui", "Qu Daokui", "曲道奎", "Mitgründer, SIASUN",
  "Jiang Xinsongs wichtigster Schüler, promoviert und aus Deutschland zurückgekehrt, um die Kommerzialisierung der chinesischen Robotik voranzutreiben. Im April 2000 führte er mehr als 30 Forscher aus dem Shenyang Institute of Automation und gründete SIASUN — aus Jahrzehnten Laborforschung wurde Chinas erstes Robotikunternehmen.",
  ["Promotion, Forschungsaufenthalt in Deutschland", "2000: Ausgründung von SIASUN mit 30+ Forschern", "Aufbau von Industrie- und Mobilrobotik-Linien", "Börsengänge in Shenzhen und Hongkong"],
  "Pionier", "—"),
 ("person-li-zexiang", "Li Zexiang", "李泽湘", "Professor und Inkubatorgründer · „Pate von DJI“",
  "Ein Professor der Hong Kong University of Science and Technology, der lernte, Gründer zu produzieren. Seine Studierenden gründeten über 50 Firmen. 2014 startete er in Dongguans Songshan Lake den Inkubator XbotPark, aus dem mehr als 80 Hardwarefirmen und mehrere Unicorns hervorgingen — mit DJI als Krönung. Sein Rezept aus Lieferkettennähe und disziplinierter Hardware-Ausbildung wird heute in ganz China kopiert.",
  ["Professor an der HKUST", "2014: Gründung von XbotPark in Songshan Lake", "80+ Hardwarefirmen, mehrere Unicorns", "Standorte in Ningbo, Changzhou, Chongqing, Shenzhen, Hongkong"],
  "Pionier", "—"),
 ("person-wang-tao", "Wang Tao", "汪滔", "Gründer, DJI",
  "Das widerwillige Genie der chinesischen Hardware. Sein Abschlussprojekt stürzte in einer Live-Demo ab — Note C, Auslandspläne dahin. Professor Li Zexiang nahm ihn trotzdem als Masterstudenten. 2006 gründete Wang DJI in einer 20-Quadratmeter-Garage in Shenzhen; heute dominiert das Unternehmen den globalen Consumer-Drohnenmarkt.",
  ["2006: Gründung von DJI in Shenzhen", "Aufstieg zum weltgrößten Drohnenhersteller", "Aufbau eines Zulieferer-Ökosystems in Shenzhen", "Vorbild für die Gründergeneration danach"],
  "Pionier", "—"),
 ("person-wang-xingxing", "Wang Xingxing", "王兴兴", "Gründer, Unitree Robotics · geb. 1990",
  "Der Post-90er-Gründer, der kostenoptimierte Vierbeiner in die meistverkauften Humanoiden der Welt verwandelte. 2025 lieferte Unitree über 5.500 Humanoide aus und führte damit global; der G1 war der erste seriengefertigte Humanoide über 10.000 Einheiten. Der H1 lief 2026 mit 10 m/s. Der Star-Market-Antrag war in 73 Tagen durch.",
  ["2016: Gründung von Unitree in Hangzhou", "2023–2025: Wechsel vom Vierbeiner zum Humanoiden", "2025: 5.500+ Humanoide, weltweit Platz 1", "2026: Star-Market-Verfahren in Rekordzeit"],
  "Humanoide", "1990"),
 ("person-peng-zhihui", "Peng Zhihui", "彭志辉 / 稚晖君", "Mitgründer, Agibot · „Wild Iron Man“",
  "Huaweis „Genie“, das ein Zwei-Millionen-Yuan-Angebot ausschlug und eines der heißesten Robotik-Startups Chinas aufbaute. Agibot, 2023 mit Ex-Huawei-VP Deng Taihua gegründet, erreichte in drei Jahren 15 Mrd. Yuan Bewertung, überholte Unitree im ersten Halbjahr 2026 bei Auslieferungen (~8.400 Einheiten) und steuert auf einen Hongkong-IPO zu. Sein „358-Plan“: 10 Mrd. Yuan Umsatz 2027, 100 Mrd. 2030.",
  ["Aufbau der Robotik bei Huawei", "2023: Gründung von Agibot mit Deng Taihua", "2026: ~8.400 Humanoide im Halbjahr, Marktführer", "Ziel: 100 Mrd. Yuan Umsatz bis 2030"],
  "Humanoide", "—"),
 ("person-zhang-wei", "Zhang Wei", "张巍", "Gründer, LimX Dynamics",
  "Der SUSTech-Professor, der eine Tenure-Stelle an der Ohio State University aufgab und 2022 LimX Dynamics gründete. Der Purdue-Promovierte forscht zu Bewegungssteuerung und will LimX zum „NVIDIA der embodied intelligence“ machen — Vierbeiner und Rad-Bein-Roboter mit tiefem Motion-Control-Kern statt KI-Plattformhülle.",
  ["PhD, Purdue University", "Forschung zu Bewegungssteuerung", "2022: Gründung von LimX Dynamics in Shenzhen", "Fokus Vierbeiner, Rad-Bein und Humanoide"],
  "Humanoide", "—"),
 ("person-wang-he", "Wang He", "王鹤", "Gründer & CTO, Galbot",
  "Der Stanford-Promovierte (Betreuer: Leonidas Guibas) und Assistenzprofessor der Peking-Universität gründete 2023 Galbot. In drei Jahren sammelte das Unternehmen über 7 Mrd. Yuan in sechs Runden ein und gehört damit zu den bestfinanzierten Embodied-AI-Startups Chinas. 2026 erhielt er die Jugendmedaille des 4. Mai in Peking — als einziger Vertreter der embodied AI.",
  ["PhD, Stanford University", "Assistenzprofessor, Peking-Universität", "2023: Gründung von Galbot", "7 Mrd.+ Yuan in sechs Finanzierungsrunden"],
  "Humanoide", "—"),
 ("person-jiang-zheyuan", "Jiang Zheyuan", "姜哲源", "Gründer, Noetix Robotics",
  "Der 1998 geborene Tsinghua-Abbrecher, dessen Humanoide N2 bei den Pekinger Humanoiden-Halbmarathon 2025 auf Platz zwei und drei lief. Danach brachte er „Bumi“ auf den Markt — einen Konsumenten-Humanoiden für 9.998 Yuan, einen der günstigsten vollwertigen Humanoiden überhaupt. Noetix trat 2026 in der CCTV-Neujahrsgala auf.",
  ["Studium an der Tsinghua-Universität", "2025: N2 bei den Humanoiden-Halbmarathon vorn", "Bumi für 9.998 Yuan", "2026: CCTV-Neujahrsgala"],
  "Humanoide", "1998"),
 ("person-gao-jiyang", "Gao Jiyang", "高继扬", "Gründer & CEO, Galaxea AI",
  "Der frühere Waymo-Senioringenieur und Momenta-Direktor gründete 2023 Galaxea AI (星海图). Der Tsinghua-Absolvent für Elektrotechnik und USC-Promovierte in Computer Vision erreichte in 18 Monaten mit vier Runden Unicorn-Status. Galaxea positioniert sich als Embodied-Foundation-Modell für verschiedene Roboterformen.",
  ["Tsinghua, Elektrotechnik", "PhD, USC Computer Vision", "Waymo und Momenta", "2023: Gründung Galaxea AI"],
  "Humanoide", "—"),
 ("person-zhou-jian", "Zhou Jian", "周剑", "Gründer, UBTECH",
  "Der beharrlichste Verkäufer der Humanoidenbranche. Zhou verkaufte dreimal sein Haus und dreimal seine Autos, um UBTECH am Leben zu halten — bis daraus im Dezember 2023 das weltweit erste börsennotierte Humanoid-Unternehmen wurde (HKEX). Die Walker-S-Serie zielt 2026 auf 5.000 Auslieferungen: die Wette, dass zuerst Fabrikhallen zahlen, nicht Wohnzimmer.",
  ["Mehrfacher Verkauf von Haus und Autos zur Finanzierung", "2023: Börsengang in Hongkong (09880)", "Walker-Serie für Industrie und Service", "Ziel 2026: 5.000 Walker S"],
  "Humanoide", "—"),
 ("person-gu-jie", "Gu Jie", "顾捷", "Gründer, Fourier Intelligence",
  "Begann in der Reha-Robotik und wechselte dann zu Humanoiden — ein Umweg, der Fourier ungewöhnlich disziplinierte Aktorik brachte. Der GR-1 (2023) war einer der ersten seriengefertigten Vollformat-Humanoiden, GR-2 und GR-3 folgten. Unterstützt von SoftBank Vision Fund 2 und Saudi Aramcos Prosperity7, hat Fourier rund 190 Mio. US-Dollar eingesammelt.",
  ["Aufbau in der Rehabilitationsrobotik", "2023: GR-1 als Vollformat-Humanoid", "GR-2 und GR-3 für Pflege und Haushalt", "190 Mio. US-Dollar Finanzierung"],
  "Humanoide", "—"),
 ("person-zhao-tongyang", "Zhao Tongyang", "赵同阳", "Gründer, EngineAI",
  "Der Mann, der von seinem eigenen Roboter gekickt wurde. Zhao setzte 2016 eine Dekade auf Robotik, verkaufte sein Vierbeiner-Startup 2020 an XPeng und begann 2023 mit kaum einem Jahr Lebenshaltungskosten von null. EngineAI erreichte 10 Mrd. Yuan Bewertung und steuert auf Hongkong zu. Sein T800 wurde berühmt, weil er den Gründer durch den Showroom kickte.",
  ["2016: Einstieg in die Robotik", "2020: Verkauf des Vierbeiner-Startups an XPeng", "2023: Neustart mit EngineAI", "T800 als Vollformat-Humanoid"],
  "Humanoide", "—"),
 ("person-guo-yandong", "Guo Yandong", "郭彦东", "Gründer, AI² Robotics",
  "Ein seltener Gründer mit Elite-Laborkarriere und praktischer Erfahrung in E-Autos und Smart Devices. Sein Unternehmen verfolgt End-to-End-VLA-Modelle; der „Aibo“-Roboter arbeitet bereits in Auto-, Halbleiter- und Biopharmafabriken. Seine Regel: erst Fabriken, später Wohnzimmer — und in absehbarer Zeit keine Roboter mit Gewinn an Haushalte verkaufen.",
  ["Forschung in Computer Vision und embodied AI", "Stationen in E-Auto- und Smart-Device-Konzernen", "2023: Gründung von AI² Robotics", "AlphaBot in Industriefabriken"],
  "Humanoide", "—"),
 ("person-liu-songming", "Liu Songming", "刘松铭", "Gründer, LiberAI · geb. 2003",
  "Chemie-Olympiade-Gold → Nummer eins im Tsinghua-Studiengang Informatik → bester Bachelor-Abschluss → Erstautor der RDT-Serie → Doktorand bei Professor Zhu Jun. Im Dezember 2025 gründete er LiberAI für „physische Weltmodelle“. Vier Monate später schälte sein Zweihandroboter Bananen. In unter sechs Monaten kamen fast 500 Mio. Yuan von Sequoia China, Meituan, Shunwei und ZhenFund.",
  ["Gold bei der Chemie-Olympiade", "Tsinghua, Informatik (Jahrgangsbester)", "Forschung zu Robotertransformern (RDT)", "2025: Gründung von LiberAI"],
  "PhD-Gründer", "2003"),
 ("person-qin-shentao", "Qin Shentao", "秦深涛", "Gründer, OriginFlow · geb. 2001",
  "Aus einem abgelegenen Dorf in Shanxi an die Spitze des Harbin Institute of Technology und dann in die Tsinghua-Promotion. OriginFlow baut keine Roboter, sondern die Trainingsdaten, die sie lehren — über neuromuskuläre Signale (sEMG) wird erfasst, wie menschliche Hände tatsächlich arbeiten. Die Wette „Daten als Infrastruktur“ brachte in fünf Monaten über 500 Mio. Yuan von Investoren wie Monolith und 58.",
  ["Jahrgangsbester am Harbin Institute of Technology", "Promotion an der Tsinghua-Universität", "2025: Gründung von OriginFlow", "500 Mio.+ Yuan in fünf Monaten"],
  "PhD-Gründer", "2001"),
 ("person-chen-hao", "Chen Hao", "陈昊", "Gründer, Yingkan Zhiyi",
  "Doktorand der Shanghai Jiao Tong University mit vier Publikationen in Top-Journalen und einem Team aus Post-00-Jahrgängen. Statt Vierbeiner oder Humanoide baut sein Unternehmen Ornithopter — Schlagflügler, die so lebensecht sind, dass echte Vögel im Flug folgen. Eine selbstgebaute Strömungssimulation lässt die Robotervögel per Reinforcement Learning fliegen lernen, bevor sie echte Hardware berühren.",
  ["Promotion, Shanghai Jiao Tong University", "Vier Publikationen in Top-Journalen", "2025: Gründung von Yingkan Zhiyi", "Eigene Strömungssimulation „Vortrix“"],
  "PhD-Gründer", "—"),
 ("person-shao-tianlan", "Shao Tianlan", "邵天兰", "Gründer, Mech-Mind",
  "Tsinghua-Absolvent mit Bestnoten in Robotik an der TU München und 3,5 Jahren in einem deutschen Robotikunternehmen, wo er industrielle Zuverlässigkeit lernte. 2016 gründete er Mech-Mind für KI- und 3D-Vision-„Augen und Gehirne“ von Industrierobotern. Die Formel „deutsche Ingenieurskunst plus chinesische KI“ brachte rund 22 % des globalen Markts für KI-3D-Vision-Komponenten.",
  ["Studium an der Tsinghua-Universität", "Robotik-Abschluss an der TU München", "3,5 Jahre in der deutschen Robotikindustrie", "2016: Gründung von Mech-Mind"],
  "Spezialisten", "—"),
 ("person-cheng-haotian", "Cheng Haotian", "程昊天", "Gründer, Gausium · geb. 1985",
  "Cambridge-Absolvent, der 2013 mit Robotern begann, als „humanoid“ noch kein Modewort war. Er ignorierte den Hype und blieb bei gewerblichen Reinigungsrobotern. Die „langweilige“ Wette zahlte sich aus: 14 Mrd. Yuan Bewertung, Geräte in Dutzenden Ländern, Hongkong-IPO in Vorbereitung. Als 2026 die Branche den Humanoiden nachlief, wischte er weiter Böden.",
  ["Studium in Cambridge", "2013: Start mit Reinigungsrobotern", "Aufbau von Gausium in Shanghai", "14 Mrd. Yuan Bewertung, IPO in Vorbereitung"],
  "Spezialisten", "1985"),
 ("person-xia-yingsong", "Xia Yingsong", "夏迎松", "Vorsitzender, Zhongding",
  "Der Industrielle der zweiten Generation, der ein französisches Unternehmen für 1 Euro kaufte und in einem Jahr profitabel machte. Über ein Jahrzehnt übernahm er mehr als zehn europäische Technologiefirmen und formte aus einem Gummidichtungshersteller einen Fahrwerksriesen. Seit 2024 setzt er auf Humanoiden-Gelenke — Harmonic-Getriebe, Kraftsensoren, Mikromotoren — mit bereits 300.000 bestellten Einheiten.",
  ["Übernahme von 10+ europäischen Technologiefirmen", "Umbau zum Fahrwerks- und Systemzulieferer", "2024: Einstieg in Humanoiden-Gelenke", "300.000 Getriebebestellungen gesichert"],
  "Spezialisten", "1977"),
 ("person-zeng-fangqin", "Zeng Fangqin", "曾芳勤", "Vorsitzende, Lingyi iTech · geb. 1965",
  "Die „Apple-Lieferkettenkönigin“, die mit 41 in einer Mietwerkstatt mit 80 Mitarbeitern begann. Ihr Präzisionsfertigungsimperium liefert heute Hunderte Bauteile pro Smartphone. Im Juni 2026 brachte sie Lingyi an die Hongkonger Börse und sammelte 8,3 Mrd. HKD ein — das Geld fließt in KI-Server, E-Autos und, am ehrgeizigsten, in Humanoiden-Gelenke und -Skelette.",
  ["Gründung mit 41 Jahren, 80 Mitarbeiter", "Aufstieg zum Apple-Zulieferer", "2026: Hongkong-IPO, 8,3 Mrd. HKD", "Investition in Humanoiden-Komponenten"],
  "Spezialisten", "1965"),
]

ACT = {
 "Pionier": ("Akt I", "Die Pioniere und Ökosystembauer",
             "Wissenschaftler und Professoren, die die Saat legten — und der Lehrer, der lernte, Gründer zu produzieren."),
 "Humanoide": ("Akt II", "Die humanoide Generation",
               "Gründer, die darauf wetten, dass eine zweibeinige, zweairmige Maschine die nächste Billionen-Plattform wird."),
 "PhD-Gründer": ("Akt III", "Die neue Welle: PhD-Gründer",
                 "Das Durchschnittsalter der KI-Gründer ist auf 29 gefallen. Chinas jüngste Robotikstars sitzen noch im Hörsaal."),
 "Spezialisten": ("Akt IV", "Spezialisten und Industrieführer",
                  "Gründer, die ihre Nische fanden — und Industrielle, die Fabriken in Roboter-Komponentenimperien verwandeln."),
}


def card(p):
    slug, name, cn, role, bio, stations, cat, born = p
    img = imgmap.get(name, "assets/og-default.jpg")
    return f"""<article class="profile-card">
  <div class="profile-top">
    <img class="p-photo" src="../{img}" alt="{name}" loading="lazy">
    <div><div class="pname">{name}</div><div class="prole">{role}</div></div>
  </div>
  <p class="bio">{bio.split('. ')[0]}.</p>
  <a class="site-link" href="{slug}.html">Profil lesen →</a>
</article>"""


groups = {}
for p in P:
    groups.setdefault(p[6], []).append(p)

blocks = []
for cat, items in groups.items():
    eye, h2, intro = ACT[cat]
    blocks.append(f"""  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">{eye}</span>
        <h2>{h2}</h2>
        <p>{intro}</p>
      </div>
      <div class="profile-grid">
{chr(10).join(card(i) for i in items)}
      </div>
    </div>
  </section>""")

page = S.head("people.html",
              "Gründer und Schlüsselfiguren der chinesischen Robotik | China Robotics Insider",
              "Zwei Generationen prägen Chinas Robotik: Pionierwissenschaftler und eine sehr junge Gründergeneration — 21 Porträts.",
              published="2026-08-20", modified="2026-12-13", schema="CollectionPage", bc_name="people") + f"""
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
      <span class="kicker">Köpfe</span>
      <h1>Gründer und Schlüsselfiguren</h1>
      <p>Chinas Robotik wurde von zwei Generationen gebaut: den Pionierwissenschaftlern, die das Ökosystem schufen, und einer erstaunlich jungen Gründergeneration — viele noch keine 30.</p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="prose" style="max-width:860px;">
        <p>Die eine Hälfte der Branche entstand in Laboren der 1980er, die andere in den letzten fünf Jahren. Zwischen Jiang Xinsong, der 1972 Roboter vorschlug, und Liu Songming, der 2003 geboren wurde und 2025 ein Weltmodell-Startup gründete, liegen vier Jahrzehnte — und ein kompletter Industriewandel.</p>
      </div>
    </div>
  </section>

{chr(10).join(blocks)}
""" + S.FOOT
io.open(os.path.join(S.DE, "people.html"), "w", encoding="utf-8", newline="\n").write(page)

# ---- person pages ----
for slug, name, cn, role, bio, stations, cat, born in P:
    body = f"""<p>{bio}</p>
<h2>Wichtigste Stationen</h2>
{S.ul(stations)}
<h2>Kurzprofil</h2>
<table class="spec-table">
<tr><th>Name</th><td>{name}（{cn}）</td></tr>
<tr><th>Rolle</th><td>{role}</td></tr>
<tr><th>Jahrgang</th><td>{born}</td></tr>
<tr><th>Kategorie</th><td>{ACT[cat][1]}</td></tr>
</table>
<p><a href="../{slug}.html">Vollständiges Profil auf der englischen Originalseite →</a></p>"""
    S.render(slug + ".html", f"{name}（{cn}） — {role.split('·')[0].strip()} | China Robotics Insider",
             bio[:150], "Köpfe · " + ACT[cat][1], name,
             role, body, published="2026-08-20", modified="2026-12-13", schema="Person", bc_name="people")

print("people written", len(P))