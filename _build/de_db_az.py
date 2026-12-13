# -*- coding: utf-8 -*-
"""A–Z index of all German company cards inside the German directory page."""
import os, io, json, re, html
ROOT = r'D:\ObsidianVault\机器人精英圈\china-robotic-pause'
DE = os.path.join(ROOT, 'de')
DB = os.path.join(DE, 'database')
meta = json.load(open(os.path.join(ROOT, '_build', 'de_db_rest.json'), encoding='utf-8'))
items = []
for f in sorted(os.listdir(DB)):
    if f.startswith('company-') and f.endswith('.html'):
        slug = f[:-5]
        name = meta.get(slug, {}).get('name') or slug.replace('company-', '')
        items.append((name, f))
items.sort(key=lambda x: x[0].lower())
groups = {}
for name, f in items:
    groups.setdefault(name[0].upper(), []).append((name, f))
parts = []
for letter in sorted(groups):
    links = " · ".join(f'<a href="{f}">{html.escape(n)}</a>' for n, f in groups[letter])
    parts.append(f'<p><strong>{letter}</strong> — {links}</p>')
block = f"""
<h2>Alle deutschen Profile A–Z</h2>
<p>{len(items)} Firmenprofile auf Deutsch, alphabetisch. Die vollständigen englischen Profile mit Finanzdaten und Lieferkette sind jeweils verlinkt.</p>
{''.join(parts)}
"""
p = os.path.join(DB, 'companies-directory.html')
s = io.open(p, encoding='utf-8').read()
if 'Alle deutschen Profile A–Z' in s:
    s = re.sub(r'(?s)<h2>Alle deutschen Profile A–Z</h2>.*?(?=</div>\s*</div>\s*</section>)', block, s)
else:
    s = s.replace('<p>Zur <a href="../companies.html">Unternehmensübersicht', block + '\n<p>Zur <a href="../companies.html">Unternehmensübersicht')
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('A–Z added:', len(items))