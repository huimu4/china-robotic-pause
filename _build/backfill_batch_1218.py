# -*- coding: utf-8 -*-
"""Backfill the 21 article cards of the 2026-12-18 batch into de/ and ko/ articles.html."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MON = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]

BATCH = [
    "china-eda", "cxmt-hbm", "semi-equipment-parts", "low-altitude-infrastructure",
    "evtol-certification", "embodied-data-factory", "dji-supply-chain",
    "sanhua-valve-to-actuator", "tuopu-actuator-bet", "luxshare-robot-odm",
    "humanoids-in-factories", "galbot-synthetic-data", "ubtech-commercialization-exam",
    "agibot-volume-bet", "unitree-cash-machine", "integrated-joint-module",
    "dexterous-hand-bom", "six-axis-force-sensor", "planetary-roller-screw",
    "harmonic-reducer-gap", "luxshare-openai-ai-hardware",
]


def read(rel):
    with open(os.path.join(ROOT, rel), "rb") as f:
        raw = f.read()
    return raw.decode("utf-8-sig").replace("\r\n", "\n"), b"\r\n" in raw


def write(rel, text, crlf):
    data = text.encode("utf-8")
    if crlf:
        data = data.replace(b"\n", b"\r\n")
    with open(os.path.join(ROOT, rel), "wb") as f:
        f.write(data)


def page_meta(lang, slug):
    t, _ = read(f"{lang}/{slug}.html")
    h1 = re.search(r"<h1>(.*?)</h1>", t, re.S).group(1).strip()
    desc = re.search(r'<meta name="description" content="(.*?)">', t, re.S).group(1).strip()
    kick = re.search(r'class="kicker">(.*?)</span>', t, re.S).group(1).strip()
    dpub = re.search(r'"datePublished": "(\d{4})-(\d{2})-(\d{2})"', t)
    y, m, d = dpub.group(1), int(dpub.group(2)), int(dpub.group(3))
    cat = kick.split("·")[0].strip()
    if lang == "de":
        cat = cat[:1].upper() + cat[1:].lower() if cat.isupper() else cat
        date_de = f"{d}. {MON[m-1]} {y}"
    else:
        date_de = f"{y}.{m:02d}.{d:02d}"
    return h1, desc, cat, date_de


de_cards, ko_cards = [], []
for slug in BATCH:
    h, d, c, dt = page_meta("de", slug)
    de_cards.append(f"""<article class="card">
  <div class="tag-row"><span class="tag teal">{c}</span><span class="tag">{dt}</span></div>
  <h3><a href="{slug}.html">{h}</a></h3>
  <p>{d}</p>
</article>""")
    h, d, c, dt = page_meta("ko", slug)
    ko_cards.append(f"""<article class="card">
          <h3><a href="{slug}.html">{h}</a></h3>
          <p>{d}</p>
          <div class="tag-row"><span class="tag blue">{c}</span> <span class="tag amber">{dt}</span></div>
        </article>""")

JOBS = [
    ("de/articles.html", "\n".join(de_cards)),
    ("ko/articles.html", "\n".join(ko_cards)),
]

for rel, block in JOBS:
    t, crlf = read(rel)
    for slug in BATCH:
        assert f'href="{slug}.html"' not in t, f"{rel} already has {slug}"
    anchor = t.index('href="zju-jepa-claim-world-model.html"')
    head = t.rfind('<article class="card">', 0, anchor)
    t = t[:head] + block + "\n" + t[head:]
    write(rel, t, crlf)
    print(rel, "inserted", len(BATCH), "cards", "crlf" if crlf else "lf")