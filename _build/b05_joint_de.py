# -*- coding: utf-8 -*-
SLUG = "integrated-joint-module.html"
TITLE = "Das Gelenk ist das Produkt: warum Chinas Roboterlieferkette modular wird"
DESC = "Motor, Getriebe, Encoder, Bremse und Treiber in einem geschlossenen Zylinder. Integrierte Gelenkmodule machen aus dem Humanoiden ein Montageproblem — und verschieben den Burggraben zu Ausrichtung und Thermik."
KICKER = "FERTIGUNG · 18. DEZ. 2026"
LEDE = "Ein Humanoide hat zwanzig bis vierzig Gelenke. Alle selbst zu bauen bedeutet zwanzig bis vierzig Gelegenheiten, Encoder-Ausrichtung, Spiel und Wärme falsch zu machen. Eine wachsende chinesische Lieferkette verkauft das ganze Gelenk als geschlossenes Teil — und verändert, wer einen Roboter bauen kann."
ALT = "Ein aufgeschnittenes integriertes Robotergelenk auf einer Werkbank, Glockenankermotor, Harmonic-Reducer und Encoder auf einer Achse"
CAPTION = "Ein integriertes Gelenk bündelt rahmenlosen Motor, Getriebe, Doppelencoder, Bremse und Treiber in einem Gehäuse. Der Wert liegt in der Ausrichtung, nicht in der Stückliste."
BODY = """
<p>Vor zehn Jahren war ein chinesischer Roboterarm ein Projekt. Man kaufte Servomotor, Getriebe, Encoder und Treiber, fräste ein Gehäuse, richtete alles von Hand aus, stimmte die Regelkreise ab und hoffte, dass das Spiel nach einigen hundert Stunden noch in der Toleranz lag. Das Gelenk war der Ort, an dem Ingenieurszeit verschwand.</p>

<p>Heute verkaufen immer mehr Anbieter das Gelenk als geschlossenen Zylinder: rahmenloser Torquemotor, Harmonic-Reducer, Absolutencoder, Bremse, Servotreiber und manchmal einen Drehmomentsensor — ausgerichtet und geprüft. An den Link schrauben, Strom und EtherCAT anschließen, fertig. Das klingt nach Handelsware. Tatsächlich ist es eine stille Übertragung des schwierigsten Fertigungswissens im Roboter.</p>

<h2>Was Integration wirklich bringt</h2>

<p>Die Teile sind nicht der Punkt. Ein rahmenloser Motor und ein Harmonic-Reducer sind Katalogware. Der Wert liegt in vier Dingen, die getrennt schwer zu beherrschen sind. Erstens die Konzentrizität: Rotor, Wellengenerator und Abtriebsflansch müssen auf wenige Mikrometer dieselbe Achse teilen, sonst verschleißt das Getriebe ungleichmäßig und das Gelenk pfeift.</p>

<p>Zweitens die Encoderplatzierung. Ein Gelenk braucht einen abtriebsseitigen Encoder für den wahren Winkel nach dem Getriebe und einen eingangsseitigen für die Kommutierung. Beide in einem Gehäuse mit richtiger Auflösung und Steifigkeit unterzubringen, ist eine mechanische Aufgabe, die viele Roboterteams unterschätzen.</p>

<p>Drittens der Wärmepfad. Ein Kniegelenk läuft bei hohem Drehmoment und niedriger Drehzahl — also hoher Strom und Wärme genau dort, wo Encoder und Fett sitzen. Das Gehäuse muss Wärme nach außen führen, ohne die Ausrichtung zu verziehen.</p>

<p>Viertens die Abstimmung. Ein Modul kommt mit charakterisierten Strom-, Drehzahl- und Positionsreglern sowie Reibungs- und Spielkompensation. Das ist der Unterschied zwischen einem Teil, das am ersten Tag funktioniert, und einem, das drei Monate Integration kostet.</p>

<h2>Warum die Lieferkette dorthin ging</h2>

<p>Die Ökonomie ist einfach. Wer zwanzig Gelenke selbst entwickelt, braucht zwanzig Designteams, zwanzig Prüfstände und für jede Unterkomponente eine Lieferkette. Module zu kaufen reduziert das auf eine Stückliste und eine Wareneingangsprüfung. Für ein Start-up, das in zwölf Monaten eine Demo liefern will, ist das Modul die einzige vernünftige Wahl.</p>

<p>Auch die Anbieterseite hat ihre Logik. Wer Gelenkmodule verkauft, liefert an jeden Humanoid-Hersteller und amortisiert sein Prüflabor über Kunden. Er sammelt das Ausrichtungswissen, das schwer zu kopieren und noch schwerer zu dokumentieren ist. RealMan Robotics, bekannt für Leichtbauarme, ist eines der Unternehmen, die auf dieser Ebene ein Geschäft aufgebaut haben; ein Cluster in Suzhou, Changzhou und Shenzhen bietet Kataloge mit Drehmoment-, Drehzahl-, Spannungs- und Kommunikationsoptionen.</p>

<p>Das Ergebnis ist eine Teilung der Branche. Roboterfirmen konkurrieren über Formfaktor, Steuerung und Anwendung. Gelenkfirmen über Drehmomentdichte, Lebensdauer, Kosten und Lieferzeit. Das sind nicht mehr dieselben Geschäfte, und die Gelenkfirmen könnten am Ende die besseren Margen haben.</p>

<h2>Der Haken: Integration versteckt Fehler</h2>

<p>Ein geschlossenes Modul ist bequem, bis es ausfällt. Driftet der Encoder, kann die Roboterfirma es nicht öffnen, den Encoder nicht tauschen und nicht diagnostizieren, ob das Problem thermisch, mechanisch oder in der Firmware liegt. Sie schickt die Einheit zurück und wartet. Für eine Fabrik mit zwanzig Robotern ist das ein Produktionsrisiko, keine Garantieunannehmlichkeit.</p>

<p>Deshalb halten ernsthaftere Programme eine zweite Quelle und einen Reparaturpfad vor. Manche verlangen, dass das Gelenk geöffnet, der Encoder getauscht und die Ausrichtung im Feld wiederhergestellt werden kann. Andere akzeptieren das geschlossene Modul, fordern aber einen Ersatzteilpool und eine dokumentierte MTBF. Die Kaufentscheidung dreht sich weniger um den Preis als um die Frage, was am schlechtesten Tag passiert.</p>

<p>Es gibt auch eine Leistungsdecke. Ein für den Katalog optimiertes Modul muss in vielen Robotern funktionieren und ist für keinen optimal. Die besten Humanoid-Knie sind noch immer kundenspezifisch, weil Lastspektrum und Packaging spezifisch sind. Module gewinnen das Lange Ende, Custom-Gelenke das Flaggschiff.</p>

<h2>Worauf man achten sollte</h2>

<ul>
<li><strong>Drehmomentdichte am Abtrieb, nicht am Motor.</strong> Gelenkdrehmoment pro Kilogramm inklusive Gehäuse und Treiber vergleichen, nicht Motorpeak.</li>
<li><strong>Encoderauflösung nach dem Getriebe.</strong> Eingangsauflösung geteilt durch die Übersetzung ist nicht dasselbe wie ein abtriebsseitiger Absolutencoder.</li>
<li><strong>Spiel über die Lebensdauer.</strong> Ein neues Gelenk mit zwei Bogenminuten und ein verschlissenes mit zwanzig sind verschiedene Produkte. Nach der End-of-Life-Kurve fragen.</li>
<li><strong>Wartbarkeit.</strong> Ob das Modul im Feld geöffnet und neu ausgerichtet werden kann, entscheidet die Gesamtbetriebskosten.</li>
</ul>

<p>Modularisierung ist der Weg, auf dem die chinesische Roboterindustrie skaliert, ohne dass jedes Unternehmen denselben mechanischen Stack neu baut. Sie bedeutet aber auch, dass der Roboter zunehmend ein Systemintegrationsgeschäft ist und der mechanische Burggraben zu denen wandert, die ein Mikrometer über eine Million Einheiten halten können.</p>

<h2>Quellen</h2>
<ul>
<li><a href="https://www.realman-robotics.com/" target="_blank" rel="noopener">RealMan Robotics — Leichtbauarme und Gelenkmodule ↗</a></li>
<li><a href="china-industrial-robots.html">China Robotics Insider: Chinas Industrieroboter-Basis ↗</a></li>
<li><a href="humanoid-robot-race.html">China Robotics Insider: das Rennen der Humanoiden ↗</a></li>
</ul>
"""