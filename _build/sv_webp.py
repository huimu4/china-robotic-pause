from PIL import Image
import os
src = os.path.join("_build", "sv_src.png")
dst = os.path.join("assets", "products", "china-robot-vacuum-window-cleaner-subsidy-2027.webp")
im = Image.open(src).convert("RGB")
im = im.resize((1600, 900), Image.LANCZOS)
im.save(dst, "WEBP", quality=82, method=6)
print(dst, os.path.getsize(dst), im.size)
