# -*- coding: utf-8 -*-
"""German core section pages (batch 1)."""
import os, re, json, io
import de_site as S

ROOT = S.ROOT
DE = S.DE

# ---------------- Geschichte ----------------
hist_body = """
<p>China ist innerhalb von vier Jahrzehnten vom Land ohne einen einzigen eigenen Industrieroboter zum größten Robotermarkt der Welt geworden — und heute zum größten Hersteller humanoider Roboter. Die Geschichte lässt sich in sechs Akten erzählen.</p>

<h2>1970er–1980er · Die Saat</h2>
<p>1972 schlug Jiang Xinsong vom Shenyang Institute of Automation vor, China solle Roboter bauen. Acht Jahre später, 1980, stellte sein Team den ersten chinesischen Industrieroboter fertig — einen Teach-and-Playback-Manipulator. Zu einer Zeit, in der kaum jemand im Land Robotik ernst nahm, brachte ihm das den Titel ein, der bis heute hält: „Vater der chinesischen Robotik“.</p>

<h2>1986–1999 · Das 863-Programm</h2>
<p>1986 startete China das 863-Programm, einen nationalen High-Tech-Plan, der Robotik zur strategischen Priorität machte. Jiang Xinsong war dort leitender Wissenschaftler für Automatisierung. Unter diesem Dach entstanden der Lackierroboter PJ-1 (1990), sieben Serien von Industrierobotern mit eigenen Patenten, mehr als 100 Anwendungsprojekte und neun Industrialisierungsbasen. In den 1990ern war die Forschung weltklasse — es fehlte nur der Markt.</p>

<h2>2000–2013 · Industrialisierung</h2>
<p>Im April 2000 gründete ein Team um Qu Daokui, einen Schüler von Jiang Xinsong, das Unternehmen SIASUN — benannt nach dem Verstorbenen. Es war Chinas erstes reines Roboterunternehmen. In den folgenden zehn Jahren verwandelten SIASUN und Wettbewerber wie Estun (gegründet 1993) Forschung in Produkte, während boomende Auto- und Elektronikfabriken eine endlose Nachfrage erzeugten. 2013 überholte China Japan und wurde der größte Industrieroboter-Markt der Welt — eine Position, die es nie wieder abgegeben hat.</p>

<h2>2013–2020 · Der Robot-Replacement-Boom</h2>
<p>2014 wurde Dongguan, das Herz der „Werkbank der Welt“, die erste Stadt mit einem Programm zur „Roboter-Ablösung“ (机器换人). Im selben Jahr gründete HKUST-Professor Li Zexiang in Songshan Lake den Inkubator XbotPark, aus dem mehr als 80 Hardware-Firmen und mehrere Unicorns hervorgingen — mit DJI als Krönung. Gleichzeitig startete die Consumer-Robotik: Ecovacs und Roborock machten chinesische Haushalte zum größten Markt für Saugroboter. Der entscheidende Wandel dieser Jahre: China kaufte nicht mehr nur Roboter, sondern baute sein eigenes Ökosystem.</p>

<h2>2020–2023 · Der humanoide Funke</h2>
<p>Teslas Optimus-Vorstellung 2022 goss Öl ins Feuer des globalen Humanoiden-Rennens — und China reagierte am schnellsten. 2023 war das Wendepunkt-Jahr: Agibot wurde von Huawei-„Genie“ Peng Zhihui in Shanghai gegründet, Fourier lieferte den GR-1 aus, UBTECH ging im Dezember als weltweit erstes Humanoid-Unternehmen an die Hongkonger Börse. Mehr als 47 chinesische Humanoid-Startups jagten plötzlich dasselbe Ziel.</p>

<h2>2024–heute · Serienfertigung und Auslese</h2>
<p>2025 war der Kreuzungspunkt: Inlandsmarken überholten bei Industrierobotern erstmals die ausländischen Anbieter, und China lieferte rund 18.000 Humanoide aus — die Mehrheit der Weltproduktion. Unitree reichte in Rekordzeit von 73 Tagen den Antrag für den Star Market ein, Agibot folgte Richtung Hongkong. 2026 gilt als Jahr der Serienfertigung — und der Konsolidierung: Das Kapital, das einst 50 Anbieter finanzierte, konzentriert sich auf fünf bis acht.</p>

<h2>Die Wendepunkte auf einen Blick</h2>
<table class="spec-table">
<tr><th>Jahr</th><th>Meilenstein</th><th>Warum es zählt</th></tr>
<tr><td>1980</td><td>Erster chinesischer Industrieroboter</td><td>Beweis, dass chinesische Labore von null auf bauen konnten.</td></tr>
<tr><td>1986</td><td>Start des 863-Programms</td><td>Robotik wird nationale strategische Priorität.</td></tr>
<tr><td>1990</td><td>Lackierroboter PJ-1</td><td>Erster Roboter für den realen Industrieeinsatz.</td></tr>
<tr><td>2000</td><td>Gründung SIASUN</td><td>Chinas erstes reines Roboterunternehmen; die Branche wird kommerziell.</td></tr>
<tr><td>2013</td><td>China wird größter Industrieroboter-Markt</td><td>Größte Nachfragebasis der Welt, mit passendem Angebot.</td></tr>
<tr><td>2014</td><td>Dongguan „Roboter-Ablösung“; XbotPark</td><td>Politik plus Inkubator bringen DJI und eine Hardware-Gründerwelle.</td></tr>
<tr><td>2022</td><td>Tesla zeigt Optimus</td><td>Zündfunke des globalen Humanoiden-Rennens.</td></tr>
<tr><td>2023</td><td>UBTECH an der HKEX; Fourier GR-1; Agibot gegründet</td><td>Humanoide werden investierbar, lieferbar und zahlreich.</td></tr>
<tr><td>2025</td><td>Inlandsmarken vorn; ~18.000 Humanoide ausgeliefert</td><td>Die Branche erreicht Escape Velocity.</td></tr>
<tr><td>2026</td><td>Serienfertigung; Unitree und Agibot Richtung Börse</td><td>Die Auslese beginnt — Kapital konzentriert sich auf wenige Gewinner.</td></tr>
</table>
<p><em>Lieferzahlen sind Branchenschätzungen chinesischer Medien und Beratungen; die Definition „humanoider Roboter“ unterscheidet sich je nach Quelle.</em></p>

<h2>Die Menschen hinter der Zeitleiste</h2>
<p>Geschichte entsteht durch eigensinnige Wissenschaftler und Gründer Mitte zwanzig. <a href="people.html">Hier sind ihre Porträts</a>.</p>
"""
S.render("history.html",
         "Geschichte der chinesischen Robotik: Vier Jahrzehnte im Überblick | China Robotics Insider",
         "Vom ersten Industrieroboter 1980 über das 863-Programm und den Robot-Replacement-Boom bis zur Humanoiden-Serienfertigung 2026 — die chinesische Robotik in sechs Akten.",
         "Geschichte", "Vier Jahrzehnte, ein Aufstieg",
         "Von null Robotern 1980 zum größten Robotermarkt der Welt — und heute zum größten Hersteller humanoider Roboter. Die Geschichte in sechs Akten.",
         hist_body, published="2026-08-20", modified="2026-12-13", schema="Article", bc_name="history")

