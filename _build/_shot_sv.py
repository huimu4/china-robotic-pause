# -*- coding: utf-8 -*-
import os, subprocess, urllib.parse, shutil
ROOT = r"D:\ObsidianVault\机器人精英圈\china-robotic-pause"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
TMP = r"C:\Users\huimu\AppData\Local\Temp\svcheck"
UUD = r"C:\Users\huimu\AppData\Local\Temp\svcheck_uud"
os.makedirs(TMP, exist_ok=True)
shutil.rmtree(UUD, ignore_errors=True)
os.makedirs(UUD, exist_ok=True)

SLUG = "china-robot-vacuum-window-cleaner-subsidy-2027"
pages = {"en": SLUG + ".html", "de": "de/" + SLUG + ".html", "ko": "ko/" + SLUG + ".html"}
for lg, rel in pages.items():
    abspath = os.path.join(ROOT, rel).replace("\\", "/")
    url = "file:///" + urllib.parse.quote(abspath, safe="/")
    out = os.path.join(TMP, f"sv_{lg}.png")
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
           f"--user-data-dir={UUD}", "--window-size=1280,1500",
           "--virtual-time-budget=3000", f"--screenshot={out}", url]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    print(lg, "exists", os.path.exists(out), os.path.getsize(out) if os.path.exists(out) else 0, r.returncode)
