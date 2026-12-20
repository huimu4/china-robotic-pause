# -*- coding: utf-8 -*-
"""合并 5 组重复公司档案：
1) database/index.html 删掉指向被弃页的重复卡片；
2) 全站把被弃页文件名改指保留页（含 canonical / og:url / 正文内链）；
3) 被弃页加 meta refresh，直达用户跳到保留页。
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = ('_build', '.preview', 'node_modules', '.git')

# 被弃页 -> 保留页
PAIRS = {
    'company-robotera.html': 'company-robot-era.html',
    'company-ai-squared.html': 'company-ai2robotics.html',
    'company-zw-motion.html': 'company-zhaowei.html',
    'company-songyan.html': 'company-noetix.html',
    'company-xcc.html': 'company-wuzhou.html',
}


def pages():
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP]
        for fn in filenames:
            if fn.endswith('.html'):
                out.append(os.path.join(dirpath, fn))
    return out


def dedupe_index():
    path = os.path.join(ROOT, 'database', 'index.html')
    html = open(path, encoding='utf-8').read()
    before = html.count('<div class="card">')
    blocks = re.split(r'(?=        <div class="card">)', html)
    kept, dropped = [], []
    for b in blocks:
        hit = next((k for k in PAIRS if 'href="%s"' % k in b), None)
        if hit:
            dropped.append(hit)
            continue
        kept.append(b)
    html2 = ''.join(kept)
    after = html2.count('<div class="card">')
    open(path, 'w', encoding='utf-8', newline='').write(html2)
    print('index 卡片 %d -> %d，删除: %s' % (before, after, dropped))


def retarget():
    changed = 0
    for p in pages():
        html = open(p, encoding='utf-8').read()
        new = html
        for old, keep in PAIRS.items():
            new = new.replace(old, keep)
        if new != html:
            open(p, 'w', encoding='utf-8', newline='').write(new)
            changed += 1
    print('内链改写涉及 %d 个文件' % changed)


def add_refresh():
    n = 0
    for old, keep in PAIRS.items():
        p = os.path.join(ROOT, 'database', old)
        if not os.path.exists(p):
            continue
        html = open(p, encoding='utf-8').read()
        if 'http-equiv="refresh"' in html:
            continue
        html = html.replace(
            '</title>',
            '</title>\n  <meta http-equiv="refresh" content="0;url=%s">' % keep, 1)
        open(p, 'w', encoding='utf-8', newline='').write(html)
        n += 1
    print('加跳转 %d 页' % n)


if __name__ == '__main__':
    dedupe_index()
    retarget()
    add_refresh()
