# -*- coding: utf-8 -*-
"""Wire vla-model-compute-cost into indexes, sitemap and feed."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "vla-model-compute-cost"
IMG = "assets/products/vla-model-compute-cost.webp"
DATE = "2027-01-02"
RSS = "Sat, 02 Jan 2027 02:40:00 +0000"

EN_TITLE = "Training a Robot VLA Is Not the Expensive Part: Open Weight Bases, Data and the Thousand-GPU Cluster Carry the Cost"
DE_TITLE = "Das Training eines Roboter-VLA ist nicht der teure Teil: Open-Weight-Basen, Daten und der Tausend-GPU-Cluster tragen die Kosten"
KO_TITLE = "로봇 VLA 훈련이 비싼 부분이 아니다: 오픈 웨이트 기반·데이터·천 GPU 클러스터가 부담"

EN_DECK = ("OpenVLA's reference 7B VLA trained on 21,500 A100-hours, renting for about US$30k&ndash;75k at "
           "December 2026 cloud rates. The robot-side action model is cheap; the VLM backbone's internet "
           "pretraining, teleoperated data and frontier thousand-GPU clusters carry the real cost. Open bases run "
           "0.45B&ndash;7B; closed tracks keep weights private.")
EN_EXCERPT = ("A reference open VLA trains in about 21,500 A100-hours (US$30k&ndash;75k cloud rental), but that bill "
              "excludes the VLM backbone's internet pretraining, the teleoperated episodes and the frontier "
              "clusters. Open checkpoints cover Octo 27M to SmolVLA 450M, OpenVLA 7B, pi0 3.3B and GR00T N1.7 "
              "3B; LingBot-VLA runs 4B on 20,000 real hours. Closed tracks &mdash; pi0.6/0.7, Gemini Robotics, "
              "Helix, 1X, Tesla &mdash; disclose no compute or data. The binding constraint is data, not GPU hours.")
EN_ALT = "VLA compute bill split: GPU server racks on one side, robot arm and dexterous hand on the other, data-flow and layered cost nodes between them, neutral flat editorial illustration, deep blue and off-white"
EN_NEWS = ("OpenVLA, the Stanford-led reference open VLA, trained its 7B checkpoint on 64 A100 GPUs for 14 days, "
           "about 21,500 A100-hours at batch size 2048 over 27 epochs, on 970k Open X-Embodiment episodes. At "
           "December 2026 cloud-rental rates that robot-side run works out to about US$29.9k at the US$1.39/hour "
           "A100 low, US$64.3k at the US$2.99 median, and US$73.7k at a US$3.43 hyperscaler rate; this excludes the "
           "internet-scale pretraining of the VLM backbone behind it. The open-weight landscape spans Octo "
           "27M/93M (800k OpenX trajectories, MIT), SmolVLA 450M (22.9K episodes across 481 LeRobot datasets, "
           "Apache 2.0), OpenVLA 7B, pi0 3.3B (PaliGemma 3B plus 300M action expert; 10,000+ teleoperation hours, 7 "
           "configurations, 68 tasks), GR00T N1 2.2B (1.34B VLM), GR00T N1.7 3B (about 32K real-robot hours, 8K "
           "simulation hours, 20K hours of EgoScale human video), and GR00T 2 (402,730 hours egocentric human "
           "video, 10,184 hours UMI handheld demos over 2,897 tasks, 23,500 hours teleoperation). Chinese open "
           "releases include Ant Group LingBot-VLA 1.0, 4B on 20,000 real-world hours across 9 dual-arm "
           "configurations, with an 8-GPU cluster at 261 samples/second; LingBot-VLA 2.0 reports 60,000 cleaned "
           "real-robot hours across 17 brands and 20 configurations, under 130ms on an RTX 4090; and "
           "Xiaomi-Robotics-1, Apache 2.0, checkpoint named 5B. Closed tracks do not disclose compute or data: "
           "Physical Intelligence pi0.6 (Recap RL) and pi0.7 5B, Google DeepMind Gemini Robotics 1/1.5/2, Figure "
           "Helix and its 2.5 update, 1X and Tesla. On capital, Zhiyuan Robotics (Agibot) rents compute rather "
           "than owning it, with training capacity equivalent to several thousand NVIDIA H100s (co-president Yao "
           "Maoqing); founder Peng Zhihui said training chips approach ten thousand; the team runs 30% hardware, "
           "70% intelligence, with revenue near RMB2bn in H1 2026. Industry estimates put a thousand-GPU cluster "
           "at about RMB100&ndash;200m (US$14.1&ndash;28.2m) a year; Yuanli Lingjiu CEO Tang Wenbin said a team "
           "that has not spent around RMB100m on compute should not train a model, with a few VLA demos at "
           "RMB30&ndash;50m a year and a world-model route above RMB100m. H100 list price is about US$20k&ndash;23k "
           "per card, with Chinese secondary prices once above US$30k and multi-month lead times. In September 2026 "
           "Figure AI signed a US$3.5bn deal for up to 100,000 NVIDIA chips, with an option toward US$6bn. "
           "Apple's HALO used about 300 hours of synthetic clips and 250 H100s for 48 hours to reach 91% single-task "
           "success on a Unitree G1. People cost: a 300-person embodied-AI firm spends about RMB300m a year on "
           "staff; ordinary algorithm engineers near RMB50k a month, senior RL, world-model and motion-control "
           "talent RMB2&ndash;3m a year; UBTECH's April 2026 embodied chief-scientist role carried RMB15m starting, "
           "up to RMB124m. Post-training on a new robot or task is comparatively light: OpenVLA fine-tunes on 8 "
           "A100s for 5&ndash;15 hours on 10&ndash;150 demonstrations, and LoRA trains 1.4% of parameters. Inference: "
           "OpenVLA 15GB bf16, about 6Hz on one RTX 4090; pi0 73ms per 50-action chunk on a 4090, up to 50Hz; "
           "GR00T N1 63.9ms per 16-action chunk on an L40; N1.7 about 16GB and 27.9ms; LingBot 2.0 under 130ms. The "
           "2026 survey and brokerage literature describe data as the binding constraint rather than GPU hours; "
           "LingBot reports success rates rising steadily from 3,000 to 20,000 hours without reported saturation. "
           "A counterweight: GPT-6 Astra, with no robot training data, reached 95% block-stacking in one reported "
           "trial and matched a fine-tuned pi0.5 on RoboDojo, but plans at 13&ndash;18 seconds per decision against "
           "tens of milliseconds for a dedicated VLA. Caliber: episodes and hours are not converted; the VLM "
           "backbone's internet pretraining is excluded from the robot-side bill; cloud dollar figures are December "
           "2026 on-demand and marketplace estimates; closed-source compute, data and cost are not disclosed; "
           "benchmark suites are not directly comparable. RMB7.1 to the dollar; public-document analysis, not "
           "investment advice.")

DE_DECK = ("Das Referenz-7B-VLA OpenVLA trainierte in 21.500 A100-Stunden, zur Cloud-Miete Dezember 2026 etwa "
           "US$30k&ndash;75k. Das roboterseitige Aktionsmodell ist günstig; das Internet-Pretraining des VLM-Backbones, "
           "teleoperierte Daten und Frontier-Tausend-GPU-Cluster tragen die Realkosten. Offene Basen 0,45B&ndash;7B, "
           "geschlossene Gewichte privat.")
DE_EXCERPT = ("Ein offenes Referenz-VLA trainiert in etwa 21.500 A100-Stunden (US$30k&ndash;75k Miete), doch diese "
              "Rechnung schließt das VLM-Backbone-Pretraining, teleoperierte Episoden und Frontier-Cluster aus. "
              "Offene Checkpoints reichen von Octo 27M über SmolVLA 450M, OpenVLA 7B, pi0 3.3B bis GR00T N1.7 3B; "
              "LingBot-VLA 4B nutzt 20.000 echte Stunden. Geschlossene Spuren &mdash; pi0.6/0.7, Gemini Robotics, "
              "Helix, 1X, Tesla &mdash; nennen kein Rechenvolumen und keine Daten. Der bindende Engpass sind Daten, "
              "nicht GPU-Stunden.")
DE_ALT = "VLA-Rechenrechnung aufgeteilt: GPU-Serverracks auf der einen, Roboterarm und dexteröse Hand auf der anderen Seite, Datenfluss und gestaffelte Kostenknoten dazwischen, neutrale flache Editorial-Illustration, tiefblau und off-White"
DE_NEWS = ("OpenVLA, das vom Stanford geleitete Referenz-Open-VLA, trainierte den 7B-Checkpoint auf 64 A100-GPUs 14 "
           "Tage, etwa 21.500 A100-Stunden bei Batch 2048 über 27 Epochen, auf 970k Open-X-Embodiment-Episoden. Zu "
           "Cloud-Mietpreisen Dezember 2026 ergibt dieser roboterseitige Lauf etwa US$29,9k zum A100-Tiefpreis "
           "US$1,39/Stunde, US$64,3k zum Median US$2,99 und US$73,7k zum Hyperscaler-Satz US$3,43; das Internet-"
           "Pretraining des dahinterliegenden VLM-Backbones ist ausgenommen. Die Offene-Gewichte-Landschaft umfasst "
           "Octo 27M/93M (800k OpenX-Trajektorien, MIT), SmolVLA 450M (22,9K Episoden aus 481 LeRobot-Datensätzen, "
           "Apache 2.0), OpenVLA 7B, pi0 3,3B (PaliGemma 3B plus 300M Aktionsexperte; 10.000+ Teleoperationsstunden, "
           "7 Konfigurationen, 68 Aufgaben), GR00T N1 2,2B (1,34B VLM), GR00T N1.7 3B (etwa 32K Stunden echte Roboter, "
           "8K Simulation, 20K Stunden EgoScale-Menschenvideo) und GR00T 2 (402.730 Stunden egozentrisches Menschenvideo, "
           "10.184 Stunden UMI-Handdemos über 2.897 Aufgaben, 23.500 Stunden Teleoperation). Chinesische Open-Releases: "
           "Ant Group LingBot-VLA 1.0, 4B auf 20.000 Echtwelt-Stunden aus 9 Zweihand-Konfigurationen, 8-GPU-Cluster mit "
           "261 Samples/Sek; LingBot-VLA 2.0 meldet 60.000 bereinigte Echtroboter-Stunden über 17 Marken und 20 "
           "Konfigurationen, unter 130ms auf RTX 4090; Xiaomi-Robotics-1, Apache 2.0, Checkpoint 5B genannt. Geschlossene "
           "Spuren nennen kein Rechenvolumen und keine Daten: PI pi0.6 (Recap RL) und pi0.7 5B, Google DeepMind Gemini "
           "Robotics 1/1.5/2, Figure Helix und 2.5, 1X und Tesla. Kapital: Zhiyuan Robotics (Agibot) mietet Rechenleistung "
           "statt sie zu besitzen, Kapazität mehreren tausend NVIDIA-H100s gleichwertig (Co-Präsident Yao Maoqing); "
           "Gründer Peng Zhihui sagte, die Trainingschips nähern sich zehntausend; 30% Hardware, 70% Intelligenz, Umsatz "
           "nahe RMB2 Mrd. im H1 2026. Branchenschätzungen setzen einen Tausend-GPU-Cluster auf RMB100&ndash;200m "
           "(US$14,1&ndash;28,2m) jährlich; Yuanli-Lingjiu-CEO Tang Wenbin, wer nicht rund RMB100m in Rechenleistung "
           "investiert habe, solle kein Modell trainieren, ein paar VLA-Demos RMB30&ndash;50m jährlich, Weltmodell über "
           "RMB100m. H100-Liste etwa US$20k&ndash;23k je Karte, chinesische Sekundärpreise einmal über US$30k, "
           "Lieferzeiten Monate. Im September 2026 unterschrieb Figure AI einen US$3,5-Mrd.-Deal für bis zu 100.000 "
           "NVIDIA-Chips, Option Richtung US$6 Mrd. Apples HALO nutzte etwa 300 Stunden synthetische Clips und 250 H100s "
           "48 Stunden, 91% Einzelaufgabe auf Unitree G1. Personal: 300-köpfiges Embodied-AI-Unternehmen etwa RMB300m "
           "jährlich; Algorithmen-Ingenieure nahe RMB50k/Monat, Senior RL-, Weltmodell- und Bewegungssteuerungstalente "
           "RMB2&ndash;3m/Jahr; Ubtechs Chefwissenschaftler-Rolle April 2026 RMB15m Einstieg, bis RMB124m. Post-Training "
           "am neuen Roboter oder Task ist vergleichsweise leicht: OpenVLA stimmt auf 8 A100s 5&ndash;15 Stunden auf "
           "10&ndash;150 Demos ab, LoRA trainiert 1,4% der Parameter. Inferenz: OpenVLA 15GB bf16, etwa 6Hz auf RTX 4090; "
           "pi0 73ms je 50-Aktions-Chunk auf 4090, bis 50Hz; GR00T N1 63,9ms je 16-Aktions-Chunk auf L40; N1.7 etwa 16GB "
           "und 27,9ms; LingBot 2.0 unter 130ms. Die Survey- und Brokerage-Literatur 2026 beschreibt Daten als bindenden "
           "Engpass statt GPU-Stunden; LingBot meldet steigende Erfolgsraten von 3.000 auf 20.000 Stunden ohne Sättigung. "
           "Gegengewicht: GPT-6 Astra ohne Robotertrainingsdaten erreichte 95% Blockstapel in einem gemeldeten Versuch und "
           "entsprach einem feinabgestimmten pi0.5 auf RoboDojo, plant aber 13&ndash;18 Sekunden je Entscheidung gegen "
           "einige zehn Millisekunden beim dedizierten VLA. Kaliber: Episoden und Stunden werden nicht umgerechnet; das "
           "VLM-Backbone-Pretraining ist aus der roboterseitigen Rechnung ausgenommen; Dollar-Cloudwerte sind Dezember-2026-"
           "On-Demand- und Marketplace-Schätzungen; geschlossene Rechenleistung, Daten und Kosten sind nicht offengelegt; "
           "Benchmark-Suites sind nicht direkt vergleichbar. RMB7,1 zum Dollar; öffentlich-dokumentierte Analyse, keine "
           "Anlageberatung.")

KO_DECK = ("레퍼런스 7B VLA OpenVLA는 21,500 A100-시간 훈련, 2026년 12월 클라우드 임대 약 US$3만&ndash;7.5만입니다. "
           "로봇 측 동작 모델은 저렴하고, VLM 백본 인터넷 선학습·텔레오퍼레이션 데이터·프론티어 천 GPU "
           "클러스터가 실제 부담입니다. 오픈 베이스 0.45B~7B, 폐쇄 가중치 비공개.")
KO_EXCERPT = ("오픈 레퍼런스 VLA는 약 21,500 A100-시간(US$3만~7.5만 임대)에 훈련되지만, 이 비용에는 VLM 백본 "
              "선학습, 텔레오퍼레이션 에피소드, 프론티어 클러스터가 빠져 있습니다. 공개 체크포인트는 Octo 27M부터 "
              "SmolVLA 450M, OpenVLA 7B, pi0 3.3B, GR00T N1.7 3B까지, LingBot-VLA 4B는 실제 20,000시간을 씁니다. 폐쇄 "
              "라인(pi0.6/0.7, Gemini Robotics, Helix, 1X, Tesla)은 컴퓨팅·데이터를 공개하지 않습니다. 묶는 병목은 GPU "
              "시간이 아니라 데이터입니다.")
KO_ALT = "VLA 컴퓨팅 비용 분할: 한쪽 GPU 서버 랙, 다른쪽 로봇 암과 덱스터러스 핸드, 사이 데이터 흐름과 계층형 비용 노드, 중립 플랫 편집 삽화, 짙은 파랑·미색"
KO_NEWS = ("스탠퍼드 주도 레퍼런스 오픈 VLA OpenVLA는 7B 체크포인트를 A100 64장에서 14일, 배치 2048로 27 에포크, "
           "OpenX 에피소드 970k에 대해 약 21,500 A100-시간으로 훈련했습니다. 2026년 12월 클라우드 임대가 기준 이 "
           "로봇 측 런은 A100 최저가 US$1.39/시간 때 약 US$2.99만, 중간값 US$2.99 때 US$6.43만, 하이퍼스케일러 "
           "US$3.43 때 US$7.37만이며, 뒤단 VLM 백본의 인터넷 프리트레이닝은 제외됩니다. 오픈 가중치 스펙트럼은 "
           "Octo 27M/93M(OpenX 궤적 800k, MIT), SmolVLA 450M(LeRobot 481 데이터셋 에피소드 22.9K, Apache 2.0), OpenVLA "
           "7B, pi0 3.3B(PaliGemma 3B + 300M 동작 전문가; 텔레오퍼레이션 10,000+시간, 구성 7종, 태스크 68개), GR00T N1 "
           "2.2B(VLM 1.34B), GR00T N1.7 3B(실제 로봇 약 32K시간, 시뮬 8K시간, EgoScale 인간 영상 20K시간), GR00T 2(인간 "
           "에고 영상 402,730시간, UMI 핸드헬드 데모 10,184시간 2,897 태스크, 텔레오퍼레이션 23,500시간)입니다. 중국 "
           "오픈 릴리스는 안트그룹 LingBot-VLA 1.0(4B, 실세계 20,000시간, 양팔 구성 9종, 8-GPU 클러스터 261 "
           "samples/초), LingBot-VLA 2.0(정제 실제 로봇 60,000시간, 17브랜드 20구성, RTX 4090 130ms 미만), Xiaomi-"
           "Robotics-1(Apache 2.0, 5B 명칭 체크포인트)입니다. 폐쇄 라인은 컴퓨팅·데이터를 공개하지 않습니다: PI "
           "pi0.6(Recap RL)·pi0.7 5B, Google DeepMind Gemini Robotics 1/1.5/2, Figure Helix·2.5, 1X, Tesla. 자본 측면에서 "
           "즈위위안(Agibot)은 컴퓨팅을 소유가 아닌 임대로 쓰며, 훈련 용량이 NVIDIA H100 수천 장 등가입니다(공동대표 "
           "야오마오칭); 창업자 펑즈후이는 훈련 칩이 거의 1만 장에 이른다고 했고, 30% 하드웨어·70% 지능, 2026 상반기 "
           "매출 RMB 약 20억 근처입니다. 업계 추정은 천 GPU 클러스터 연 RMB1억~2억(US$1,410만~2,820만); 위안리링주 "
           "최고경영자 탕원빈은 RMB1억을 컴퓨팅에 쓰지 않았다면 모델을 훈련하지 말라고 했으며, VLA 데모 몇 개는 연 "
           "RMB3,000만~5,000만, 월드모델은 RMB1억 이상입니다. H100 정가는 카드당 US$2만~2.3만, 중국 이차 시세 한때 "
           "US$3만 이상, 리드 타임 수개월입니다. 2026년 9월 Figure AI는 NVIDIA 칩 최대 10만 장을 묶는 US$35억 계약을 "
           "맺고 옵션으로 US$60억까지 봅니다. 애플 HALO는 합성 클립 약 300시간·H100 250장 48시간으로 유니트리 G1 "
           "단일 태스크 91%를 달성했습니다. 인건비: 임베디드 AI 300명 기업 연 RMB3억; 일반 알고리즘 엔지니어 월 RMB5만 "
           "근처, 시니어 RL·월드모델·모션컨트롤 인재 연 RMB200만~300만; 유비텍 2026년 4월 임베디드 최고과학자는 "
           "RMB1,500만 시작, 최고 RMB1.24억입니다. 새 로봇·태스크 후훈련은 비교적 가볍습니다: OpenVLA는 8 A100에서 "
           "5~15시간, 데모 10~150개로 적응, LoRA는 파라미터 1.4%를 훈련합니다. 추론: OpenVLA 15GB bf16, RTX 4090 단일 "
           "약 6Hz; pi0 4090 50동작 청크 73ms, 최대 50Hz; GR00T N1 L40 16동작 청크 63.9ms; N1.7 약 16GB·27.9ms; LingBot "
           "2.0 130ms 미만. 2026 리뷰·증권가 문헌은 묶는 병목이 GPU 시간이 아니라 데이터라고 보고, LingBot는 3,000시간에서 "
           "20,000시간까지 성공률이 꾸준히 오르고 포화는 미보고입니다. 반대쪽은 GPT-6 Astra가 로봇 데이터 없이 보고된 "
           "시험에서 블록 쌓기 95%에 도달하고 RoboDojo에서 미세 조정 pi0.5에 맞섰지만, 의사결정당 13~18초를 계획하며 "
           "전용 VLA의 수십 밀리초와 다릅니다. 칼리버: 에피소드와 시간은 환산 불가; VLM 백본 인터넷 프리트레이닝은 "
           "로봇 측 장부에서 제외; 달러 클라우드 수치는 2026년 12월 온디맨드·마켓플레이스 추정; 폐쇄형 컴퓨팅·데이터·비용 "
           "미공개; 벤치마크 스위트는 직접 비교 불가. RMB7.1/달러; 공개 문서 기반 분석, 투자 자문 아니다.")


def read(rel):
    with open(os.path.join(ROOT, rel), "rb") as f:
        raw = f.read()
    crlf = b"\r\n" in raw
    return raw.decode("utf-8-sig").replace("\r\n", "\n"), crlf


def write(rel, text, crlf):
    data = text.encode("utf-8")
    if crlf:
        data = data.replace(b"\n", b"\r\n")
    with open(os.path.join(ROOT, rel), "wb") as f:
        f.write(data)


def insert_after(text, anchor, block):
    i = text.index(anchor)
    j = i + len(anchor)
    return text[:j] + block + text[j:]


def bump_home(path, card):
    t, crlf = read(path)
    assert SLUG not in t
    i = t.index('      <div class="insight-grid">\n')
    gi = i + len('      <div class="insight-grid">\n')
    a1 = t.index("<article", gi)
    a2s = t.index("<article", t.index("</article>", a1))
    a2e = t.index("</article>", a2s) + len("</article>")
    t = t[:gi] + card + "        " + t[a1:a2s] + t[a2e:]
    write(path, t, crlf)


# ------------------------------------------------------------------ EN articles.html
en_card = f"""
<article class="card">
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
          <p>{EN_DECK}</p>
          <div class="tag-row"><span class="tag blue">Models</span> <span class="tag amber">Compute</span></div>
        </article>
