import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, "de", "openai-robot-brain-china-startups.html")
b = open(p, "rb").read()
old = b'<a href="agibot-vs-unitree-humanoid-showdown.html">'
new = b'<a href="../agibot-vs-unitree-humanoid-showdown.html">'
assert b.count(old) == 1
open(p, "wb").write(b.replace(old, new))

pb = os.path.join(ROOT, "_build", "build_openai_brain.py")
s = open(pb, "r", encoding="utf-8").read()
o = '<li><a href="agibot-vs-unitree-humanoid-showdown.html">AgiBot gegen Unitree'
n = '<li><a href="../agibot-vs-unitree-humanoid-showdown.html">AgiBot gegen Unitree'
assert s.count(o) == 1
open(pb, "w", encoding="utf-8", newline="\n").write(s.replace(o, n))
print("patched")
