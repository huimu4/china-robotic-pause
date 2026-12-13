# -*- coding: utf-8 -*-
"""Batch 2: Korean editions of the three directory pages (products / companies / people)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ko_site import head, FOOT, LOGO, NAV, SITE, KO

PUB = "2026-12-13"

HEADER = """<body>
<header class="site-header">
  <div class="container nav-wrap">
    <a class="brand" href="index.html" aria-label="China Robotics Insider 홈">{logo}<span>China Robotics <b>Insider</b></span></a>
    <button class="nav-toggle" aria-label="네비게이션 전환" aria-expanded="false"><span></span><span></span><span></span></button>
    {nav}
  </div>
</header>
<main>""".format(logo=LOGO, nav=NAV)


def hero(kicker, h1, lede):
    return """
  <section class="page-hero">
    <div class="container ph-inner">
      <span class="kicker">{k}</span>
      <h1>{h}</h1>
      <p>{p}</p>
    </div>
  </section>""".format(k=kicker, h=h1, p=lede)


def section(eyebrow, h2, intro, cards, alt=False, sid=None):
    cls = "section section-alt" if alt else "section"
    idattr = ' id="{}"'.format(sid) if sid else ""
    return """
  <section class="{cls}"{idattr}>
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">{eyebrow}</span>
        <h2>{h2}</h2>
        <p>{intro}</p>
      </div>
      <div class="card-grid">
{cards}
      </div>
    </div>
  </section>""".format(cls=cls, idattr=idattr, eyebrow=eyebrow, h2=h2, intro=intro,
                        cards="\n".join(cards))


def pcard(img, alt, caption, name, desc, tags, links):
    """Product card: optional image, caption, tags, action links."""
    parts = ['<article class="card">']
    if img:
        parts.append('  <img class="product-photo" src="../assets/products/{f}" alt="{a}" loading="lazy">'.format(f=img, a=alt))
        parts.append('  <p class="product-caption">{c}</p>'.format(c=caption))
    parts.append("  <h3>{}</h3>".format(name))
    parts.append("  <p>{}</p>".format(desc))
    parts.append('  <div class="tag-row">{}</div>'.format(
        "".join('<span class="tag {c}">{t}</span>'.format(c=c, t=t) for c, t in tags)))
    if links:
        parts.append('  <div class="card-actions">{}</div>'.format("".join(
            '<a class="site-link" href="{h}"{x}>{l}</a>'.format(
                h=h, l=l, x=' target="_blank" rel="noopener"' if h.startswith("http") else "")
            for l, h in links)))
    parts.append("</article>")
    return "\n".join(parts)


def profcard(avatar, cls, name, cn, role, bio, fact, site=None, href=None, link_label="전체 프로필",
             photo=None):
    """Company / person profile card."""
    if photo:
        top = ('    <div class="profile-top">\n'
               '      <img class="p-photo" src="{src}" alt="{a}">\n'
               '      <div>\n        <div class="pname">{n}</div>\n'
               '        <div class="prole">{r}</div>\n      </div>\n    </div>').format(
                   src=("../assets/og-default.jpg" if photo == "og-default.jpg" else "../assets/people/" + photo),
                   a=name, n=name, r=role)
    else:
        top = ('    <div class="profile-top">\n'
               '      <div class="avatar {c}">{av}</div>\n'
               '      <div><div class="pname">{n} <span class="cn">{cn}</span></div>'
               '<div class="prole">{r}</div></div>\n    </div>').format(
                   c=cls, av=avatar, n=name, cn=cn, r=role)
    body = ['<article class="profile-card">', top, "  <p class=\"bio\">{}</p>".format(bio)]
    if href:
        body.append('  <a class="p-link" href="{}">{}</a>'.format(href, link_label))
    body.append('  <div class="fact"><strong>사실:</strong> {}</div>'.format(fact))
    if site:
        body.append('  <a class="site-link" href="{}" target="_blank" rel="noopener">공식 사이트</a>'.format(site))
    body.append("</article>")
    return "\n".join(body)


def wrap(slug, title, desc, kicker, h1, lede, body, schema="WebPage"):
    html = head(slug, title, desc, PUB, schema=schema, og_type="website",
                bc_name=kicker, bc_href="{}/{}/{}".format(SITE, "ko", slug))
    html += HEADER + hero(kicker, h1, lede) + body + FOOT
    path = os.path.join(KO, slug)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", path, len(html.encode("utf-8")), "bytes")


# ----------------------------------------------------------------------------- products
P_HUMANOID = [
    pcard("unitree-g1.webp", "Unitree G1", "Unitree G1 — 1만 대를 넘긴 최초의 양산형 2족 휴머노이드",
          "Unitree G1",
          "1만 대를 넘긴 최초의 양산형 2족 휴머노이드. 가격을 과감히 낮춘 표준화 플랫폼으로, 연구자와 개발자, 최근에는 상용 고객까지 전 세계에 공급된다.",
          [("teal", "유니트리"), ("", "2족")],
          [("공식 사이트 ↗", "https://www.unitree.com/"), ("상세 프로필 →", "../database/product-unitree-g1.html")]),
    pcard("unitree-h1.webp", "Unitree H1 / H2", "Unitree H1 — 휴머노이드 단거리 챔피언",
          "Unitree H1 / H2",
          "유니트리의 속도형 모델. 2026년 H1은 초속 10m로 달려 인간 최고 기록에 근접했고, H2는 실제 작업을 위해 팔의 힘을 키웠다. 수직 2m 점프를 선보인 '슈퍼맨' 프로토타입도 공개됐다.",
          [("teal", "유니트리"), ("", "속도")],
          [("공식 사이트 ↗", "https://www.unitree.com/"), ("상세 프로필 →", "../database/product-unitree-h1.html")]),
    pcard("agibot-a2.webp", "Agibot Yuanzheng A2", "Agibot 위안정 A2 — 풀사이즈 휴머노이드 플래그십",
          "Agibot Yuanzheng A2",
          "아지봇 '위안정(远征)' 패밀리의 플래그십. 자체 구현 모델을 중심으로 설계된 풀사이즈 휴머노이드다. 아지봇은 2026년 상반기에만 약 8,400대를 출하해 세계 1위를 기록했다.",
          [("amber", "아지봇"), ("", "풀사이즈")],
          [("공식 사이트 ↗", "https://www.agibot.com/"), ("상세 프로필 →", "../database/product-agibot-a2.html")]),
    pcard("ubtech-walker.webp", "UBTECH Walker S", "UBTECH Walker S — 실제 조립 라인에서 교대 근무",
          "UBTECH Walker S",
          "실제 공장에서 교대 근무를 서는 첫 휴머노이드 중 하나로, 자동차 조립 라인에서 사람과 협업한다. UBTECH는 2026년 Walker S 출하 목표를 5,000대로 올리며 '대규모 상용화'를 밀어붙이고 있다.",
          [("blue", "UBTECH"), ("", "산업용")],
          [("공식 사이트 ↗", "https://www.ubtrobot.com/"), ("상세 프로필 →", "../database/product-ubtech-walker-s.html")]),
    pcard(None, None, None, "Fourier GR 시리즈",
          "GR-1·GR-2·GR-3로 이어지는 풀사이즈 휴머노이드. 최대 54자유도. 재활 로봇용 액추에이션에서 출발한 기술이 기반이며, GR-3은 요양과 가사 보조를 겨냥한다.",
          [("amber", "푸리에"), ("", "풀사이즈")],
          [("공식 사이트 ↗", "https://www.fftai.com/")]),
    pcard("engineai-t800.webp", "EngineAI T800", "EngineAI T800 — 무대를 장악하는 휴머노이드",
          "EngineAI T800",
          "1.7m 키에 춤추고 축구하고, 창업자를 걷어차 날려버린 '쇼맨' 로봇. T800(범용)·SA02(상업용)·PM01(연구용)으로 이어지는 제품 사다리의 정점이다.",
          [("teal", "엔진에이아이"), ("", "쇼케이스")],
          [("공식 사이트 ↗", "https://www.engineai.com.cn/"), ("상세 프로필 →", "../database/product-engineai-t800.html")]),
    pcard(None, None, None, "Booster Robotics T2",
          "2026 세계휴머노이드로봇대회와 로보컵의 표준 선수 플랫폼. T2 Pro는 시스템 지연을 4ms로 줄이고 엣지 컴퓨팅을 10배로 끌어올렸다.",
          [("navy", "부스터"), ("", "스포츠")],
          [("공식 사이트 ↗", "https://www.booster.tech/")]),
    pcard("kepler-k2.webp", "Kepler K2", "Kepler K2 — 3만 달러 이하 산업용 휴머노이드",
          "Kepler K2",
          "3만 달러 이하로 산업 작업을 겨냥한 풀사이즈 휴머노이드. 유니트리의 물량 공세에 맞서는 상하이의 도전자다.",
          [("blue", "케플러"), ("", "산업용")],
          [("상세 프로필 →", "../database/product-kepler-k2.html")]),
    pcard("limx-cl1.webp", "LimX Dynamics CL-1", "LimX CL-1 — 동적 계단 보행 휴머노이드",
          "LimX Dynamics CL-1",
          "리막스의 4족 보행 엔지니어링을 그대로 올린 풀사이즈 휴머노이드. 선전발 동적 보행과 계단 오르기가 강점이다.",
          [("teal", "리막스"), ("", "풀사이즈")],
          [("상세 프로필 →", "../database/product-limx-cl1.html")]),
]

P_QUAD = [
    pcard("unitree-go2.webp", "Unitree Go2 / B2", "Unitree Go2 — 세계로 퍼진 로봇개",
          "Unitree Go2 / B2",
          "글로벌 현상이 된 로봇개. 미국에서는 50대 이상 단위로 임대돼 점검과 엔터테인먼트에 투입된다. 중국 로봇이 하드웨어를 대량으로 공급할 수 있음을 보여준 저가·고물량 사례다.",
          [("teal", "유니트리"), ("", "4족")],
          [("공식 사이트 ↗", "https://www.unitree.com/"), ("상세 프로필 →", "../database/product-unitree-go2.html")]),
    pcard(None, None, None, "Benmo 바퀴형 로봇",
          "직구동 바퀴형 플랫폼(D1·TITA·'형천')을 50개국 이상에 수출한다. 연구 플랫폼에서 징둥(JD)과의 배송 실증까지 확장했고, 자체 직구동 모듈이 기반이다.",
          [("teal", "번모"), ("", "바퀴형")],
          [("공식 사이트 ↗", "https://directdrive.com/")]),
]

P_MANIP = [
    pcard(None, None, None, "LiberAI 다관절 손",
          "바나나를 까고 병뚜껑을 열고 팬을 뒤집는 두 손 로봇. 인간 시연 데이터로 학습한 '물리 세계 모델'이 엔진이다. 창업 4개월 만인 2026년 4월 업계를 놀라게 한 데모였다.",
          [("amber", "리버AI"), ("", "다관절")], []),
    pcard(None, None, None, "OriginFlow sEMG 데이터 플랫폼",
          "손 자체가 아니라 손을 가르치는 기술. 근전도(sEMG) 신호로 인간의 정교한 조작을 포착해 로봇 학습 데이터로 바꾼다. 로봇 스택의 '데이터 레이어'다.",
          [("teal", "오리진플로우"), ("", "데이터")], []),
    pcard(None, None, None, "AlphaBot (AI² Robotics)",
          "산업용 실적을 갖춘 바퀴형 양팔 로봇. 핵심 고장 없이 5만 시간 이상 가동됐고 자동차·반도체·바이오 공장에 투입된다. 궈옌둥의 VLA 모델이 올라간 플랫폼이다.",
          [("blue", "AI² 로보틱스"), ("", "매니퓰레이션")],
          [("공식 사이트 ↗", "https://ai2robotics.com/")]),
    pcard("astribot-s1.webp", "Astribot S1", "Astribot S1 — 초속 10m 양팔 조작",
          "Astribot S1",
          "초속 10m로 움직이는 양팔 조작 로봇. 옷 개기, 서예, 조립을 인간 이상의 속도로 해낸다.",
          [("amber", "아스트리봇"), ("", "다관절")],
          [("상세 프로필 →", "../database/product-astribot-s1.html")]),
]

P_IND = [
    pcard(None, None, None, "Estun 산업용 암",
          "중국 1위 산업용 로봇 브랜드의 6축·SCARA·협동 로봇. 2025년 약 33,400대를 출하해 외국 '빅4'를 제치고 국내 점유율 1위에 올랐다. EV 배터리와 태양광 라인에 깊숙이 들어가 있다.",
          [("navy", "에스튼"), ("", "산업용")],
          [("공식 사이트 ↗", "https://en.estun.com/")]),
    pcard(None, None, None, "Mech-Mind 3D 비전 & AI",
          "산업용 로봇의 '눈과 뇌'. 비정형 부품 피킹, 빈피킹, 검사를 가능하게 하는 AI 3D 카메라와 소프트웨어. 세계 AI+3D 비전 유도 부품 시장의 약 22%를 차지한다.",
          [("teal", "메크마인드"), ("", "비전")],
          [("공식 사이트 ↗", "https://www.mech-mind.com/")]),
    pcard(None, None, None, "Tianji 힘제어 양팔 로봇",
          "힘제어 휴머노이드 양팔 로봇을 일찍부터 양산한 축. 4개월에 2,000대 이상을 출하했고, 사람처럼 부드러운 손길이 필요한 정밀 작업을 겨냥한다.",
          [("amber", "톈지"), ("", "힘제어")],
          [("공식 사이트 ↗", "https://www.tianjizn.com/")]),
    pcard(None, None, None, "Zhongding 로봇 관절",
          "하모닉 감속기·힘센서·마이크로 모터, 즉 휴머노이드의 '근육과 힘줄'. 엔진에이아이·푸리에 등에서 이미 약 30만 대 규모의 감속기 주문을 받았다.",
          [("blue", "중딩"), ("", "부품")],
          [("공식 사이트 ↗", "https://www.zhongdinggroup.com/")]),
]

P_SERV = [
    pcard(None, None, None, "Gausium 청소 로봇",
          "수십 개국에 깔린 상업용 바닥 청소 로봇. 화려함 대신 '지루한' 제품으로 140억 위안 기업이 됐다. 2026년에는 소프트뱅크 미국 법인과 AI 청소 라인을 출시했다.",
          [("teal", "가우시움"), ("", "서비스")],
          [("공식 사이트 ↗", "https://gausium.com/")]),
    pcard(None, None, None, "Narwal 로봇청소기",
          "자동 물걸레 세척으로 둥관의 스타트업을 글로벌 브랜드로 만든 로봇청소기. 2026년 해외 수주가 수억 위안 규모다. XbotPark 계열의 대표주자.",
          [("amber", "나월"), ("", "가정용")],
          [("공식 사이트 ↗", "https://www.narwal.com/")]),
    pcard("dji-drone.webp", "DJI Drones", "DJI — 중국 하드웨어 생태계의 기준점",
          "DJI 드론",
          "중국 하드웨어 생태계의 기준점. 소비자 드론이라는 카테고리를 만들고 세계 시장을 지배한다. 중국 로봇이 따라잡기가 아니라 창조할 수 있다는 증거다.",
          [("navy", "DJI"), ("", "항공")],
          [("공식 사이트 ↗", "https://www.dji.com/")]),
    pcard(None, None, None, "Yingkan Zhiyi 날갯짓 로봇",
          "진짜 새가 옆에서 함께 날 정도로 사실적인 날갯짓 로봇. 조용하고 안전한 생체모방형으로, 자체 구축한 유체 시뮬레이션 엔진에서 먼저 비행을 학습했다.",
          [("teal", "잉칸즈이"), ("", "항공")], []),
    pcard("ecovacs-deebot.webp", "Ecovacs Deebot", "Ecovacs Deebot — 가정용 로봇의 개척자",
          "Ecovacs Deebot",
          "2006년 중국 로봇청소기 카테고리를 만든 브랜드. 지금은 자동 물걸레 세척 플래그십을 전 세계에 공급한다.",
          [("teal", "에코백스"), ("", "가정용")],
          [("상세 프로필 →", "../database/product-ecovacs-deebot.html")]),
    pcard("roborock-s8.webp", "Roborock S8", "Roborock S8 — 스펙으로 승부하는 도전자",
          "Roborock S8",
          "스펙으로 승부하는 도전자. 8,000Pa 흡입력과 이중 고무 브러시, 자동 비움 도크로 글로벌 프리미엄 구간을 장악했다.",
          [("amber", "로보락"), ("", "가정용")],
          [("상세 프로필 →", "../database/product-roborock-s8.html")]),
]

products_body = (
    section("카테고리 01", "휴머노이드 로봇",
            "가장 주목받는 카테고리이자, 중국이 출하 대수에서 세계를 앞선 분야.",
            P_HUMANOID)
    + section("카테고리 02", "4족·바퀴형 로봇",
              "중국의 로봇개는 수출 효자이고, 바퀴형 설계는 바퀴와 발의 경계를 지우고 있다.",
              P_QUAD, alt=True)
    + section("카테고리 03", "매니퓰레이션과 다관절 손",
              "로봇의 '라스트 마일' — 인간의 손이 하는 일을 하는 손.",
              P_MANIP)
    + section("카테고리 04", "산업용 로봇과 머신비전",
              "산업의 척추. 용접하고 조립하고 집어 올리는 암.",
              P_IND, alt=True)
    + section("카테고리 05 · 06", "서비스·항공 로봇",
              "이미 우리 삶에 들어온 로봇부터 하늘에 있는 로봇까지.",
              P_SERV)
    + """
  <section class="section">
    <div class="container">
      <div class="cta-band">
        <div>
          <h3>처음 오셨나요? 큰 그림부터</h3>
          <p>이 기계들을 만들어낸 힘을 1980년부터 휴머노이드 시대까지 따라가 보세요.</p>
        </div>
        <a class="btn btn-primary" href="history.html">산업사 읽기</a>
      </div>
    </div>
  </section>"""
)

# ----------------------------------------------------------------------------- companies
C_HUMANOID = [
    profcard("宇", "", "Unitree Robotics", "우수과기", "항저우 · 2016년 설립",
             "원가 설계의 기계. 4족 로봇으로 시작해 세계 최대 휴머노이드 출하 기업이 됐다(2025년 5,500대 이상, G1은 1만 대 돌파). 공격적 가격, 액추에이션 전 스택 자체 개발, 화제가 된 데모 영상으로 유명하다. 상하이과기판(스타마켓) 상장을 신청해 73일 만에 승인됐다.",
             "H1 휴머노이드가 2026년 초속 10m를 기록했고, 2026년 목표는 1만~2만 대.",
             "https://www.unitree.com/"),
    profcard("智", "alt", "Agibot", "즈위안 로봇", "상하이 · 2023년 설립",
             "화웨이 '천재소년' 펑즈후이와 화웨이 부총재 출신 덩타이화가 세웠다. 3년 만에 10차례 금융 조달, 50곳 이상의 투자자로 150억 위안 가치에 도달했다. 2026년 상반기 출하량(약 8,400대, 점유율 약 44%)에서 유니트리를 앞질렀고 홍콩 상장을 추진 중이다.",
             "'위안정(远征)'과 '링시(灵犀)' 제품군.",
             "https://www.agibot.com/"),
    profcard("优", "alt2", "UBTECH", "유비테크", "선전 · 2012년 설립",
             "세계 최초로 상장한 휴머노이드 로봇 기업(홍콩거래소 09880, 2023년 12월). Walker 시리즈와, 증권거래소에서 '개장 타종'을 한 최초의 휴머노이드로 유명하다. 2026년은 '대규모 상용화'의 해로, Walker S 목표를 5,000대로 올리고 생산능력을 1만 대로 계획하고 있다.",
             "창업자 저우젠은 회사를 살리기 위해 집을 세 번 팔았다.",
             "https://www.ubtrobot.com/"),
    profcard("傅", "alt3", "Fourier Intelligence", "푸리에 인텔리전스", "상하이 · 2015년 설립",
             "재활 로봇 강자에서 풀사이즈 휴머노이드로 전환했다. GR-1(2023)은 양산된 최초의 풀사이즈 휴머노이드 중 하나였고 GR-2, GR-3로 이어졌다. 소프트뱅크 비전펀드 2호와 사우디 아람코의 프로스페리티7이 투자했고 누적 조달은 약 1억 9,000만 달러다.",
             "휴머노이드 학습 데이터셋 'Fourier ActionNet'을 공개했다.",
             "https://www.fftai.com/"),
    profcard("众", "", "EngineAI", "중칭 로봇", "선전 · 2023년 설립",
             "샤오펑 로봇 책임자 출신 자오퉁양이 세웠다. T800 풀사이즈 휴머노이드로 100억 위안 가치에 올랐고, 그 로봇은 쇼룸에서 창업자를 걷어차 날려버린 것으로 유명하다. 제품 사다리는 T800(범용)·SA02(상업용)·PM01(연구용). 홍콩 상장을 준비 중이다.",
             "2026년 헤난펀드와 럭스셰어가 주도한 2억 달러 시리즈 B.",
             "https://www.engineai.com.cn/"),
    profcard("平", "alt", "AI² Robotics", "즈핑팡", "선전 · 2023년 설립",
             "창업자 궈옌둥의 승부수는 엔드투엔드 VLA(시각-언어-행동) 모델이다. '아이바오(爱宝)' 로봇은 이미 자동차·반도체·바이오 공장에서 일한다. 최근 기업가치 200억 위안을 넘어 거대 경제권 첫 구현AI 유니콘으로 평가받는다.",
             "GOVLA 구현 기반 모델을 전 스택 자체 개발.",
             "https://ai2robotics.com/"),
    profcard("将", "alt2", "LiberAI", "장시안 테크", "2025년 설립",
             "칭화대 박사과정 류쑹밍의 '물리 세계 모델' 스타트업. 4개월 만에 두 손 로봇으로 바나나 까기, 병뚜껑 돌리기, 팬 뒤집기를 시연했다. 로봇의 '라스트 마일'로 불리는 정교 조작이다. 6개월간 약 5억 위안을 세쿼이아 차이나, 메이투안, 순웨이, 진펀드에서 조달했다.",
             "UMI 데이터 루프를 끝까지 닫은 유일한 중국 팀.", None),
    profcard("加", "alt3", "Booster Robotics", "자쑤 진화", "베이징 · 2023년 설립",
             "칭화대 '화신' 로봇축구팀 주장 출신 청하오가 세웠다. 개발자 생태계와 교육에 포지셔닝한 T시리즈 휴머노이드는 2026 세계휴머노이드로봇대회와 로보컵의 표준 '선수'였다. 2026년 약 10억 위안 규모의 투자를 마감했다.",
             "2026 세계휴머노이드대회 참가팀의 약 92%가 이 플랫폼을 썼다.",
             "https://www.booster.tech/"),
    profcard("渊", "", "OriginFlow", "위안처타이추", "2025년 설립",
             "로봇 제조사가 아니라 '데이터 레이어' 기업이다. 근전도(sEMG) 신호로 인간의 손이 정교한 작업을 수행하는 방식을 포착해 로봇 학습 데이터로 바꾼다. 산업·가사 서비스 데이터 계약을 맺었다. 5개월간 모놀리식, 58 등에서 5억 위안 이상을 조달했다.",
             "창업자 친선타오는 26세 칭화대 박사, 외딴 산촌 출신.", None),
]

C_IND = [
    profcard("新", "", "SIASUN", "신쑹 로봇", "선양 · 2000년 설립",
             "중국 최초의 로봇 기업. '중국 로봇의 아버지' 장신쑹의 이름을 땄다. 산업용 로봇, 이동 로봇, 최근에는 휴머노이드 연구 플랫폼까지 아우르는 업계의 원로다. 선전·홍콩 증시에 상장돼 있다.",
             "2000년 선양자동화연구소에서 분사했다.",
             "https://www.siasun.com/"),
    profcard("埃", "alt", "Estun", "아이스턴", "난징 · 1993년 설립",
             "새로운 1위. 2025년 산업용 로봇 약 33,400대(점유율 약 10.6%)를 출하해 중국 브랜드 최초로 외국 '빅4'를 제치고 국내 1위에 올랐다. 서보 드라이브와 컨트롤러를 포함해 80% 이상을 자체 개발하는 수직계열화가 강점이다. A주와 H주에 상장(2026).",
             "중국 산업용 로봇 브랜드 1위를 8년 연속 유지.",
             "https://en.estun.com/"),
    profcard("汇", "alt2", "Inovance", "후이촨 테크", "선전 · 2010년 상장",
             "SCARA 1위이자 중국 최대 모션컨트롤·드라이브 기업. 화웨이 전기팀에서 출발했다. 에스튼과 다른 경로로, 막대한 서보·PLC 기반을 활용해 완성 로봇 암으로 올라왔다. 국내 산업용 로봇 시장 점유율 약 9~12%.",
             "로봇 암을 넘어 공장 자동화 전반의 거인.",
             "https://www.inovance.com/"),
]

C_SERV = [
    profcard("高", "", "Gausium", "가오셴 로봇", "상하이 · 2013년 설립",
             "'지루한' 승자. 휴머노이드 유행 대신 13년간 상업용 청소 로봇을 만들었다. 기업가치 140억 위안, 수십 개국에 로봇을 깔았고 홍콩 상장을 진행 중이다. 2026년 소프트뱅크 미국 법인과 AI 청소 라인을 출시했다.",
             "2026년 북미 출시 행사에서 하루 주문 10억 위안 이상.",
             "https://gausium.com/"),
    profcard("云", "alt", "Narwal", "윈징 인텔리전스", "둥관 · 2016년 설립",
             "둥관의 로봇청소기 스타. 리쩌샹/XbotPark 계열의 장쥔빈이 세웠다. 자동 물걸레 세척으로 유명하다. 해외에서 폭발적으로 성장해 2026년 해외 수주 수억 위안, 유럽 그룹 세보와 전략 제휴를 맺었다. 기업가치 100억 위안 이상.",
             "XbotPark 동문 네트워크의 대표 사례.",
             "https://www.narwal.com/"),
    profcard("石", "alt2", "Roborock", "스터우 테크", "베이징 · 2020년 상장",
             "샤오미 투자를 받은 엔지니어들(창징 주도)이 세워 로봇청소기를 글로벌 소비자 브랜드로 키웠다. 2020년 스타마켓 상장. 매출 기준 세계 최상위 로봇청소기 제조사에 꾸준히 이름을 올린다.",
             "중국에서 가장 수익성이 좋은 소비자 로봇 기업 중 하나.",
             "https://global.roborock.com/"),
    profcard("科", "alt3", "Ecovacs", "커워스", "쑤저우 · 1998년 설립",
             "중국 가정용 로봇의 개척자. 1998년 청소기 OEM으로 시작해 Deebot 브랜드의 자율 청소기로 전환했고 2018년 상장했다. 중국 로봇청소기 카테고리를 실질적으로 만든 회사다.",
             "쑤저우 공구 공장 관리자 출신 첸둥치가 창업.",
             "https://www.ecovacs.com/"),
]

C_AIR = [
    profcard("大", "", "DJI", "다장 이노베이션", "선전 · 2006년 설립",
             "세계 드론 챔피언. 왕타오가 20㎡ 차고에서 세웠다. 소비자 드론 세계 시장을 지배하며 중국 하드웨어 생태계의 기준점을 정의한다. 스스로 만든 카테고리이자 세계가 알아보는 브랜드다.",
             "리쩌샹의 '학생 창업자' 모델을 증명한 사례.",
             "https://www.dji.com/"),
    profcard("鹰", "alt", "Yingkan Zhiyi", "잉칸즈이", "선전 · 2025년 설립",
             "구현지능 날갯짓(ornithopter) 로봇에 집중한 세계 최초 기업. 상하이자오퉁대 00년생 박사과정생들이 천하오를 중심으로 세웠고, 비행 학습용 유체 시뮬레이션 엔진 'Vortrix'를 자체 구축했다. 3개월에 3차례 투자 유치.",
             "비행 시험에서 진짜 새들이 로봇 새를 따라 날았다.", None),
]

C_COMP = [
    profcard("梅", "", "Mech-Mind", "메카만더", "베이징 · 2016년 설립",
             "산업용 로봇을 위한 AI+3D 비전 '눈'과 '뇌'. 창업자 사오톈란은 독일식 엔지니어링 규율을 가지고 귀국해 중국의 AI와 제조 원가 경쟁력에 결합했다. 세계 AI+3D 비전 유도 부품 시장의 약 22%, 매출의 약 50%가 해외다.",
             "약 50개국에 제품을 공급하고 2026년 홍콩에 상장했다.",
             "https://www.mech-mind.com/"),
    profcard("中", "alt", "Zhongding Co.", "중딩 지펀", "안후이 · 2006년 상장",
             "고무 개스킷 제조사에서 로봇 관절 제국으로 변신했다. 10년간 유럽 기업을 인수(프랑스 회사는 1유로에 사들였다)한 뒤, 지금은 하모닉 감속기·힘센서·마이크로 모터의 상위 공급사다. 엔진에이아이·푸리에 등에서 약 30만 대 규모 감속기 주문을 확보했다.",
             "2026년 로봇 사업 목표 3억 2,000만 위안, 2027년 9억 위안으로 두 배.",
             "https://www.zhongdinggroup.com/"),
    profcard("领", "alt2", "Lingyi iTech", "링이즈짜오", "선전 · 2025년 홍콩 상장",
             "'애플 공급망의 여왕'에서 로봇 하드웨어 제조사로. 2026년 6월 홍콩 상장으로 83억 홍콩달러를 조달한 뒤 AI 서버, EV, 휴머노이드 관절과 골격에 자본을 쏟고 있다. 로봇 분야 세계 3대 하드웨어 제조사를 노린다.",
             "회장 쩡팡친은 임대 공장에서 시작해 시가총액 1,000억 위안 기업을 만들었다.",
             "https://www.lingyiitech.com/"),
    profcard("天", "alt3", "Tianji Intelligent", "톈지 인텔리전트", "둥관 · 2015년 설립",
             "쑹산후의 힘제어 휴머노이드 양팔 전문 기업. 힘제어 양팔 휴머노이드를 일찍부터 양산해 4개월에 2,000대 이상을 납품했다. 2026년 가오링, 메이투안, 텐센트의 투자를 받아 유니콘이 됐다.",
             "'세계의 공장'에서 로봇 수출국으로, 둥관 제조.",
             "https://www.tianjizn.com/"),
    profcard("拓", "", "Topstar", "투스다", "둥관 · 2017년 상장",
             "사출 성형 자동화를 기반으로 성장한 둥관 로봇 체인의 '선도 기업'. 2025년 약 1만 2,000대를 출하했고, 사출 성형 공정에 특화된 첫 휴머노이드 '샤오투오'를 출시했다. 2026년 1월 홍콩 상장을 신청했다.",
             "2025년 매출 25억 1,000만 위안, 흑자 전환.",
             "https://www.topstarmachine.com/"),
    profcard("本", "alt", "Benmo", "번모 테크", "둥관 · 2018년 설립",
             "직구동 모듈 전문 기업으로 해당 세부 시장 국내 점유율 60% 이상. 바퀴형 로봇(D1·TITA·'형천')을 50개국 이상에 수출한다. 징둥과 라스트마일 배송 실증을 진행했고 홍콩 상장을 앞두고 있다.",
             "둥관 XbotPark 생태계 기업.",
             "https://directdrive.com/"),
    profcard("X", "alt2", "XbotPark", "쑹산후 로봇 기지", "둥관 · 2014년 설립",
             "리쩌샹이 쑹산후에 만든 하드웨어 창업 인큐베이터, '로봇계의 호그와트'. 80개 이상 기업을 배출했고 여러 유니콘과 함께 DJI가 창업 신화로 자리한다. 이 모델은 지금 닝보, 창저우, 충칭, 선전, 홍콩에서 운영된다.",
             "유니콘 6곳 이상, DJI·나월 등이 동문.",
             "https://www.xbotpark.com/"),
]

companies_body = """
  <section class="stats-band">
    <div class="container" style="padding:18px 20px; display:flex; flex-wrap:wrap; gap:10px;">
      <a class="tag" style="font-size:.85rem; padding:6px 14px;" href="#humanoid">휴머노이드·구현AI</a>
      <a class="tag" style="font-size:.85rem; padding:6px 14px;" href="#industrial">산업용 로봇</a>
      <a class="tag" style="font-size:.85rem; padding:6px 14px;" href="#service">서비스·청소</a>
      <a class="tag" style="font-size:.85rem; padding:6px 14px;" href="#aerial">항공·특수</a>
      <a class="tag" style="font-size:.85rem; padding:6px 14px;" href="#components">부품·생태계</a>
    </div>
  </section>""" + section(
    "섹터 01", "휴머노이드·구현 AI",
    "가장 붐비고 자금이 몰리는 구간. 중국은 2025년 약 1만 8,000대의 휴머노이드를 출하해 세계 물량의 대부분을 차지했다. 원가는 액추에이터가, 액추에이터는 모터가 좌우한다. <a href=\"../china-humanoid-motors-vs-maxon-kollmorgen.html\">막스온·콜모겐의 휴머노이드 모터 능력</a>과 중국 프레임리스·코어리스 공급사를 비교해 보라.",
    C_HUMANOID, sid="humanoid") + section(
    "섹터 02", "산업용 로봇",
    "2025년 중국 산업용 로봇 시장에서 처음으로 국내 브랜드가 외국 브랜드를 앞질렀다. 그 선두 주자들.",
    C_IND, alt=True, sid="industrial") + section(
    "섹터 03", "서비스·청소 로봇",
    "중국은 세계 최대 로봇청소기 시장이고, 상업용 청소 로봇은 이제 5개 대륙의 바닥을 닦는다.",
    C_SERV, sid="service") + section(
    "섹터 04", "항공·특수 로봇",
    "지상 로봇을 넘어: 세계 드론 왕과 새로운 생체모방 비행체 세대.",
    C_AIR, alt=True, sid="aerial") + section(
    "섹터 05", "부품·데이터·생태계",
    "로봇 붐의 '곡괭이와 삽' — 그리고 그것을 만들어내는 인큐베이터.",
    C_COMP, sid="components") + """
  <section class="section">
    <div class="container">
      <div class="cta-band">
        <div>
          <h3>이들이 만드는 기계를 보기</h3>
          <p>질주하는 휴머노이드부터 바나나를 까는 손까지, 최전선의 하드웨어를 둘러보세요.</p>
        </div>
        <a class="btn btn-primary" href="products.html">제품 보기</a>
      </div>
    </div>
  </section>"""

# ----------------------------------------------------------------------------- people
PP = [
    # act I
    ("jiang-xinsong.webp", "Jiang Xinsong", "중국 로봇의 아버지 · 1931–1997",
     "산업 전체의 창시자. 1972년, 중국에서 로봇을 진지하게 여기는 사람이 거의 없던 시기에 로봇을 만들자고 제안했다. 그의 팀은 1980년 중국 최초의 산업용 로봇을, 이어 중국 최초의 6,000m 무케이블 수중정을 완성했다. 국가 863계획 자동화 분야 수석과학자를 지냈고, 1997년 과로로 세상을 떠났다. 그의 이름을 딴 회사가 세워지기 3년 전이었다.",
     "그의 이름(新松)을 이어받은 중국 최초의 로봇 기업이 SIASUN이다.", "person-jiang-xinsong.html"),
    ("qu-daokui.webp", "Qu Daokui", "SIASUN 공동창업자 · 취다오쿠이",
     "장신쑹의 수제자. 독일에서 박사 학위를 받고 돌아와 중국 로봇의 상용화를 이끌었다. 2000년 4월, 연구원 30여 명과 함께 선양자동화연구소를 나와 SIASUN을 세웠고, 수십 년의 실험실 연구를 중국 최초의 로봇 기업으로 바꿔놓았다.",
     "\"중국 로봇을 전시품에서 시장의 제품으로 바꾸고 싶었다.\"", "person-qu-daokui.html"),
    ("li-zexiang.webp", "Li Zexiang", "교수·인큐베이터 창업자 · 'DJI의 대부' · 리쩌샹",
     "홍콩과기대 교수이자 '창업자를 제조하는' 사람. 제자들이 세운 회사가 50곳을 넘는다. 2014년 둥관 쑹산후에 XbotPark을 열어 80개 이상 하드웨어 기업과 여러 유니콘을 배출했고, DJI가 그 왕관이다. 공급망 몰입과 규율 있는 하드웨어 훈련이라는 그의 공식은 지금 중국 전역에 복제되고 있다.",
     "구골테크(1999), XbotPark(2014), 선전 이노X 연구원 설립.", "person-li-zexiang.html"),
    ("wang-tao.webp", "Wang Tao", "DJI 창업자 · 왕타오",
     "중국 하드웨어의 겸손한 천재. 대학 졸업작품이 시연 중 추락해 C학점을 받고 유학 계획이 틀어졌지만, 리쩌샹 교수가 그를 대학원생으로 받아줬다. 2006년 선전의 20㎡ 차고에서 DJI를 세웠고, 지금 DJI는 세계 소비자 드론 시장을 지배한다. 중국 로봇 생태계가 글로벌 카테고리 킹을 만들 수 있다는 증거다.",
     "DJI는 중국 시장이 아니라 세계 드론 시장을 만들었다.", "person-wang-tao.html"),
    # act II
    ("wang-xingxing.webp", "Wang Xingxing", "Unitree Robotics 창업자 · 1990년생 · 왕싱싱",
     "원가 설계한 4족 로봇을 세계 최다 판매 휴머노이드로 바꾼 90년생 창업자. 유니트리는 2025년 5,500대 이상의 휴머노이드를 출하해 세계 1위였고, G1은 1만 대를 넘긴 최초의 양산형 휴머노이드가 됐다. H1은 2026년 초속 10m를 기록했다. 왕싱싱은 스타마켓 상장을 신청해 73일 만에 승인을 받았다.",
     "2026년 목표는 휴머노이드 1만~2만 대 출하.", "person-wang-xingxing.html"),
    ("peng-zhihui.webp", "Peng Zhihui", "Agibot 공동창업자 · '야생 철인' · 펑즈후이",
     "연봉 200만 위안 제안을 뿌리치고 중국에서 가장 뜨거운 로봇 스타트업을 만든 화웨이 '천재소년'. 2023년 화웨이 부총재 출신 덩타이화와 아지봇을 세워 3년 만에 150억 위안 가치에 도달했고, 2026년 상반기 출하량(약 8,400대)에서 유니트리를 앞질렀으며 홍콩 상장을 준비 중이다. 그의 '358 계획'은 2027년 매출 100억, 2030년 1,000억 위안이다.",
     "3년간 10차례 조달, 텐센트부터 BYD까지 50곳 이상 투자.", "person-peng-zhihui.html"),
    ("og-default.jpg", "Zhang Wei (Will Zhang)", "LimX Dynamics 창업자 · 장웨이",
     "오하이오주립대 종신 교수를 포기하고 2022년 리막스를 세운 남방과기대 교수. 퍼듀대 박사이자 모션컨트롤 연구자로, 리막스를 '구현지능의 엔비디아'로 만들겠다는 목표다. AI 플랫폼 껍데기가 아니라 깊은 모션컨트롤 코어를 가진 4족·바퀴형 로봇이다.",
     "오하이오주립대 종신 부교수였고 2019년 귀국했다.", "person-zhang-wei.html"),
    ("og-default.jpg", "He Wang", "Galbot 창업자·CTO · 왕허",
     "스탠퍼드대 박사(지도교수 리오니다스 기바스)이자 베이징대 조교수로 2023년 갈봇을 세웠다. 3년 안에 6차례 조달로 70억 위안 이상을 유치해 중국에서 가장 자금이 많은 구현AI 스타트업 중 하나가 됐다. 2026년 베이징 청년오사훈장을 받았고, 그해 구현AI 인물로는 유일했다.",
     "1992년생, 3년 안에 6차례 투자 유치.", "person-wang-he.html"),
    ("og-default.jpg", "Jiang Zheyuan", "Noetix Robotics 창업자 · 장저위안",
     "1998년생 칭화대 박사 중퇴. N2 휴머노이드로 2025 베이징 휴머노이드 하프마라톤에서 2·3위를 기록했다. 이어 9,998위안의 소비자용 휴머노이드 '부미'를 내놓아 시장 최저가 풀사이즈 휴머노이드 중 하나가 됐다. 노에틱스는 2026년 CCTV 춘제 갈라쇼에 등장했다.",
     "2023년 칭화대 강화학습 박사과정을 중퇴했다.", "person-jiang-zheyuan.html"),
    ("og-default.jpg", "Gao Jiyang", "Galaxea AI 창업자·CEO · 가오지양",
     "웨이모 선임 엔지니어, 모멘타 이사를 지낸 인물로 2023년 싱하이투(星海图)를 세웠다. 칭화대 전자공학과 졸업, USC 컴퓨터비전 박사로 18개월 만에 4차례 조달로 유니콘이 됐다. 여러 로봇 형태에 올라가는 구현 기반 모델을 표방한다.",
     "18개월에 4차례 라운드, 기업가치 약 10배 성장.", "person-gao-jiyang.html"),
    ("zhou-jian.webp", "Zhou Jian", "UBTECH 창업자 · 저우젠",
     "휴머노이드 업계에서 가장 집요한 영업사원. 회사를 살리기 위해 집을 세 번, 차를 세 번 팔았고, 그 회사는 세계 최초로 상장한 휴머노이드 로봇 기업이 됐다(홍콩거래소, 2023년 12월). Walker S 시리즈는 2026년 5,000대 출하를 목표로 한다. 거실이 아니라 공장 바닥이 먼저 돈을 낸다는 베팅이다.",
     "\"진짜 휴머노이드를 만들기 위해 모든 것을 걸 준비가 돼 있다.\"", "person-zhou-jian.html"),
    ("gu-jie.webp", "Gu Jie", "Fourier Intelligence 창업자 · 구제",
     "재활 로봇에서 시작해 휴머노이드로 전환했다. 이 우회로가 푸리에에게 유난히 규율 있는 액추에이터 엔지니어링을 남겼다. GR-1(2023)은 양산된 최초의 풀사이즈 휴머노이드 중 하나였고 GR-2, GR-3로 이어졌다. 소프트뱅크 비전펀드 2호와 아람코 프로스페리티7의 투자를 받아 약 1억 9,000만 달러를 조달했다.",
     "휴머노이드 학습용 'Fourier ActionNet' 데이터셋을 공개했다.", "person-gu-jie.html"),
    ("zhao-tongyang.webp", "Zhao Tongyang", "EngineAI 창업자 · 자오퉁양",
     "자기 로봇에 걷어차인 남자. 2016년 로봇에 10년을 걸었고, 2020년 4족 스타트업을 샤오펑에 매각한 뒤 2023년 생활비 1년치만 들고 처음부터 다시 시작했다. 새 회사 엔진에이아이는 100억 위안 가치에 도달해 홍콩 상장을 준비 중이다. T800은 그를 쇼룸 너머로 걷어차 화제가 됐다.",
     "\"아이 학비 1년치밖에 없었다.\"", "person-zhao-tongyang.html"),
    ("guo-yandong.webp", "Guo Yandong", "AI²Robotics(즈핑팡) 창업자 · 궈옌둥",
     "최고 수준 연구실 이력과 EV·스마트기기 현장 경험을 함께 갖춘 드문 창업자. 엔드투엔드 VLA 모델을 추구하고, '아이바오' 로봇은 이미 자동차·반도체·바이오 공장에서 일한다. 그의 원칙은 공장 먼저, 거실은 나중, 그리고 당장 가정용 로봇으로 수익을 내지 않는다는 것이다.",
     "2026년 다보스 휴머노이드 세션에서 세 차례 질문을 받았다.", "person-guo-yandong.html"),
    # act III
    ("liu-songming.webp", "Liu Songming", "LiberAI(장시안 테크) 창업자 · 2003년생 · 류쑹밍",
     "화학올림피아드 금메달 → 칭화대 컴퓨터과학 수석 → 학부 최고상(특별장학금) → RDT 시리즈 1저자 → 주쥔 교수 지도 박사과정. 2025년 12월 '물리 세계 모델'을 만들기 위해 리버AI를 설립했고, 4개월 뒤 두 손 로봇이 바나나를 깠다. 6개월 안에 세쿼이아 차이나, 메이투안, 순웨이(레이쥔), 진펀드에서 약 5억 위안을 유치했다.",
     "\"모든 탐색과 선택은 열정에서 나온다.\"", "person-liu-songming.html"),
    ("qin-shentao.webp", "Qin Shentao", "OriginFlow 창업자 · 2001년생 · 친선타오",
     "산시 외딴 마을에서 하얼빈공대 수석, 다시 칭화대 박사로. 오리진플로우는 로봇을 만들지 않고 로봇을 가르치는 '학습 데이터'를 만든다. 근전도(sEMG) 신호로 인간 손의 실제 동작을 포착한다. '데이터를 인프라로'라는 베팅에 5개월 만에 모놀리식, 58 등에서 5억 위안 이상이 몰렸다.",
     "졸업 전에 5개월간 5차례 조달, 5억 위안 이상.", "person-qin-shentao.html"),
    ("chen-hao.webp", "Chen Hao", "Yingkan Zhiyi(날갯짓 로봇) 창업자 · 천하오",
     "상하이자오퉁대 박사과정으로 최상위 저널 논문 4편을 냈고, 팀원도 00년생 동료들이다. 4족이나 휴머노이드 대신 날갯짓 로봇을 만든다. 진짜 새가 따라 날 정도로 사실적이다. 자체 유체 시뮬레이션 엔진에서 강화학습으로 먼저 비행을 익히고 하드웨어를 붙인다.",
     "구현지능 날갯짓 로봇에 집중한 세계 최초 기업을 세웠다.", "person-chen-hao.html"),
    # act IV
    ("shao-tianlan.webp", "Shao Tianlan", "Mech-Mind 창업자 · 사오톈란",
     "칭화대를 나와 뮌헨공대에서 로봇공학 최우수 성적을 받고, 독일 로봇 기업에서 3년 반 동안 산업 신뢰성의 규율을 배웠다. 2016년 산업용 로봇의 AI+3D 비전 '눈'과 '뇌'를 만들기 위해 메크마인드를 세웠다. '독일 엔지니어링 + 중국 AI' 공식으로 세계 AI+3D 비전 유도 부품 시장의 약 22%까지 키웠다.",
     "매출의 약 50%가 독일을 포함한 해외에서 나온다.", "person-shao-tianlan.html"),
    ("cheng-haotian.webp", "Cheng Haotian", "Gausium 창업자 · 1985년생 · 청하오톈",
     "케임브리지 졸업 후 2013년부터 로봇을 만들었다. '휴머노이드'가 유행어가 되기 전이었다. 유행을 무시하고 상업용 청소 로봇을 계속 만들었고, 그 '지루한' 베팅은 140억 위안 가치, 수십 개국 로봇, 홍콩 상장으로 이어졌다. 2026년 업계 전체가 휴머노이드로 몰렸을 때도 그는 바닥을 닦았다.",
     "CTO 친바오싱은 MIT 박사후, nuTonomy 창업팀 출신.", "person-cheng-haotian.html"),
    ("xia-yingsong.webp", "Xia Yingsong", "Zhongding Co. 회장 · 1977년생 · 샤잉쑹",
     "프랑스 기업을 1유로에 사들여 1년 만에 흑자로 돌려놓은 2세 경영자. 10년 넘게 유럽 기술기업 10곳 이상을 인수해 고무 개스킷 회사를 섀시 시스템 거인으로 바꿨다. 2024년부터는 회사의 명운을 휴머노이드 관절(하모닉 감속기·힘센서·마이크로 모터)에 걸었고, 이미 30만 대 규모 주문을 확보했다.",
     "2024년 매출 311억 위안, 72%가 해외.", "person-xia-yingsong.html"),
    ("zeng-fangqin.webp", "Zeng Fangqin", "Lingyi iTech 회장 · 1965년생 · 쩡팡친",
     "'애플 공급망의 여왕'. 41세에 직원 80명의 임대 공장에서 시작했다. 지금은 스마트폰 한 대당 수백 개 부품을 공급하는 정밀 제조 제국이다. 2026년 6월 홍콩거래소에 링이를 상장해 83억 홍콩달러를 조달했고, 그 자금을 AI 서버, EV, 그리고 가장 야심차게 휴머노이드 관절과 골격에 배분했다.",
     "목표는 로봇 분야 세계 3대 하드웨어 제조사.", "person-zeng-fangqin.html"),
]

people_body = section(
    "1막", "개척자와 생태계 설계자",
    "씨앗을 심은 과학자와 교수들 — 그리고 '창업자를 제조하는 법'을 배운 교사.",
    [profcard(None, "", n, "", r, b, f, None, "../" + href, "전체 프로필", photo=p) for p, n, r, b, f, href in PP[:4]]) + section(
    "2막", "휴머노이드 세대",
    "두 발과 두 팔을 가진 기계가 다음 100조 위안 플랫폼이 될 수 있다고 거는 창업자들.",
    [profcard(None, "", n, "", r, b, f, None, "../" + href, "전체 프로필", photo=p) for p, n, r, b, f, href in PP[4:14]], alt=True) + section(
    "3막", "새로운 물결: 박사 창업자",
    "AI 창업자의 평균 나이는 29세까지 내려왔다. 중국 로봇의 최신 스타들은 아직 학교에 있다.",
    [profcard(None, "", n, "", r, b, f, None, "../" + href, "전체 프로필", photo=p) for p, n, r, b, f, href in PP[14:17]]) + section(
    "4막", "전문가와 산업 리더",
    "자기 길을 찾은 창업자들 — 그리고 공장을 로봇 부품 제국으로 바꾸는 산업인들.",
    [profcard(None, "", n, "", r, b, f, None, "../" + href, "전체 프로필", photo=p) for p, n, r, b, f, href in PP[17:]], alt=True) + """
  <section class="section">
    <div class="container">
      <div class="cta-band">
        <div>
          <h3>이름을 기계와 연결하기</h3>
          <p>이들이 만든 제품을 보세요. 초속 10m 휴머노이드부터 바나나를 까는 손까지.</p>
        </div>
        <a class="btn btn-primary" href="products.html">제품 보기</a>
      </div>
    </div>
  </section>"""


if __name__ == "__main__":
    wrap("products.html",
         "중국 로봇 제품: 휴머노이드, 로봇 손, 드론",
         "가장 인상적인 중국 로봇 제품: 유니트리 G1·H1 휴머노이드, 아지봇 위안정, UBTECH Walker S, 푸리에 GR 시리즈, 엔진에이아이 T800, 로봇 손과 드론 기술.",
         "제품", "최전선의 제품",
         "중국의 로봇은 더 이상 데모 소품이 아니다. 초속 10m 휴머노이드부터 바나나를 까는 다관절 손까지, 지금 실제로 출하되는 기계들이다.",
         products_body)
    wrap("companies.html",
         "중국 로봇 기업과 스타트업: 전체 디렉터리",
         "중국 로봇 기업 가이드: 유니트리, 아지봇, UBTECH, 푸리에, DJI, SIASUN, 에스튼, 가우시움과 휴머노이드·산업용·서비스·항공·부품 분야의 수십 개 스타트업.",
         "기업", "기업과 스타트업",
         "휴머노이드 스타트업 47곳 이상, 세계 3위 산업용 로봇 시장, 그리고 세계에서 가장 공격적인 하드웨어 생태계. 섹터별로 정리했다.",
         companies_body)
    wrap("people.html",
         "중국 로봇 산업의 창업자와 핵심 인물",
         "중국 로봇 산업을 만든 사람들: 장신쑹, 리쩌샹, 왕타오, 왕싱싱, 펑즈후이, 저우젠과 새로운 박사 창업자 세대의 프로필.",
         "인물", "창업자와 핵심 인물",
         "중국 로봇 산업은 두 세대가 만들었다. 생태계를 세운 과학자·교수, 그리고 수억 위안을 끌어오는, 여전히 20대인 창업자 물결이다.",
         people_body)