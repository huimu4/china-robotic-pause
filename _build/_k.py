import re, html
from pathlib import Path
ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")
for p in sorted((ROOT/"ko").rglob("*.html")):
    rel=p.relative_to(ROOT)
    if "database" in rel.parts: continue
    s=p.read_text(encoding="utf-8",errors="ignore")
    if 'http-equiv="refresh"' in s: continue
    m=re.search(r'<meta name="description" content="([^"]*)"',s)
    d=html.unescape(m.group(1)).strip() if m else ""
    if len(d)<60 or len(d)>175:
        print("%-50s %3d  %s"%(str(rel).replace(chr(92),"/"),len(d),d[:120]))
