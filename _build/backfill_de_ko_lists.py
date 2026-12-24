# -*- coding: utf-8 -*-
"""Backfill the three missing article cards into de/articles.html and ko/articles.html."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(rel):
    with open(os.path.join(ROOT, rel), "rb") as f:
        raw = f.read()
    return raw.decode("utf-8-sig").replace("\r\n", "\n"), b"\r\n" in raw


def write(rel, text, crlf):
    data = text.encode("utf-8")
    if crlf:
        data = data.replace(b"\n", b"\r\n")
    with open(os.path.join(ROOT, rel), "wb") as f:
        f.write(data)


DE_CARDS = """
<article class="card">
  <div class="tag-row"><span class="tag teal">Nachrichtenanalyse</span><span class="tag">17. Dez. 2026</span></div>
  <h3><a href="zju-jepa-claim-world-model.html">Drei S&auml;tze, 12 Millionen Aufrufe: Ein Doktorand aus Zhejiang will JEPA gel&ouml;st haben</a></h3>
  <p>Sun Junhan behauptet, JEPA &bdquo;vollst&auml;ndig gel&ouml;st&ldquo; zu haben. Es gibt kein Paper und keinen Code, aber zwei Fremde haben die Mechanik nachgebaut.</p>
</article>
<article class="card">
  <div class="tag-row"><span class="tag teal">Wochenreport</span><span class="tag">15. Dez. 2026</span></div>
  <h3><a href="china-robotics-week-dec-11-15.html">Automarke, bionisches Gesicht, Sub-Sekunden-Gehirn: Chinas Roboterwoche</a></h3>
  <p>Seres startet AIROB, Songyan liefert einen bionischen Ganzk&ouml;rper, Striding AI open-sourct eine 0,89-s-Regelschleife: f&uuml;nf Tage von der Demo zur Lieferung.</p>
</article>
<article class="card">
  <div class="tag-row"><span class="tag teal">Nachrichtenanalyse</span><span class="tag">15. Dez. 2026</span></div>
  <h3><a href="lingyi-meta-humanoid-odm.html">Metas Roboter-K&ouml;rper entsteht in Dongguan &ndash; der Auftrag ist noch nicht unterschrieben</a></h3>
  <p>Meta-Manager besichtigten am 14. Dezember Lingyi iTechs Roboterlinien in Dongguan. Laut Caijing gibt es eine vorl&auml;ufige ODM-Vereinbarung f&uuml;r Metas Haushumanoiden.</p>
</article>
"""

KO_CARDS = """
<article class="card">
          <h3><a href="zju-jepa-claim-world-model.html">세 문장, 1200만 조회…저장대 박사과정생, &ldquo;JEPA 완전히 풀었다&rdquo;</a></h3>
          <p>쑨쥔한이 얀 르쿤이 대형언어모델 이후의 길로 내세운 JEPA를 &ldquo;완전히 해결했다&rdquo;고 주장했다. 논문도 코드도 아직 없지만, 이틀 만에 낯선 개발자 두 명이 같은 메커니즘을 재현했다.</p>
          <div class="tag-row"><span class="tag blue">뉴스 분석 · 프런티어 모델</span> <span class="tag amber">2026.12.17</span></div>
        </article>
<article class="card">
          <h3><a href="china-robotics-week-dec-11-15.html">자동차 브랜드, 바이오닉 얼굴, 1초 미만의 두뇌: 중국 로봇의 한 주</a></h3>
          <p>세레스가 AIROB를 출범시키고, 송옌둥리가 전신 바이오닉 로봇을 출하했으며, 스트라이딩AI가 0.89초 제어 루프를 오픈소스로 공개하고, Ti5가 10개 관절 라인을 가동했다. 데모에서 납품으로 넘어간 5일.</p>
          <div class="tag-row"><span class="tag blue">주간 브리핑</span> <span class="tag amber">2026.12.15</span></div>
        </article>
<article class="card">
          <h3><a href="lingyi-meta-humanoid-odm.html">메타 로봇의 몸체, 둥관에서 만든다 &mdash; 아직 주문서는 없다</a></h3>
          <p>메타 경영진이 12월 14일 둥관의 링이지테크 로봇 라인을 찾았다. 차이신은 메타 가정용 휴머노이드의 ODM 잠정 합의를 보도했고, 데이터 수집 장비는 이미 납품됐다.</p>
          <div class="tag-row"><span class="tag blue">뉴스 분석 · 공급망</span> <span class="tag amber">2026.12.15</span></div>
        </article>
"""

JOBS = [
    ("de/articles.html", DE_CARDS, "openai-robot-brain-china-startups.html"),
    ("ko/articles.html", KO_CARDS, "openai-robot-brain-china-startups.html"),
]

for rel, cards, anchor_slug in JOBS:
    t, crlf = read(rel)
    for slug in ("zju-jepa-claim-world-model.html", "lingyi-meta-humanoid-odm.html", "china-robotics-week-dec-11-15.html"):
        assert f'href="{slug}"' not in t, f"{rel} already links {slug}"
    i = t.index(anchor_slug)
    j = t.index("</article>", i) + len("</article>")
    t = t[:j] + cards.rstrip("\n") + t[j:]
    write(rel, t, crlf)
    print(rel, "inserted 3 cards", "crlf" if crlf else "lf")