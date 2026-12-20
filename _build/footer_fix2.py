# -*- coding: utf-8 -*-
"""第二轮页脚修复：
1) 单行精简页脚只缺 Sitemap，补一条；
2) 完全没有 <footer> 的页面，从同目录（或语言根）donor 复制一份页脚插入 </body> 前。
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = ('_build', '.preview', 'node_modules', '.git')

LANG_SITEMAP = {'en': 'Sitemap', 'de': 'Sitemap', 'ko': '사이트맵'}


def lang_of(rel):
    p = rel.replace('\\', '/')
    if p.startswith('de/'):
        return 'de'
    if p.startswith('ko/'):
        return 'ko'
    return 'en'


def prefixes(rel):
    p = rel.replace('\\', '/')
    d = p.split('/')[:-1]
    if not d:
        return '', ''
    if d[0] in ('de', 'ko'):
        return '../' * (len(d) - 1), '../' * len(d)
    lp = '../' * len(d)
    return lp, lp


def all_pages():
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP]
        for fn in filenames:
            if fn.endswith('.html'):
                out.append(os.path.join(dirpath, fn))
    return out


PAGES = all_pages()
BY_DIR = {}
for p in PAGES:
    BY_DIR.setdefault(os.path.dirname(p), []).append(p)


def donor_footer(path):
    d = os.path.dirname(path)
    cands = [p for p in BY_DIR.get(d, []) if p != path]
    # 优先 atlas / index
    cands.sort(key=lambda x: (0 if os.path.basename(x) in ('atlas.html', 'index.html') else 1, x))
    for c in cands:
        with open(c, encoding='utf-8') as f:
            t = f.read()
        m = re.search(r'(?s)<footer.*?</footer>', t)
        if m:
            return m.group(0)
    return None


def main():
    fixed_slim, fixed_missing, fail = 0, 0, []
    for path in PAGES:
        rel = os.path.relpath(path, ROOT)
        with open(path, encoding='utf-8') as f:
            html = f.read()
        lang = lang_of(rel)
        lp, sp = prefixes(rel)

        if '<footer' not in html:
            foot = donor_footer(path)
            if not foot:
                fail.append(rel)
                continue
            if '</body>' in html:
                html = html.replace('</body>', '\n' + foot + '\n</body>', 1)
            else:
                html += '\n' + foot
            with open(path, 'w', encoding='utf-8', newline='') as f:
                f.write(html)
            fixed_missing += 1
            continue

        foot = re.search(r'(?s)<footer.*?</footer>', html).group(0)
        if 'sitemap.xml' in foot or len(foot) > 900:
            continue
        # 单行精简页脚
        m = re.search(r'(?s)(<p>(?:<a [^>]*>[^<]*</a>(?:\s*·\s*)?)+)</p>', foot)
        if not m or 'about.html' not in m.group(1):
            continue
        new_p = m.group(1) + ' · <a href="%ssitemap.xml">%s</a>' % (sp, LANG_SITEMAP[lang])
        new_foot = foot[:m.start(1)] + new_p + foot[m.end(1):]
        html = html.replace(foot, new_foot, 1)
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(html)
        fixed_slim += 1

    print({'slim_fixed': fixed_slim, 'footer_added': fixed_missing})
    if fail:
        print('仍失败:', fail)


if __name__ == '__main__':
    main()
