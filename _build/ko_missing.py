# -*- coding: utf-8 -*-
import glob, os
root = '.'
skip = {'search.html'}
done = set(os.path.basename(f) for f in glob.glob('ko/*.html'))
missing = []
for f in sorted(glob.glob('*.html')):
    n = os.path.basename(f)
    if n in skip or n in done:
        continue
    missing.append(n)
print(len(missing))
for i in range(0, len(missing), 10):
    print(i + 1, '|', ', '.join(missing[i:i + 10]))