# ---------------- Über uns ----------------
about_body = """
<p>China ist heute der größte Robotermarkt der Welt und die dichteste Gründerszene der Branche — doch ein Großteil dieser Geschichte wird auf Chinesisch erzählt. China Robotics Insider macht sie einem internationalen Publikum zugänglich: die Gründer, die Unternehmen, die Entwicklung und die Produkte, die die Front bestimmen.</p>

<h2>Was wir abdecken</h2>
<ul>
<li><strong>Geschichte</strong> — vom ersten Roboter 1980 und dem 863-Programm bis zur Humanoiden-Serienfertigung.</li>
<li><strong>Köpfe</strong> — die Pionierwissenschaftler, Professoren und eine neue Welle von Gründern, viele noch keine 30.</li>
<li><strong>Unternehmen</strong> — humanoide Unicorns, Industriegiganten, Exporteure von Servicerobotern und Zulieferer.</li>
<li><strong>Produkte</strong> — die Hardware, die heute tatsächlich ausgeliefert wird, vom Humanoiden-Sprinter bis zur filigranen Roboterhand.</li>
<li><strong>Datenbank</strong> — Firmenprofile, Produktdaten und Zuliefererketten als Referenz.</li>
</ul>

<h2>Redaktionelle Grundsätze</h2>
<p>Wir setzen Genauigkeit über Hype und legen die Grenzen unserer Daten offen.</p>
<ul>
<li><strong>Zahlen sind belegt.</strong> Liefermengen, Bewertungen und Marktanteile stammen aus Unternehmensangaben, Börsenpflichtmitteilungen, offiziellen Medien und Branchenstudien.</li>
<li><strong>Definitionen werden benannt.</strong> Wo Quellen unterschiedlich zählen — etwa bei „humanoiden Robotern“ — sagen wir es.</li>
<li><strong>Fakten und Schätzungen bleiben getrennt.</strong> Frühphasendaten sind oft Näherungen; wir kennzeichnen Unsicherheit, statt sie zu verstecken.</li>
<li><strong>Wir korrigieren uns.</strong> Wer einen Fehler findet, schreibt uns — Genauigkeit ist die Grundlage des Vertrauens in dieser Branche.</li>
<li><strong>Keine bezahlte Berichterstattung.</strong> Wir nehmen kein Geld dafür, ein Unternehmen zu behandeln oder auszulassen.</li>
</ul>

<h2>Haftungsausschluss</h2>
<p>China Robotics Insider ist eine unabhängige redaktionelle Publikation. Sie steht in keiner Verbindung zu den genannten Unternehmen, Behörden oder Fonds und wird von ihnen weder unterstützt noch gesponsert. Nichts auf dieser Seite ist Anlageberatung; Bewertungen und Marktzahlen ändern sich schnell.</p>

<h2>Kontakt</h2>
<p>Korrekturen, Hinweise, Themenvorschläge und Kooperationen: <a href="mailto:hello@robotichina.com">hello@robotichina.com</a>. Wir lesen alles, auch wenn wir nicht auf jede Mail antworten können.</p>
<p><a class="btn-primary" href="history.html">Mit der Geschichte beginnen →</a></p>
"""
S.render("about.html",
         "Über uns — China Robotics Insider",
         "China Robotics Insider ist ein unabhängiger Guide zur chinesischen Robotik-Industrie: Gründer, Unternehmen, Geschichte, Produkte und Lieferkette.",
         "Über uns", "China Robotics Insider",
         "Ein unabhängiger Guide zur chinesischen Robotik-Industrie — wer sie baut, was gebaut wird und wie es dazu kam.",
         about_body, published="2026-08-20", modified="2026-12-13", schema="AboutPage", bc_name="about")

