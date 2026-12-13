# -*- coding: utf-8 -*-
"""Three German analysis pages that the site nav/footer reference."""
import os, io
import de_site as S

ART1 = """
<div class="answer-nugget"><strong>Das Wichtigste:</strong> China hat 2025 rund 18.000 Humanoide ausgeliefert — die Mehrheit der Weltproduktion. Sieben Firmen tragen das Rennen. Entscheidend ist nicht die Demo, sondern die Kosten pro Arbeitsstunde.</div>

<p>Vor zwei Jahren war der Humanoide eine Requisite: eine Maschine, die winkte, lief und auf der Bühne umfiel. 2026 ist er ein Produkt mit Auftragsbüchern, Fertigungslinien und Börsenprospekten. Und kein Land ist schneller geworden als China.</p>

<h2>Sieben Firmen, die den Takt vorgeben</h2>

<p><strong>Unitree Robotics</strong> ist die Kostenmaschine. Der Hangzhouer Hersteller begann mit Vierbeinern und wurde zum weltgrößten Auslieferer von Humanoiden. Der G1 war der erste seriengefertigte Zweibeiner über 10.000 Einheiten; 2026 lief der H1 mit 10 m/s. Der Vorteil liegt in der vertikalen Integration — Motoren, Aktoren und Steuerungssoftware kommen aus dem eigenen Haus, was den Preis weit unter Wettbewerber drückt. Der Star-Market-Antrag war in 73 Tagen durch.</p>

<p><strong>AgiBot</strong> ist der schnellste Aufsteiger. 2023 vom Huawei-„Genie“ Peng Zhihui gegründet, erreichte das Shanghaier Unternehmen in drei Jahren 15 Mrd. Yuan Bewertung — mit zehn Finanzierungsrunden und über 50 Investoren. Im ersten Halbjahr 2026 überholte es Unitree bei den Auslieferungen (rund 8.400 Einheiten, etwa 44 % Marktanteil) und strebt an die Hongkonger Börse. Die Baureihen „Yuanzheng“ und „Lingxi“ decken Vollformat und Kompaktklasse ab.</p>

<p><strong>UBTECH</strong> ist der börsennotierte Pionier. Im Dezember 2023 wurde das Shenzhener Unternehmen als weltweit erstes Humanoid-Unternehmen gelistet (HKEX 09880). Die Walker-S-Serie arbeitet als eine der wenigen Maschinen echte Schichten in Automobilwerken. 2026 ist das Jahr der „großmaßstäblichen Kommerzialisierung“, das Ziel für den Walker S wurde auf 5.000 Einheiten angehoben.</p>

<p><strong>Fourier Intelligence</strong> kommt aus der Rehabilitation. Shanghai's Fourier baute seine Aktorik-Kompetenz in der Reha-Robotik auf, bevor es auf Vollformat-Humanoide wechselte. Die GR-Reihe — GR-1, GR-2, GR-3 — wuchs aus diesem Fundament; GR-3 zielt auf Altenpflege. Hinter dem Unternehmen stehen SoftBank Vision Fund 2 und Saudi Aramcos Prosperity7. Mit „Fourier ActionNet“ wurde zudem ein großer Trainingsdatensatz offengelegt.</p>

<p><strong>EngineAI</strong> ist der Showman. Der T800 — 1,7 Meter, tanzend, Fußball spielend und den eigenen Gründer mit einem Tritt durch den Showroom befördernd — brachte dem Shenzhener Startup 10 Mrd. Yuan Bewertung. Dahinter steht eine Produktleiter: T800 für den Allgemeineinsatz, SA02 für Gewerbe, PM01 für Forschung. Eine 200-Mio.-US-Dollar-Runde 2026 ebnete den Weg nach Hongkong.</p>

<p><strong>AI² Robotics</strong> wettet auf Software. Gründer Guo Yandong hält Humanoiden für ein Modellproblem: End-to-End-Vision-Language-Action-Modelle, ausgerollt über den radgetriebenen Doppelarm „AlphaBot“ in Auto-, Halbleiter- und Biopharmafabriken — über 50.000 Stunden ohne Kernausfall. Der Bewertung wird bei über 20 Mrd. Yuan gehandelt.</p>

<p><strong>Booster Robotics</strong> ist die Entwicklerplattform. Gegründet von einem früheren Kapitän der Tsinghua-Roboterfußballmannschaft, setzt das Pekinger Unternehmen auf Forschung und Bildung. Bei den World Humanoid Robot Games 2026 nutzten rund 92 % der Teams seine T-Serie als Standardplattform.</p>

<h2>Die eine Kennzahl: Kosten pro Arbeitsstunde</h2>

<p>Alle sieben jagen dieselbe Schwelle — einen Humanoiden, der eine Acht-Stunden-Schicht in der Fabrik fährt, zu Kosten unter denen eines menschlichen Arbeiters. Wer diese Zahl zuerst erreicht, gewinnt. 2026 gilt als Jahr der Serienfertigung, ist aber auch das Jahr der Auslese: Das Kapital, das einst 50 Anbieter finanzierte, konzentriert sich auf fünf bis acht.</p>

<p>Wer die vollständigen Porträts der sieben Unternehmen lesen will, findet sie in der <a href="database/companies-directory.html">Unternehmensdatenbank</a> und auf der <a href="companies.html">Unternehmensseite</a>.</p>
"""

