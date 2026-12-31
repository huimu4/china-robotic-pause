from PIL import Image
import os, urllib.request, io

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
url = "https://aka.doubaocdn.com/s/ZdeVdk1Jep"
dst = os.path.join(ROOT, "assets", "products", "china-industrial-robot-replacement-cycle.webp")

with urllib.request.urlopen(url, timeout=60) as r:
    data = r.read()
im = Image.open(io.BytesIO(data)).convert("RGB")
im = im.resize((1600, 900), Image.LANCZOS)
im.save(dst, "WEBP", quality=82, method=6)
print(dst, os.path.getsize(dst), im.size)
