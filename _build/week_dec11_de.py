# -*- coding: utf-8 -*-
"""German body for the Dec 11-15, 2026 weekly dispatch."""

SLUG = "china-robotics-week-dec-11-15.html"
TITLE = "Automarke, bionisches Gesicht, Sub-Sekunden-Gehirn: Chinas Roboterwoche"
DESC = ("Seres startet die Marke AIROB, Songyan liefert einen bionischen Ganzkörper, Striding AI "
        "open-sourct eine 0,89-Sekunden-Regelschleife, Ti5 nimmt zehn Gelenklinien in Betrieb — fünf Tage, "
        "in denen Chinas Humanoiden-Rennen von der Demo zur Lieferung wechselt.")
KICKER = "Wochenreport · 11.–15. Dezember 2026"
LEDE = ("Fünf Tage, vier Wetten auf dieselbe Frage: Was braucht ein Robotikunternehmen, damit es als "
        "Lieferant gilt und nicht als Demo? Ein Autobauer antwortete mit einer Marke, ein Bionikhersteller "
        "mit einem Körper, ein Tsinghua-Spin-off mit offenen Gewichten und ein Gelenkhersteller mit einer Taktrate.")

BODY = r"""
<p>Zwischen dem 11. und 15. Dezember hat Seres einem Roboterprogramm ein Fahrzeug-Badge gegeben, hat Songyan Dynamics aufgehört, nur Köpfe zu verkaufen, und einen ganzen Körper geliefert, hat Striding AI einen Regelstack veröffentlicht, der auf einem echten Arm in 0,89 Sekunden schließt, und Ti5 Robot meldet alle zehn automatisierten Gelenklinien im Betrieb — ein Modul alle 90 Sekunden. Nichts davon ist ein Humanoide, der in großem Stil in eine Fabrik einzieht. Zusammen zeigen sie, wohin der Engpass gewandert ist: von der Frage, ob sich ein Roboter bewegen kann, zu der Frage, ob ein Unternehmen ihn liefern kann.</p>

<h2>Ein Autobauer startet eine Robotermarke, bevor er ein Produkt hat</h2>

<p>Am 14. Dezember stellte Seres in Chongqing <strong>AIROB</strong> vor — AI plus ROBOT —, eine Marke für Physical AI. Das erste Consumer-Produkt, ein Vierbeiner, soll am 17. Dezember folgen. Aussagekräftiger ist, was bereits läuft: Ein Humanoide aus demselben Programm arbeitet nach Angaben des Unternehmens im Seres-Superwerk an echten Produktionsaufgaben, nicht in einer inszenierten Demozelle.</p>

<p>Die Marke erbt die Fahrzeugentwicklung, Sensorik und Regelung und soll industrielle, Service- und Consumer-Linien auf einer offenen Plattform abdecken. Das ist der Vorteil des Autobauers in einem Satz: Der erste Kunde ist die eigene Fabrik, und Qualitätssystem, End-of-Line-Prüfung und Lieferantenbasis existieren schon. Es bedeutet aber auch, dass AIROB eine Marke starten kann, bevor Preis, Nutzlast oder Stückziel veröffentlicht sind — für den Vierbeiner wurde keines davon genannt.</p>

<p>Der Markt las das weniger als Produkt- denn als Branchensignal. Am 15. Dezember legte der CSI-Robot-Index bis zum späten Vormittag um 1,53 % zu und erreichte intraday fast 2 %; Huachangda stieg um 20,06 %, Julun Intelligent um 9,91 %, Veichi Electric um 9,70 %. Goldman Sachs beziffert die globalen Humanoiden-Auslieferungen 2027 in einer Lieferkettenrunde Mitte Dezember auf rund 200.000 Einheiten. Für eine Marke ohne ausgeliefertes Consumer-Produkt ist das viel Erwartung in fünf Tagen.</p>

<h2>Songyan liefert keine Köpfe mehr, sondern einen Körper</h2>

<p>Ebenfalls am 14. Dezember veröffentlichte Songyan Dynamics (松延动力) die Ganzkörperversion von <strong>X-Head 1</strong> sowie die darauf gebaute Kunstfigur „Moyuan“. Kopf und Hals tragen 30 aktive Freiheitsgrade; die Gliedmaßen werden von Hand in Position gebracht, das Gestell steht ohne externe Stütze. Ein bionisches Interaktionsmodell koordiniert Sprache, Mundbewegung, Mimik, Blick und Kopfbewegung.</p>

<p>Laut Songyan ist die Bionik-Linie bereits in Serienlieferung, mit Forschungs- und Bildungseinrichtungen sowie Integratoren als Hauptkunden und Einsätzen in Pflege, Kultur und Tourismus sowie Forschung. Der Weg dorthin war ungewöhnlich konsistent: eine Cai-Ming-Kopie bei der CCTV-Frühjahrsgala im Februar 2026, der kompakte X-Head-1-Kopf „Xiaoyue“ im April, die radgetriebenen Bionik-Plattformen W0 und W1 und nun ein vollständiger Körper.</p>

<p>Es lohnt, genau zu sein: 30 Freiheitsgrade in Kopf und Hals, dazu manuell posierte Gliedmaßen, machen X-Head 1 zu einer animatronischen Plattform für Präsenz und Interaktion — nicht zu einem mobilen Manipulator und nicht zu einem Arbeitskraftersatz. Das ist keine Kritik. Empfang, Museumsführung, Begleitung in Pflegeeinrichtungen und Bühne sind reale Märkte mit zahlenden Kunden, und sie belohnen Aussehen, Ausdruckslatenz und Kosten, nicht Nutzlast oder Taktrate. Es ist nur ein anderes Geschäft als das der industriellen Humanoiden, die die Auslieferungsstatistik dominieren.</p>

<h2>Die Regelschleife fällt unter eine Sekunde — und die Gewichte sind offen</h2>

<p>Am 15. Dezember hat Striding AI (正行创新) gemeinsam mit der Tsinghua-Universität und Infinigence <strong>Lento 1.0</strong> open-sourced, ein Echtzeit-System-2-Modell für Embodied AI, zusammen mit RUAInfer, dem dafür gebauten Inferenz-Stack. Die Zahlen sind die Geschichte: 0,57 Sekunden mediane Ende-zu-Ende-Latenz in der Simulation, 0,89 Sekunden für den geschlossenen Regelkreis auf einem echten Arm — laut Team 18,1-mal bzw. 12,5-mal schneller als GPT-6 Astra bei denselben Aufgaben.</p>

<p>Feinabgestimmt wurde auf 6.584 geschlossenen Simulations-Trajektorien, ohne teleoperierte Echtdaten. Über acht Simulations-Benchmarks und zehn Test-Splits stieg der vereinheitlichte Score von 7,04 für das Basismodell auf 52,44, gegenüber 54,40 für GPT-6 Astra. Dieselben Gewichte liefen anschließend ohne Feinabstimmung auf echten Robotern auf drei verschiedenen Körpern — einem Franka-Arm, einem Doppelarm ARX X5 und einem Doppelarm YAM — und lösten 11 Open-World-Aufgaben, darunter Whiteboard-Zeichnen, physisches Sudoku und Gesteninteraktion, mit einer durchschnittlichen Erfolgsquote von 82,5 % über 40 Versuche auf dem Franka.</p>

<p>Die Architektur setzt auf eine Agent-Robot-Schnittstelle, ARI, mit fünf Primitiven: visuelles Grounding, Zielerreichung, 3D-Feinjustierung, Greifersteuerung und Aufgabenabbruch. Wenn diese Schnittstelle über Körper hinweg hält, wird die System-2-Ebene portabel und der Wert verschiebt sich zu Daten und Hardware. Der Vorbehalt ist ebenso klar: 40 Versuche sind eine Laberstichprobe, die Trainingsdaten sind rein simuliert, und eine Abnahmeprüfung aus der Fabrik ist nicht veröffentlicht. Sub-Sekunden-Latenz ist für kontaktintensive Arbeit notwendig, aber nicht hinreichend.</p>

<h2>Die Teilelinie und die Uhr</h2>

<p>Am 11. Dezember meldete Ti5 Robot, dass alle zehn automatisierten Montagelinien für Gelenkmodule in Produktion sind, jede mit einem fertigen Modul alle 90 Sekunden, in einem Werk mit 80.000 Quadratmetern und mehr als 1.000 Bearbeitungs- und Montagemaschinen. Präzisionsteile und Motoren entstehen im Haus; ein kundenspezifisches Lager sei in etwa zwei Wochen fertig, und die Eigenfertigung senke die Kosten eines kompletten Moduls um mehr als 60 % gegenüber Fremdbezug. Jedes Modul wird vor dem Versand geprüft und ist bis auf die Schrauben zurückverfolgbar. Lite-1 umfasst fünf Größen von 40 bis 80 mm und ist axial 22,5 % kürzer als die Vorgängergeneration; Core-1 deckt sechs Modelle von 40 bis 120 mm ab, bei 60 % niedrigeren Kosten und Preisen als die Pro-2-Serie, optional mit Drehmomentsensor.</p>

<p>Das ist die Angebotsseite, die auf die Nachfrageseite antwortet. Die politische Uhr läuft in die andere Richtung. Die Bekanntmachung Nr. 63 von 2026 von MOFCOM und Zoll, veröffentlicht am 30. November, tritt am 29. Dezember in Kraft und unterstellt bestimmte Beinroboter sowie Kernkomponenten, Software und Technologie der Exportlizenz. Unitree fiel am ersten Handelstag danach um 8,04 %. Das Risiko ist nicht theoretisch: 41,07 % seiner zweibeinigen Auslieferungen gingen von Januar bis September ins Ausland — rund 4.600 von etwa 11.200 Einheiten —, und der Auslandsumsatz machte 2025 43,65 % des Kerngeschäfts aus.</p>

<p>Die Volumendaten erklären, warum beide Seiten in Bewegung sind. Counterpoint zählte im dritten Quartal weltweit mehr als 16.000 Humanoiden-Auslieferungen und in den ersten neun Monaten mehr als 38.000, mit AGIBOT bei 28,8 %, Unitree bei 26,1 % und UBTECH bei 19,8 %. Für 2027 erwartet Smart Analytics Global etwa 86.000 Einheiten; die Lieferkettenarbeit von Goldman deutet auf 200.000. Ein Faktor 2,3 im selben Jahr ist kein Rundungsfehler — es ist der Unterschied zwischen Bauteilmangel und Preiskampf.</p>

<p>Drei Termine klären mehr als jede Prognose: der 17. Dezember, wenn der AIROB-Vierbeiner Spezifikation und Preis bekommt; der 29. Dezember, wenn das Exportlizenzregime beginnt; und die Auslieferungszahlen im Januar, die zeigen, ob die Produktion des vierten Quartals bei Kunden oder im Lager gelandet ist.</p>

<h2>Quellen</h2>
<ul class="source-list">
  <li><a href="https://finance.sina.com.cn/tech/digi/2026-12-14/doc-inkeasum3069053.shtml" target="_blank" rel="noopener">Sina Tech, Seres startet die Physical-AI-Marke AIROB, 14. Dezember 2026</a> — Markenbildung, Vierbeiner am 17. Dezember, Humanoide im Superwerk, drei Geschäftsrichtungen.</li>
  <li><a href="https://news.pconline.com.cn/2187/21875010.html" target="_blank" rel="noopener">PConline, Seres stellt AIROB vor, 14. Dezember 2026</a> — offene Technologieplattform, Transfer der Fahrzeugentwicklung, Industrie/Service/Consumer.</li>
  <li><a href="https://c.m.163.com/news/a/LE6G8LFN0534A4SC.html" target="_blank" rel="noopener">Jiemian via NetEase, Robotikindex steigt nach AIROB-Meldung, 15. Dezember 2026</a> — CSI-Robot-Index +1,53 %, intraday fast 2 %, Huachangda +20,06 %, Julun +9,91 %, Veichi +9,70 %; Goldman-Prognose 2027 rund 200.000 Einheiten.</li>
  <li><a href="https://m.weibo.cn/detail/5376353308248310" target="_blank" rel="noopener">Songyan Dynamics via Weibo, X-Head 1 als Ganzkörper, 14. Dezember 2026</a> — 30 aktive Freiheitsgrade in Kopf und Hals, manuelle Gliedmaßenpose, bionisches Interaktionsmodell, Serienlieferung und Kundensegmente.</li>
  <li><a href="http://m.toutiao.com/group/7719367170899067433/" target="_blank" rel="noopener">Striding AI via Toutiao, Lento 1.0 und RUAInfer open-sourced, 15. Dezember 2026</a> — 0,57 s Simulation und 0,89 s am echten Arm, 18,1-fach und 12,5-fach schneller, 6.584 Simulationstrajektorien, 82,5 % Erfolg über 40 Franka-Versuche, ARI-Primitive.</li>
  <li><a href="https://enmobile.prnasia.com/releases/apac/ti5-robot-brings-all-10-automated-joint-module-assembly-lines-into-production-560206.shtml" target="_blank" rel="noopener">PR Newswire, Ti5 Robot nimmt alle 10 Gelenklinien in Betrieb, 11. Dezember 2026</a> — 90-Sekunden-Takt, 80.000 m², Eigenfertigung von Teilen und Motoren, 60 % Kostenreduktion, Lite-1- und Core-1-Daten.</li>
  <li><a href="https://tech.ifeng.com/c/8yqh1Od8O9p" target="_blank" rel="noopener">Phoenix Tech, Exportkontrollen für Beinroboter ab 29. Dezember, 14. Dezember 2026</a> — Bekanntmachung Nr. 63, Lizenzumfang, Unitrees 8,04 % Kursverlust, 41,07 % Exportanteil bei zweibeinigen Einheiten, 43,65 % Auslandsumsatz.</li>
  <li><a href="https://www.ainvest.com/news/chinas-humanoid-robot-factories-are-ready-the-robots-are-still-in-training-2612/" target="_blank" rel="noopener">AInvest, Chinas Humanoidenfabriken sind bereit, die Roboter lernen noch, 12. Dezember 2026</a> — Counterpoint: Q3 über 16.000, neun Monate über 38.000; Anbieteranteile; SAG-Prognose 2027 von 86.000 Einheiten.</li>
</ul>

<h2>Verwandte Analysen</h2>
<ul>
  <li><a href="china-automakers-humanoid-robots.html">Warum Chinas Autobauer die eigentlichen Geldgeber der Humanoiden sind</a></li>
  <li><a href="china-llm-labs-physical-ai.html">Von Tokens zu Drehmoment: Chinas Modelllabore gehen in die Physical AI</a></li>
  <li><a href="china-humanoid-supply-chain.html">Die Humanoiden-Lieferkette, Schicht für Schicht</a></li>
  <li><a href="china-robot-exports.html">Chinas Roboterexporte: Wer kauft, und zu welchem Preis</a></li>
</ul>
"""