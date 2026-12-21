# -*- coding: utf-8 -*-
import io

p = r"D:\ObsidianVault\机器人精英圈\china-robotic-pause\_build\trim_article_desc.py"
s = io.open(p, encoding="utf-8").read()
rep = {
    "Galbot bets synthetic data plus a wheeled dual-arm platform can win retail and pharmacy first. The evidence is thin.":
        "Galbot bets synthetic data plus a wheeled dual-arm platform can win retail and pharmacy. The evidence is thin.",
    "China shipped most of the world's humanoid robots in 2025. The 7 companies leading the race — Unitree, AgiBot, UBTECH, Fourier, EngineAI, AI² Robotics and Booster.":
        "China shipped most of the world's humanoids in 2025. The 7 companies leading the race — Unitree, AgiBot, UBTECH, Fourier, EngineAI, AI² and Booster.",
    "The AirPods maker is positioning itself as the contract manufacturer of the humanoid era. Precision assembly is a real moat, but a thin-margin one at hundreds of units.":
        "The AirPods maker wants to be the contract manufacturer of the humanoid era. Assembly is a real moat, but a thin-margin one at hundreds of units.",
    "Zhang Wei (Will Zhang) left a tenured Ohio State post for SUSTech and founded LimX Dynamics, the Shenzhen humanoid and quadruped startup targeting 10,000+ deployed.":
        "Zhang Wei left a tenured Ohio State post for SUSTech and founded LimX Dynamics, the Shenzhen humanoid and quadruped startup targeting 10,000+ deployed.",
    "Max quadruped, TRX-Hand, the Tairos platform and Hy-Embodied open models make it the industry's titanium screw.":
        "Max quadruped, TRX-Hand, Tairos and Hy-Embodied open models make it the industry's titanium screw.",
}
for a, b in rep.items():
    assert a in s, a[:50]
    s = s.replace(a, b)
io.open(p, "w", encoding="utf-8", newline="").write(s)
print("patched", len(rep))
