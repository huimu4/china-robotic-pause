# -*- coding: utf-8 -*-
"""Ten profiles still carried descriptions over 160 characters.

They are not template text - they are dense hand-written summaries that simply
run long, so they are shortened by hand rather than by a generic rule.
"""
import html
import re
from pathlib import Path

DB = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause\database")

NEW = {
    "company-ai2robotics.html": "AI²Robotics (智平方) is the Shenzhen humanoid startup founded by Purdue PhD and former XPeng/OPPO chief scientist Guo Yandong, valued at ~RMB 20B.",
    "company-beite.html": "Northern Precision (北特科技, SH:603009) is the Shanghai auto-parts maker building an RMB 1.85B Kunshan plant for humanoid roller screws and Optimus hands.",
    "company-green-harmonic.html": "Leaderdrive (绿的谐波, 688017.SH) makes LCS/LHS/LHD/LCD harmonic reducers, KGU humanoid joint modules and KAH/KAT rotary actuators for robot joints.",
    "company-hanyu.html": "Hanyu Group (汉宇集团, 300403) is the Jiangmen pump maker holding 36% of Tongchuan Technology, a harmonic reducer supplier to XPeng's IRON humanoid.",
    "company-kuka.html": "KUKA, Midea's wholly owned robot maker in Shunde, ranked No.2 in China's industrial-robot market in H1 2026 with a 9.7% share.",
    "company-noetix.html": "Noetix Robotics (松延动力) is the Beijing humanoid startup of Tsinghua dropout Jiang Zheyuan, maker of the N2 humanoid and the 9,998 RMB Bumi robot.",
    "company-robot-era.html": "Robot Era (星动纪元) is the Tsinghua-incubated humanoid startup of UC Berkeley PhD Chen Jianyu, backed by Sequoia, SF Express and Alibaba.",
    "company-sanhua.html": "Sanhua Robotics (三花智控, 002050.SZ) is Tesla Optimus' humanoid-actuator Tier-1 supplier, with specs and capacity compared against Harmonic Drive.",
    "company-topstar.html": "Topstar (拓斯达, 300607.SZ) is the first Guangdong robot company on ChiNext, with H1 2026 revenue of 1.29B CNY and robot business up 121.6%.",
    "company-tuopu.html": "Tuopu Group (拓普集团, 601689.SH) is Tesla Optimus' exclusive humanoid actuator Tier-1, with 300K units a year of capacity and a Mexico plant.",
}

n = 0
for name, desc in NEW.items():
    p = DB / name
    if not p.exists():
        print("missing:", name)
        continue
    if len(desc) > 158:
        print("still long (%d): %s" % (len(desc), name))
    s = p.read_bytes().decode("utf-8")
    e = html.escape(desc, quote=True)
    s, a = re.subn(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), s, count=1)
    s, b = re.subn(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), s, count=1)
    s, c = re.subn(r'("description":\s*")[^"\\]*(")', lambda m: m.group(1) + e + m.group(2), s, count=1)
    p.write_bytes(s.encode("utf-8"))
    n += 1

print("rewritten:", n)
