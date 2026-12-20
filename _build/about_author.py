# -*- coding: utf-8 -*-
"""在 About 页三语版本插入「谁在写」小节，位置在编辑原则之前。"""

ROOT = r'D:\ObsidianVault\机器人精英圈\china-robotic-pause'

BLOCKS = {
    'about.html': ('<h2 id="privacy">Editorial standards</h2>', '''<h2>Who writes this</h2>
      <p>China Robotics Insider is written and edited in China by one person whose day job is executive search in the robotics industry — hiring for humanoid, industrial and component companies. That is where the material comes from: bill-of-materials breakdowns, quoted prices, shipment numbers and hiring signals that rarely make it into a press release.</p>
      <p>Every figure on this site is tied to a source we can name — a prospectus, a filing, a published price list, a company statement, or a dated supplier quote. When a number cannot be verified, we say so or leave it out. Corrections go through the contact page and are noted at the foot of the article.</p>
      '''),
    r'de\about.html': ('<h2>Redaktionelle Grundsätze</h2>', '''<h2>Wer hier schreibt</h2>
      <p>China Robotics Insider wird in China von einer Person geschrieben und redigiert, die hauptberuflich in der Robotikbranche Personal sucht — für Humanoide, Industrieroboter und Komponentenhersteller. Daher stammt das Material: Stücklisten, genannte Preise, Stückzahlen und Einstellungssignale, die selten in Pressemitteilungen auftauchen.</p>
      <p>Jede Zahl auf dieser Seite ist an eine benennbare Quelle gebunden — Prospekt, Pflichtmitteilung, veröffentlichte Preisliste, Unternehmensangabe oder ein datiertes Lieferantenzitat. Lässt sich eine Zahl nicht prüfen, sagen wir das oder lassen sie weg. Korrekturen laufen über die Kontaktseite und werden am Ende des Artikels vermerkt.</p>
      '''),
    r'ko\about.html': ('<h2>편집 원칙</h2>', '''<h2>누가 씁니까</h2>
      <p>China Robotics Insider는 중국에서 로봇 산업 헤드헌팅을 본업으로 하는 한 사람이 쓰고 편집합니다. 휴머노이드, 산업용 로봇, 부품 기업의 인재를 찾는 일에서 얻은 BOM 구성, 실제 견적가, 출하량, 채용 신호가 이 사이트의 재료입니다.</p>
      <p>이 사이트의 모든 숫자는 출처를 밝힐 수 있는 자료에 연결됩니다. 검증할 수 없는 숫자는 그렇다고 쓰거나 뺍니다. 정정은 연락 페이지로 받고 글 말미에 남깁니다.</p>
      '''),
}

for rel, (anchor, block) in BLOCKS.items():
    p = ROOT + '\\' + rel
    html = open(p, encoding='utf-8').read()
    if 'Who writes this' in html or 'Wer hier schreibt' in html or '누가 씁니까' in html:
        print(rel, 'already')
        continue
    if anchor not in html:
        print(rel, 'ANCHOR MISS')
        continue
    html = html.replace(anchor, block + anchor, 1)
    open(p, 'w', encoding='utf-8', newline='').write(html)
    print(rel, 'inserted')
