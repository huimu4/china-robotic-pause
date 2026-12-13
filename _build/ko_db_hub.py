# -*- coding: utf-8 -*-
"""Korean database hub + company directory."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ko_db as K

SECTORS = [
    ("humanoid", "휴머노이드·구현체 AI", "전신 휴머노이드와 바퀴형·특수 플랫폼, 그리고 그 뒤의 구현체 AI 모델.", [
        ("company-unitree", "유니트리", "사족보행 세계 1위에서 휴머노이드 세계 1위로", "assets/products/unitree-g1.webp", ["휴머노이드", "항저우"]),
        ("company-agibot", "아지봇", "2026년 상반기 8,400대, 세계 출하 1위", "assets/products/agibot-a2.webp", ["휴머노이드", "상하이"]),
        ("company-ubtech", "유비테크", "세계 첫 상장 휴머노이드 기업", "assets/products/ubtech-walker.webp", ["휴머노이드", "선전"]),
        ("company-engineai", "엔진AI", "달리고 넘어지는 T800의 선전 스타트업", "assets/products/engineai-t800.webp", ["휴머노이드", "선전"]),
        ("company-limx", "림엑스 다이나믹스", "바퀴다리에서 전신 이족으로", "assets/products/limx-cl1.webp", ["휴머노이드", "선전"]),
        ("company-galbot", "갤봇", "휠형 휴머노이드 + VLA 파운데이션 모델", "assets/products/galbot.webp", ["휴머노이드", "베이징"]),
        ("company-kepler", "케플러 로보틱스", "3만 달러 미만을 노리는 K2", "assets/products/kepler-k2.webp", ["휴머노이드", "상하이"]),
        ("company-fourier", "푸리에 인텔리전스", "재활 외골격에서 GR-3로", "assets/products/fourier-gr1.webp", ["휴머노이드", "상하이"]),
        ("company-noetix", "노이텍스", "9,998위안 소비자 휴머노이드", "assets/products/songyan.webp", ["휴머노이드", "베이징"]),
        ("company-cloudminds", "클라우드마인즈", "클라우드 두뇌 휴머노이드 진저", "assets/products/cloudminds.webp", ["휴머노이드", "베이징"]),
        ("company-deep-robotics", "딥로보틱스", "산업용 사족보행의 중국 대표 수출 기업", "assets/products/deep-robotics.webp", ["사족보행", "항저우"]),
    ]),
    ("industrial", "산업용·협동로봇", "자동차와 3C 공장에서 외국 브랜드와 정면으로 맞서는 토종 로봇.", [
        ("company-estun", "에스턴", "중국 로봇 출하 1위, 서보 수직 계열화", "assets/products/estun.webp", ["산업용", "난징"]),
        ("company-kuka", "쿠카", "미디어그룹 100% 자회사가 된 독일 명가", "assets/og-default.jpg", ["산업용", "아우크스부르크"]),
        ("company-siasun", "신쑹로봇", "중국 로봇 산업의 원조", "", ["산업용", "선양"]),
        ("company-dobot", "도봇", "데스크톱 팔에서 홍콩 상장까지", "assets/products/dobot.webp", ["협동로봇", "선전"]),
        ("company-aubo", "아우보", "중국 협동로봇 4년 연속 출하 1위", "", ["협동로봇", "베이징"]),
        ("company-topstar", "톱스타", "사출기까지 파는 로봇 기업", "", ["산업용", "둥관"]),
    ]),
    ("home", "가정용·서비스", "로봇청소기로 시작해 세계 시장을 장악한 중국 소비자 로봇.", [
        ("company-ecovacs", "에코백스", "중국 첫 글로벌 소비자 로봇 브랜드", "assets/products/ecovacs-deebot.webp", ["가정용", "쑤저우"]),
        ("company-roborock", "로보락", "2025년 매출 187억 위안, 해외 56%", "assets/products/roborock-s8.webp", ["가정용", "베이징"]),
        ("company-dreame", "드리미", "고속 모터로 프리미엄 가전을 만드는 회사", "assets/products/dreame.webp", ["가정용", "쑤저우"]),
    ]),
    ("components", "부품·공급망", "감속기, 모터, 스크류, 베어링, 정교한 손과 비전. 휴머노이드 원가의 대부분이 여기서 결정된다.", [
        ("company-green-harmonic", "리더드라이브", "중국 하모닉 감속기 1위", "assets/products/green-harmonic-lcs.webp", ["감속기", "쑤저우"]),
        ("company-double-ring", "솽환전동", "RV 감속기·행성 롤러 스크류", "assets/products/double-ring.webp", ["감속기", "타이저우"]),
        ("company-hengli", "헝리유압", "정밀 가공에서 롤러 스크류로", "assets/products/hengli.webp", ["스크류", "우시"]),
        ("company-sanhua", "싼화지컨", "열관리 강자의 로봇 액추에이터", "assets/products/sanhua.webp", ["액추에이터", "사오싱"]),
        ("company-tuopu", "퉈푸그룹", "옵티머스 다리·허리 모듈 공급", "assets/products/tuopu.webp", ["액추에이터", "닝보"]),
        ("company-kinco", "킨코", "프레임리스 토크 모터 물량 1위", "", ["모터", "상하이"]),
        ("company-moons", "문스", "코어리스·프레임리스 모터", "assets/products/moons.webp", ["모터", "상하이"]),
        ("company-dings", "딩즈테크", "6mm 코어리스 모터에서 관절 모듈까지", "", ["모터", "창저우"]),
        ("company-hechuan", "허촨과기", "산업용 로봇용 서보 시스템", "assets/products/hechuan.webp", ["서보", "취저우"]),
        ("company-wuzhou", "우저우신춘", "휴머노이드 1대당 베어링 153개", "", ["베어링", "신창"]),
        ("company-inspire-robots", "인스파이어 로봇", "중국 휴머노이드의 손을 만드는 회사", "assets/products/inspire-robots.webp", ["정교한 손", "베이징"]),
        ("company-mech-mind", "메카마인드", "공장 로봇에 눈과 손을 주는 3D 비전", "assets/products/mech-mind.webp", ["비전", "베이징"]),
    ]),
]

PRODUCTS = [
    ("product-unitree-g1", "유니트리 G1", "127cm·35kg, 1만6천 달러대, 세계 최다 판매"),
    ("product-unitree-h1", "유니트리 H1", "34자유도, 10m/s 질주 기록"),
    ("product-unitree-go2", "유니트리 Go2", "1,600달러대 사족보행, 세계 최다 판매"),
    ("product-agibot-a2", "아지봇 A2", "44자유도, 자체 개발 정교한 손"),
    ("product-ubtech-walker-s", "유비테크 워커 S1", "42자유도, 자동차 조립 라인 실배치"),
    ("product-engineai-t800", "엔진AI T800", "173cm, 민첩 동작 중심 전신 기체"),
    ("product-kepler-k2", "케플러 K2", "175cm·80kg, 3만 달러 미만 목표"),
    ("product-limx-cl1", "림엑스 CL-1", "동적 보행과 계단 오르기"),
    ("product-astribot-s1", "아스트리봇 S1", "말단 10m/s 양팔 조작 로봇"),
    ("product-roborock-s8", "로보락 S8", "8,000Pa급, 자동 비움 도크"),
    ("product-ecovacs-deebot", "에코백스 디봇", "2006년 중국 첫 대중형 로봇청소기"),
]

CARDS = {}


def card(slug, name, desc, img, tags):
    im = ('  <img class="product-photo" src="../../%s" alt="%s" loading="lazy">\n' % (img, name)) if img else ""
    tg = "".join('<span class="tag %s">%s</span>' % ("teal" if i == 0 else "", t) for i, t in enumerate(tags))
    return ('<article class="card">\n%s  <h3>%s</h3>\n  <p>%s</p>\n'
            '  <div class="tag-row">%s</div>\n'
            '  <div class="card-actions"><a class="site-link" href="%s.html">프로필 보기 →</a></div>\n</article>'
            % (im, name, desc, tg, slug))


# ---------------- directory ----------------
sec_html = []
for i, (anchor, title, intro, items) in enumerate(SECTORS, 1):
    cards = "\n".join(card(*x) for x in items)
    sec_html.append("""      <div class="section-head" id="%s">
        <span class="eyebrow">카테고리 %02d</span>
        <h2>%s</h2>
        <p>%s</p>
      </div>
      <div class="card-grid">