# ---------------- Kontakt ----------------
contact_body = """
<p>Fragen, Korrekturen, Themenhinweise oder geschäftliche Anfragen — wir lesen alles.</p>

<h2>E-Mail</h2>
<p>Schreiben Sie an <a href="mailto:info@robotichina.com">info@robotichina.com</a> für:</p>
<ul>
<li><strong>Korrekturen</strong> — wir prüfen jeden Artikel und korrigieren Fehler zügig.</li>
<li><strong>Themenhinweise</strong> — Sie kennen ein Unternehmen, einen Gründer oder ein Produkt, über das wir berichten sollten?</li>
<li><strong>Presse und Kooperationen</strong> — Interviews, Datenlizenzen, Anzeigenanfragen.</li>
<li><strong>Unternehmensdatenbank</strong> — Profil aktualisieren oder für sich beanspruchen.</li>
</ul>

<h2>Antwortzeit</h2>
<p>Wir antworten in der Regel innerhalb von zwei bis drei Werktagen. Bei dringenden Angelegenheiten bitte „DRINGEND“ in den Betreff.</p>

<h2>Redaktionelle Unabhängigkeit</h2>
<p>China Robotics Insider ist eine unabhängige Publikation. Berichterstattung wird nie durch bezahlte Platzierungen beeinflusst; gesponserte Inhalte würden klar als solche gekennzeichnet.</p>
"""
S.render("contact.html",
         "Kontakt — China Robotics Insider",
         "Kontakt zu China Robotics Insider: Korrekturen, Themenhinweise, Presse- und Kooperationsanfragen.",
         "Kontakt", "Kontakt",
         "Fragen, Korrekturen, Themenhinweise oder geschäftliche Anfragen — wir lesen alles.",
         contact_body, published="2026-08-26", modified="2026-12-13", schema="ContactPage", bc_name="contact")

