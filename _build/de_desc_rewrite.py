# -*- coding: utf-8 -*-
"""Rewrite the 41 German descriptions that ran past the SERP window.

These are hand-written one at a time because the German version lists companies
with commas ("Tuopu, Sanhua, Leaderdrive und ..."), so any mechanical cut ends
up producing "Tuopu, Sanhua." Nothing here is cut: each sentence is rewritten to
carry the core fact plus the hook inside ~175 characters.

Usage: python _build/de_desc_rewrite.py --dry | --write
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")
WRITE = "--write" in sys.argv
LIMIT = 175

NEW = {
    "agibot-volume-bet.html":
        "Nach drei Jahren hat AgiBot eine Produktionslinie und einen Weg an den Kapitalmarkt. Offen ist, ob Volumen Daten erzeugt, die den Preis wert sind.",
    "china-automakers-humanoid-robots.html":
        "Vierzehn chinesische Autobauer haben Humanoiden-Programme: Chery 3.000 Auslieferungen, GAC 63.000 km Patrouillendaten, XPeng eine Pilotlinie und 6,3 Mrd. $ Robotiksparte.",
    "china-eda.html":
        "Empyrean, Primarius und X-Epic liefern glaubwürdige Punktwerkzeuge. Die Lücke ist der durchgängige Flow von RTL bis GDS — und die Gewohnheiten drumherum.",
    "china-frameless-torque-motor-suppliers.html":
        "Frameless-Drehmomentmotoren treiben jedes Humanoid-Gelenk. Inovance hält 50 %+ des chinesischen Markts, Kinco FMK erreicht 18,3 Nm/kg, Leadshine 80 % der OEMs.",
    "china-humanoid-actuator-suppliers.html":
        "Aktoren sind 40–56 % der Humanoid-Stückliste. Tuopu, Sanhua und Zhongda Leader liefern die Module für Tesla Optimus, AgiBot und Xiaomi.",
    "china-humanoid-stocks-rebound-musk-policy.html":
        "Nach 23,6 % Verlust in sieben Sitzungen erholten sich Chinas Humanoiden-Aktien am 23. November 2026. Drei Kräfte trafen aufeinander — was den Kurs bewegte.",
    "china-humanoid-supply-chain.html":
        "Chinas Humanoid-Lieferkette ist die vollständigste der Welt: Unitree lieferte 20.000+ Einheiten, jeder Gelenk-Stack hat einen heimischen Führer.",
    "china-intimate-companion-robots.html":
        "Chinas Puppenhersteller rüsten ihre TPE- und Silikonbasis mit Servoköpfen, KI-Sprachmodellen und Taktilsensoren auf. Wer liefert, was die KI leistet, wo die Preise stehen.",
    "china-legged-robot-export-controls.html":
        "Ankündigung Nr. 63 ab 29. Dezember 2026: Lizenzpflicht für schwere Laufroboter, hochdrehmomentige Gelenke und — entscheidend — die Software dahinter.",
    "china-planetary-reducer-suppliers.html":
        "Planetengetriebe tragen das Drehmoment in Hüfte, Knie und Taille. Zhongda Leader und Shuanghuan gegen Neugart und Nabtesco — Spiel, Preis, Zahlen 2026.",
    "china-planetary-roller-screw-suppliers.html":
        "Planetenrollenmuttern treiben jedes lineare Gelenk. Nanjing Gongyi führt den Markt, Wuzhou Xinchun senkte die Preise um 39 % — wer das Monopol bricht.",
    "china-robotics-market.html":
        "Chinas Robotik-Branche setzte 2025 über 300 Mrd. Yuan um (~44 Mrd. $), im ersten Halbjahr 2026 waren es 165,5 Mrd. Yuan (+24,5 %). Marktgröße mit Quellen.",
    "china-robotics-week-dec-11-15.html":
        "Seres startet AIROB, Songyan liefert einen bionischen Ganzkörper, Striding AI open-sourct eine 0,89-s-Regelschleife: fünf Tage von der Demo zur Lieferung.",
    "china-semiconductor-embodied-ai-leap.html":
        "Embodied AI hebt die EUV-Grenze nicht auf, kann aber den Output pro Anlage um 11 % erhöhen und Stillstand von 200.000 $ pro Stunde senken.",
    "china-semiconductor-robots.html":
        "Der chinesische AMHS-Markt ist 1,48 Mrd. $ schwer, zwei japanische Firmen halten rund 90 %. Vakuumhände, Deckenschienen, Gangroboter, Pilotlinie.",
    "cxmt-hbm.html":
        "ChangXin hat bei Standardspeicher aufgeholt. HBM ist ein anderes Problem: TSVs, Dünn-Die-Handling und Packaging begrenzen den Yield, nicht das Design.",
    "dexterous-hand-bom.html":
        "Eine geschickte Hand kostete mehr als ein Auto. Chinesische Anbieter drücken den Preis, indem sie die Stückliste um Glockenankermotoren neu bauen.",
    "dji-supply-chain.html":
        "DJI hat rund um Shenzhen ein Netz aus Motor-, Gimbal-, Optik-, Akku- und LiDAR-Zulieferern gebaut, das heute Robotikfirmen bedient.",
    "embodied-data-factory.html":
        "Teleoperationsräume in Peking, Shanghai und Shenzhen zahlen Arbeitskräften dafür, Roboterarme den ganzen Tag zu führen. Ob der Datensatz stimmt, ist offen.",
    "evtol-certification.html":
        "EHang und Vertaxi haben Typ-, Produktions- und Streckengenehmigungen. Der Engpass liegt jetzt im Betrieb: Flugfrequenz und wer den Vertiport bezahlt.",
    "galbot-synthetic-data.html":
        "Während andere Humanoid-Firmen Fabrikpiloten jagen, setzt Galbot auf synthetische Daten und eine rollende Zweiarmplattform für Handel und Apotheke.",
    "harmonic-reducer-gap.html":
        "Harmonic-Reducer sind das teuerste mechanische Bauteil im Humanoidegelenk. Green Harmonic hat den Konstruktionsrückstand zu Japan geschlossen; Lebensdauer bleibt.",
    "hefei-china-robot-factory.html":
        "Hefei hat fast 200 Roboter- und Embodied-AI-Firmen versammelt — Geek+, YouiBot, LimX, X Square, KUKA China. Welche Kette und Fonds wirklich da sind.",
    "humanoids-in-factories.html":
        "Seit zwei Jahren laufen Humanoide in Karosseriebau und Montagehallen. Die Ergebnisse drehen sich um Taktzeit und Verfügbarkeit, nicht ums Gehen.",
    "integrated-joint-module.html":
        "Motor, Getriebe, Encoder, Bremse und Treiber in einem Zylinder. Integrierte Gelenkmodule verschieben den Burggraben zu Ausrichtung und Thermik.",
    "lingyi-meta-humanoid-odm.html":
        "Meta-Manager besichtigten am 14. Dezember Lingyi iTechs Roboterlinien in Dongguan. Laut Caijing gibt es eine vorläufige ODM-Vereinbarung für Metas Haushumanoiden.",
    "low-altitude-infrastructure.html":
        "China hat die Tiefflug-Wirtschaft in nationale Pläne geschrieben. Der Engpass sind nicht die Flugzeuge, sondern Luftraum, Funk und tausende Flüge gleichzeitig.",
    "luxshare-openai-ai-hardware.html":
        "Lieferkettenberichte sehen Luxshare als Montagepartner von OpenAIs bildschirmlosem KI-Begleiter. Vorstellung auf 2027 verschoben, Humanoid-Auftrag: keiner.",
    "luxshare-robot-odm.html":
        "Der AirPods-Fertiger will Auftragshersteller der Humanoid-Ära werden. Präzisionsmontage ist ein echter Burggraben — aber ein margenschwacher.",
    "microduck-shenzhen-supply-chain.html":
        "Hugging Faces Microduck setzte in 24 Stunden 2,6 Mio. $ um: ein 399-$-Biped aus Shenzhen, gebaut von Seeed, mit Rockchip RK3566 als Gehirn.",
    "nvidia-ceo-exit-china-robot-makers.html":
        "Jetson Thor und Isaac GR00T machten Nvidia zum Standardgehirn chinesischer Humanoide. Mit dem Wechsel an der Spitze läuft die Hardware weiter, die Lobbyarbeit nicht.",
    "planetary-roller-screw.html":
        "Lineargelenke brauchen eine Spindel, die Millionen Zyklen übersteht. Planetenrollengewindetriebe leisten das — das Gewindeschleifen dahinter ist der Engpass.",
    "sanhua-valve-to-actuator.html":
        "Ein Thermomanagement-Zulieferer mit vierzig Jahren Erfahrung in billigen Präzisionsteilen liefert jetzt elektromechanische Aktoren für Humanoide.",
    "semi-equipment-parts.html":
        "Heimische Anlagenbauer sind aufgestiegen, doch elektrostatische Chucks, RF-Generatoren und Quarzteile bleiben importabhängig. Das Modul ist nicht die Kette.",
    "six-axis-force-sensor.html":
        "Ein Roboter ohne Kraftgefühl kann nicht montieren oder sicher übergeben. Sechs-Achsen-Kraftsensoren sind billig in der Theorie, hartnäckig in der Praxis.",
    "tesla-optimus-china-supplier-audit.html":
        "Ein Tesla-Optimus-Team landete am 16. September in Ningbo und startete neue Zuliefereraudits. Tuopu, Sanhua und Joyson stehen auf der Liste.",
    "ubtech-commercialization-exam.html":
        "Chinas erstes börsennotiertes Humanoid-Unternehmen hat zwei Jahre Piloten in Bestellungen verwandelt. Die nächsten Zahlen zeigen, ob die Marge mitkommt.",
    "unitree-apec-2026-shenzhen.html":
        "Unitrees APEC-Woche hatte zwei Bühnen: Wang Xingxing beim CEO Summit, G1-Humanoide, die in Longgang Kung-Fu zeigten. Die Kaffee kochenden Roboter kamen von anderen.",
    "unitree-cash-machine.html":
        "Unitree verkauft Vierbeiner an Inspektion, Hochschulen und Versorger und finanziert daraus Humanoiden, die billiger sind als alle anderen.",
    "xpeng-iron-production-line.html":
        "Acht IRON-Roboter bedienten am 27. November den XPENG-Stand. Serienproduktion ab Januar 2027, Store-Pilot im Q1, Geschäftskunden im Q2.",
    "zju-jepa-claim-world-model.html":
        "Sun Junhan behauptet, JEPA „vollständig gelöst“ zu haben. Es gibt kein Paper und keinen Code, aber zwei Fremde haben die Mechanik nachgebaut.",
}

rows = []
for name, new in NEW.items():
    p = ROOT / "de" / name
    if not p.exists():
        print("MISSING", name)
        continue
    s = p.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r'<meta name="description" content="([^"]*)"', s)
    old = html.unescape(m.group(1)).strip() if m else ""
    if len(new) > LIMIT:
        print("TOO LONG %d  %s" % (len(new), name))
    if new != old:
        rows.append((name, len(old), new))

print("pages:", len(rows))
for n, L, new in rows:
    print("  %-46s %3d -> %3d" % (n, L, len(new)))

if WRITE:
    k = 0
    for name, _, new in rows:
        p = ROOT / "de" / name
        s = p.read_bytes().decode("utf-8")
        e = html.escape(new, quote=True)
        before = s
        for attr, key in (("name", "description"), ("property", "og:description"), ("name", "twitter:description")):
            s = re.sub(r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(key)),
                       lambda mm: mm.group(1) + e + mm.group(2), s, count=1)
        s = re.sub(r'("description":\s*")[^"\\]*(")',
                   lambda mm: mm.group(1) + e + mm.group(2), s, count=1)
        if s != before:
            p.write_bytes(s.encode("utf-8"))
            k += 1
    print("written:", k)