ART2 = """
<div class="answer-nugget"><strong>Das Wichtigste:</strong> 2025 haben einheimische Marken in Chinas Industrierobotermarkt erstmals die ausländischen Anbieter überholt. Estun lieferte rund 33.400 Einheiten (etwa 10,6 % Anteil), Inovance folgt mit 9–12 %. Der Wechsel ist das Ergebnis von Lieferkette, Tempo und Nachfrage — nicht von Subventionen allein.</div>

<p>Jahrelang standen an den Roboterarmen in chinesischen Fabriken die Namen ABB, FANUC, Yaskawa und KUKA. 2025 stand dort zum ersten Mal Estun, Inovance und SIASUN.</p>

<h2>Der neue Erste: Estun</h2>

<p>Estun aus Nanjing lieferte 2025 rund 33.400 Industrieroboter — etwa 10,6 % Marktanteil und damit erstmals die Nummer eins vor den vier großen Ausländern. Der Vorteil ist vertikale Integration: Über 80 % des Inhalts entstehen im eigenen Haus, einschließlich Servoantriebe und Steuerungen, also des Nervensystems des Roboters. Das verschafft Kosten- und Reaktionszeitvorteile, die reine Montagebetriebe nicht erreichen.</p>

<h2>Der Bewegungssteuerungsriese: Inovance</h2>

<p>Shenzhen's Inovance ging einen anderen Weg. Als größtes chinesisches Unternehmen für Bewegungssteuerung und Antriebe — hervorgegangen aus Huaweis Elektrik-Team — nutzte es seine installierte Basis aus Servomotoren und SPS, um in komplette Roboterarme vorzudringen. Heute hält es rund 9–12 % des heimischen Markts, am stärksten bei SCARA-Robotern für die Elektronikmontage.</p>

<h2>Der Elder Statesman: SIASUN</h2>

<p>SIASUN aus Shenyang ist Chinas erstes Robotikunternehmen, 2000 gegründet und nach Jiang Xinsong benannt, dem „Vater der chinesischen Robotik“. Das Portfolio reicht von Industrierobotern über mobile Roboter bis zu Humanoiden-Forschungsplattformen. Wenn Estun der neue Herausforderer ist, ist SIASUN das institutionelle Gedächtnis der Branche.</p>

<h2>Warum das Heimteam gewonnen hat</h2>

<p>Drei Kräfte kamen zusammen. Erstens die Lieferkette: Motoren, Getriebe und Steuerungen werden in China gebaut. Zweitens das Tempo: Chinesische Anbieter iterieren und individualisieren schneller als etablierte Ausländer. Drittens die Nachfrage: Der Boom bei E-Auto-Batterien und Solarmodulen schuf eine Armee von Käufern, die Service, Preis und Geschwindigkeit wollten — keine Traditionsmarken.</p>

<p>Das hat zwei Folgen. Es gibt der chinesischen Robotik eine profitable, echte Umsatzbasis, aus der sich spekulativere Wetten wie Humanoide finanzieren lassen. Und es verschiebt den Schwerpunkt der Fabrikautomation nach Osten: Die „Werkbank der Welt“ kauft die Maschinen nicht mehr nur, sie baut sie.</p>

<p>Vertiefend: <a href="history.html">die vier Jahrzehnte bis hierher</a> und die <a href="companies.html">25 wichtigsten Unternehmen</a> im Überblick.</p>
"""

