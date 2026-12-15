# -*- coding: utf-8 -*-
import re, os, sys
root = r'D:\ObsidianVault\机器人精英圈\china-robotic-pause'
slug = sys.argv[1] if len(sys.argv) > 1 else 'lingyi-meta-humanoid-odm.html'
for lang in ('', 'de', 'ko'):
    p = os.path.join(root, lang, slug)
    s = open(p, encoding='utf-8').read()
    links = {l for l in re.findall(r'(?:href|src)="([^"#:]+)"', s) if not l.startswith('//')}
    miss = [l for l in sorted(links) if not os.path.exists(os.path.join(root, lang, l))]
    print(lang or 'en', 'bytes', len(s.encode()), 'links', len(links), 'missing', miss,
          'h2', s.count('<h2'), 'divs', s.count('<div'), s.count('</div>'),
          'img', s.count('<img'))