# -*- coding: utf-8 -*-
import os, re, io
ROOT = r'D:\ObsidianVault\机器人精英圈\china-robotic-pause'
DE = os.path.join(ROOT, 'de')
SITE = 'https://www.robotichina.com/de/'
sm_path = os.path.join(ROOT, 'sitemap.xml')
sm = io.open(sm_path, encoding='utf-8').read()
have = set(re.findall(r'<loc>([^<]+)</loc>', sm))
files = []
for n in sorted(os.listdir(DE)):
    if n.endswith('.html'):
        files.append(n)
files += ['database/index.html', 'database/companies-directory.html']
files = [f.replace('\\', '/') for f in files]
added = []
for f in files:
    u = SITE + f
    if u in have:
        continue
    pri = '0.8' if f in ('index.html',) else ('0.6' if f.startswith('person-') else '0.7')
    added.append(f"""  <url>
    <loc>{u}</loc>
    <lastmod>2026-12-13</lastmod>
    <changefreq>monthly</changefreq>
    <priority>{pri}</priority>
  </url>
""")
if added:
    sm = sm.replace('</urlset>', ''.join(added) + '</urlset>')
    io.open(sm_path, 'w', encoding='utf-8', newline='\n').write(sm)
print('added', len(added), 'now', sm.count('<loc>'))