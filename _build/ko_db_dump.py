# -*- coding: utf-8 -*-
"""Dump parsed JSON for English company pages that have no Korean version yet."""
import os, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ko_db_parse import parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

out = []
for p in sorted(glob.glob("database/company-*.html")):
    name = os.path.basename(p)
    if os.path.exists(os.path.join("ko", "database", name)):
        continue
    out.append(parse(p))

json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
print("\n# count:", len(out), file=sys.stderr)