"""
t, crlf = read("articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', en_card)
write("articles.html", t, crlf)
print("en articles ok")

# ------------------------------------------------------------------ EN news.html
en_news = f"""<article class="card news-item">
          <span class="news-date">Jan 2, 2027 &middot; Compute cost</span>
          <img class="product-photo" src="{IMG}" alt="{EN_ALT}" loading="lazy">
          <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
          <p>{EN_NEWS}</p>
          <div class="news-src">Source: arXiv &middot; model cards &middot; NVIDIA &middot; trade press &middot; brokerage notes &#8599;</div>
        </article>
"""
t, crlf = read("news.html")
assert SLUG not in t
i = t.index('<article class="card news-item">')
t = t[:i] + en_news + "\n        " + t[i:]
write("news.html", t, crlf)
print("en news ok")

# ------------------------------------------------------------------ EN homepage
en_c1 = f"""        <article class="insight-card">
          <a class="insight-media" href="{SLUG}.html" tabindex="-1" aria-hidden="true">
            <img src="{IMG}" alt="{EN_ALT}" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="{DATE}">2 January 2027</time><span class="meta-sep">&middot;</span><span>Models &amp; Compute</span></p>
            <h3><a href="{SLUG}.html">{EN_TITLE}</a></h3>
            <p class="insight-excerpt">{EN_EXCERPT}</p>
            <a class="insight-link" href="{SLUG}.html">Read the analysis <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
