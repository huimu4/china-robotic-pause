# -*- coding: utf-8 -*-
"""Render Korean company cards from batch modules (ko_db_cards_*.py)."""
import os, sys, json, html as H, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ko_db as K

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

META = {x["slug"]: x for x in json.load(open("_build/db_rest.json", encoding="utf-8"))}


def collect():
    cards = []
    for mod in sorted(os.listdir("_build")):
        if mod.startswith("ko_db_cards_") and mod.endswith(".py"):
            m = importlib.import_module(mod[:-3])
            cards.extend(getattr(m, "C", []))
    return cards


def render(c):
    meta = META.get(c["slug"], {})
    en = meta.get("h1", c["slug"])
    cn = meta.get("cn", "")
    listing = ""
    official = meta.get("official", "")
    for s in meta.get("sections", []):
        if s["h2"] == "Key Facts":
            for t in s.get("tables", []):
                for r in t["rows"]:
                    if len(r) == 2 and r[0] == "Listing":
                        listing = r[1]

    name = "%s(%s)" % (en, cn) if cn and cn not in en else en
    title = "%s — %s | China Robotics Insider" % (name, c["focus"])
    desc = c["lede"][:150]
    chips = [(c["focus"], "on")]
    if c["city"]:
        chips.append((c["city"], ""))

    rows = [("중국명", cn or "—")]
    if c["city"]:
        rows.append(("본사", c["city"]))
    if listing:
        rows.append(("상장", listing))
    rows.append(("주력", c["focus"]))
    if official:
        rows.append(("공식 사이트", '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>'
                     % (H.escape(official), H.escape(official.replace("https://", "").replace("http://", "").rstrip("/")))))

    content = K.h2("개요") + K.para(c["lede"]) + K.h2("핵심 정보") + K.spec(rows)
    if c["products"]:
        content += K.h2("제품·스펙") + K.ul(c["products"])
    if c["customers"]:
        content += K.h2("주요 고객·응용") + K.ul(c["customers"])
    content += K.h2("원문") + K.para(
        '<a href="../../database/%s.html">전체 프로필 원문 보기</a> · '
        '<a href="companies-directory.html">기업 목록으로</a>' % c["slug"])

    return K.head(c["slug"], H.escape(title), H.escape(desc), noindex=True, alt_en=True) + K.body(
        c["slug"], "데이터베이스 · 기업 카드", H.escape(en), H.escape(c["lede"]), H.escape(cn),
        H.escape(c["focus"]), chips, official, "", "", "", content)


def main():
    cards = collect()
    seen = set()
    for c in cards:
        if c["slug"] in seen:
            print("DUP", c["slug"])
        seen.add(c["slug"])
        K.write(c["slug"], render(c))
    print("rendered %d cards" % len(cards))


if __name__ == "__main__":
    main()