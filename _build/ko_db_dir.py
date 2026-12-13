# -*- coding: utf-8 -*-
"""Append a full A-Z index of the 255 Korean company cards to ko/database/companies-directory.html."""
import json, os, io, re, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
meta = json.load(open(os.path.join(ROOT, "_build", "db_rest.json"), encoding="utf-8"))
rows = []
for d in meta:
    slug = d.get("slug", "")
    if not slug:
        continue
    path = os.path.join(ROOT, "ko", "database", slug + ".html")
    if not os.path.exists(path):
        continue
    h1 = (d.get("h1") or "").strip()
    if not h1:
        continue
    cn = (d.get("cn") or "").strip()
    if h1.lower().startswith("zw motion"):
        h1 = "ZW Motion"
    rows.append((h1, cn, slug))

rows.sort(key=lambda r: r[0].lower())
groups = collections.OrderedDict()
for h1, cn, slug in rows:
    k = h1[0].upper()
    if not k.isalpha():
        k = "0-9"
    groups.setdefault(k, []).append((h1, cn, slug))

out = []
out.append('        <div class="callout" style="margin-top:2rem;">')
out.append('          <p>아래는 한국어로 옮긴 기업 카드 <strong>%d개</strong>의 전체 목록입니다. 영문 데이터베이스에는 290개 카드가 있으며, 그중 색인 대상 32곳은 위에 상세 프로필로 정리했습니다.</p>' % len(rows))
out.append('        </div>')
out.append('      </div>')
out.append('    </div>')
out.append('  </section>')
out.append('')
out.append('  <section class="section" id="all-cards">')
out.append('    <div class="container">')
out.append('      <h2>전체 기업 카드 A–Z</h2>')
out.append('      <p>창업 연도와 관계없이 브랜드명 알파벳 순으로 정렬했습니다. 각 카드에는 본사, 주력 분야, 제품·스펙, 주요 고객과 원문 링크가 담겨 있습니다.</p>')
for k, items in groups.items():
    out.append('      <h3>%s</h3>' % k)
    out.append('      <ul class="dir-list">')
    for h1, cn, slug in items:
        label = "%s (%s)" % (h1, cn) if cn else h1
        out.append('        <li><a href="%s.html">%s</a></li>' % (slug, label))
    out.append('      </ul>')
out.append('    </div>')
out.append('  </section>')

# remove the old closing of the previous section block, we already closed it above
p = os.path.join(ROOT, "ko", "database", "companies-directory.html")
s = io.open(p, encoding="utf-8").read()
start = s.index('        <div class="callout" style="margin-top:2rem;">')
end = s.index('  </section>\n</main>')
new = s[:start] + "\n".join(out) + "\n</main>" + s[end + len('  </section>\n</main>'):]
io.open(p, "w", encoding="utf-8", newline="\n").write(new)
print("indexed", len(rows), "cards in", len(groups), "letter groups")