"""
bump_home("index.html", en_c1)
print("en homepage ok")

# ------------------------------------------------------------------ DE articles.html
de_card = f"""
<article class="card">
  <div class="tag-row"><span class="tag teal">Modelle &amp; Rechenleistung</span><span class="tag">2. Jan. 2027</span></div>
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_DECK}</p>
</article>
"""
t, crlf = read("de/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', de_card)
t = t.replace("<p>70 Artikel auf Deutsch", "<p>71 Artikel auf Deutsch")
write("de/articles.html", t, crlf)
print("de articles ok")

# ------------------------------------------------------------------ DE news.html
de_news = f"""<article class="card news-item">
  <span class="news-date">2. Jan. 2027 &middot; Rechenkosten</span>
  <img class="product-photo" src="../{IMG}" alt="{DE_ALT}" loading="lazy">
  <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
  <p>{DE_NEWS}</p>
  <div class="news-src">Quellen: arXiv &middot; Modellkarten &middot; NVIDIA &middot; Fachpresse &middot; Brokerage</div>
</article>
"""
t, crlf = read("de/news.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">', de_news)
write("de/news.html", t, crlf)
print("de news ok")

# ------------------------------------------------------------------ DE homepage
de_c1 = f"""        <article class="insight-card">
          <a class="insight-media" href="{SLUG}.html" tabindex="-1" aria-hidden="true">
            <img src="../{IMG}" alt="{DE_ALT}" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="{DATE}">2. Januar 2027</time><span class="meta-sep">&middot;</span><span>Modelle &amp; Rechenleistung</span></p>
            <h3><a href="{SLUG}.html">{DE_TITLE}</a></h3>
            <p class="insight-excerpt">{DE_EXCERPT}</p>
            <a class="insight-link" href="{SLUG}.html">Zur Analyse <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
