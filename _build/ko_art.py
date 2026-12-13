# -*- coding: utf-8 -*-
"""Helpers for Korean article pages (batch 4+)."""
import os
import ko_site
from ko_site import nugget, ul, related


def table(headers, rows):
    th = "".join("<th>%s</th>" % h for h in headers)
    tr = "".join("<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>" for r in rows)
    return ('<div class="table-wrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
            % (th, tr))


def faq(items):
    out = ["<h2>자주 묻는 질문</h2>"]
    for q, a in items:
        out.append("<h3>%s</h3>\n<p>%s</p>" % (q, a))
    return "\n".join(out)


def sources(items):
    return "<h2>출처</h2>\n" + ul(items)


def art(slug, title, desc, kicker, h1, lede, body, published, extra_body=""):
    return ko_site.render(slug, title, desc, kicker, h1, lede, body + "\n" + extra_body,
                          published, schema="Article")


def redirect(slug, target):
    html = """<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <title>페이지 이동</title>
  <link rel="canonical" href="https://www.robotichina.com/ko/%s">
  <meta http-equiv="refresh" content="0; url=%s">
  <meta name="robots" content="noindex,follow">
</head>
<body>
  <p>이 페이지는 <a href="%s">새 주소</a>로 이동했습니다.</p>
</body>
</html>
""" % (target, target, target)
    path = os.path.join(ko_site.KO, slug)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", slug, len(html.encode("utf-8")), "bytes")