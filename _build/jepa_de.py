# -*- coding: utf-8 -*-
"""German body for the ZJU JEPA claim story."""

SLUG = "zju-jepa-claim-world-model.html"
TITLE = "Drei Sätze, 12 Millionen Aufrufe: Ein Doktorand aus Zhejiang will JEPA gelöst haben"
DESC = ("Sun Junhan behauptet, JEPA „vollständig gelöst“ zu haben – jene Architektur, die Yann LeCun als Weg "
        "jenseits großer Sprachmodelle bewirbt. Es gibt noch kein Paper und keinen Code, aber zwei Fremde haben "
        "die Mechanik bereits nachgebaut. Was davon belastbar ist und warum Robotikentwickler hinschauen sollten.")
KICKER = "Nachrichtenanalyse · 17. Dez. 2026"
LEDE = ("Die Behauptung kam als Tweet, nicht als Paper: JEPA sei gelöst, das multimodale Zeitalter breche an, "
        "der Code folge. Vier Tage später sind die Gewichte noch immer nicht veröffentlicht. Die Vorarbeiten "
        "hinter der Behauptung sind real – die Lücke zwischen einer Demo mit zehn Millionen Parametern und "
        "einem Ersatz für das LLM ebenso.")

BODY = r"""
<p>Am 13. Dezember um 22:39 Uhr stellte ein Doktorand im ersten Jahr an der Zhejiang-Universität namens Sun Junhan drei Sätze auf X. „Ich habe JEPA vollständig gelöst. Ein neues Zeitalter – das multimodale Zeitalter – beginnt. Ich werde es quelloffen veröffentlichen.“ Die chinesische Technikpresse griff es am nächsten Tag auf. Bis zum 17. Dezember zeigten Screenshots 11,9 Millionen Aufrufe. In den ersten 24 Stunden zählte ein Portal 7,3 Millionen Aufrufe, 24.000 Likes und mehr als 3.800 Reposts.</p>

<p>Yann LeCun, Turingpreisträger und 2022 Urheber von JEPA, der seit Jahren argumentiert, große Sprachmodelle seien ein Umweg, tauchte in den Antworten auf. Er hinterließ ein Emoji und schrieb dann: „He contributes to them. We'll see the results.“ Mehr Rückhalt hat die Behauptung von niemandem bekommen, der ein eigenes Interesse an dieser Architektur hat.</p>

<p>Stand 17. Dezember gibt es kein Paper, keinen Code und keine Gewichte. Sun sagte zunächst, die Gewichte seien „zu gefährlich“ für eine Veröffentlichung, und versprach dann ein Demonstrationsvideo „nächste Woche“ sowie ein Paper, das er „Real Intelligence“ nennen will. Sein externer Betreuer Zhao Hao von der Tsinghua-Universität schrieb auf WeChat, die Richtung stimme und die Arbeit sei auf vielen Benchmarks State of the Art – räumte aber ein, die Sache habe „zu viel öffentliche Aufmerksamkeit beansprucht“.</p>

<p>Die korrekte Bezeichnung lautet daher: eine Behauptung, kein Ergebnis. Kalt ist sie trotzdem nicht. Sie steht auf zwei Preprints, und binnen zwei Tagen haben zwei Fremde aus den veröffentlichten Fragmenten eigene Versionen der Mechanik gebaut. Das ist der interessante Teil: nicht, ob ein Doktorand Meta und OpenAI beim nächsten Paradigma zuvorgekommen ist, sondern was seine Fragmente heute leisten – und was sie noch nicht leisten.</p>

<h2>Was JEPA tatsächlich ist</h2>

<p>Ein herkömmliches Sprachmodell wird darauf trainiert, das nächste Token vorherzusagen. Bei genügend Skalierung und genügend Text lernt es zu schreiben, zu schließen und Werkzeuge aufzurufen. JEPA – Joint-Embedding Predictive Architecture – ändert das Ziel. Es kodiert eine Szene in eine Repräsentation und sagt dann die Repräsentation eines künftigen oder fehlenden Zustands voraus, statt Pixel oder Wörter dazwischen zu rekonstruieren.</p>

<p>LeCuns Standardbeispiel ist ein Glas, das vom Tisch gestoßen wird. Ein generatives Modell, das die nächste Sekunde rendern will, muss jede Brechung, jede Scherbe und jeden Tropfen simulieren. Ein Mensch, der ein Glas fallen sah, muss das nicht. JEPA wettet darauf, dass der nützliche Teil von Intelligenz die Abstraktion ist – Objektpermanenz, Gravitation, Kausalität – und dass Vorhersage in diesem Raum billiger und übertragbarer ist als die Vorhersage von Oberflächen.</p>

<p>Meta hat die Familie öffentlich gebaut: I-JEPA für Bilder, V-JEPA für Video und im Juni 2025 V-JEPA 2, ein Weltmodell mit 1,2 Milliarden Parametern, vortrainiert auf mehr als einer Million Stunden Video und anschließend mit Roboter-Interaktionsdaten angepasst. Das Versprechen ist einfach. Wenn ein Modell physikalische Dynamik aus gewöhnlichem Video lernt, muss Robotertraining nicht mehr von teurer Teleoperation abhängen, und Regelung muss nicht pro Schritt ein Bild erzeugen.</p>

<p>Der Haken ist ebenso einfach. Prädiktives Repräsentationslernen kennt einen Fehlermodus namens Collapse: Das Modell kann die Vorhersageverluste gegen null treiben, indem es jede Eingabe auf denselben Vektor abbildet. Repräsentationen ohne Labels informativ zu halten und das stabil in großem Maßstab zu tun, ist genau das Problem, das JEPA aus den Frontier-Systemen herausgehalten hat. Und genau dieses Problem will Sun gelöst haben.</p>

<h2>Die zwei Paper hinter dem Tweet</h2>

<p>Sun kommt nicht aus dem Nichts. Im Juli veröffentlichte er INTACT, ein Verfahren, das eine visuelle Absicht ohne Suche über Kandidaten-Aktionsfolgen in eine Aktion übersetzt; die Revision vom 3. Dezember berichtet eine Planungszeit von 1,48 Sekunden sinkend auf 4,8 Millisekunden, rund ein Dreihundertstel der suchbasierten Basislinie. Im November folgte SADL, das Repräsentations-Collapse als Ungleichgewicht von Angebot und Nachfrage behandelt: Die nachgelagerten Schichten verlangen reichhaltige Merkmale, der Encoder liefert zu wenige, und die Loss bestraft die Unterdeckung direkt.</p>

<p>SADL ist von beiden das relevantere. Es fügt keine trainierbaren Parameter hinzu und ändert die Architektur nicht; nach einer Epoche steigt der effektive Rang des Encoders – ein grobes Maß dafür, wie viele unabhängige Richtungen die Repräsentation nutzt – auf das 3,4- bis 6,4-Fache der Basislinie, und der Vorhersagefehler fällt auf ein Zwanzigstel bis ein Dreihundertstel. Solche Zahlen bringen andere Forscher dazu, eine Behauptung zu testen statt sie zu verspotten.</p>

<p>Es sind aber kleine Zahlen. Beide Arbeiten arbeiten mit kompakten Vision-Action-Modellen und simulierten Benchmarks, nicht mit einem Foundation Model, das auf Billionen Tokens trainiert wurde. Die Lücke zwischen „Collapse lässt sich in dieser Größenordnung unterdrücken“ und „das ersetzt Next-Token-Vorhersage“ ist der ganze Streit.</p>

<h2>Zwei Nachbauten, beide klein</h2>

<p>Der erste Nachbau heißt open_solved_jepa, veröffentlicht vom GitHub-Nutzer vanwayplus auf Basis von Suns früherer Vision-Action-Arbeit und von Spezifikationen, die nach dem Tweet kursierten. Seine Diagnose ist das Nützlichste, was diese Woche hervorgebracht hat. In einem eingefrorenen SigLIP-Textraum haben die Sätze „open the white box“ und „close the white box“ eine Kosinusähnlichkeit von 0,925 bis 0,985; mehr als 90 Prozent der Energie des Embeddings stecken im statischen Substantiv „white box“. Richtet man ein statisches Kamerabild auf diesen Vektor aus, kollabiert die Geometrie einer Szene mit mehreren Objekten. Im Test der Autoren fällt die Erfolgsrate bei Multi-Objekt-Aufgaben auf 6,7 Prozent.</p>

<p>Die Korrektur: Sprache wird nicht auf das Bild ausgerichtet, sondern auf die Zustandsänderung im latenten Raum – „nimm die Tasse“ entspricht der Verschiebung eines Objekts vom Tisch in die Luft, nicht dem Foto einer Tasse. Das Modell hat 10,16 Millionen Inferenzparameter. Auf einer H200 plant es einen Schritt in 1,62 Millisekunden, 616 Mal pro Sekunde, mit CUDA Graph in 0,44 Millisekunden. Auf LIBERO, einer simulierten Manipulationssuite mit 40 Aufgaben, erreicht es 46,7 Prozent Makro-Erfolgsrate gegenüber 17,5 Prozent bei statischer Bildausrichtung. Unbekannte Antonympaare – schieben gegen ziehen, öffnen gegen schließen – kehrt es in 75 Prozent der Fälle um, und es folgt Geschwindigkeitsadverbien, die es im Training nie sah, von 2,07 bis 9,30 Zentimetern pro Sekunde.</p>

<p>Der zweite, Roll-JEPA, bekämpft die Fehlerakkumulation über lange Horizonte, indem er eine lange Vorhersage in verkettete kurze Übergänge zerlegt. Er nutzt 19,88 Millionen Parameter, trainiert etwa zwei Stunden auf einer einzigen RTX 5090 und erreicht 96,70 Prozent auf LIBERO – 1.934 Erfolge bei 2.000 Versuchen. Diese Zahl braucht einen Vorbehalt, den das Repository offen nennt: Das Modell erhält eine feste Aufgaben-ID und 50 Demonstrationen pro Aufgabe, keine freie Sprache. Unter diesen Bedingungen ist es mit OpenVLA (76,5 Prozent) und OpenVLA-OFT (97,1 Prozent) vergleichbar, nicht besser als ein Generalist.</p>

<p>Beide Systeme sind drei Größenordnungen kleiner als ein Frontier-Sprachmodell, und beide werden auf einem simulierten Tisch evaluiert. Ein Nachbau beweist, dass sich eine Mechanik aus einer Beschreibung bauen lässt. Er beweist nicht, dass sie skaliert – und Skalierung ist das Einzige, was je eine kluge Architektur von einem Paradigma getrennt hat.</p>

<h2>Warum Robotikentwickler trotzdem hinschauen sollten</h2>

<p>Robotik hat ein Datenproblem, das Sprache nicht hat. Text ist reichlich und kostenlos; Demonstrationen einer Hand, die ein Ventil dreht, sind es nicht. Teleoperation erzeugt Tausende Stunden zu hohen Kosten, und jeder neue Greifer oder jedes neue Werkslayout entwertet einen Teil des Sets. Ein Modell, das Dynamik aus gewöhnlichem Video lernt, würde die Ökonomie der gesamten Branche verändern – deshalb finanzieren chinesische Embodied-AI-Firmen weiterhin videovortrainierte Weltmodelle, auch wenn die Benchmarks nicht überzeugen.</p>

<p>Latenz zählt genauso. Ein Sprachmodell darf ein Token nach dem anderen ausgeben; eine Regelung darf nicht Bild für Bild erzeugen. Wenn ein latentes Modell die Folge einer Aktion in einer Millisekunde vorhersagt, wird Planung zu einer Suche in einer Repräsentation statt zu einem Rollout in einem Renderer. Das ist der praktische Fall für JEPA in einer Roboterzelle – und er hängt nicht an der großen Behauptung, LLMs zu ersetzen.</p>

<p>Der Gegenfall ist der Benchmark selbst. LIBERO ist eine simulierte Küche mit starren Objekten und kurzen Aufgaben. Reale Montage bedeutet Kontakt, Reibung, Kabel, Stoff und Erholung nach Fehlern – nichts davon fängt ein Tischplatten-Score ein. Und JEPA hat noch kein Skalierungsgesetz. Niemand kann sagen, ob zehnmal mehr Rechenleistung zehnmal mehr Fähigkeit kauft oder einen weiteren Collapse, der sich als Ergebnis verkleidet.</p>

<h2>Die leisere Route im selben Monat</h2>

<p>Vier Tage vor dem Tweet lieferte eine ganz andere chinesische Behauptung über die Zukunft der LLMs tatsächlich Gewichte. InfiX, gegründet von Yang Hongxia – früher Leiterin des M6-Teams von Alibaba DAMO und des US-Großmodellprojekts von ByteDance –, veröffentlichte InfiX-V1, ein Mixture-of-Experts-Modell mit 209 Milliarden Gesamt- und 14 Milliarden aktiven Parametern, von Grund auf trainiert für etwa eine Million Dollar Rechenkosten.</p>

<p>Die Methode heißt PACE und lässt das Netz während des Pretrainings wachsen, statt seine Form am ersten Tag festzulegen: in vier Stufen verbreitern und vertiefen, die Datenschwierigkeit mitziehen und die Kommunikation zwischen Knoten senken, während die Experten balanciert bleiben. Das Modell verbrauchte 13,36 Billionen Tokens, erreichte 80,59 im Mittel über 23 chinesische und englische Benchmarks und meldet einen Intelligence-per-Compute-Wert vom Achtfachen des besten Vergleichsmodells. Die nachtrainierte Version kommt auf 92,00 bei SWE-bench Verified. Die Gewichte und, ungewöhnlich genug, der Trainingspfad werden geöffnet.</p>

<p>Die beiden Geschichten sind Antworten auf dieselbe Angst und zeigen in entgegengesetzte Richtungen. InfiX sagt: Das LLM ist zu teuer im Training, also macht das Training billig. Sun sagt: Das LLM hat das falsche Ziel, also sagt Zustände statt Tokens voraus. Eines hat heute Artefakte und eine bescheidene Behauptung; das andere hat eine spektakuläre Behauptung und bislang ein Video, das kommen soll. Beide Teams sind chinesisch, und beide werden lokal als Beleg dafür gelesen, dass sich die Rechenhierarchie verlassen lässt. Nur eine dieser Lesarten ist in diesem Monat überprüfbar.</p>

<h2>Was als Beweis gelten würde</h2>

<p>Vier Dinge, in dieser Reihenfolge. Ein technischer Bericht mit Zurückhaltungs-Evaluationen statt ausgewählter Demos. Code und Gewichte, die ein Labor außerhalb Zhejiangs ohne den Autor im Raum ausführen kann. Eine Skalierungskurve jenseits einer Milliarde Parameter, die zeigt, dass der Collapse unterdrückt bleibt, während das Modell wächst. Und eine kontaktintensive Aufgabe auf einem echten Roboter – denn dort ist jedes Weltmodell bisher auf die physische Welt getroffen und hat verloren.</p>

<p>Sun hat die ersten beiden in irgendeiner Form binnen Wochen versprochen. Bis sie existieren, lautet die faire Zusammenfassung: ein Student mit zwei glaubwürdigen Preprints, eine Behauptung, die weit größer ist als seine Belege, und ein weltweites Publikum, das schon entschieden hat, welche Geschichte es lieber mag. Ein Tweet ersetzt kein LLM. Eine Repräsentation könnte es irgendwann – deshalb zählt die nächste Veröffentlichung mehr als der letzte Post.</p>

<h2>Quellen</h2>
<ul class="source-list">
  <li><a href="https://www.ithome.com/1/043/216.htm" target="_blank" rel="noopener">IT之家, Das JEPA des Zhejiang-Doktoranden ist noch nicht draußen, aber es gibt zwei Open-Source-Nachbauten, 17. Dezember 2026</a> — der Tweet, die Aufrufzahlen, LeCuns Antwort, die beiden GitHub-Projekte, Spezifikationen und Scores.</li>
  <li><a href="https://www.leiphone.com/category/ai/zQAjSeeo6gglippn.html" target="_blank" rel="noopener">雷峰网, 24 Stunden nach „JEPA gelöst“: Traffic oder Chinas GPT-Moment?, 16. Dezember 2026</a> — Suns Werdegang, INTACT und SADL, Zhao Haos Reaktion, das fehlende Paper.</li>
  <li><a href="http://news.qq.com/rain/a/20261216A0CSC600?adChannelId=tech" target="_blank" rel="noopener">腾讯新闻, Ein Doktorand aus Zhejiang behauptet, JEPA geknackt zu haben, 16. Dezember 2026</a> — LeCuns Kommentar, SADL-Rang und -Fehler, INTACT-Latenz, V-JEPA 2.</li>
  <li><a href="https://www.163.com/dy/article/LE9VS4S705118HA4.html" target="_blank" rel="noopener">网易 / AI科技评论, „JEPA vollständig gelöst“ nach 24 Stunden, 16. Dezember 2026</a> — die „zu gefährlich“-Aussage, das versprochene Video, der geplante Paper-Titel.</li>
  <li><a href="https://github.com/vanwayplus/open_solved_jepa" target="_blank" rel="noopener">GitHub, open_solved_jepa</a> — SigLIP-Kosinuswerte, Zustandsänderungs-Ausrichtung, LIBERO-Ergebnisse, Latenz.</li>
  <li><a href="https://github.com/teee000/Roll-JEPA" target="_blank" rel="noopener">GitHub, Roll-JEPA</a> — zeitliche Faktorisierung, Parameter, Trainingszeit, LIBERO-Ergebnisse samt Vorbehalt zur festen Aufgaben-ID.</li>
  <li><a href="https://infix.io/news/infix-v1-launch" target="_blank" rel="noopener">InfiX, From tens of millions to one million, 1. Dezember 2026</a> — PACE, 209B/14B, Trainingskosten, Benchmark-Mittel, IPC.</li>
  <li><a href="https://jigou.jiqizhixin.com/articles/2026-12-01-7" target="_blank" rel="noopener">机器之心, Das frühere Alibaba- und ByteDance-Team trainiert ein Frontier-Modell für eine Million Dollar, 1. Dezember 2026</a> — 13,36 Billionen Tokens, 30 Prozent Trainingskosten, SWE-bench 92,00, Yang Hongxias Werdegang.</li>
</ul>

<h2>Verwandte Analysen</h2>
<ul class="source-list">
  <li><a href="china-robotics-week-dec-11-15.html">Eine Automarke, ein bionisches Gesicht und ein Gehirn unter einer Sekunde: Chinas Roboterwoche</a> — fünf Tage, in denen die Branche von Demos zur Auslieferung überging.</li>
  <li><a href="luxshare-openai-ai-hardware.html">OpenAIs erstes Gerät ist ein Donut, kein Roboter – und Luxshare baut es</a> — wo die Hardware-Lieferkette wirklich steht.</li>
  <li><a href="lingyi-meta-humanoid-odm.html">Metas Roboterkörper wird in Dongguan eingekauft – der Auftrag ist nicht unterschrieben</a> — der andere amerikanische KI-Gigant im Perlflussdelta.</li>
</ul>
"""