# -*- coding: utf-8 -*-
"""补齐每页页脚缺失的法律/联系入口：Terms / Contact / Sitemap。
按语言取对应文案，按页面深度取相对前缀。
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = ('_build', '.preview', 'node_modules', '.git')

LANG_TEXT = {
    'en': ('Terms of Service', 'Contact', 'Sitemap'),
    'de': ('Nutzungsbedingungen', 'Kontakt', 'Sitemap'),
    'ko': ('이용약관', '문의', '사이트맵'),
}

PAT_A = re.compile(
    r'(?s)(<div[^>]*>\s*<h4>[^<]*</h4>)((?:\s*<a [^>]*>[^<]*</a>)+)(\s*</div>)')
PAT_LI = re.compile(
    r'(?s)(<div[^>]*>\s*<h4>[^<]*</h4>\s*<ul>)((?:\s*<li>\s*<a [^>]*>[^<]*</a>\s*</li>)+)(\s*</ul>)')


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


def insert_into(footer, pat, wrap, links, keys=('privacy.html', 'about.html'), fallback=False):
    ms = list(pat.finditer(footer))
    target = None
    for key in keys:
        for m in ms:
            if key in m.group(2):
                target = m
                break
        if target:
            break
    if target is None and fallback and ms:
        target = ms[-1]
    if target is None:
        return footer, False
    add = ''.join(wrap(h, t) for h, t in links)
    new_block = target.group(2) + add
    out = footer[:target.start(2)] + new_block + footer[target.end(2):]
    return out, True


def process(path, rel):
    with open(path, encoding='utf-8') as f:
        html = f.read()
    m = re.search(r'(?s)<footer.*?</footer>', html)
    if not m:
        return 'nofooter'
    footer = m.group(0)
    lang = lang_of(rel)
    lp, sp = prefixes(rel)
    t_txt, c_txt, s_txt = LANG_TEXT[lang]

    need = []
    if 'terms.html' not in footer:
        need.append((lp + 'terms.html', t_txt))
    if 'contact.html' not in footer:
        need.append((lp + 'contact.html', c_txt))
    if 'sitemap.xml' not in footer:
        need.append((sp + 'sitemap.xml', s_txt))
    if not need:
        return 'ok'

    pat, wrap = PAT_LI, (lambda h, t: '<li><a href="%s">%s</a></li>' % (h, t))
    new_footer, done = insert_into(footer, pat, wrap, need, fallback=True)
    if not done:
        pat, wrap = PAT_A, (lambda h, t: '<a href="%s">%s</a>' % (h, t))
        new_footer, done = insert_into(footer, pat, wrap, need, fallback=True)
    if not done:
        return 'nocol'

    html = html[:m.start()] + new_footer + html[m.end():]
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(html)
    return 'fixed'


def main():
    stats = {}
    failed = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP]
        for fn in filenames:
            if not fn.endswith('.html'):
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, ROOT)
            r = process(full, rel)
            stats[r] = stats.get(r, 0) + 1
            if r == 'nocol':
                failed.append(rel)
    print(stats)
    if failed:
        print('未能定位容器:')
        for x in failed[:20]:
            print('  ', x)


if __name__ == '__main__':
    main()
