# -*- coding: utf-8 -*-
import re, glob, os
p = 'sitemap.xml'
c = open(p, encoding='utf-8').read()
have = set(re.findall(r'<loc>([^<]+)</loc>', c))
files = sorted(os.path.basename(f) for f in glob.glob('ko/person-*.html'))
add = []
for f in files:
    u = 'https://www.robotichina.com/ko/' + f
    if u in have:
        continue
    add.append('  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-13</lastmod>\n'
               '    <changefreq>monthly</changefreq>\n    <priority>0.6</priority>\n  </url>' % u)
c = c.replace('</urlset>', '\n'.join(add) + '\n</urlset>')
open(p, 'w', encoding='utf-8', newline='\n').write(c)
print('added', len(add), 'total', len(re.findall(r'<loc>', c)))