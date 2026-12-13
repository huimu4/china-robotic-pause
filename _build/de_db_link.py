# -*- coding: utf-8 -*-
"""Point the German directory at German cards where they exist; add cards to sitemap."""
import os, re, io
ROOT = r'D:\ObsidianVault\机器人精英圈\china-robotic-pause'
DE = os.path.join(ROOT, 'de')
DB = os.path.join(DE, 'database')
p = os.path.join(DB, 'companies-directory.html')
s = io.open(p, encoding='utf-8').read()
n = 0
for f in os.listdir(DB):
    if f.startswith('company-') and f.endswith('.html'):
        en = f'../../database/{f}'
        if f'href="{en}"' in s:
            s = s.replace(f'href="{en}"', f'href="{f}"').replace('Vollprofil (EN)', 'Vollprofil (DE)')
            n += 1
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('directory relinked to DE:', n)

sm_path = os.path.join(ROOT, 'sitemap.xml')
sm = io.open(sm_path, encoding='utf-8').read()
have = set(re.findall(r'<loc>([^<]+)</loc>', sm))
added = []
for f in sorted(os.listdir(DB)):
    if f.startswith('company-') and f.endswith('.html'):
        u = f'https://www.robotichina.com/de/database/{f}'
        if u not in have:
            added.append(f"""  <url>
    <loc>{u}</loc>
    <lastmod>2026-12-13</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.5</priority>
  </url>
""")
if added:
    sm = sm.replace('</urlset>', ''.join(added) + '</urlset>')
    io.open(sm_path, 'w', encoding='utf-8', newline='\n').write(sm)
print('sitemap added', len(added), 'total', sm.count('<loc>'))