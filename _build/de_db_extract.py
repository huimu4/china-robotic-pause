# -*- coding: utf-8 -*-
"""Dump structured data from English database company pages to JSON (German card pipeline)."""
import os, re, io, json, html

ROOT = r'D:\ObsidianVault\机器人精英圈\china-robotic-pause'
DB = os.path.join(ROOT, 'database')
out = {}

def clean(x):
    x = re.sub(r'<[^>]+>', '', x)
    x = html.unescape(x)
    return re.sub(r'\s+', ' ', x).strip()

for f in sorted(os.listdir(DB)):
    if not (f.startswith('company-') and f.endswith('.html')):
        continue
    s = io.open(os.path.join(DB, f), encoding='utf-8').read()
    slug = f[:-5]
    h1 = re.search(r'<h1>(.*?)</h1>', s, re.S)
    kicker = re.search(r'<span class="kicker">(.*?)</span>', s, re.S)
    lede = re.search(r'(?s)<h1>.*?</h1>\s*<p>(.*?)</p>', s)
    chips = re.findall(r'class="chip[^"]*">(.*?)</span>', s)
    cn = re.search(r'class="p-cn">(.*?)</span>', s, re.S)
    site = re.search(r'href="(https?://[^"]+)"[^>]*>Official site', s)
    img = re.search(r'class="p-figure".*?src="(.*?)"', s, re.S)
    facts = {}
    m = re.search(r'(?s)<h2>Key Facts</h2>\s*<table.*?</table>', s)
    if m:
        for tr in re.findall(r'(?s)<tr><th>(.*?)</th><td>(.*?)</td></tr>', m.group(0)):
            facts[clean(tr[0])] = clean(tr[1])
    snap = {}
    m2 = re.search(r'(?s)<h2>Data Snapshot</h2>\s*<table.*?</table>', s)
    if m2:
        for tr in re.findall(r'(?s)<tr><th>(.*?)</th><td>(.*?)</td></tr>', m2.group(0)):
            snap[clean(tr[0])] = clean(tr[1])
    ov = []
    m3 = re.search(r'(?s)<h2>Company Overview</h2>\s*<ul>(.*?)</ul>', s)
    if m3:
        ov = [clean(x) for x in re.findall(r'(?s)<li>(.*?)</li>', m3.group(1))]
    prods = []
    m4 = re.search(r'(?s)<h2>Products &amp; Specs</h2>(.*?)(?:<h2>|</div>)', s)
    if m4:
        prods = [clean(x) for x in re.findall(r'(?s)<li>(.*?)</li>', m4.group(1))]
    out[slug] = {
        "file": f, "name": clean(h1.group(1)) if h1 else "",
        "cn": clean(cn.group(1)) if cn else "",
        "sector": clean(kicker.group(1)) if kicker else "",
        "lede": clean(lede.group(1)) if lede else "",
        "chips": [clean(c) for c in chips],
        "site": site.group(1) if site else "",
        "img": img.group(1) if img else "",
        "facts": facts, "snap": snap, "overview": ov, "products": prods,
    }

p = os.path.join(ROOT, '_build', 'de_db_rest.json')
io.open(p, 'w', encoding='utf-8').write(json.dumps(out, ensure_ascii=False, indent=1))
print('companies:', len(out), 'with lede:', sum(1 for v in out.values() if v['lede']), 'with facts:', sum(1 for v in out.values() if v['facts']))