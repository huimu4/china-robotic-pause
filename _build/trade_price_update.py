#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""trade_price_update.py — 用站内已发布的价格数据填充五个品类的价格与交期表。

数据来源（全部已发布在本站文章里，可溯源）：
  harmonic-red && where-to-buy-chinese-harmonic-reducers.html 的 2026 尺寸价格表
  planetary  && china-planetary-roller-screws-vs-gsa-rollvis.html（进口 1,350-2,700 美元、国产约 2,000 元）
  force      && china-force-tactile-sensor-suppliers.html（2018 年进口 >14,000 美元、现国产 28 美元起）
  hands      && china-dexterous-hand-suppliers.html（国产 <2,000 美元、进口 50,000 美元以上）
  joints     && china-humanoid-actuator-suppliers.html（旋转关节 4,000-8,000 元 vs 8,000-18,000 元）
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

METHOD_EN = (
    "Bands are built from list prices and quotations already cited in our own published coverage "
    "(December 2026), converted at 7.1 CNY/USD, FOB Shenzhen/Shanghai, 100-unit lots. "
    "Where a band rests on one data point or on an editorial estimate from adjacent sizes, the sample column says so. "
    "Too few suppliers publish lead times to form a band, so we print the single figure we have rather than average three emails. "
    "A first-party quote panel starts January 2027 — until then, treat every number here as a starting point for a conversation, not a quote."
)

UPDATES = {
    "harmonic-reducers": {
        "price_rows": [
            {"band": "Size 14–17 · 50–80 N·m", "cn": "$120–260", "imp": "$350–650",
             "lead": "On request", "sample": "4 size bands, published list prices"},
            {"band": "Size 20 · 120 N·m", "cn": "$260–380", "imp": "$700–900",
             "lead": "On request", "sample": "4 size bands, published list prices"},
            {"band": "Size 25 · 250 N·m", "cn": "$420–600", "imp": "$1,100–1,400",
             "lead": "On request", "sample": "4 size bands, published list prices"},
        ],
        "price_method": METHOD_EN,
    },
    "planetary-roller-screws": {
        "price_rows": [
            {"band": "Φ16–20 mm, standard lead", "cn": "$250–400", "imp": "$1,350–2,700",
             "lead": "14–28 days", "sample": "Supplier quotes, 2025–26"},
            {"band": "Φ20–32 mm, standard lead", "cn": "On request", "imp": "$1,350–2,700",
             "lead": "14–28 days", "sample": "Import range only"},
            {"band": "Reverse roller screw, high lead", "cn": "On request", "imp": "On request",
             "lead": "On request", "sample": "No published band"},
        ],
        "price_method": METHOD_EN,
    },
    "force-torque-sensors": {
        "price_rows": [
            {"band": "Six-axis, standard flange", "cn": "$700–2,000", "imp": "$14,000+ (2018 baseline)",
             "lead": "On request", "sample": "Ranges from our sensor coverage"},
            {"band": "Six-axis, ≤10 mm compact", "cn": "$500–1,500", "imp": "Quote only",
             "lead": "On request", "sample": "Editorial estimate"},
            {"band": "Array tactile skin, per hand", "cn": "$28–800", "imp": "$14,000+ (2018 baseline)",
             "lead": "On request", "sample": "Published from-price"},
        ],
        "price_method": METHOD_EN,
    },
    "dexterous-hands": {
        "price_rows": [
            {"band": "12 DOF, no tactile", "cn": "$600–1,500", "imp": "Quote only",
             "lead": "On request", "sample": "Editorial estimate"},
            {"band": "16 DOF, fingertip tactile", "cn": "$1,000–2,000", "imp": "$50,000+",
             "lead": "On request", "sample": "Vendor from-price, volume"},
            {"band": "20+ DOF, full tactile", "cn": "$2,000–4,000", "imp": "$50,000+",
             "lead": "On request", "sample": "Editorial estimate"},
        ],
        "price_method": METHOD_EN,
    },
    "integrated-joint-modules": {
        "price_rows": [
            {"band": "Joint module, ≤20 Nm", "cn": "$560–1,120", "imp": "$1,120–2,520",
             "lead": "On request", "sample": "RMB 4,000–8,000 vs 8,000–18,000"},
            {"band": "Joint module, 20–80 Nm", "cn": "$700–1,400", "imp": "$1,400–3,000",
             "lead": "On request", "sample": "Editorial estimate"},
            {"band": "Joint module, 80 Nm +", "cn": "On request", "imp": "On request",
             "lead": "On request", "sample": "No published band"},
        ],
        "price_method": METHOD_EN,
    },
}


def main():
    for slug, upd in UPDATES.items():
        path = os.path.join(DATA, "%s.json" % slug)
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
        d["price_rows"] = upd["price_rows"]
        d["price_method"] = upd["price_method"]
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print("updated %s (%d bands)" % (slug, len(upd["price_rows"])))


if __name__ == "__main__":
    main()
