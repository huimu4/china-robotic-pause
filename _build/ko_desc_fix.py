# -*- coding: utf-8 -*-
"""Korean description on the export-control page ran to 187 characters; keep
the two sentences that carry the rule itself."""
import html
import re
from pathlib import Path

p = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause\ko\china-legged-robot-export-controls.html")
s = p.read_bytes().decode("utf-8")
m = re.search(r'<meta name="description" content="([^"]*)"', s)
old = html.unescape(m.group(1))
new = ("중국 상무부·해관총서는 2026년 63호 공고를 11월 30일 발표하고 12월 29일부터 시행한다. "
       "무겁고 빠르고 멀리 가는 다리형 로봇, 고토크 일체형 관절, 그리고 모든 다리형 로봇용 "
       "운영체제·시뮬레이션·학습·운동제어 기술이 허가 대상이다.")
print("old", len(old), "-> new", len(new))
e = html.escape(new, quote=True)
s = re.sub(r'(<meta name="description" content=")[^"]*(")',
           lambda mm: mm.group(1) + e + mm.group(2), s, count=1)
s = re.sub(r'("description":\s*")[^"\\]*(")',
           lambda mm: mm.group(1) + e + mm.group(2), s, count=1)
p.write_bytes(s.encode("utf-8"))
print("written")
