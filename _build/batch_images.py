# -*- coding: utf-8 -*-
import os, io, urllib.request
from PIL import Image

ROOT = r"D:\ObsidianVault\机器人精英圈\china-robotic-pause"
OUT = os.path.join(ROOT, "assets", "products")

M = {
 "harmonic-reducer": "https://aka.doubaocdn.com/s/b7RsONDBpA",
 "planetary-roller-screw": "https://aka.doubaocdn.com/s/eXtdHK0VET",
 "six-axis-force-sensor": "https://aka.doubaocdn.com/s/Jf0N2YYdjT",
 "dexterous-hand": "https://aka.doubaocdn.com/s/XOSyDcVWJv",
 "joint-module": "https://aka.doubaocdn.com/s/o0WwnFpYIz",
 "unitree": "https://aka.doubaocdn.com/s/fQeVVLFFyf",
 "agibot": "https://aka.doubaocdn.com/s/abtkt9578F",
 "ubtech": "https://aka.doubaocdn.com/s/lXTbZrmXGM",
 "galbot": "https://aka.doubaocdn.com/s/DAyibFoouh",
 "humanoid-factory": "https://aka.doubaocdn.com/s/1umljKNUo5",
 "luxshare": "https://aka.doubaocdn.com/s/LNGOA2OoeH",
 "tuopu": "https://aka.doubaocdn.com/s/1SwJkn5Ft9",
 "sanhua": "https://aka.doubaocdn.com/s/VtMeKZ8tbX",
 "dji": "https://aka.doubaocdn.com/s/fvYKt9FD3n",
 "data-factory": "https://aka.doubaocdn.com/s/hMtE26i1ye",
 "evtol": "https://aka.doubaocdn.com/s/s5sVB1Ig4D",
 "low-altitude": "https://aka.doubaocdn.com/s/AXa6Ilp0di",
 "semi-parts": "https://aka.doubaocdn.com/s/vnKIx62zCI",
 "cxmt-hbm": "https://aka.doubaocdn.com/s/U6gQYot2uq",
 "eda": "https://aka.doubaocdn.com/s/vyqtuMXZzc",
}

for name, url in M.items():
    dst = os.path.join(OUT, name + ".webp")
    if os.path.exists(dst):
        print("skip", name)
        continue
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    data = urllib.request.urlopen(req, timeout=60).read()
    im = Image.open(io.BytesIO(data)).convert("RGB")
    w, h = im.size
    target = 16 / 9
    if w / h > target:
        nw = int(h * target)
        im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = int(w / target)
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im = im.resize((1600, 900), Image.LANCZOS)
    im.save(dst, "WEBP", quality=82, method=6)
    print("saved", name, os.path.getsize(dst))