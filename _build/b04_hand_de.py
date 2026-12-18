# -*- coding: utf-8 -*-
SLUG = "dexterous-hand-bom.html"
TITLE = "Die Hand ist zur Stückliste geworden: wie China Robotikhände neu bepreist"
DESC = "Eine geschickte Hand kostete früher mehr als ein Auto. Chinesische Anbieter haben den Preis gedrückt, indem sie die Stückliste um Glockenankermotoren, Mikrospindeln, Sehnen und billige Taktil-Arrays neu gebaut haben."
KICKER = "KOMPONENTEN · 18. DEZ. 2026"
LEDE = "Ein Jahrzehnt lang war die geschickte Hand ein Forschungsobjekt: schön, fragil und so teuer wie ein Kleinwagen. Die interessante Veränderung der letzten zwei Jahre ist kein neuer Mechanismus, sondern dass die Hand ein Lieferkettenprodukt wurde."
ALT = "Eine mehrfingrige Roboterhand vor dunklem Hintergrund, Sehnenwege und Mikroaktuatoren im blauen Gegenlicht sichtbar"
CAPTION = "Eine moderne Hand ist ein Verpackungsproblem: Motoren, Sehnen, Sensoren und Controller auf Handflächengröße."

BODY = """
<p>Fragt man einen Roboteringenieur, was den Einsatz von Humanoiden begrenzt, hört man Batterien, Getriebe und Steuerungspolitiken. Fragt man jemanden, der eine Hand gebaut hat, hört man Verpackung. Eine menschliche Hand hat rund 20 Freiheitsgrade in einem Volumen kleiner als ein Tennisball, mit Sensoren, Sehnen und Blutversorgung. Eine Roboterhand bekommt ähnlich viel Platz und muss Motoren, Getriebe, Kabel und Controller unterbringen.</p>

<p>Diese Einschränkung ist der Grund, warum Hände so lange teuer blieben. Jeder zusätzliche Freiheitsgrad braucht einen Aktuator, ein Getriebe und einen Sensor, und alle konkurrieren um dieselben Kubikzentimeter. Die Technik hat sich auf drei Familien eingependelt, jede mit eigener Kostenstruktur.</p>

<h2>Sehnen, Gestänge und Direktantrieb</h2>

<p>Sehnengetriebene Hände legen die Aktuatoren in die Handfläche oder den Unterarm und ziehen die Finger mit Kabeln, wie ein Muskel eine Sehne. Das verlagert Masse von den Fingern weg, macht die Hand schneller und sicherer und erlaubt mehr Freiheitsgrade auf engem Raum. Der Preis ist die Führung: Kabel dehnen sich, scheuern und verschleißen, und eine gerissene Sehne kann einen Finger lahmlegen.</p>

<p>Gestängegetriebene Hände nutzen starre Stangen und Gelenke. Sie sind steifer, leichter zu modellieren und robuster in der Fabrik, aber schwerer am Finger und mechanisch komplex. Direktangetriebene Hände setzen einen kleinen Motor in jedes Gelenk — elegant, teuer und mit Wärme genau dort, wo man sie nicht will.</p>

<p>Die meisten chinesischen Humanoid-Programme mischen inzwischen alle drei: Sehnen für die Finger, Gestänge für den Daumen, Direktantrieb für das Handgelenk. Die Entscheidung ist weniger ideologisch als vor fünf Jahren, weil die Lieferkette jede Variante zu einem Preis liefert.</p>

<h2>Was tatsächlich billiger wurde</h2>

<p>Vier Komponenten erklären den größten Teil des Preisverfalls. Erstens der Glockenankermotor: klein, hochdrehend, trägheitsarm — früher eine schweizerisch-deutsche Spezialität, heute in Jiangsu und Guangdong in Serie gebaut. Zweitens das Mikro-Planetengetriebe und die winzige Kugelumlaufspindel, beide inzwischen Katalogteile statt Sonderanfertigung. Drittens das Taktil-Array, das von Laborfertigung auf flexible Leiterplatten wanderte. Viertens der Controller, der auf eine kleine Platine schrumpfte, als MCUs und Gate-Treiber zur Handelsware wurden.</p>

<p>Das Ergebnis: Eine Hand mit sechs aktiven Freiheitsgraden und einfacher Taktilsensorik, die vor wenigen Jahren zehntausende Yuan kostete, wird heute bei Serienabnahme im niedrigen vierstelligen Bereich angeboten. Eine Fünffingerhand mit mehr Geschick und Kraftsensorik kostet weiterhin mehr, aber die Richtung ist klar.</p>

<p>Die treibenden Firmen sind eine Mischung aus Komponentenherstellern und Handspezialisten. Inspire Robots in Peking baute das Geschäft mit mikrolinearen Aktuatoren auf, bevor es in Hände einstieg. Zhaowei Machinery in Shenzhen bringt Mikroantriebsfertigung aus der Unterhaltungselektronik mit. Linker Hand und BrainCo kommen aus der Prothetik, wo Kosten und Gewicht immer brutal waren. Die Humanoid-Hersteller selbst, darunter UBTech und AgiBot, halten für die Topmodelle eigene Handteams.</p>

<h2>Die Zuverlässigkeitsfrage steckt in den Sehnen</h2>

<p>Eine Hand, die in einer Demo funktioniert, muss ein Jahr funktionieren. Die Ausfallarten sind unspektakulär: Sehnenkriechen, Kabelaufrieb an der Umlenkrolle, sich ablösende Taktilsensoren nach wiederholtem Kontakt, überhitzende Motoren, wenn die Hand Minuten lang eine Last hält. Nichts davon steht im Datenblatt, alles zeigt sich in der Fabrik.</p>

<p>Deshalb ist der aktuelle Preiskampf weniger bequem, als er aussieht. Eine Hand ist ein Verschleißteil, und wer nach Preis kauft, erfährt die Verschleißrate später. Anbieter, die Zyklustests veröffentlichen — Hunderttausende Öffnen-Schließen-Zyklen, Kraft-Derating-Kurven, Wechselintervalle für Sehnen — machen eine andere Aussage als die, die Freiheitsgrade drucken.</p>

<h2>Worauf man achten sollte</h2>

<ul>
<li><strong>Kosten pro aktivem Freiheitsgrad.</strong> Diese Zahl zählt für die Stückliste eines Humanoiden, nicht der Ladenpreis der Hand.</li>
<li><strong>Lebensdauer der Sehnen.</strong> Nach Zyklen bis zum Ausfall unter Last fragen und ob ein Finger einzeln getauscht werden kann.</li>
<li><strong>Taktile Abdeckung.</strong> Ein Kraftsensor in der Fingerspitze ist keine Taktilsensorik. Auf Array-Dichte achten und darauf, ob die Daten im Regelkreis genutzt werden.</li>
<li><strong>Wem das Design gehört.</strong> Bei Händen behaupten Humanoid-Hersteller am häufigsten Eigenentwicklung und kaufen Module. Die Stückliste sagt meist die Wahrheit.</li>
</ul>

<p>Die geschickte Hand zeigt am deutlichsten, wie chinesische Fertigung eine Technologie verändert: nicht durch einen neuen Mechanismus, sondern indem sie ein Laborobjekt in ein Katalogteil mit Preis, Lieferzeit und Garantie verwandelt. Das ist weniger romantisch als ein Durchbruch — und deutlich folgenreicher.</p>

<h2>Quellen</h2>
<ul>
<li><a href="https://www.inspirerobots.com/" target="_blank" rel="noopener">Inspire Robots — geschickte Hände und Mikroaktuatoren ↗</a></li>
<li><a href="https://www.zhaowei.com/" target="_blank" rel="noopener">Zhaowei Machinery — Mikroantriebssysteme ↗</a></li>
<li><a href="humanoid-robot-race.html">China Robotics Insider: das Rennen der Humanoiden ↗</a></li>
</ul>
"""