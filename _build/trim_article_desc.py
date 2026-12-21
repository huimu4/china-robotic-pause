# -*- coding: utf-8 -*-
"""Bring every English page description inside the ~158-character SERP window.

Page descriptions outside database/ were written by hand and often run 200-400
characters, so Google truncates them mid-fact. This keeps the opening sentences
and drops the rest, cutting on a sentence boundary; a single overlong sentence is
cut at a semicolon or comma above 90 characters so it never ends mid-clause.

Also repairs three person pages whose description was clipped to "The" by an
earlier generator (it stopped at the first double quote).

Usage: python _build/trim_article_desc.py --dry | --write
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")
DRY = "--dry" in sys.argv
WRITE = "--write" in sys.argv
SKIP_DIRS = {"de", "ko", "database", "assets", ".git", "_build", ".preview"}

LIMIT = 158

# hand-written replacements for descriptions that were clipped or missing
FIX = {
    "person-peng-zhihui.html": "The Huawei \"genius\" who turned a 2-million-yuan salary offer into one of China's hottest robotics startups, as co-founder of AgiBot.",
    "person-zeng-fangqin.html": "The \"Apple supply-chain queen\" who started at 41 in a rented workshop and now aims to be a top-3 robotics hardware maker, as Lingyi iTech chairwoman.",
    "person-shao-tianlan.html": "Tsinghua and TU Munich engineer building the eyes and brains of industrial robots, as founder of Mech-Mind.",
    "person-wang-tao.html": "The reluctant genius whose crashed graduation project became DJI, the company that defined the global drone market.",
    # clauses the mechanical cut left dangling on a preposition
    "china-legged-robot-export-controls.html": "China's Announcement No. 63, effective Dec 29 2026, requires export licences for heavy, fast or long-range legged robots and high-torque joints.",
    "china-loona-robot-pet-playbook.html": "KEYi Tech (now Loona Inc.) turned a Beijing startup into China's most successful consumer-robot exporter, with ClicBot and Loona shipping worldwide.",
    "integrated-joint-module.html": "Motor, reducer, encoder, brake and driver in one cylinder. Integrated joint modules turn humanoids from a manufacturing problem into a supply-chain one.",
    "planetary-roller-screw.html": "Linear joints need a screw that survives millions of cycles. Planetary roller screws do the job, but the thread grinding behind them is the hard part.",
    "sanhua-valve-to-actuator.html": "A thermal-management supplier with a 40-year habit of making cheap precision parts at volume is now shipping actuators for humanoid joints.",
}

# pages where the opening sentence is setup and the data sits in sentence two,
# so a mechanical cut would throw the hook away
HAND = {
    "agibot-vs-unitree-humanoid-showdown.html": "AgiBot shipped ~9,700 humanoids in H1 2026 (43% global share) on ~RMB 2B revenue; Unitree ~7,000 (31%). The two business models compared.",
    "china-3d-vision-suppliers-vs-realsense-photoneo.html": "How Orbbec (>70% China service-robot share, inside AgiBot and Unitree) and Mech-Mind (29,000 deployments) compare with RealSense and Photoneo.",
    "china-automakers-humanoid-robots.html": "Fourteen Chinese automakers run humanoid programs. Chery has 3,000 deliveries, GAC 63,000 km of patrol data, XPeng a pilot line and a $6.3bn robot unit.",
    "china-eda.html": "Empyrean, Primarius and X-Epic have credible point tools. The gap is the integrated RTL-to-GDS flow, and the ecosystem habits built around it.",
    "china-frameless-torque-motor-suppliers.html": "Frameless torque motors power every humanoid joint. Inovance holds 50%+ of China's market and Kinco hits 18.3 Nm/kg — the suppliers breaking the West's grip.",
    "china-harmonic-drive-suppliers.html": "The complete guide to China's harmonic reducer makers — Leaderdrive, Laifual, Haozhi — who supplies whom, and how they stack up against Japan.",
    "china-humanoid-actuator-suppliers.html": "Actuators are 40-56% of a humanoid's BOM. Tuopu, Sanhua and Zhongda Leader now own the muscle — Tesla's $685M Sanhua order, price parity, specs.",
    "china-humanoid-robot-policy-fund.html": "Beijing, Shanghai and Shenzhen are pouring hundreds of billions into humanoids — national funds, industrial parks and supply-chain mandates, mapped.",
    "china-robotics-week-dec-11-15.html": "Seres launched AIROB, Songyan shipped a bionic human, Striding AI open-sourced a 0.89-second control loop: five days that moved China from demos to delivery.",
    "galbot-synthetic-data.html": "Most Chinese humanoids chase factory pilots. Galbot bets synthetic data plus a wheeled dual-arm platform can win retail and pharmacy. The evidence is thin.",
    "humanoid-robot-race.html": "China shipped most of the world's humanoids in 2025. The 7 companies leading the race — Unitree, AgiBot, UBTECH, Fourier, EngineAI, AI² and Booster.",
    "luxshare-openai-ai-hardware.html": "Supply chains put Luxshare behind OpenAI's screenless AI companion — final assembly and core parts. The reveal slipped to 2027 and no humanoid order exists.",
    "luxshare-robot-odm.html": "The AirPods maker wants to be the contract manufacturer of the humanoid era. Assembly is a real moat, but a thin-margin one at hundreds of units.",
    "person-gao-jiyang.html": "Gao Jiyang, born 1992, left Waymo and Momenta to found Galaxea AI (星海图), a Tsinghua/USC-rooted embodied AI unicorn valued in the billions within 18 months.",
    "person-jiang-zheyuan.html": "Jiang Zheyuan, born 1998, quit Tsinghua's PhD to found Noetix Robotics (松延动力) — the N2 humanoid that won the Beijing half-marathon, and the 9,998-yuan Bumi.",
    "person-wang-he.html": "He Wang (王鹤) is the Stanford PhD and Peking University professor who founded Galbot (银河通用), one of China's best-funded embodied AI startups at 7B+ RMB raised.",
    "person-zhang-wei.html": "Zhang Wei left a tenured Ohio State post for SUSTech and founded LimX Dynamics, the Shenzhen humanoid and quadruped startup targeting 10,000+ deployed.",
    "tencent-robotics-fullstack-2026.html": "Tencent Robotics X builds no humanoid of its own: Max quadruped, TRX-Hand, Tairos and Hy-Embodied open models make it the industry's titanium screw.",
    "unitree-go2-specs.html": "Every Unitree Go2 spec that matters — size, weight, 12 DOF, 45 N·m joints, 4D LiDAR L2, speed, payload, battery and price, explained for 2026.",
}


def meta_get(s, attr, key):
    m = re.search(r'<meta %s="%s" content="([^"]*)"' % (attr, re.escape(key)), s)
    return html.unescape(m.group(1)).strip() if m else ""


def cut_piece(s, room):
    """Cut one sentence down to `room` characters, on a clause boundary."""
    cut = s[:room]
    for sep in ("; ", " — ", ", "):
        i = cut.rfind(sep)
        if i > 45:
            cut = s[:i]
            break
    else:
        i = cut.rfind(" ")
        cut = s[:i] if i > 45 else cut
    cut = cut.rstrip(" ,;:—-")
    # never leave a bracket open
    while cut.count("(") > cut.count(")") and "(" in cut:
        cut = cut[:cut.rfind("(")].rstrip(" ,;:—-")
        if len(cut) < 40:
            return ""
    return cut + "."


def shorten(text, limit=LIMIT):
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    sents = [x for x in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9(\"“])", text) if x]
    out = ""
    for s in sents:
        if len(out) + len(s) + (1 if out else 0) <= limit:
            out = (out + " " + s).strip()
        else:
            room = limit - len(out) - (1 if out else 0)
            if room >= 55:
                piece = cut_piece(s, room)
                if piece:
                    out = (out + " " + piece).strip() if out else piece
            break
    return out if out else cut_piece(text, limit)


rows = []
for p in sorted(ROOT.rglob("*.html")):
    rel = p.relative_to(ROOT)
    if rel.parts[0] in SKIP_DIRS:
        continue
    s = p.read_text(encoding="utf-8", errors="ignore")
    if 'http-equiv="refresh"' in s:
        continue
    d = meta_get(s, "name", "description")
    name = str(rel).replace("\\", "/")
    if name in FIX or name in HAND:
        target = FIX.get(name) or HAND[name]
        if target != d:
            rows.append({"name": name, "old": d, "new": target,
                         "why": "repair" if name in FIX else "rewrite"})
    elif len(d) > LIMIT:
        rows.append({"name": name, "old": d, "new": shorten(d), "why": "trim"})

print("pages to change:", len(rows))
for r in rows:
    print("\n%-52s [%d -> %d] %s" % (r["name"], len(r["old"]), len(r["new"]), r["why"]))
    print("   NEW: %s" % r["new"])

if WRITE:
    n = 0
    for r in rows:
        p = ROOT / r["name"]
        s = p.read_bytes().decode("utf-8")
        e = html.escape(r["new"], quote=True)
        before = s
        for attr, key in (("name", "description"), ("property", "og:description"), ("name", "twitter:description")):
            s = re.sub(r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(key)),
                       lambda m: m.group(1) + e + m.group(2), s, count=1)
        s = re.sub(r'("description":\s*")[^"\\]*(")',
                   lambda m: m.group(1) + e + m.group(2), s, count=1)
        if s != before:
            p.write_bytes(s.encode("utf-8"))
            n += 1
    print("\nwritten:", n)
