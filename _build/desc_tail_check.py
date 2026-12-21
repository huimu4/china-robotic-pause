# -*- coding: utf-8 -*-
"""Find descriptions that were cut mid-clause and now end on a function word."""
import html
import re
from pathlib import Path

ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")
SKIP = {"de", "ko", "database", "assets", ".git", "_build", ".preview"}
BAD_END = {
    "for", "and", "of", "to", "with", "in", "the", "a", "an", "but", "or", "as",
    "by", "from", "at", "on", "into", "than", "that", "which", "its", "their",
    "is", "are", "was", "were", "has", "have", "be", "it", "this", "these",
}

hits = []
for p in sorted(ROOT.rglob("*.html")):
    rel = p.relative_to(ROOT)
    if rel.parts[0] in SKIP:
        continue
    s = p.read_text(encoding="utf-8", errors="ignore")
    if 'http-equiv="refresh"' in s:
        continue
    m = re.search(r'<meta name="description" content="([^"]*)"', s)
    d = html.unescape(m.group(1)).strip() if m else ""
    words = re.findall(r"[A-Za-z']+", d)
    if not words:
        continue
    last = words[-1].lower()
    if last in BAD_END or not d.endswith((".", "!", "?", '"')):
        hits.append((str(rel).replace("\\", "/"), last, d))

print("suspect:", len(hits))
for f, last, d in hits:
    print("\n%-50s <%s>" % (f, last))
    print("   " + d)