# ---------------- Datenschutz ----------------
privacy_body = """
<p>Zuletzt aktualisiert: 26. August 2026 · Gültig für die Website robotichina.com („China Robotics Insider“).</p>

<h2>1. Verantwortlicher</h2>
<p>China Robotics Insider betreibt die Website www.robotichina.com. Wir sind eine unabhängige redaktionelle Publikation zur chinesischen Robotik-Industrie. Diese Erklärung beschreibt, welche Daten beim Besuch der Seite anfallen.</p>

<h2>2. Welche Daten wir erheben</h2>
<p>Die Seite ist ein reines Leseprojekt; ein Konto ist nicht nötig. Wir erheben direkt sehr wenig:</p>
<ul>
<li><strong>Daten, die Sie uns schicken</strong> — bei einer E-Mail (Korrektur, Hinweis) speichern wir den Schriftwechsel nur zur Beantwortung. Wir verkaufen oder teilen ihn nicht.</li>
<li><strong>Technische Standarddaten</strong> — wie bei den meisten Websites protokollieren Hosting und Analyse grundlegende technische Informationen (etwa IP-Adresse, Browsertyp, aufgerufene Seiten), um den Betrieb abzusichern und aggregierten Traffic zu verstehen.</li>
</ul>

<h2>3. Cookies</h2>
<p>Cookies sind kleine Textdateien auf Ihrem Gerät. Wir nutzen sie für:</p>
<ul>
<li><strong>Notwendige Funktionen</strong> — Cookies, ohne die die Seite nicht korrekt läuft.</li>
<li><strong>Werbe-Cookies</strong> — sobald Werbung aktiv ist (Abschnitt 4), können Partner Cookies zur Auslieferung und Messung von Anzeigen setzen.</li>
</ul>
<p>Sie können Cookies in den Browsereinstellungen löschen oder blockieren. Das kann die Bedienung beeinträchtigen, hindert Sie aber nicht am Lesen.</p>

<h2>4. Werbung Dritter (Google AdSense)</h2>
<p>Wir können Anzeigen Dritter einbinden, darunter Google AdSense. Google und Partner können dabei Cookies (etwa das DoubleClick-Cookie) verwenden, um Anzeigen auf Basis früherer Besuche dieser und anderer Websites auszuliefern. Personalisierte Werbung lässt sich in den <a href="https://adssettings.google.com" rel="noopener" target="_blank">Google-Anzeigeneinstellungen</a> abschalten. Für Besucher im EWR und in Großbritannien setzen wir Werbe-Cookies nur mit Einwilligung, soweit gesetzlich erforderlich.</p>

<h2>5. Analyse</h2>
<p>Wir können datenschutzfreundliche Werkzeuge einsetzen, um zu verstehen, welche Seiten nützlich sind. Analysedaten werden aggregiert und anonymisiert verarbeitet; wir erstellen keine individuellen Besucherprofile für Werbung.</p>

<h2>6. Externe Links</h2>
<p>Artikel verlinken auf externe Seiten (Unternehmen, Nachrichten, Behörden). Für deren Datenpraktiken sind wir nicht verantwortlich; bitte prüfen Sie die dortigen Hinweise.</p>

<h2>7. Weitergabe</h2>
<p>Wir verkaufen oder vermieten keine personenbezogenen Daten. Weitergabe erfolgt nur an Dienstleister, die den Betrieb tragen (Hosting, Analyse, Werbung), jeweils nach deren eigenen Datenschutzbestimmungen.</p>

<h2>8. Sicherheit</h2>
<p>Wir treffen angemessene Maßnahmen zum Schutz der wenigen Daten, die wir halten. Da wir kaum personenbezogene Daten erheben, ist das Risiko gering; wir folgen den üblichen Sicherheitsstandards der eingesetzten Dienste.</p>

<h2>9. Kinder</h2>
<p>Die Seite richtet sich nicht an Kinder unter 13 Jahren; wir erheben wissentlich keine Daten von Kindern.</p>

<h2>10. Ihre Rechte</h2>
<p>Je nach Wohnort (etwa DSGVO im EWR, CCPA/CPRA in Kalifornien) haben Sie Rechte auf Auskunft, Berichtigung, Löschung und Einschränkung der Verarbeitung. Wenden Sie sich dazu an <a href="mailto:hello@robotichina.com">hello@robotichina.com</a>.</p>

<h2>11. Änderungen</h2>
<p>Wir können diese Erklärung anpassen. Änderungen erscheinen auf dieser Seite mit neuem Datum; die weitere Nutzung gilt als Zustimmung.</p>

<h2>12. Kontakt</h2>
<p>Fragen zu dieser Erklärung oder Ihren Daten: <a href="mailto:hello@robotichina.com">hello@robotichina.com</a>.</p>
"""
S.render("privacy.html",
         "Datenschutzerklärung — China Robotics Insider",
         "Datenschutzerklärung von China Robotics Insider: welche Daten beim Besuch anfallen, Cookies, Google AdSense, Analyse und Ihre Rechte.",
         "Rechtliches", "Datenschutzerklärung",
         "Welche Daten beim Besuch von robotichina.com anfallen — und welche Rechte Sie haben.",
         privacy_body, published="2026-08-26", modified="2026-12-13", schema="WebPage", bc_name="privacy")

