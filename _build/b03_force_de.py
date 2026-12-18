# -*- coding: utf-8 -*-
SLUG = "six-axis-force-sensor.html"
TITLE = "Fühlen ist der nächste Engpass: Chinas Sechs-Achsen-Kraftsensor-Problem"
DESC = "Ein Roboter, der Kraft nicht fühlt, kann nicht montieren, polieren oder sicher übergeben. Sechs-Achsen-Kraft-Moment-Sensoren sind theoretisch billig und praktisch hartnäckig — Kalibrierung, Übersprechen und Drift entscheiden."
KICKER = "SENSORIK · 18. DEZ. 2026"
LEDE = "Sehen sagt dem Roboter, wo etwas ist. Kraft sagt ihm, ob es nachgibt, rutscht oder bricht. Der Sensor, der alle sechs Komponenten gleichzeitig misst, ist der unspektakulärste Teil der embodied AI — und einer der entscheidenden."
ALT = "Ein Sechs-Achsen-Kraft-Moment-Sensor am Robotergelenk, Dehnungsmessstreifen unter blauem Ringlicht sichtbar"
CAPTION = "Ein Sechs-Achsen-Sensor misst drei Kräfte und drei Momente über einen elastischen Körper. Die Schwierigkeit ist, die sechs Kanäle davon abzuhalten, miteinander zu sprechen."

