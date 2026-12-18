# -*- coding: utf-8 -*-
SLUG = "embodied-data-factory.html"
TITLE = "In Chinas Roboter-Datenfabriken bringen Menschen Maschinen von Hand bei"
DESC = "Teleoperationsräume in Peking, Shanghai und Shenzhen zahlen Arbeitskräften dafür, Roboterarme den ganzen Tag durch Alltagsaufgaben zu führen. Das Ergebnis ist ein Datensatz. Ob es der richtige ist, ist die teuerste offene Frage der embodied AI."
KICKER = "ANALYSE · 18. DEZ. 2026"
LEDE = "Eine Datenfabrik sieht aus wie ein Callcenter mit Roboterarmen. Arbeitskräfte tragen Motion-Capture-Anzüge oder halten Controller und wiederholen Greifbewegungen tausendfach, während Kameras alles aufzeichnen. China baut solche Anlagen in einem Maßstab, den kein anderes Land versucht hat."
ALT = "Eine Person im Motion-Capture-Anzug mit Markern, daneben ein humanoider Roboter in blauem Licht"
CAPTION = "Motion Capture und Teleoperation erzeugen die Demonstrationen. Der Roboter lernt aus der Wiedergabe, nicht aus dem Zuschauen."
BODY = """
<p>Chinas Vorteil bei Humanoiden wird meist als Lieferkette beschrieben. Es gibt einen zweiten, weniger sichtbaren: Datenerhebung im industriellen Maßstab. In Pekings Bezirk Yizhuang, Shanghais Zhangjiang und mehreren Shenzhener Parks entstanden Anlagen, die gezielt Menschen und Roboter bei alltäglichen Aufgaben aufzeichnen — Wäsche falten, Pakete sortieren, Tische wischen, Kabel einstecken.</p>

<p>Die Ökonomie ist einfach und brutal. Ein Foundation Model für Manipulation braucht Demonstrationen, und Demonstrationen sind teuer. Eine teleoperierte Stunde erzeugt einige hundert Episoden. Ein Datensatz mit einer Million Trajektorien braucht hunderte Roboterjahre Aufnahme — oder einen cleveren Weg, die Arbeit eines Menschen zu vervielfachen.</p>

<h2>Drei Wege zu Daten</h2>

<p><strong>Teleoperation.</strong> Ein Mensch führt Controller oder Exoskelett und bewegt die Arme des Roboters. Der Roboter zeichnet Gelenkpositionen, Kamerabilder und Kraft auf. Höchste Genauigkeit, langsamster Weg. Auch die Fehler des Bedieners werden erfasst, was nützlich ist: Eine nur auf perfekten Demonstrationen trainierte Policy scheitert an der unordentlichen Welt.</p>

<p><strong>Motion Capture.</strong> Ein Mensch führt die Aufgabe im Anzug aus, die Bewegung wird auf die Kinematik des Roboters übertragen. Schneller und billiger, weil kein Roboter blockiert ist, aber die Übertragung verliert Kontaktinformation. Der Roboter sieht, was der Mensch tat, nicht was die Objekte fühlten.</p>

<p><strong>Simulation.</strong> Szenen entstehen in Physik-Engines, Policies lernen an synthetischen Bildern. Unendlich skalierbar, unvollkommen übertragbar, besonders bei verformbaren Objekten und kontaktintensiven Aufgaben.</p>

<p>Die meisten chinesischen Firmen nutzen alle drei, gewichtet nach Aufgabe. AgiBot veröffentlichte mit AgiBot World einen Datensatz aus echten Robotertrajektorien über mehr als hundert Szenen und rahmte ihn als Versuch, dem Feld einen gemeinsamen Benchmark zu geben statt eines proprietären Assets.</p>

<h2>Warum eine Fabrik, kein Labor</h2>

<p>Ein Labor produziert tausend saubere Demonstrationen und ein Paper. Eine Fabrik produziert hunderttausend unordentliche und einen Datensatz. Der Unterschied ist Durchsatz, und auf Durchsatz reagieren Foundation Models.</p>

<p>Das Fabrikmodell schafft zudem einen Arbeitsmarkt. Datenzentren stellen Arbeitskräfte für repetitive körperliche Aufgaben ein, oft zu Löhnen vergleichbar mit leichter Fertigung. Die Arbeit ist langweilig, körperlich anstrengend und teils von Überlastungsschäden geprägt. Sie ist derzeit billiger, als Ingenieure zu teleoperieren.</p>

<p>Der chinesische Staat unterstützt das über Innovationszentren, die Geräte teilen und Standards publizieren. Das ist eine Koordinationsfunktion, die private Firmen schwer leisten, weil ein Datensatz nur wertvoll ist, wenn andere dasselbe Schema übernehmen.</p>

<h2>Die harte Frage: Sind die Daten richtig?</h2>

<p>Die unbequeme Möglichkeit: Die Branche erhebt sehr effizient die falschen Daten. Ein Datensatz zu Pick-and-Place auf Tischen lehrt Pick-and-Place auf Tischen. Er lehrt nicht, eine Tür zu öffnen, eine Stufe zu steigen oder nach einem Sturz aufzustehen.</p>

<p>Zweites Problem: Embodiment-Mismatch. Daten vom Arm eines Roboters übertragen sich nicht sauber auf einen anderen mit anderen Gliedlängen, Übersetzungen und Nachgiebigkeit. Die Antwort des Feldes ist, auf vielen Embodiments zu erheben — was die Kosten multipliziert.</p>

<p>Drittes: Evaluation. Es gibt keinen Standardtest für eine Manipulations-Policy wie für Bilderkennung. Ohne ihn wachsen Datensätze, und Aussagen sind schwer vergleichbar. Mehrere chinesische Gruppen treiben deshalb Benchmarks voran, und der Gewinner ist vielleicht der mit dem meistübernommenen Test, nicht dem meisten Daten.</p>

<h2>Worauf man achten sollte</h2>

<ul>
<li><strong>Datensatz-Adoption.</strong> Downloads und Drittzitate zählen mehr als Terabyte.</li>
<li><strong>Kosten pro nutzbarer Stunde.</strong> Die Zahl entscheidet, ob Datenskalierung Geschäft oder Subvention ist.</li>
<li><strong>Cross-Embodiment-Transfer.</strong> Eine Policy, die auf einem Roboter trainiert auf einem anderen funktioniert, ist der echte Generalitätstest.</li>
<li><strong>Benchmark-Konvergenz.</strong> Auf welche Evaluationssuite chinesische Labore sich einigen, prägt die nächsten zwei Jahre.</li>
</ul>

<p>Daten sind der unglamouröseste Input der embodied AI und der, der den Ausgang am ehesten entscheidet. China wettet, dass Volumen plus Standardisierung Eleganz schlägt. Auf diese Wette hat das Land in anderen Branchen schon gewonnen.</p>

<h2>Quellen</h2>
<ul>
<li><a href="https://agibot-world.com/" target="_blank" rel="noopener">AgiBot World — Datensatz ↗</a></li>
<li><a href="https://www.agibot.com/" target="_blank" rel="noopener">AgiBot ↗</a></li>
<li><a href="galbot-synthetic-data.html">China Robotics Insider: Galbot und synthetische Daten ↗</a></li>
</ul>
"""