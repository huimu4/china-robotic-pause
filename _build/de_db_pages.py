# -*- coding: utf-8 -*-
"""German database hub + directory (paths adjusted for the /de/database/ level)."""
import os, io, re
import de_site as S

DATA = [
 ("Humanoide & Embodied AI", [
  ("Unitree Robotics", "宇树科技", "Hangzhou", "company-unitree.html", "Kostenmaschine und größter Humanoid-Auslieferer der Welt (5.500+ Einheiten 2025)."),
  ("Agibot", "智元机器人", "Shanghai", "company-agibot.html", "Schnellster Aufsteiger: 15 Mrd. Yuan Bewertung in drei Jahren, ~8.400 Einheiten im H1 2026."),
  ("UBTECH", "优必选", "Shenzhen", "company-ubtech.html", "Weltweit erstes börsennotiertes Humanoid-Unternehmen (HKEX 09880), Walker-Serie."),
  ("Fourier Intelligence", "傅利叶智能", "Shanghai", "company-fourier.html", "Aus der Reha-Robotik in Vollformat-Humanoide; GR-Serie, Fourier ActionNet."),
  ("EngineAI", "众擎机器人", "Shenzhen", "company-engineai.html", "T800 als Vollformat-Humanoid, 10 Mrd. Yuan Bewertung, Weg nach Hongkong."),
  ("AI² Robotics", "智平方", "Shenzhen", "company-ai2robotics.html", "End-to-End-VLA-Modelle, AlphaBot in Auto-, Halbleiter- und Biopharmafabriken."),
  ("Booster Robotics", "加速进化", "Peking", "company-booster.html", "Entwicklerplattform; 92 % der Teams bei den World Humanoid Games 2026 nutzten sie."),
  ("LiberAI", "将闲科技", "—", None, "Weltmodell-Startup von Liu Songming; feine Manipulation, 500 Mio. Yuan in sechs Monaten."),
  ("OriginFlow", "渊澈太初", "—", None, "Datenschicht für Robotik: sEMG-Signale als Trainingsdaten für feine Handarbeit."),
 ]),
 ("Industrieroboter", [
  ("SIASUN", "新松机器人", "Shenyang", "company-siasun.html", "Chinas erstes Robotikunternehmen (2000), benannt nach Jiang Xinsong."),
  ("Estun", "埃斯顿", "Nanjing", "company-estun.html", "Neue Nummer eins: 33.400 Einheiten 2025, ~10,6 % Anteil, über 80 % Eigenanteil."),
  ("Inovance", "汇川技术", "Shenzhen", "company-inovance.html", "Bewegungssteuerungs- und Antriebsriese, 9–12 % des heimischen Markts."),
  ("Mech-Mind", "梅卡曼德", "Peking", "company-mech-mind.html", "KI- und 3D-Vision für Industrieroboter, ~22 % Weltmarktanteil in seiner Nische."),
  ("Topstar", "拓斯达", "Dongguan", "company-topstar.html", "Systemintegrator für Industrierobotik und Automatisierung."),
 ]),
 ("Service- & Reinigungsroboter", [
  ("Gausium", "高仙机器人", "Shanghai", None, "Gewerbliche Reinigungsroboter, 14 Mrd. Yuan Bewertung, IPO in Vorbereitung."),
  ("Narwal", "云鲸智能", "Shenzhen", "company-narwal.html", "Selbstreinigende Saug- und Wischroboter, bekannt für die J-Serie."),
  ("Roborock", "石头科技", "Peking", "company-roborock.html", "Weltweit führend bei Saugrobotern, börsennotiert (688169.SH)."),
  ("Ecovacs", "科沃斯", "Suzhou", "company-ecovacs.html", "Pionier der chinesischen Haushaltsrobotik, global vertreten."),
 ]),
 ("Flug- & Spezialroboter", [
  ("DJI", "大疆创新", "Shenzhen", "company-dji.html", "Weltgrößter Drohnenhersteller, aus einer 20-m²-Garage entstanden."),
  ("Yingkan Zhiyi", "影瞰智翼", "Shanghai", None, "Ornithopter-Robotik, Strömungssimulation plus Reinforcement Learning."),
 ]),
 ("Komponenten, Daten & Ökosystem", [
  ("Zhongding Co.", "中鼎股份", "Ningde", None, "Fahrwerkszulieferer, seit 2024 in Humanoiden-Gelenken aktiv."),
  ("Lingyi iTech", "领益智造", "Shenzhen", "company-lingyi-robot.html", "Präzisionsfertigung; Humanoiden-Einheit für Gelenke und Skelette."),
  ("Tianji Intelligent", "天机智能", "—", None, "Komponenten für humanoide Antriebsstränge."),
  ("Benmo", "本末科技", "Shenzhen", None, "Direktantriebe und Radmodule für mobile Roboter."),
  ("XbotPark", "松山湖机器人基地", "Dongguan", None, "Inkubator von Li Zexiang; 80+ Hardwarefirmen, darunter DJI."),
 ]),
]

sections = []
for sec, items in DATA:
    rows = []
    for name, cn, hq, slug, desc in items:
        link = f'<a href="../../database/{slug}">Vollprofil (EN)</a>' if slug else '<a href="../companies.html">Porträt</a>'
        rows.append(f'<tr><td><strong>{name}</strong><br><span class="muted">{cn}</span></td><td>{hq}</td><td>{desc}</td><td>{link}</td></tr>')
    sections.append(f"""<h2>{sec}</h2>
<table class="spec-table"><thead><tr><th>Unternehmen</th><th>Sitz</th><th>Kurzprofil</th><th>Weiter</th></tr></thead><tbody>
{''.join(rows)}
</tbody></table>""")

