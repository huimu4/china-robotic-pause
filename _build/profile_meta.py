# -*- coding: utf-8 -*-
"""Rewrite profile titles and descriptions so they carry the business line.

Scope measured on the live tree (283 non-stub company profiles):
  - 173 pages still carry the template title "Name (CN) | China Robotics Insider"
  - 110 pages already have a hand-written title (em dash or colon) -> keep them
  - 158 pages carry the template description "Name (CN) profile: X. <sentence>"
  - 19 pages have an empty description
  - 95 pages carry "Profile of ..." descriptions (specific enough) -> keep
  - 1 page (company-starchart) is an empty shell -> noindex, out of sitemap

Writes:
  title            Name (CN) — Bipedal Humanoids, Hefei        (<=62 chars)
  description      the page's own second sentence, de-templated,
                   cut on a sentence or word boundary at <=158
  og:title / og:description / JSON-LD name+description kept in sync
  keywords         de-duplicated, rebuilt from category + city
  body             "…, China, China" -> "…, China"

Usage:  python _build/profile_meta.py --dry     # review
        python _build/profile_meta.py --write   # apply
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(r"D:\ObsidianVault\机器人精英圈\china-robotic-pause")
DB = ROOT / "database"
DRY = "--dry" in sys.argv
WRITE = "--write" in sys.argv

SHELL = {"company-starchart.html"}

# manual overrides where the page text is not reliable enough for the classifier
OVERRIDE = {
    "company-kuka.html": ("Industrial Robots", "industrial robots"),
    "company-zhaowei.html": ("Reducers", "harmonic and planetary reducers"),
}

CITY_OVERRIDE = {
    "company-kuka.html": "Shunde",
    "company-zhaowei.html": "Shenzhen",
    "company-rokae.html": "Beijing",
}

CATS = [
    (r"harmonic|rv reducer|planetary roller|roller screw|cycloidal|reducer", "Reducers", "harmonic and planetary reducers"),
    (r"dexterous hand|bionic hand|robot hand|gripper", "Dexterous Hands", "dexterous hands and grippers"),
    (r"tactile|force sensor|six-axis force|force/torque", "Force & Tactile Sensors", "force and tactile sensors"),
    (r"lidar", "LiDAR", "LiDAR"),
    (r"construction robot|construction machinery|unmanned site|smart crane", "Construction Robots", "construction robots"),
    (r"nuclear|hot-cell|remote handling|radioactive", "Nuclear Robots", "nuclear and remote-handling robots"),
    (r"packaging", "Packaging Automation", "packaging automation"),
    (r"laser", "Laser Equipment", "laser and automation equipment"),
    (r"automation equipment|test equipment|test and assembly|assembly equipment|automated test|automation system", "Automation Equipment", "automation and assembly equipment"),
    (r"industrial robot|industrial automation|automation line|assembly line|automotive line|gantry", "Industrial Robots", "industrial robots and automation lines"),
    (r"exoskeleton", "Exoskeletons", "industrial and consumer exoskeletons"),
    (r"surgical|endoscopic|laparoscopic", "Surgical Robots", "surgical robots"),
    (r"rehab", "Rehabilitation Robots", "rehabilitation robots"),
    (r"underwater|usv|rov|bionic fish|subsea|marine", "Underwater Robots", "underwater robots"),
    (r"pool cleaner|pool cleaning", "Pool Cleaning Robots", "robotic pool cleaners"),
    (r"vacuum|mop|floor clean|cleaning robot", "Cleaning Robots", "cleaning robots"),
    (r"drone|uav|aerial", "Drones", "drones and aerial platforms"),
    (r"welding", "Welding Robots", "welding robots"),
    (r"cnc", "CNC Systems", "CNC systems and controllers"),
    (r"cobot|collaborative|scara|delta", "Cobots & Light Robots", "cobots and light-industrial arms"),
    (r"amr|agv|warehouse|logistics|forklift|case-handling", "AMR & Warehouse Robots", "AMR and warehouse robots"),
    (r"quadruped.*humanoid|humanoid.*quadruped", "Quadruped & Humanoid Robots", "quadruped and humanoid robots"),
    (r"quadruped|four-legged|legged robot", "Quadruped Robots", "legged robots"),
    (r"bipedal|biped", "Bipedal Humanoids", "bipedal humanoid robots"),
    (r"wheeled humanoid|wheel-footed", "Wheeled Humanoids", "wheeled humanoid robots"),
    (r"humanoid", "Humanoid Robots", "humanoid robots"),
    (r"education|educational|stem", "Education Robots", "education robots"),
    (r"delivery|service robot|hospitality|restaurant", "Service Robots", "service and delivery robots"),
    (r"inspection|patrol", "Inspection Robots", "inspection robots"),
    (r"machine vision|3d vision|depth camera|vision|measurement", "Machine Vision", "3D vision and machine-vision systems"),
    (r"servo|motor|actuator|joint module|drive system|coreless", "Motors & Actuators", "motors, actuators and joint modules"),
    (r"motion control|plc|controller|drive", "Motion Control", "motion control and drives"),
    (r"ai chip|chip|processor", "AI Chips", "robot AI chips"),
    (r"embodied|vla|foundation model|robot brain", "Embodied AI", "embodied AI models"),
    (r"companion|emotional", "Companion Robots", "companion robots"),
    (r"yard|lawn|mower|snow blower|garden", "Yard Robots", "yard and garden robots"),
    (r"agricultur|agri-|orchard|harvest", "Agricultural Robots", "agricultural robots"),
    (r"3d print|additive", "3D Printing", "additive manufacturing equipment"),
    (r"teleop|data collection|data factory|motion capture", "Robot Data & Teleop", "teleoperation and robot data collection"),
    (r"sensor", "Sensors", "robot sensors"),
    (r"robot arm|manipulator|arm", "Robot Arms", "robot arms"),
]
FALLBACK = ("Robotics", "robotics")

CITIES = ["Shenzhen", "Shanghai", "Beijing", "Hangzhou", "Suzhou", "Nanjing", "Wuhan",
          "Hefei", "Wuhu", "Changsha", "Guangzhou", "Dongguan", "Foshan", "Ningbo",
          "Xiamen", "Qingdao", "Tianjin", "Chengdu", "Chongqing", "Wuxi", "Changzhou",
          "Jinan", "Xi'an", "Zhengzhou", "Shunde", "Xuzhou", "Shaoxing", "Huizhou",
          "Zhuhai", "Tengzhou", "Shenyang", "Dalian", "Kunshan", "Nantong", "Jiaxing",
          "Taizhou", "Wenzhou", "Huzhou", "Liuzhou", "Yantai", "Weifang", "Luoyang",
          "Xiangtan", "Zhuzhou", "Ma'anshan", "Bengbu", "Zibo", "Baoding", "Jiangmen"]

STOPWORDS = {"of", "with", "and", "the", "a", "an", "to", "in", "for", "on", "by",
             "from", "its", "their", "as", "at", "or", "that", "which", "into", "than"}


def field(raw, label):
    m = re.search(r"<th>%s</th>\s*<td>([^<]*)</td>" % label, raw)
    return html.unescape(m.group(1)).strip() if m else ""


def meta(raw, attr, key):
    m = re.search(r'<meta %s="%s" content="([^"]*)"' % (attr, re.escape(key)), raw)
    return html.unescape(m.group(1)).strip() if m else ""


def pick_summary(raw, name):
    cands = []
    for m in re.finditer(r"<p(?![^>]*btn-primary)[^>]*>([\s\S]{40,900}?)</p>", raw):
        t = re.sub(r"<[^>]+>", "", m.group(1))
        t = html.unescape(re.sub(r"\s+", " ", t)).strip()
        if len(t) < 55 or "Official site" in t:
            continue
        if t.startswith("China's") and "crowded" in t:
            continue
        cands.append(t)
    for t in cands:
        if name in t and 80 <= len(t) <= 210:
            return t
    for t in cands:
        if name in t:
            return t
    return cands[0] if cands else ""


def clip(s, limit=158):
    s = " ".join(s.split())
    if len(s) <= limit:
        return s
    cut = s[:limit]
    i = cut.rfind(". ")
    if i > 70:
        return s[:i + 1]
    tail = cut[:cut.rfind(" ")]
    while tail and tail.split()[-1].lower().strip(",;:(") in STOPWORDS:
        tail = tail[:tail.rfind(" ")]
    return tail.rstrip(" ,;:—-(") + "."


def clip_title(s, limit=62):
    if len(s) <= limit:
        return s
    return s[:limit - 1].rstrip(" ,;-—(") + "…"


def classify(focus, sumry, title=""):
    hay = (focus + " " + sumry + " " + title).lower()
    for pat, lab, long in CATS:
        if re.search(pat, hay):
            return lab, long
    return FALLBACK


def find_city(raw, hq):
    city = hq.split(",")[0].strip()
    if city and city != "China":
        return city
    m = re.search(r"(?:HQ in|headquartered in|head office in|based in)\s+([A-Z][a-z]+)", raw)
    if m and m.group(1) in CITIES:
        return m.group(1)
    m = re.search(r"\b([A-Z][a-z]+)-based\b", raw)
    if m and m.group(1) in CITIES:
        return m.group(1)
    best, cnt = "", 0
    for c in CITIES:
        n = len(re.findall(r"\b%s\b" % re.escape(c), raw))
        if n > cnt:
            best, cnt = c, n
    return best or "China"


def de_template(name, d):
    """Strip the 'Name (CN) profile: X.' opener and the template verbosity."""
    d = re.sub(r"^" + re.escape(name) + r"(?:\s*\([^)]*\))?\s+profile:\s*[^.]+\.\s*", "", d)
    d = re.sub(r"^" + re.escape(name) + r"(?:\s*\([^)]*\))?\s+profile:\s*", "", d)
    d = d.replace("develops both ", "builds ")
    d = d.replace("designs both ", "builds ")
    if ", targeting " in d:
        head, tail = d.split(", targeting ", 1)
        d = head + (" aimed at " if " for " in head else " for ") + tail
    d = re.sub(r"\s+", " ", d).strip()
    return d


def sentence_desc(text, limit=158):
    """Keep whole sentences; never cut mid-clause unless one sentence alone is too long."""
    text = " ".join(text.split())
    if not text:
        return ""
    sents = [s for s in re.split(r"(?<=\.)\s+(?=[A-Z0-9(\"“])", text) if s]
    out = ""
    for s in sents:
        if len(out) + len(s) + (1 if out else 0) <= limit:
            out = (out + " " + s).strip()
        else:
            if not out:
                cut = s[:limit]
                i = cut.rfind(", ")
                if i > 90:
                    return s[:i] + "."
                return clip(s, limit)
            break
    return out


def city_kw(city):
    return ("%s robotics companies" % city) if city and city != "China" else "China robotics companies"


def build(f):
    raw = f.read_text(encoding="utf-8")
    if 'http-equiv="refresh"' in raw:
        return None
    h1 = re.search(r"<h1[^>]*>([\s\S]*?)</h1>", raw)
    if not h1:
        return None
    name = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h1.group(1)))).strip()
    cn_m = re.search(r'<span class="p-cn">([^<]*)</span>', raw)
    cn = html.unescape(cn_m.group(1)).strip() if cn_m else ""
    tm = re.search(r"<title>([^<]*)</title>", raw)
    old_title = html.unescape(tm.group(1)).strip() if tm else ""
    old_desc = meta(raw, "name", "description")

    is_tpl_title = bool(re.search(r"\|\s*China Robotics Insider$", old_title)) and not re.search(r"[—:]", old_title)
    is_shell = f.name in SHELL or not name or old_title.startswith("Redirecting")

    hq = field(raw, "Headquarters")
    focus = field(raw, "Focus") or field(raw, "Core Products")
    sumry = pick_summary(raw, name)
    city = find_city(raw, hq)

    if f.name in OVERRIDE:
        cat, cat_long = OVERRIDE[f.name]
    else:
        cat, cat_long = classify(focus, sumry, old_title)
    city = CITY_OVERRIDE.get(f.name, city)

    base = "%s (%s)" % (name, cn) if cn else name
    title = clip_title("%s — %s, %s" % (base, cat, city))
    if len(title) > 62:
        title = clip_title("%s — %s" % (base, cat))
    if len(title) > 62:
        title = clip_title("%s — %s" % (name, cat))

    needs_desc = ("profile:" in old_desc) or (not old_desc)
    desc = ""
    if needs_desc:
        cand = de_template(name, old_desc) if old_desc else ""
        BAD = ("robot-industry cluster", "company focused on", "company whose focus",
               "fast-growing robotics ecosystem", "China, China")
        if len(cand) < 55 or any(b in cand for b in BAD):
            cand = de_template(name, sumry)
        if len(cand) < 55 or any(b in cand for b in BAD):
            where = city if city != "China" else "Chinese"
            cand = "%s is a %s developer of %s." % (name, ("%s-based" % where) if where != "Chinese" else "Chinese", cat_long)
        if not cand.startswith((name, "It ", "The ")):
            cand = "%s %s" % (base, cand[0].lower() + cand[1:] if cand[:1].isupper() else cand)
        desc = sentence_desc(cand, 158)

    return {"file": f, "name": name, "cn": cn, "city": city, "focus": focus,
            "cat": cat, "cat_long": cat_long, "title": title, "desc": desc,
            "old_title": old_title, "old_desc": old_desc,
            "is_tpl_title": is_tpl_title, "is_shell": is_shell,
            "needs_desc": needs_desc, "sumry": sumry,
            "tlen": len(title), "dlen": len(desc)}


rows = [r for r in (build(f) for f in sorted(DB.glob("company-*.html"))) if r]
live = [r for r in rows if not r["is_shell"]]
print("profiles:", len(rows), "| live:", len(live), "| shell:", len(rows) - len(live))
print("template titles to rewrite:", sum(1 for r in live if r["is_tpl_title"]))
print("descriptions to rewrite:", sum(1 for r in live if r["needs_desc"]))
print("title len max:", max(r["tlen"] for r in live), "| desc len max:", max(r["dlen"] for r in live))
print("desc empty:", sum(1 for r in live if r["needs_desc"] and not r["desc"]))
print("city unresolved:", [r["file"].name for r in live if r["city"] == "China"])

from collections import Counter
print("\ncategory distribution:")
for k, v in Counter(r["cat"] for r in live).most_common():
    print("  %3d  %s" % (v, k))

if DRY:
    import random
    random.seed(11)
    empty = [r for r in live if not r["old_desc"]]
    print("\n=== pages that had no description: %d ===" % len(empty))
    for r in empty:
        print("\n%s\n  T[%d]: %s\n  D[%d]: %s" % (r["file"].name, r["tlen"], r["title"], r["dlen"], r["desc"]))
    print("\n=== short descriptions (<80) ===")
    for r in live:
        if r["needs_desc"] and r["desc"] and len(r["desc"]) < 80:
            print("  %-42s %s" % (r["file"].name, r["desc"]))
    pool = [r for r in live if r["is_tpl_title"] and r["needs_desc"]]
    print("\n=== sample rewrites ===")
    for r in random.sample(pool, min(10, len(pool))):
        print("\n%s\n  OLD T: %s\n  NEW T[%d]: %s\n  NEW D[%d]: %s" %
              (r["file"].name, r["old_title"], r["tlen"], r["title"], r["dlen"], r["desc"]))

if WRITE:
    n_t = n_d = 0
    for r in live:
        p = r["file"]
        s = p.read_bytes().decode("utf-8")
        if r["is_tpl_title"]:
            s = re.sub(r"<title>[\s\S]*?</title>", "<title>%s</title>" % html.escape(r["title"], quote=False), s, count=1)
            s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + html.escape(r["title"], quote=True) + m.group(2), s, count=1)
            n_t += 1
        if r["needs_desc"] and r["desc"]:
            s = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + html.escape(r["desc"], quote=True) + m.group(2), s, count=1)
            s = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + html.escape(r["desc"], quote=True) + m.group(2), s, count=1)
            s = re.sub(r'("description":\s*")[^"\\]*(")', lambda m: m.group(1) + html.escape(r["desc"], quote=True) + m.group(2), s, count=1)
            n_d += 1
        # keywords: rebuild, de-duplicated
        cn_kw = ""
        if r["cn"]:
            cn_kw = r["cn"] if r["cn"].endswith("机器人") else r["cn"] + " 机器人"
        kw = [r["cat"], r["cat_long"], r["name"] + (" " + r["cn"] if r["cn"] else ""),
              cn_kw, city_kw(r["city"]), "China robotics"]
        kw = ", ".join(dict.fromkeys([k for k in kw if k]))
        s = re.sub(r'(<meta name="keywords" content=")[^"]*(")', lambda m: m.group(1) + html.escape(kw, quote=True) + m.group(2), s, count=1)
        s = s.replace(", China, China", ", China")
        s = re.sub(r"<td>China,\s*China</td>", "<td>China</td>", s)
        p.write_bytes(s.encode("utf-8"))
    print("\nwritten: titles %d, descriptions %d" % (n_t, n_d))

    # empty shell page: keep it reachable but out of the index
    shell = DB / "company-starchart.html"
    if shell.exists():
        s = shell.read_bytes().decode("utf-8")
        if '<meta name="robots"' in s:
            s = re.sub(r'<meta name="robots" content="[^"]*"', '<meta name="robots" content="noindex,follow"', s, count=1)
        else:
            s = s.replace("<meta charset", '<meta name="robots" content="noindex,follow">\n<meta charset', 1)
        shell.write_bytes(s.encode("utf-8"))
        sm = ROOT / "sitemap.xml"
        if sm.exists():
            t = sm.read_bytes().decode("utf-8")
            t2 = re.sub(r"\s*<url>\s*<loc>[^<]*company-starchart\.html</loc>[\s\S]*?</url>", "", t)
            if t2 != t:
                sm.write_bytes(t2.encode("utf-8"))
                print("sitemap: removed company-starchart entry")
        print("starchart: set noindex")
