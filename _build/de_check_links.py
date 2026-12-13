# -*- coding: utf-8 -*-
"""Recursive link check for the German site (de/ including subdirectories)."""
import os, re, io
DE = r'D:\ObsidianVault\机器人精英圈\china-robotic-pause\de'
missing = {}
for root, dirs, files in os.walk(DE):
    for n in files:
        if not n.endswith('.html'):
            continue
        p = os.path.join(root, n)
        s = io.open(p, encoding='utf-8').read()
        for attr in ('href', 'src'):
            for h in re.findall(rf'{attr}="([^"#?]+)"', s):
                if re.match(r'^(https?:|mailto:|tel:|data:|//)', h):
                    continue
                t = os.path.normpath(os.path.join(root, h))
                if not os.path.exists(t):
                    rel = os.path.relpath(p, DE)
                    missing.setdefault((h, rel.split(os.sep)[0]), set()).add(rel)
for (h, top), where in sorted(missing.items())[:40]:
    print(len(where), h, sorted(where)[:2])
print('missing targets:', len(missing))