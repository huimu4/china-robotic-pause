# -*- coding: utf-8 -*-
"""Tighten German title/description so they fit the SERP window.

German descriptions on de/ run to 366 characters, more than twice what Google
shows, so the second half is never seen. They are hand-written and read well,
so this never cuts inside a clause: it keeps whole sentences while they fit and
drops the rest, skipping sentence breaks that fall after a German abbreviation.

Titles over 75 characters that still carry " | China Robotics Insider" lose the
suffix; the brand is already in the domain and Google would cut it anyway.

Usage: python _build/de_trim.py --dry | --write
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")
DRY = "--dry" in sys.argv
WRITE = "--write" in sys.argv

DESC_LIMIT = 180
TITLE_LIMIT = 75
SUFFIX = " | China Robotics Insider"

ABBR = {"z", "b", "u", "a", "ca", "mio", "mrd", "nr", "dr", "prof", "inkl",
        "zzgl", "bspw", "ggf", "sog", "vgl", "usw", "evtl", "max", "min", "etc"}


def split_sents(text):
    """Split on sentence ends, keeping German abbreviations and dates intact.

    A break after "Mio." or after the dot of an ordinal date ("29. Dezember")
    is not a sentence end, and a German sentence always opens with a capital,
    so a lowercase or numeric opener means the break was spurious.
    """
    parts = re.split(r"(?<=[.!?])\s+", text)
    out = []
    for p in parts:
        if out:
            prev = out[-1]
            words = re.findall(r"[A-Za-zÄÖÜäöüß]+", prev)
            last = words[-1].lower() if words else ""
            opener = p[:1]
            if (last in ABBR
                    or re.search(r"\d+\.$", prev)
                    or (opener and (opener.islower() or opener.isdigit()))):
                out[-1] = prev + " " + p
                continue
        out.append(p)
    return out


def shorten(text, limit=DESC_LIMIT):
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    sents = split_sents(text)
    out = ""
    for i, s in enumerate(sents):
        cand = (out + " " + s).strip() if out else s
        if len(cand) <= limit:
            out = cand
            continue
        # the opening sentence is too thin to stand alone: take whole clauses
        # from the next sentence (German commas join coordinate items)
        if len(out) < 110:
            for clause in re.split(r"(?<=,)\s+", s):
                nxt = (out + " " + clause).strip()
                if len(nxt) > limit:
                    break
                out = nxt
        break
    # a trailing comma means the last coordinate item was cut in half: drop it
    while out.endswith(","):
        i = out.rfind(", ")
        if i < 60:
            out = out.rstrip(", ")
            break
        out = out[:i]
    if out and not out.endswith((".", "!", "?", ":", ";")):
        out += "."
    return out if out else text


rows = []
for p in sorted((ROOT / "de").rglob("*.html")):
    rel = p.relative_to(ROOT)
    if "database" in rel.parts:
        continue
    s = p.read_text(encoding="utf-8", errors="ignore")
    if 'http-equiv="refresh"' in s:
        continue
    m = re.search(r'<meta name="description" content="([^"]*)"', s)
    d = html.unescape(m.group(1)).strip() if m else ""
    t = re.search(r"<title>([^<]*)</title>", s)
    tv = html.unescape(t.group(1)).strip() if t else ""
    # German lists companies as "Tuopu, Sanhua, Leaderdrive und ...", where the
    # comma is not a clause boundary; a mechanical cut turns that into "Tuopu,
    # Sanhua." So descriptions are left as written — only titles are touched.
    newd = d
    newt = tv[: -len(SUFFIX)].strip() if (len(tv) > TITLE_LIMIT and tv.endswith(SUFFIX)) else tv
    if newd != d or newt != tv:
        rows.append((str(rel).replace("\\", "/"), tv, newt, d, newd))

print("pages to change:", len(rows))
for n, tv, newt, d, newd in rows:
    if newt != tv:
        print("\n%-50s TITLE %d -> %d\n   %s" % (n, len(tv), len(newt), newt))
    if newd != d:
        print("\n%-50s DESC  %d -> %d\n   %s" % (n, len(d), len(newd), newd))

if WRITE:
    k = 0
    for n, tv, newt, d, newd in rows:
        p = ROOT / n
        s = p.read_bytes().decode("utf-8")
        before = s
        if newt != tv:
            e = html.escape(newt, quote=True)
            s = re.sub(r"<title>[^<]*</title>", lambda m: "<title>" + e + "</title>", s, count=1)
            s = re.sub(r'(<meta property="og:title" content=")[^"]*(")',
                       lambda m: m.group(1) + e + m.group(2), s, count=1)
        if newd != d:
            e = html.escape(newd, quote=True)
            for attr, key in (("name", "description"), ("property", "og:description"), ("name", "twitter:description")):
                s = re.sub(r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(key)),
                           lambda m: m.group(1) + e + m.group(2), s, count=1)
            s = re.sub(r'("description":\s*")[^"\\]*(")',
                       lambda m: m.group(1) + e + m.group(2), s, count=1)
        if s != before:
            p.write_bytes(s.encode("utf-8"))
            k += 1
    print("\nwritten:", k)
