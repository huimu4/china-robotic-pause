# -*- coding: utf-8 -*-
import os, re, json, sys, glob
from html.parser import HTMLParser

KO = r"D:\ObsidianVault\机器人精英圈\china-robotic-pause\ko"

class Bal(HTMLParser):
    VOID = {"area","base","br","col","embed","hr","img","input","link","meta","param","source","track","wbr"}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.errors = []
    def handle_starttag(self, tag, attrs):
        if tag not in self.VOID:
            self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        if not self.stack:
            self.errors.append(f"extra </{tag}>")
            return
        if self.stack[-1] == tag:
            self.stack.pop()
        else:
            if tag in self.stack:
                while self.stack and self.stack[-1] != tag:
                    self.errors.append(f"unclosed <{self.stack.pop()}>")
                self.stack.pop()
            else:
                self.errors.append(f"stray </{tag}>")

bad = 0
files = sorted(glob.glob(os.path.join(KO, "*.html")))
for p in files:
    t = open(p, encoding="utf-8").read()
    b = Bal(); b.feed(t)
    errs = list(b.errors) + [f"unclosed <{x}>" for x in b.stack]
    # json-ld
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try:
            json.loads(m.group(1))
        except Exception as e:
            errs.append("JSONLD " + str(e)[:60])
    # internal links
    for m in re.finditer(r'href="([^"#]+\.html)"', t):
        href = m.group(1)
        if href.startswith("http"):
            continue
        tgt = os.path.normpath(os.path.join(KO, href))
        if not os.path.exists(tgt):
            errs.append("missing " + href)
    if errs:
        bad += 1
        print(os.path.basename(p), "->", "; ".join(errs[:6]))
print(f"checked {len(files)} files, {bad} with issues")