"""
bump_home("de/index.html", de_c1)
print("de homepage ok")

# ------------------------------------------------------------------ KO articles.html
ko_card = f"""
<article class="card">
          <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
          <p>{KO_DECK}</p>
          <div class="tag-row"><span class="tag blue">모델</span> <span class="tag amber">2027.01.02</span></div>
        </article>
"""
t, crlf = read("ko/articles.html")
assert SLUG not in t
t = insert_after(t, '<div class="card-grid">\n', ko_card)
t = t.replace("137편의 글", "138편의 글")
write("ko/articles.html", t, crlf)
print("ko articles ok")

# ------------------------------------------------------------------ KO news.html
ko_news = f"""        <article class="news-item">
          <div class="news-date">2027-01-02</div>
          <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
          <p>{KO_NEWS}</p>
          <div class="news-src">출처: arXiv · 모델카드 · NVIDIA · 업계 매체 · 증권가 노트</div>
        </article>
"""
t, crlf = read("ko/news.html")
assert SLUG not in t
anchor = '      <div class="news-list">\n'
t = insert_after(t, anchor, ko_news)
write("ko/news.html", t, crlf)
print("ko news ok")

# ------------------------------------------------------------------ KO homepage
ko_c1 = f"""        <article class="insight-card">
          <a class="insight-media" href="{SLUG}.html" tabindex="-1" aria-hidden="true">
            <img src="../{IMG}" alt="{KO_ALT}" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="{DATE}">2027년 1월 2일</time><span class="meta-sep">&middot;</span><span>컴퓨팅·모델</span></p>
            <h3><a href="{SLUG}.html">{KO_TITLE}</a></h3>
            <p class="insight-excerpt">{KO_EXCERPT}</p>
            <a class="insight-link" href="{SLUG}.html">분석 읽기 <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
