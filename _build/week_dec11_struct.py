# -*- coding: utf-8 -*-
import os, re
root = r'D:\ObsidianVault\机器人精英圈\china-robotic-pause'
for lang in ('', 'de', 'ko'):
    p = os.path.join(root, lang, 'china-robotics-week-dec-11-15.html')
    s = open(p, encoding='utf-8').read()
    print(lang or 'en', 'h2', s.count('<h2'), 'h3', s.count('<h3'),
          'divs', s.count('<div'), s.count('</div>'),
          'sections', s.count('<section'), s.count('</section>'),
          'img', s.count('<img'),
          'ends', s.strip()[-30:].replace('\n', ' '))