# -*- coding: utf-8 -*-
"""Validate ko/database/*.html: tag balance, relative links, images, JSON-LD."""
import os, re, json, glob, html as H
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.err = [], []
        self.hrefs, self.srcs = [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and a.get("href"):
            self.hrefs.append(a["href"])
        if tag == "img" and a.get("src"):
            self.srcs.append(a["src"])
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            self.err.append("extra </%s>" % tag)
        elif self.stack[-1] == tag:
            self.stack.pop()
        else:
            self.err.append("mismatch </%s> vs <%s>" % (tag, self.stack[-1]))


bad = 0
for p in sorted(glob.glob("ko/database/*.html")):
    t = open(p, encoding="utf-8").read()
    par = P()
    par.feed(t)
    issues = list(par.err)
    if par.stack:
        issues.append("unclosed " + ",".join(par.stack))
    for h in par.hrefs:
        if h.startswith(("http", "mailto", "#")):
            continue
        target = os.path.normpath(os.path.join(os.path.dirname(p), h.split("#")[0].split("?")[0]))
        if not os.path.exists(target):
            issues.append("missing link " + h)
    for s in par.srcs:
        target = os.path.normpath(os.path.join(os.path.dirname(p), s))
        if not os.path.exists(target):
            issues.append("missing img " + s)
    for m in re.findall(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', t, re.S):
        try:
            json.loads(H.unescape(m))
        except Exception as e:
            issues.append("bad json-ld %s" % e)
    if "None" in t:
        issues.append("literal None")
    if "data/products/.webp" in t:
        issues.append("empty img path")
    if issues:
        bad += 1
        print(p, "->", "; ".join(issues[:6]))
print("checked", len(glob.glob("ko/database/*.html")), "files,", bad, "with issues")