%s
      </div>
""" % (anchor, i, title, intro, cards))

dir_body = """        <p>한국어로 정리한 기업 프로필 32곳입니다. 휴머노이드와 사족보행, 산업용·협동로봇, 가정용 로봇, 그리고 부품·공급망까지 중국 로봇 산업의 주요 축을 다룹니다. 각 프로필에는 설립 배경, 핵심 정보, 확인된 실적 수치, 공급망에서의 위치가 들어 있습니다.</p>
        <p>수치의 기준 시점은 2026년 3분기까지 공개된 자료입니다. 시장 점유율은 IDC, 프로스트앤설리번, MIR 등 조사기관과 상장사 공시를 따랐고, 보도만 있는 내용은 본문에서 그렇게 표시했습니다.</p>
""" + "\n".join(sec_html) + """        <div class="callout" style="margin-top:2rem;">
          <p>영문 데이터베이스에는 290개 기업 카드가 있습니다. 한국어 프로필은 그중 지수에 포함된 32개 기업을 우선 옮긴 것입니다. <a href="../../database/companies-directory.html">영문 전체 목록 보기 →</a></p>
        </div>"""

html = K.head("companies-directory", "중국 로봇 기업 프로필 32곳 | China Robotics Insider",
              "휴머노이드·사족보행, 산업용·협동로봇, 가정용 로봇, 부품·공급망까지 중국 로봇 기업 32곳의 설립 배경과 실적, 공급망 위치를 정리했습니다.",
              noindex=False,
              schema='  <script type="application/ld+json">\n  {"@context":"https://schema.org","@type":"CollectionPage","name":"중국 로봇 기업 프로필","url":"https://www.robotichina.com/ko/database/companies-directory.html"}\n  </script>\n')
html += K.body("companies-directory", "데이터베이스 · 기업 프로필", "중국 로봇 기업 프로필",
               "중국 로봇 산업을 움직이는 32개 기업. 창업자와 자본, 제품, 그리고 공급망에서의 실제 위치를 한 페이지에 정리했습니다.",
               "32개 기업", "휴머노이드부터 감속기까지",
               [("전체", "on"), ("2026", "")], "", "", "", "", dir_body)
K.write("companies-directory", html)

# ---------------- hub ----------------
prod_cards = "".join(
    '<article class="card">\n  <h3>%s</h3>\n  <p>%s</p>\n  <div class="card-actions"><a class="site-link" href="%s.html">제원 보기 →</a></div>\n</article>\n'
    % (n, d, s) for s, n, d in PRODUCTS)

hub_body = """        <p>중국 로봇 산업을 기업, 제품, 부품의 세 층으로 정리한 참조 자료입니다. 엔지니어가 사양을 비교하고, 투자자가 실적과 밸류에이션을 확인하고, 구매 담당자가 공급사를 찾을 때 쓰도록 만들었습니다.</p>
        <h2>무엇이 들어 있나</h2>
        <ul>
          <li><strong>기업 프로필 32곳</strong> — 설립 배경, 창업자, 핵심 정보, 확인된 실적 수치, 공급망에서의 위치.</li>
          <li><strong>제품 제원 11종</strong> — 휴머노이드와 사족보행, 로봇청소기의 자유도·무게·속도·가격.</li>
          <li><strong>부품 공급망</strong> — 하모닉·RV 감속기, 코어리스·프레임리스 모터, 롤러 스크류, 베어링, 정교한 손, 3D 비전.</li>
        </ul>
        <h2>기업 프로필</h2>
        <p>휴머노이드·구현체 AI 11곳, 산업용·협동로봇 6곳, 가정용·서비스 3곳, 부품·공급망 12곳입니다. 카테고리별로 묶어 한 페이지에 정리했습니다.</p>
        <p><a class="btn-primary" href="companies-directory.html">기업 프로필 32곳 보기 →</a></p>
        <h2>제품 제원</h2>
        <p>출하량 기준으로 시장을 이끄는 기체들입니다. 가격은 공개된 최저 구성 기준이며, 기업용 견적은 별도로 표시했습니다.</p>
        <div class="card-grid">
