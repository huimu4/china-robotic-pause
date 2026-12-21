import re, html
from pathlib import Path
ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")
SKIP = {"de","ko","database","assets",".git","_build",".preview"}
out=[]
for p in sorted(ROOT.rglob("*.html")):
    rel=p.relative_to(ROOT)
    if rel.parts[0] in SKIP: continue
    s=p.read_text(encoding="utf-8",errors="ignore")
    if 'http-equiv="refresh"' in s: continue
    m=re.search(r"<title>([^<]*)</title>",s)
    t=html.unescape(m.group(1)).strip() if m else ""
    if len(t)>65 or len(t)<30:
        out.append((len(t),str(rel).replace("\\","/"),t))
out.sort(reverse=True)
print("count",len(out))
for n,f,t in out: print("%3d  %-46s %s"%(n,f,t))
