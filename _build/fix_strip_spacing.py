#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fix_strip_spacing.py — 收紧 Insights 页新闻入口带与卡片网格之间的空白。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

OLD_OPEN = '<section class="section" style="padding-bottom:0;">'
NEW_OPEN = '<section class="section" style="padding:40px 0 0;">'

OLD_TAIL = """        </a>
      </div>
    </div>
  </section>

  <section class="section">"""

NEW_TAIL = """        </a>
      </div>
    </div>
  </section>

  <section class="section" style="padding-top:32px;">"""

for rel in ("articles.html", "de/articles.html", "ko/articles.html"):
    p = ROOT / rel
    txt = p.read_text(encoding="utf-8")
    n1 = txt.count(OLD_OPEN)
    n2 = txt.count(OLD_TAIL)
    if n1 != 1 or n2 != 1:
        print(f"[{rel}] anchors: open={n1} tail={n2} — skipped")
        continue
    txt = txt.replace(OLD_OPEN, NEW_OPEN, 1).replace(OLD_TAIL, NEW_TAIL, 1)
    p.write_text(txt, encoding="utf-8")
    print(f"[{rel}] spacing tightened")
