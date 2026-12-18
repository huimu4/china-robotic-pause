# -*- coding: utf-8 -*-
SLUG = "galbot-synthetic-data.html"
TITLE = "Galbots Gegenwette: in der Simulation lernen, im Laden verkaufen"
DESC = "Während die meisten chinesischen Humanoid-Firmen Fabrikpiloten jagen, setzt Galbot auf synthetische Daten und eine rollende Zweiarmplattform für Handel und Apotheken. Das Argument ist elegant, die Belege sind noch dünn."
KICKER = "UNTERNEHMEN · 18. DEZ. 2026"
LEDE = "Galbots Roboter laufen nicht. Sie rollen, greifen und greifen zu — in Convenience Stores und Apotheken, wo Regale fest und Aufgaben repetitiv sind. Das ist entweder eine kluge Verengung des Problems oder ein Eingeständnis, dass der schwierige Teil noch nicht bereit ist."
ALT = "Ein rollender Zweiarm-Roboter greift nach einer Flasche in einem hell beleuchteten Ladenregal"
CAPTION = "Galbots Plattform tauscht Beine gegen Räder und einen stabilen Oberkörper — das macht Regalgriff heute beherrschbar."
BODY = """
<p>Galbot wurde 2023 in Peking von Wang He gegründet, einem Professor der Peking-Universität für embodied AI, und Yao Tengzhou. Der Roboter, Galbot G1, ist eine rollende Basis mit Oberkörper und zwei Armen — ein Humanoide in dem Sinne, der für Manipulation zählt, ohne das Balanceproblem, das einen großen Teil des Engineering-Budgets der Branche frisst.</p>

<p>Die technische Wette heißt synthetische Daten. Statt Roboter zu teleoperieren, um Demonstrationen zu sammeln, erzeugt Galbot Szenen in der Simulation, randomisiert Licht, Texturen und Objektposen und trainiert Policies, die in die reale Welt übertragen. Wenn es funktioniert, werden Daten billig und skalierbar. Wenn nicht, scheitert der Roboter am ersten Regal, das er nie gesehen hat.</p>

<h2>Warum zuerst Einzelhandel</h2>

<p>Ein Convenience Store ist eine kontrollierte Umgebung mit bekanntem Sortiment, festen Regalen und repetitiven Aufgaben: greifen, abstellen, auffüllen, übergeben. Der Roboter muss keine Treppen steigen und keine Türen öffnen. Er muss eine Flasche sehen, sie greifen, ohne die Reihe umzuwerfen, und in eine Tüte legen. Das ist ein engeres Problem als eine Fabrikstation — und für Kunden sichtbar.</p>

<p>Apotheken sind ähnlich, aber strenger. Medikamente sind klein, Verpackungen ähnlich, ein Fehler hat Folgen. Galbot hat unbemannte Apotheken- und Ladenpiloten in chinesischen Städten betrieben und positioniert den Roboter als Nachtschicht, die nie müde wird. Der Pitch ist nicht, einen ganzen Laden zu ersetzen, sondern die Stunden abzudecken, in denen Personal teuer ist.</p>

<p>Das ist ein anderer Go-to-Market als bei den Fabrik-First-Firmen. Ein Fabrikkunde verlangt Verfügbarkeit, Integration und Sicherheitszertifizierung. Ein Einzelhandelskunde verlangt eine funktionierende Demo, einen niedrigen Preis und eine Geschichte für Kunden. Der Einzelhandelsweg ist schneller zum Umsatz und deutlich kleiner im Auftragswert.</p>

<h2>Das Synthetikdaten-Argument, ehrlich</h2>

<p>Simulation ist dramatisch besser geworden. Rendering, Physik und Domain Randomisation erzeugen Bilder, die einem Ladenregal nahe genug kommen, und darauf trainierte Policies generalisieren auf neue Objekte. Die verbleibende Lücke ist Kontakt: wie eine weiche Packung sich verformt, wie eine Flasche rutscht, wie sich Reibung mit Feuchtigkeit ändert.</p>

<p>Galbots Antwort ist hybrid. Die Simulation liefert die Masse, eine kleinere Menge realer Daten korrigiert das Kontaktmodell. Das ist der Ansatz aus dem autonomen Fahren, mit derselben Schwäche: der lange Schwanz seltener Ereignisse. Ein Laden hat Tausende Produkte, und jedes ist ein kleines Physikexperiment.</p>

<p>Die akademische Herkunft ist real, die Demonstrationen sind beeindruckend. Investoren sollten nicht fragen, ob der Roboter in einer Demo eine Flasche greift, sondern wie hoch die Erfolgsquote bei einem nie gesehenen Produkt ist und wie schnell ein Mensch den Fehler korrigiert. Einzelhandelsökonomie ist gnadenlos: Ein Roboter, der bei 5 Prozent der Griffe einen Fernoperator braucht, kann billiger sein als eine Nachtschicht — aber nur, wenn der Operator über viele Läden geteilt wird.</p>

<h2>Finanzierung und Druck</h2>

<p>Galbot hat in kurzer Zeit große Runden eingesammelt, mit Investoren aus den aktivsten Fonds der chinesischen embodied AI. Das Geld kauft Simulationsrechenleistung, Roboterbestand und Ladenpiloten. Es setzt auch Erwartungen: Wer als Plattform bewertet wird, muss einen wiederholbaren Einsatz zeigen, keine Reihe von Schaukästen.</p>

<p>Das Wettbewerbsrisiko: Die Fabrik-First-Firmen lösen Manipulation mit realen Daten in großem Maßstab und ziehen dann mit besserem Modell und billigerem Roboter in den Handel. Galbots Gegenargument ist Fokus: Eine rollende Plattform ist billiger, sicherer und für einen Laden leichter zu zertifizieren als ein Zweibeiner.</p>

<h2>Worauf man achten sollte</h2>

<ul>
<li><strong>Läden pro Stadt, nicht Läden insgesamt.</strong> Dichte entscheidet, ob Fernaufsicht und Service geteilt werden können. Ein Laden in zehn Städten ist eine Demo; zehn Läden in einer Stadt ein Geschäft.</li>
<li><strong>Eingriffsrate.</strong> Der Anteil der Griffe, die einen Menschen brauchen, sind die echten Personalkosten. Nach Produktkategorie fragen.</li>
<li><strong>Erfolg bei neuen Produkten.</strong> Leistung bei Artikeln, die nach dem Training kamen, ist der klarste Generalisierungstest.</li>
<li><strong>Unit Economics pro Laden.</strong> Roboterkosten, Servicekosten und abgedeckte Stunden gegen den lokalen Nachtzuschlag rechnen.</li>
</ul>

<p>Galbot ist ein nützliches Gegengewicht zum Humanoid-Hype: Es nimmt das Manipulationsproblem ernst und das Laufproblem gar nicht. Ob das Disziplin ist oder ein vorübergehender Schutz, entscheidet sich bei den nächsten hundert Läden.</p>

<h2>Quellen</h2>
<ul>
<li><a href="https://www.galbot.com/" target="_blank" rel="noopener">Galbot — offizielle Seite ↗</a></li>
<li><a href="humanoid-robot-race.html">China Robotics Insider: das Rennen der Humanoiden ↗</a></li>
<li><a href="embodied-data-factory.html">China Robotics Insider: die Datenfabrik ↗</a></li>
</ul>
"""