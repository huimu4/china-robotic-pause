# -*- coding: utf-8 -*-
import os, re, io, sys
DE = r'D:\ObsidianVault\机器人精英圈\china-robotic-pause\de'
missing = {}
for n in os.listdir(DE):
    if not n.endswith('.html'):
        continue
    s = io.open(os.path.join(DE, n), encoding='utf-8').read()
    for h in re.findall(r'href="([^"#?]+\.html)"', s):
        p = os.path.normpath(os.path.join(DE, h))
        if not os.path.exists(p):
            missing.setdefault(h, set()).add(n)
for k, v in sorted(missing.items()):
    print(len(v), k, sorted(v)[:3])
print("total missing targets:", len(missing))