ART3 = """
<div class="answer-nugget"><strong>Das Wichtigste:</strong> China lieferte 2025 über 84 % der weltweiten Humanoiden (Omdia) und im ersten Halbjahr 2026 rund 97 % (Smart Analytics Global). AgiBot (8.400 Einheiten) und Unitree (5.900) kontrollieren zusammen etwa 75 % des Weltmarkts. Der Humanoiden-Export wuchs im ersten Quartal 2026 um 210 % gegenüber dem Vorjahr.</div>

<p>Im August 2026 belegte der US-Forscher Smart Analytics Global, was die Branche längst spürte: Chinesische Anbieter lieferten im ersten Halbjahr 2026 rund 97 % der weltweiten Humanoiden. AgiBot aus Shanghai kam auf etwa 8.400 Einheiten — 44 % des Weltmarkts. Unitree aus Hangzhou auf etwa 5.900 — 31 %. Andere Erhebungen mit anderer Methodik kommen zum selben Schluss: Omdia zählte 2025 weltweit rund 13.000 Einheiten, davon über 84 % aus China; die fünf größten Serienhersteller waren alle chinesisch.</p>

<h2>Die Exporte ziehen an</h2>

<p>Die Zollzahlen zeigen einen Sprung: Humanoiden-Exporte wuchsen im ersten Quartal 2026 um 210 % gegenüber dem Vorjahr, mit Europa, Südostasien und dem Nahen Osten als Kernzielen. Bei Industrierobotern wurde China 2025 erstmals Nettoexporteur; im ersten Halbjahr 2026 gingen Exporte im Wert von 6,29 Mrd. Yuan (+18,6 %) in 141 Länder. Über alle Robotikkategorien wurden 169 Länder beliefert, das Exportvolumen lag bei rund 24,85 Mrd. Yuan.</p>

<p>Rund 30 % der chinesischen Humanoiden-Auslieferungen von 2025 gingen ins Ausland — nach Nordamerika 30 %, Europa 25 %, Naher Osten 20 %, Ostasien 18 %, Südostasien 7 %.</p>

<h2>Wer tatsächlich im Ausland verkauft</h2>

<p>Unitree ist bislang die klarste Exportgeschichte: 2025 erzielte das Unternehmen 1,71 Mrd. Yuan Umsatz, etwa 44 % davon im Ausland. Seine Vierbeiner halten 60–70 % des Weltmarkts, mit über 30.000 kumulierten Einheiten in mehr als der Hälfte aller Länder. Der Börsengang (688836.SH) wurde im August 2026 mit 6,1 Mrd. Yuan platziert — der erste große Kapitalmarktschein der Branche.</p>

<p>AgiBot und Robotera exportieren anteilig am stärksten (je etwa 50 % der Einheiten). UBTECH meldete 475 Mio. Yuan Auslandsumsatz (23,7 %) und unterzeichnete eine Kooperation mit Airbus. Leju sicherte sich über britische und niederländische Kanäle über 10.000 europäische Distributionsbestellungen. DEEP Robotics liegt bei rund 18 % Auslandsanteil.</p>

<h2>Das Drehbuch in drei Stufen</h2>

<p>Die Exporteure folgen einem bekannten Muster. Erstens der Direktverkauf an Hobbyisten, Forscher und Integratoren — jener Kanal, der Unitrees Vierbeiner-Geschäft aufbaute und zuletzt Hugging Faces Microduck-Ente beflügelte, gefertigt in Shenzhen und weltweit verkauft. Zweitens Distributionsnetze, wie Lejus Europadeals und UBTECHs Airbus-Partnerschaft. Drittens lokale Produktion: 2026 ging die erste europäische Humanoiden-Serienlinie eines chinesischen Anbieters in Betrieb.</p>

<p>Eine nüchterne Einordnung aus der Branche: Unitrees Vierbeiner verdienen im Ausland echtes Geld, während die Humanoiden in Europa noch „über den Laufsteg gehen“. Unterschriebene Distribution ist nicht dasselbe wie ausgelieferte Einheiten. Die Exportmaschine ist real — ihre Humanoiden-Stufe steht aber erst am Anfang.</p>

<p>Mehr zur Produktionsbasis: <a href="companies.html">Unternehmen</a>, <a href="products.html">Produkte</a> und die <a href="china-humanoid-supply-chain.html">Lieferkette des Humanoiden</a>.</p>
"""

PAGES = [
 ("humanoid-robot-race.html", "Das große Rennen der Humanoiden: sieben chinesische Firmen | China Robotics Insider",
  "China lieferte 2025 rund 18.000 Humanoide. Sieben Unternehmen führen das Rennen — entschieden wird es über die Kosten pro Arbeitsstunde.",
  "Analysen · Humanoide", "Das große Rennen der Humanoiden",
  "China lieferte 2025 rund 18.000 humanoide Roboter — die Mehrheit der Weltproduktion. Sieben Firmen führen das Rennen, und eine Kennzahl entscheidet: die Kosten pro Arbeitsstunde.",
  ART1, "2026-07-25"),
 ("china-industrial-robots.html", "Wie chinesische Robotermarken die vier Großen im eigenen Land schlugen | China Robotics Insider",
  "2025 überholten einheimische Marken erstmals die ausländischen Anbieter in Chinas Industrierobotermarkt. Estun, Inovance und SIASUN führen.",
  "Analysen · Industrieroboter", "Chinas Industrieroboter übernehmen",
  "Jahrelang standen an den Roboterarmen in chinesischen Fabriken ABB, FANUC, Yaskawa und KUKA. 2025 stand dort Estun, Inovance und SIASUN. Wie das Heimteam gewann.",
  ART2, "2026-07-11"),
 ("china-robot-exports.html", "China liefert 97 % der weltweiten Humanoiden: die Exportmaschine | China Robotics Insider",
  "84 % der Weltproduktion 2025, 97 % im ersten Halbjahr 2026. AgiBot und Unitree dominieren — und der Export wächst um 210 %.",
  "Analysen · Industrie", "Chinas Exportmaschine für Roboter",
  "Hinter dem Roboterboom steht eine Exportmaschine: 84 % der weltweiten Humanoiden 2025, 97 % im ersten Halbjahr 2026. AgiBot und Unitree allein stellen rund 75 %.",
  ART3, "2026-09-09"),
]

for slug, title, desc, kicker, h1, lede, body, date in PAGES:
    S.render(slug, title, desc, kicker, h1, lede, body,
             published=date, modified="2026-12-13", schema="AnalysisNewsArticle", bc_name="articles")
print("3 articles written")