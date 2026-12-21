import re, html
from pathlib import Path
ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")
SKIP = {"de","ko","database","assets",".git","_build",".preview"}
bad=[]; n=0; lens=[]
for p in sorted(ROOT.rglob("*.html")):
    rel=p.relative_to(ROOT)
    if rel.parts[0] in SKIP: continue
    s=p.read_text(encoding="utf-8",errors="ignore")
    if 'http-equiv="refresh"' in s: continue
    n+=1
    m=re.search(r'<meta name="description" content="([^"]*)"',s)
    d=html.unescape(m.group(1)).strip() if m else ""
    lens.append(len(d))
    if not d or len(d)>158 or len(d)<55:
        bad.append((str(rel).replace("\\","/"),len(d),d[:90]))
print("pages",n,"| len avg %.1f min %d max %d"%(sum(lens)/len(lens),min(lens),max(lens)))
print("out of range:",len(bad))
for f,l,d in bad: print("  %-46s %3d  %s"%(f,l,d))