BODY = """
<p>Ein Telefon greifen, einen Stecker einstecken, einen Tisch wischen. Jede dieser Aufgaben verlangt, dass der Roboter nicht nur weiß, wo seine Hand ist, sondern wie stark er drückt. Ein positionsgeregelter Arm kann auf einen Zehntelmillimeter genau sein und trotzdem ein Ei zerquetschen. Genauigkeit ist nicht Empfindlichkeit.</p>

<p>Diese Empfindlichkeit liefert ein Sechs-Achsen-Kraft-Moment-Sensor, meist zwischen Handgelenk und Greifer, manchmal im Fußgelenk eines Humanoiden. Er misst drei Kräfte und drei Momente in einem Gehäuse von typisch 50 bis 100 Millimetern — der Unterschied zwischen einer Demo und einem Roboter, der neben Menschen arbeiten kann.</p>

<h2>Ein elastischer Körper, sechs Kanäle</h2>

<p>Die meisten Seriensensoren nutzen Dehnungsmessstreifen auf einem gefrästen elastischen Körper. Unter Kraft verformt sich der Körper um Mikrometer, die Streifen ändern ihren Widerstand, eine Brückenschaltung macht daraus Spannung. Sechs Kanäle entstehen aus geschickt platzierten Streifenpaaren, deren Geometrie so ausgelegt ist, dass jeder Kanal überwiegend auf eine Komponente reagiert.</p>

<p>„Überwiegend“ ist die eigentliche Ingenieursarbeit. Reale Körper haben Übersprechen: drückt man nach unten, meldet der Sensor auch ein kleines Moment. Temperatur verändert Widerstand und Steifigkeit. Überlast in eine Richtung kann den Nullpunkt dauerhaft verschieben. Ein Sensor, der auf dem Prüftisch stimmt, driftet in einer Fabrik, in der das Handgelenk nach einer Stunde warm wird.</p>

<p>Die andere Hälfte ist die Kalibrierung. Jede Einheit braucht eine definierte Folge von Kräften und Momenten, aus der eine Matrix entsteht, die invertiert wird. Der Kalibrierstand ist selbst eine Präzisionsmaschine, und das Verfahren kostet Zeit pro Stück — genau die Kosten, die mit Volumen nicht so schnell sinken wie eine Leiterplatte.</p>

<h2>Warum der Markt lange japanisch und amerikanisch war</h2>

<p>ATI Industrial Automation aus North Carolina wurde zur Referenz für robotische Kraft-Moment-Sensoren, mit deutschen und japanischen Wettbewerbern in Nischen. Der Vorsprung war kein geheimes Prinzip, sondern jahrzehntelange Anwendungsdaten: welche Überlast einen Sensor tötet, wie man ihn gegen Kühlmittel abdichtet, wie der Nullpunkt über Temperaturschwankungen stabil bleibt und wie man eine Kalibrierung zertifiziert, die eine Qualitätsabteilung akzeptiert.</p>

<p>Chinesische Anbieter haben schnell aufgeholt. Kunwei Technology in Peking, SRI, Bluepoint Touch und XJC erscheinen inzwischen in Cobot- und Humanoid-Programmen. Das Angebot ist vertraut: vergleichbare Spezifikationen, kürzere Lieferzeit, ein Bruchteil des Preises. Für Cobot-Polieren, Montage und Rehabilitation reichen die Sensoren, und der Preisverfall ist real — Einheiten, die früher zehntausende Yuan kosteten, werden heute im niedrigen vierstelligen Bereich angeboten.</p>

<p>Die offene Frage ist dieselbe wie bei Getrieben. Ein Sensor, der ein Datenblatt bei 25 °C eine Stunde lang erfüllt, ist nicht dasselbe Produkt wie einer, der drei Jahre in einer Schweißzelle den Nullpunkt hält. Die Lücke zeigt sich in Rücksendungen — und Rücksendungen sind unsichtbar, bis das Volumen kommt.</p>

<h2>Die humanoide Wendung</h2>

<p>Humanoide verändern die Anforderung doppelt. Erstens brauchen sie mehr Sensoren: zwei Handgelenke, zwei Fußgelenke, manchmal Fingerspitzen — das vervielfacht das Volumen. Zweitens brauchen sie billigere Sensoren, weil ein Roboter mit 40 Gelenken und einem 20.000-Yuan-Sensor pro Fuß nicht gegen einen Menschen konkurrieren kann.</p>

<p>Diese Kombination treibt den Markt in zwei Architekturen. Die eine hält am etablierten Dehnungsmessstreifen fest und greift Kosten über Automatisierung und vereinfachte Kalibrierung an. Die andere wechselt zu kapazitiver oder optischer Messung, billiger in der Montage, schwieriger stabil über Temperatur. Keine hat gewonnen. Die Dehnungsmessstreifen-Fraktion hat die Zuverlässigkeitsdaten, die neue Fraktion die Kostenkurve.</p>

<p>Es gibt zudem eine leise Debatte, ob ein Humanoid überhaupt sechs Achsen braucht. Ein Handgelenk, das nur drückt und zieht, käme mit drei aus. Sobald aber ein Stift eingeführt, ein Ventil gedreht oder eine Tasse übergeben wird, zählen die Momente — und der Sechs-Achsen-Sensor ist zurück.</p>

<h2>Worauf man achten sollte</h2>

<ul>
<li><strong>Nullpunktstabilität.</strong> Nach Drift über acht Stunden bei Betriebstemperatur fragen, nicht nur nach Genauigkeit bei 25 °C.</li>
<li><strong>Kalibrierzeit pro Stück.</strong> Das sind die versteckten Kosten. Wer den Stand automatisiert hat, kann schneller im Preis fallen.</li>
<li><strong>Erholung nach Überlast.</strong> Ein Sensor, der 300 Prozent Überlast ohne bleibende Nullpunktverschiebung übersteht, ist ein anderes Produkt als einer auf dem Papier.</li>
<li><strong>Wer eingeplant ist.</strong> Ist die Sensorgeometrie in einem Humanoid-Programm eingefroren, steigen die Wechselkosten stark. Frühe Designgewinne zählen mehr als Kataloganteile.</li>
</ul>

<p>Kraftsensorik ist der Punkt, an dem die embodied-AI-Geschichte aufhört, reine Software zu sein. Ein Modell kann einen Griff planen; nur ein Sensor sagt ihm, dass der Griff rutscht. China baut den Sensor inzwischen. Die nächste Frage ist, ob er langweilig zuverlässig wird.</p>

<h2>Quellen</h2>
<ul>
<li><a href="https://www.ati-ia.com/" target="_blank" rel="noopener">ATI Industrial Automation — Kraft-Moment-Sensoren ↗</a></li>
<li><a href="https://www.kunweitech.com/" target="_blank" rel="noopener">Kunwei Technology — offizielle Seite ↗</a></li>
<li><a href="humanoid-robot-race.html">China Robotics Insider: das Rennen der Humanoiden ↗</a></li>
</ul>
"""