"""
bump_home("ko/index.html", ko_c1)
print("ko homepage ok")

# ------------------------------------------------------------------ sitemap
t, crlf = read("sitemap.xml")
assert SLUG not in t
urls = ""
for lg in ("", "de/", "ko/"):
    urls += f"""  <url>
    <loc>https://www.robotichina.com/{lg}{SLUG}.html</loc>
    <lastmod>{DATE}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
  </url>
"""
t = t.replace("</urlset>", urls + "</urlset>")
write("sitemap.xml", t, crlf)
print("sitemap ok")

# ------------------------------------------------------------------ feed
t, crlf = read("feed.xml")
assert SLUG not in t
item = f"""  <item>
    <title>{EN_TITLE}</title>
    <link>https://www.robotichina.com/{SLUG}.html</link>
    <guid isPermaLink="true">https://www.robotichina.com/{SLUG}.html</guid>
    <pubDate>{RSS}</pubDate>
    <description>OpenVLA trained its 7B VLA in 21,500 A100-hours (~US$30k&ndash;75k cloud rental), excluding the VLM backbone internet pretraining. Open bases run Octo 27M to GR00T N1.7 3B and LingBot 4B; closed tracks keep weights and data private. The binding constraint is data, not GPU hours; thousand-GPU clusters run RMB100&ndash;200m a year.</description>
    <media:content url="https://www.robotichina.com/{IMG}" medium="image"/>
  </item>
"""
anchor = '  <atom:link href="https://www.robotichina.com/feed.xml" rel="self" type="application/rss+xml"/>\n'
t = insert_after(t, anchor, item)
t = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>", f"<lastBuildDate>{RSS}</lastBuildDate>", t)
write("feed.xml", t, crlf)
print("feed ok")
