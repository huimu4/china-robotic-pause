import re, html
from pathlib import Path
ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")
for p in sorted((ROOT/"de").rglob("*.html")):
    if "database" in p.relative_to(ROOT).parts: continue
    s=p.read_text(encoding="utf-8",errors="ignore")
    if 'http-equiv="refresh"' in s: continue
    m=re.search(r'<meta name="description" content="([^"]*)"',s)
    d=html.unescape(m.group(1)).strip() if m else ""
    if len(d)>175:
        print("### %s [%d]"%(p.relative_to(ROOT/"de"),len(d)))
        print(d); print()
