# -*- coding: utf-8 -*-
"""Index policy: open the English profiles, close the German mirrors.

English `database/company-*.html` and `product-*.html` that carry noindex,follow
are switched to the standard indexable robots string. Pages with a 0-second
meta refresh (the five retired duplicate profiles) are skipped: they are
redirect stubs and must stay out of the index and out of the sitemap.

German `de/database/*` profiles are switched to noindex,follow and dropped from
the sitemap. Their content is the same company record as the English profile,
so leaving 263 machine-translated mirrors indexable only splits the English
ranking signal. The German directory index and the industry list stay indexable:
they are navigation pages, not duplicates.

Edits are done on bytes so line endings are not rewritten.
"""
from pathlib import Path
import re

ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")
INDEXABLE = b'<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">'
NOINDEX = b'<meta name="robots" content="noindex,follow">'
REFRESH = b'http-equiv="refresh"'


def profiles(base):
    base = Path(base)
    return sorted(list(base.glob("company-*.html")) + list(base.glob("product-*.html")))


# 1. English: open up, skip redirect stubs
en_opened, en_stub, en_already = [], [], 0
for f in profiles(ROOT / "database"):
    raw = f.read_bytes()
    if NOINDEX in raw and REFRESH not in raw:
        f.write_bytes(raw.replace(NOINDEX, INDEXABLE))
        en_opened.append(f.name)
    elif REFRESH in raw:
        en_stub.append(f.name)
    else:
        en_already += 1

# 2. German: close mirrors
de_closed, de_already = [], 0
for f in profiles(ROOT / "de" / "database"):
    raw = f.read_bytes()
    if NOINDEX in raw:
        de_already += 1
    elif INDEXABLE in raw:
        f.write_bytes(raw.replace(INDEXABLE, NOINDEX))
        de_closed.append(f.name)
    else:
        raise SystemExit("unexpected robots on %s" % f)

# 3. Sitemap: drop German profiles, add English profiles
sm_path = ROOT / "sitemap.xml"
text = sm_path.read_bytes().decode("utf-8")
blocks = re.findall(r"<url>[\s\S]*?</url>", text)
keep = [b for b in blocks if not re.search(r"/de/database/(company|product)-", b)]
de_removed = len(blocks) - len(keep)

existing = set(re.findall(r"<loc>([^<]+)</loc>", "".join(keep)))
new_blocks = []
for name in en_opened:
    url = "https://www.robotichina.com/database/" + name
    if url in existing:
        continue
    new_blocks.append(
        "  <url>\n"
        "    <loc>%s</loc>\n"
        "    <lastmod>2026-12-21</lastmod>\n"
        "    <changefreq>monthly</changefreq>\n"
        "    <priority>0.7</priority>\n"
        "  </url>" % url
    )

head_end = re.search(r"<urlset[^>]*>", text).end()
head = text[:head_end]
body = "".join("\n  " + b for b in keep)
tail_new = "".join("\n" + nb for nb in new_blocks)
out = head + body + tail_new + "\n</urlset>\n"
sm_path.write_bytes(out.encode("utf-8"))

print({
    "en_opened": len(en_opened),
    "en_redirect_stubs_kept_noindex": len(en_stub),
    "en_already_indexable_before": en_already,
    "de_closed": len(de_closed),
    "de_already_noindex": de_already,
    "sitemap_de_profiles_removed": de_removed,
    "sitemap_en_profiles_added": len(new_blocks),
    "sitemap_total": len(keep) + len(new_blocks),
})
