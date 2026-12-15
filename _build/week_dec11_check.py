# -*- coding: utf-8 -*-
import re, os
root = r'D:\ObsidianVault\机器人精英圈\china-robotic-pause'
for lang in ('', 'de', 'ko'):
    p = os.path.join(root, lang, 'china-robotics-week-dec-11-15.html')
    s = open(p, encoding='utf-8').read()
    links = {l for l in re.findall(r'(?:href|src)="([^"#:]+)"', s) if not l.startswith('//')}
    miss = [l for l in sorted(links) if not os.path.exists(os.path.join(root, lang, l))]
    print(lang or 'en', 'links', len(links), 'missing', miss)