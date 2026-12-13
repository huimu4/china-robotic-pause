# -*- coding: utf-8 -*-
"""Print a compact TSV of remaining company cards for manual Korean writing."""
import json, sys

d = json.load(open("_build/db_rest.json", encoding="utf-8"))
start = int(sys.argv[1]) if len(sys.argv) > 1 else 0
end = int(sys.argv[2]) if len(sys.argv) > 2 else len(d)

for x in d[start:end]:
    facts = {}
    prods, custs = [], []
    for s in x["sections"]:
        if s["h2"] == "Key Facts":
            for t in s.get("tables", []):
                for r in t["rows"]:
                    if len(r) == 2:
                        facts[r[0]] = r[1]
        if s["h2"] == "Products & Specs":
            prods = s.get("ul", [])
        if s["h2"] == "Key Customers & Applications":
            custs = s.get("ul", [])
    print(" | ".join([
        x["slug"],
        x["h1"],
        x["cn"],
        facts.get("Headquarters", ""),
        facts.get("Listing", ""),
        facts.get("Focus", ""),
        "; ".join(prods),
        "; ".join(custs),
        x["official"],
        x["lede"],
    ]))