# -*- coding: utf-8 -*-
import os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bodies = {"en": "ipo-en.html", "de": "ipo-de.html", "ko": "ipo-ko.html"}
stops = {"en": "Sources and method", "de": "Quellen und Methode", "ko": "출처와 방법"}
for lg, fn in bodies.items():
    t = open(os.path.join(ROOT, "_build", "bodies", fn), encoding="utf-8").read()
    head = t.split("<h2>" + stops[lg])[0]
    head = re.sub(r"<[^>]+>", " ", head)
    head = html.unescape(head)
    toks = [x for x in re.split(r"\s+", head) if x]
    print(lg, len(toks), "tokens")
