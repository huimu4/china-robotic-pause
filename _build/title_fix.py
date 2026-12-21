# -*- coding: utf-8 -*-
"""Bring long English <title> tags inside the visible SERP width.

24 article titles still carry the " | China Robotics Insider" suffix on top of a
full news-style headline, pushing them to 83-110 characters, so Google truncates
the headline itself. The suffix is redundant on a branded domain, so it goes;
six headlines that are still over 78 even without it get tightened. Two person
titles that were too short to say what the person is known for get a role label.

Usage: python _build/title_fix.py --dry | --write
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")
DRY = "--dry" in sys.argv
WRITE = "--write" in sys.argv
SKIP_DIRS = {"de", "ko", "database", "assets", ".git", "_build", ".preview"}
SUFFIX = " | China Robotics Insider"

TITLE = {
    "sanhua-valve-to-actuator.html": "Sanhua makes the valve in every AC unit. Now it wants every robot joint",
    "planetary-roller-screw.html": "The part that decides whether a humanoid can lift: planetary roller screws",
    "humanoids-in-factories.html": "The factory floor is the honest test: what China's humanoid pilots prove",
    "dexterous-hand-bom.html": "The hand is now a bill of materials: how China is repricing robot hands",
    "lingyi-meta-humanoid-odm.html": "Meta's robot body is sourced in Dongguan — but the order isn't signed yet",
    "luxshare-openai-ai-hardware.html": "OpenAI's first device is a donut, not a robot — Luxshare builds it",
    "person-zhou-jian.html": "Zhou Jian: UBTECH Founder and the Humanoid Order Book",
    "person-wang-tao.html": "Wang Tao: DJI Founder and the Drone Supply Chain He Built",
    "china-robots-youtube-influencers.html": "Rented Attention: How Chinese Robots Sell Themselves on Camera",
}


def get_title(s):
    m = re.search(r"<title>([^<]*)</title>", s)
    return html.unescape(m.group(1)).strip() if m else ""


rows = []
for p in sorted(ROOT.rglob("*.html")):
    rel = p.relative_to(ROOT)
    if rel.parts[0] in SKIP_DIRS:
        continue
    s = p.read_text(encoding="utf-8", errors="ignore")
    if 'http-equiv="refresh"' in s:
        continue
    t = get_title(s)
    name = str(rel).replace("\\", "/")
    if name in TITLE:
        new = TITLE[name]
    elif len(t) > 65 and t.endswith(SUFFIX):
        new = t[: -len(SUFFIX)].strip()
    else:
        continue
    if new != t:
        rows.append((name, t, new))

print("pages to change:", len(rows))
for n, o, w in rows:
    print("\n%-44s %d -> %d" % (n, len(o), len(w)))
    print("   " + w)

if WRITE:
    k = 0
    for name, old, new in rows:
        p = ROOT / name
        s = p.read_bytes().decode("utf-8")
        e = html.escape(new, quote=True)
        before = s
        s = re.sub(r"<title>[^<]*</title>", lambda m: "<title>" + e + "</title>", s, count=1)
        s = re.sub(r'(<meta property="og:title" content=")[^"]*(")',
                   lambda m: m.group(1) + e + m.group(2), s, count=1)
        s = re.sub(r'(<meta name="twitter:title" content=")[^"]*(")',
                   lambda m: m.group(1) + e + m.group(2), s, count=1)
        if s != before:
            p.write_bytes(s.encode("utf-8"))
            k += 1
    print("\nwritten:", k)