# ---------------- Nutzungsbedingungen ----------------
terms_body = """
<h2>1. Zustimmung</h2>
<p>Mit dem Zugriff auf China Robotics Insider („die Seite“) akzeptieren Sie diese Nutzungsbedingungen. Wenn Sie nicht einverstanden sind, nutzen Sie die Seite bitte nicht.</p>

<h2>2. Inhalte und Genauigkeit</h2>
<p>Die Seite bietet redaktionelle Informationen zur chinesischen Robotik-Industrie zu allgemeinen Informationszwecken. Wir bemühen uns um Genauigkeit, garantieren aber nicht, dass alle Inhalte vollständig, aktuell oder fehlerfrei sind. Die Informationen sind keine fachliche, finanzielle oder rechtliche Beratung.</p>

<h2>3. Urheberrecht</h2>
<p>Eigene Artikel, Grafiken und das Seitendesign gehören China Robotics Insider. Kurze Auszüge dürfen mit Quellenangabe und Link zur Originalseite geteilt werden. Systematische Vervielfältigung, Scraping oder kommerzielle Weiterverwendung ohne schriftliche Erlaubnis ist untersagt. Produktbilder und Marken bleiben Eigentum der jeweiligen Inhaber.</p>

<h2>4. Cookies und Werbung</h2>
<p>Die Seite verwendet Cookies und ähnliche Technologien, um Traffic zu verstehen und die Nutzung zu verbessern. Sie kann Werbung Dritter einbinden, darunter Google AdSense, das Cookies auf Basis früherer Besuche setzt. Personalisierte Werbung lässt sich über <a href="https://adssettings.google.com" rel="noopener" target="_blank">adssettings.google.com</a> abschalten. Details stehen in der Datenschutzerklärung.</p>

<h2>5. Externe Links</h2>
<p>Wir verlinken zu externen Websites. Für deren Inhalte, Richtlinien und Praktiken sind wir nicht verantwortlich.</p>

<h2>6. Haftungsbeschränkung</h2>
<p>Soweit gesetzlich zulässig, haftet China Robotics Insider nicht für direkte, indirekte, zufällige oder Folgeschäden aus der Nutzung der Seite oder dem Vertrauen auf ihre Inhalte.</p>

<h2>7. Änderungen</h2>
<p>Wir können diese Bedingungen aktualisieren. Die weitere Nutzung nach Änderungen gilt als Zustimmung.</p>

<h2>8. Kontakt</h2>
<p>Fragen zu diesen Bedingungen: <a href="contact.html">Kontakt</a> oder <a href="mailto:info@robotichina.com">info@robotichina.com</a>.</p>
"""
S.render("terms.html",
         "Nutzungsbedingungen — China Robotics Insider",
         "Nutzungsbedingungen von China Robotics Insider: Inhalte, Urheberrecht, Cookies und Werbung, Haftung.",
         "Rechtliches", "Nutzungsbedingungen",
         "Die Regeln für die Nutzung von robotichina.com.",
         terms_body, published="2026-08-26", modified="2026-12-13", schema="WebPage", bc_name="terms")

print("core pages written")