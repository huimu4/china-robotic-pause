import io, os, urllib.request
from PIL import Image
M = {
 "roller-screw-precision": "https://aka.doubaocdn.com/s/eXtdHK0VET",
 "force-torque-sensor": "https://aka.doubaocdn.com/s/Jf0N2YYdjT",
 "galbot-store": "https://aka.doubaocdn.com/s/DAyibFoouh",
 "tuopu-casting": "https://aka.doubaocdn.com/s/1SwJkn5Ft9",
 "sanhua-valve": "https://aka.doubaocdn.com/s/VtMeKZ8tbX",
}
for name, url in M.items():
    data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read()
    im = Image.open(io.BytesIO(data)).convert("RGB")
    w, h = im.size
    t = 16 / 9
    if w / h > t:
        nw = int(h * t); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = int(w / t); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im = im.resize((1600, 900), Image.LANCZOS)
    p = os.path.join(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause", "assets", "products", name + ".webp")
    im.save(p, "WEBP", quality=82, method=6)
    print("saved", p, os.path.getsize(p))