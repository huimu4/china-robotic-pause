#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""link_check.py — 扫描站内相对链接，报告指向不存在文件的 href。"""
import pathlib, re, sys
from urllib.parse import unquote

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "_build", "node_modules", ".preview"}
HREF = re.compile(r'(?:href|src)="([^"]+)"')

def main():
    missing = {}
    files = [p for p in ROOT.rglob("*.html")
             if not any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts)]
    for p in files:
        txt = p.read_text(encoding="utf-8", errors="ignore")
        for raw in HREF.findall(txt):
            if raw.startswith(("http://", "https://", "mailto:", "tel:", "#", "data:", "javascript:")):
                continue
            target = raw.split("#")[0].split("?")[0]
            if not target:
                continue
            if target.endswith("/"):
                target += "index.html"
            fp = (p.parent / unquote(target)).resolve()
            if not fp.exists():
                missing.setdefault(raw, []).append(str(p.relative_to(ROOT)))

    total = sum(len(v) for v in missing.values())
    print(f"pages scanned: {len(files)} | broken link targets: {len(missing)} | occurrences: {total}")
    for href, srcs in sorted(missing.items(), key=lambda kv: -len(kv[1]))[:40]:
        print(f"  {href}  <- {len(srcs)} page(s), e.g. {srcs[0]}")

if __name__ == "__main__":
    main()