dir_body = f"""
<div class="answer-nugget"><strong>Hinweis:</strong> Die deutschsprachige Datenbank wächst. Hier stehen 25 Schlüsselunternehmen mit Kurzprofil; die vollständigen 290 Firmenprofile sind auf Englisch und Koreanisch verfügbar.</div>
<p>Die Datenbank versammelt Firmenprofile aus der gesamten chinesischen Robotik — Humanoide, Industrieroboter, Service- und Spezialroboter, Komponenten und Ökosystem. Jedes Vollprofil enthält Hauptsitz, Gründung, Finanzierung, Produkte und offizielle Quellen.</p>
{''.join(sections)}
<p>Zur <a href="../companies.html">Unternehmensübersicht mit Bildern</a> oder zu den <a href="../products.html">Produkten</a>.</p>
"""

hub_body = """
<div class="answer-nugget"><strong>Die Datenbank in Zahlen:</strong> 290 Firmenprofile auf Englisch, 287 auf Koreanisch, 25 Kurzporträts auf Deutsch. Dazu 11 Produktprofile und ein nach Segmenten sortiertes Verzeichnis.</div>

<h2>Was drin ist</h2>
<p>Jedes Profil folgt derselben Struktur: ein Absatz zur Einordnung, dann harte Angaben — chinesischer Name, Hauptsitz, Börsennotierung, Kernprodukt, offizielle Website — und eine Liste der wichtigsten Kunden und Einsatzfelder. Wo möglich, ist das englische Originalprofil verlinkt, damit sich Zahlen nachprüfen lassen.</p>

<h2>Wie man sie nutzt</h2>
<p>Wer eine Lieferkette prüfen will, beginnt beim Verzeichnis und arbeitet sich über die Segmente vor. Wer eine Firma für ein Interview sucht, findet im <a href="companies-directory.html">Unternehmensverzeichnis</a> die 25 wichtigsten Adressen mit Sitz und Kurzprofil.</p>

<h2>Deutschsprachiger Ausbau</h2>
<p>Die deutschen Profile entstehen in Batches. Aktuell sind die 25 Porträts der <a href="../companies.html">Unternehmensseite</a> als Kurzfassung verfügbar; die vollständigen Profile bleiben vorerst auf Englisch und Koreanisch. Diese Seite wird laufend ergänzt.</p>
"""

NAV_FILES = ["index.html", "history.html", "people.html", "companies.html", "products.html",
             "articles.html", "news.html", "about.html", "search.html", "privacy.html",
             "terms.html", "contact.html"]

def fix(html):
    for f in NAV_FILES:
        html = html.replace(f'href="{f}"', f'href="../{f}"')
        html = html.replace(f'href="{f}#', f'href="../{f}#')
    html = html.replace('href="database/index.html"', 'href="index.html"')
    html = html.replace('href="database/companies-directory.html"', 'href="companies-directory.html"')
    html = html.replace('action="search.html"', 'action="../search.html"')
    html = html.replace('href="../ko/', 'href="../../ko/')
    html = html.replace('href="../sitemap.xml"', 'href="../../sitemap.xml"')
    for d in ("css", "js", "assets"):
        html = html.replace(f'href="../{d}/', f'href="../../{d}/')
        html = html.replace(f'src="../{d}/', f'src="../../{d}/')
    def pref(m):
        attr, name = m.group(1), m.group(2)
        if "/" in name or name.startswith(".."):
            return m.group(0)
        return f'{attr}="../{name}"' if os.path.exists(os.path.join(S.DE, name)) else m.group(0)
    html = re.sub(r'(href|src)="([^"]+\.(?:html|xml))"', pref, html)
    return html

os.makedirs(os.path.join(S.DE, "database"), exist_ok=True)

p1 = S.render("database/index.html",
              "Datenbank: Firmenprofile der chinesischen Robotik | China Robotics Insider",
              "290 Firmenprofile, 11 Produktprofile und ein Verzeichnis nach Segmenten — die Robotikdatenbank.",
              "Datenbank", "Die Robotikdatenbank",
              "Firmenprofile, Produkte und Lieferketten — nachprüfbar und einheitlich strukturiert.",
              hub_body, published="2026-09-01", modified="2026-12-13", schema="CollectionPage", bc_name="index")
html1 = fix(io.open(p1, encoding="utf-8").read())
io.open(p1, "w", encoding="utf-8", newline="\n").write(html1)

p2 = S.render("database/companies-directory.html",
              "Unternehmensverzeichnis der chinesischen Robotik | China Robotics Insider",
              "25 Schlüsselunternehmen der chinesischen Robotik mit Kurzprofil, Sitz und weiterführendem Profil.",
              "Datenbank", "Unternehmensverzeichnis",
              "25 Unternehmen, fünf Segmente — die Kurzprofile der deutschen Datenbank.",
              dir_body, published="2026-12-13", modified="2026-12-13", schema="CollectionPage", bc_name="companies")
html2 = fix(io.open(p2, encoding="utf-8").read())
io.open(p2, "w", encoding="utf-8", newline="\n").write(html2)
print("db hub + directory written")