# -*- coding: utf-8 -*-
import json, os, re
d = json.load(open(r'_build/de_db_rest.json', encoding='utf-8'))
done = set()
for f in os.listdir(r'de/database'):
    if f.startswith('company-'):
        h = open('de/database/' + f, encoding='utf-8').read()
        m = re.search(r'Chinesischer Name</th><td>([^<]+)</td>', h)
        if m:
            done.add(m.group(1).strip())
rest = [(k, v) for k, v in d.items()
        if k not in {x[:-5] for x in os.listdir(r'de/database') if x.startswith('company-')}
        and v['lede']]
dups = [(k, v['name'], v['cn']) for k, v in rest if v['cn'] in done]
print('done names', len(done), 'rest', len(rest), 'dups', len(dups))
for x in dups:
    print(x)