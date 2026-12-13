# -*- coding: utf-8 -*-
import os, re, io, sys
sys.path.insert(0, r'D:\ObsidianVault\机器人精英圈\china-robotic-pause\_build')
import de_companies as D

DB = r'D:\ObsidianVault\机器人精英圈\china-robotic-pause\database'
idx = {}
for f in os.listdir(DB):
    if f.startswith('company-') and f.endswith('.html'):
        h = io.open(os.path.join(DB, f), encoding='utf-8', errors='ignore').read(4000)
        t = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S)
        if t:
            nm = re.sub(r'<[^>]+>', '', t.group(1)).strip()
            idx[nm.lower()] = f
for sec, (_, _, _, items) in D.DATA.items():
    print('##', sec)
    for it in items:
        nm = it[0]
        hit = idx.get(nm.lower())
        if not hit:
            cand = [v for k, v in idx.items() if nm.lower().split()[0] in k]
            hit = cand[0] if len(cand) == 1 else None
        print(('OK ' if hit else 'MISS'), nm, '->', hit or '')