%s        </div>
        <h2>읽는 방법</h2>
        <ul>
          <li>실적 수치는 상장사 공시와 실적 발표를 우선했습니다. 비상장사는 공개된 조달·출하·수주 자료를 씁니다.</li>
          <li>시장 점유율은 IDC, 프로스트앤설리번, MIR 등 조사기관 기준이며, 기관마다 모집단이 다릅니다.</li>
          <li>보도만 있고 회사가 확인하지 않은 내용은 본문에서 “보도”, “추정”으로 표시했습니다.</li>
          <li>영문 데이터베이스에는 290개 기업 카드가 있으며, 한국어 프로필은 지수에 포함된 32개를 우선 옮겼습니다.</li>
        </ul>
        <div class="callout">
          <p>이 데이터베이스는 독립 편집 자료입니다. 등재된 기업과 광고·후원 관계가 없으며, 투자 판단의 근거로 제공하지 않습니다.</p>
        </div>""" % prod_cards

html = K.head("index", "중국 로봇 데이터베이스: 기업 32곳·제품 11종 | China Robotics Insider",
              "중국 휴머노이드·사족보행, 산업용·협동로봇, 가정용 로봇, 부품 공급망을 기업 프로필과 제품 제원으로 정리한 한국어 데이터베이스.",
              noindex=False,
              schema='  <script type="application/ld+json">\n  {"@context":"https://schema.org","@type":"CollectionPage","name":"중국 로봇 데이터베이스","url":"https://www.robotichina.com/ko/database/","description":"중국 로봇 기업과 제품을 정리한 참조 자료"}\n  </script>\n')
html += K.body("index", "데이터베이스", "중국 로봇 데이터베이스",
               "기업 32곳, 제품 11종, 부품 공급망까지. 중국 로봇 산업을 숫자로 확인하는 참조 자료입니다.",
               "China Robotics Insider", "기업·제품·부품의 세 층",
               [("기업 32", "on"), ("제품 11", "")], "", "", "", "", hub_body, active="index.html")
K.write("index", html)
print("hub + directory done")