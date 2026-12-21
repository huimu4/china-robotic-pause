# -*- coding: utf-8 -*-
"""Last eight German descriptions still over 175, plus one long German title."""
import html
import re
from pathlib import Path

ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")

NEW = {
    "china-robots-youtube-influencers.html":
        "IShowSpeed lief am 10. Dezember in Shenzhen gegen einen Humanoiden. Der Clip zeigt einen Vertriebskanal, den Chinas Roboterbauer seit zwei Jahren bauen: fremde Kameras.",
    "news.html":
        "Die wichtigsten Nachrichten zur chinesischen Robotik: XPENG IRON-Serienproduktion, 25.000 Humanoide im H1 2026 (IDC), UBTECH-Massenlieferung, Galbot bei CATL.",
    "trade/dexterous-hands.html":
        "Verzeichnis chinesischer Hersteller von Dexterous Hands. Nach Freiheitsgraden, Taktilität und Liefermodell filtern, drei Hersteller vergleichen, Angebot anfragen.",
    "trade/force-torque-sensors.html":
        "Verzeichnis chinesischer Hersteller von Kraft- und Tastsensoren. Nach Sensortyp, Baugröße und Herkunft filtern, drei Hersteller vergleichen, Angebot anfragen.",
    "trade/harmonic-reducers.html":
        "Verzeichnis chinesischer Hersteller harmonischer Reduzierer. Nach Übersetzung, Verdrehspiel und Modul filtern, drei Hersteller vergleichen, Angebot anfragen.",
    "trade/integrated-joint-modules.html":
        "Verzeichnis chinesischer Hersteller integrierter Gelenkmodule. Nach Umfang, Antriebsintegration und Herkunft filtern, drei vergleichen, Angebot anfragen.",
    "trade/planetary-roller-screws.html":
        "Verzeichnis chinesischer Hersteller von Planetenrollengewindetrieben. Nach Fertigungsstadium, Lieferumfang und Herkunft filtern, drei vergleichen, Angebot anfragen.",
    "tuopu-actuator-bet.html":
        "Ein Ningboer Autozulieferer hat aus Dämpfung und Fahrwerk eine Wette auf Humanoid-Aktoren gemacht. Sein Vorteil: Automotive-Kosten bei Serienqualität.",
}

TITLE = {
    "china-robots-youtube-influencers.html":
        "Gemietete Aufmerksamkeit: Chinesische Roboter vor fremden Kameras",
}

for name, new in NEW.items():
    p = ROOT / "de" / name
    s = p.read_bytes().decode("utf-8")
    e = html.escape(new, quote=True)
    for attr, key in (("name", "description"), ("property", "og:description"), ("name", "twitter:description")):
        s = re.sub(r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(key)),
                   lambda mm: mm.group(1) + e + mm.group(2), s, count=1)
    s = re.sub(r'("description":\s*")[^"\\]*(")',
               lambda mm: mm.group(1) + e + mm.group(2), s, count=1)
    p.write_bytes(s.encode("utf-8"))
    print("%-46s %3d" % (name, len(new)))

for name, new in TITLE.items():
    p = ROOT / "de" / name
    s = p.read_bytes().decode("utf-8")
    e = html.escape(new, quote=True)
    s = re.sub(r"<title>[^<]*</title>", lambda mm: "<title>" + e + "</title>", s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*(")',
               lambda mm: mm.group(1) + e + mm.group(2), s, count=1)
    p.write_bytes(s.encode("utf-8"))
    print("%-46s TITLE %3d" % (name, len(new)))
