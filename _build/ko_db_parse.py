# -*- coding: utf-8 -*-
"""Parse database/*.html into compact JSON for Korean rewriting.

Usage: python _build/ko_db_parse.py product-unitree-g1 company-unitree ... > out.json
       python _build/ko_db_parse.py --all-indexed > out.json
"""
import os, re, json, sys, html as H, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)


def txt(s):
    s = re.sub(r"<[^>]+>", "", s)
    s = H.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def parse(path):
    raw = open(path, encoding="utf-8").read()
    d = {}
    m = re.search(r"<title>(.*?)</title>", raw, re.S)
    d["slug"] = os.path.splitext(os.path.basename(path))[0]
    d["title"] = txt(m.group(1)) if m else ""
    m = re.search(r'<meta name="description" content="([^"]*)"', raw, re.S)
    d["desc"] = H.unescape(m.group(1)) if m else ""
    m = re.search(r'<span class="kicker">(.*?)</span>', raw, re.S)
    d["kicker"] = txt(m.group(1)) if m else ""
    m = re.search(r"<h1>(.*?)</h1>", raw, re.S)
    d["h1"] = txt(m.group(1)) if m else ""
    m = re.search(r'<section class="page-hero">.*?<p>(.*?)</p>', raw, re.S)
    d["lede"] = txt(m.group(1)) if m else ""
    d["chips"] = [txt(x) for x in re.findall(r'<span class="chip[^"]*">(.*?)</span>', raw, re.S)]
    m = re.search(r'<span class="p-cn">(.*?)</span>', raw, re.S)
    d["cn"] = txt(m.group(1)) if m else ""
    m = re.search(r'<h2>(.*?)</h2>', raw[raw.find('person-head'):], re.S) if 'person-head' in raw else None
    d["subtitle"] = txt(m.group(1)) if m else ""
    m = re.search(r'<p><a class="btn-primary"[^>]*href="([^"]+)"', raw)
    d["official"] = m.group(1) if m else ""
    m = re.search(r'<img src="([^"]+)" alt="([^"]*)"', raw)
    d["img"] = m.group(1) if m else ""
    d["img_alt"] = H.unescape(m.group(2)) if m else ""
    m = re.search(r'<figcaption>(.*?)</figcaption>', raw, re.S)
    d["fig"] = txt(m.group(1)) if m else ""

    prose_i = raw.find('<div class="prose"')
    body = raw[prose_i:] if prose_i > 0 else ""
    end = body.find("</main>")
    if end > 0:
        body = body[:end]
    secs = []
    parts = re.split(r"<h2>(.*?)</h2>", body)
    for i in range(1, len(parts), 2):
        head, chunk = txt(parts[i]), parts[i + 1]
        s = {"h2": head}
        tl = re.search(r'<ul class="timeline">(.*?)</ul>', chunk, re.S)
        tb = re.findall(r"<table.*?</table>", chunk, re.S)
        if tl:
            s["timeline"] = [txt(x) for x in re.findall(r"<li>(.*?)</li>", tl.group(1), re.S)]
        if tb:
            tables = []
            for t in tb:
                rows = []
                header = []
                for tr in re.findall(r"<tr>(.*?)</tr>", t, re.S):
                    ths = re.findall(r"<th[^>]*>(.*?)</th>", tr, re.S)
                    tds = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
                    if ths and not tds:
                        header = [txt(x) for x in ths]
                    elif ths and tds:
                        rows.append([txt(ths[0]), " ".join(txt(x) for x in tds)])
                    elif tds:
                        rows.append([txt(x) for x in tds])
                tables.append({"headers": header, "rows": rows})
            s["tables"] = tables
        ul = re.search(r"<ul>(.*?)</ul>", chunk, re.S)
        if ul and not tl:
            s["ul"] = [txt(x) for x in re.findall(r"<li>(.*?)</li>", ul.group(1), re.S)]
        for p in re.findall(r"<p>(.*?)</p>", chunk, re.S):
            s.setdefault("p", []).append(txt(p))
        secs.append(s)
    d["sections"] = secs
    return d


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--all-indexed":
        sm = open("sitemap.xml", encoding="utf-8").read()
        slugs = [re.sub(r".*/database/|\.html$", "", u) for u in re.findall(r"https://www\.robotichina\.com/database/[^<]+", sm)]
    else:
        slugs = args
    out = []
    for s in slugs:
        p = os.path.join("database", s + ".html")
        if os.path.exists(p):
            out.append(parse(p))
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)