#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""home_rebuild.py — 把首页从「博客流」改成分发台：hero 双 CTA 指向 Atlas/Trade，
四入口替代原四张栏目卡，并加一条 Trade 品类入口带。"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "index.html"

HERO_CTA_OLD = """        <a class="btn btn-primary" href="#latest">Read the latest analysis</a>
        <a class="btn btn-ghost" href="companies.html">Explore the companies</a>"""

HERO_CTA_NEW = """        <a class="btn btn-primary" href="atlas.html">Explore the Atlas</a>
        <a class="btn btn-ghost" href="trade.html">Source parts from China</a>"""

HERO_META_OLD = '<p class="hero-meta">A new consumer-robotics analysis · 10 December 2026</p>'
HERO_META_NEW = '<p class="hero-meta">25 companies · 21 founders · 25 machines · 5 sourcing categories</p>'

ENTRY = """  <!-- Entry points: four doors -->
  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Where to start</span>
        <h2>Four doors into one industry</h2>
        <p>Pick the question you are actually asking. Each door leads to a different kind of answer.</p>
      </div>
      <div class="card-grid card-grid-4">
        <article class="card">
          <div class="tag-row" style="margin:0 0 14px;"><span class="tag navy">Atlas</span></div>
          <h3><a href="atlas.html">Who makes what</a></h3>
          <p>Every company, founder and machine we have documented, in one filterable view. Filter by sector, search a name, then read the profile.</p>
          <div class="tag-row"><span class="tag">25 companies</span><span class="tag">21 people</span></div>
        </article>
        <article class="card">
          <div class="tag-row" style="margin:0 0 14px;"><span class="tag amber">Insights</span></div>
          <h3><a href="articles.html">Why it is happening</a></h3>
          <p>Long-form analysis on the supply chain, the money and the machines — plus the weekly news that actually moved the industry.</p>
          <div class="tag-row"><span class="tag">Analysis</span><span class="tag">Weekly news</span></div>
        </article>
        <article class="card">
          <div class="tag-row" style="margin:0 0 14px;"><span class="tag teal">Trade</span></div>
          <h3><a href="trade.html">Where to buy it</a></h3>
          <p>Parametric supplier directories for five component categories. Filter by spec, compare three suppliers, send one enquiry.</p>
          <div class="tag-row"><span class="tag">32 suppliers</span><span class="tag">5 categories</span></div>
        </article>
        <article class="card">
          <div class="tag-row" style="margin:0 0 14px;"><span class="tag blue">About</span></div>
          <h3><a href="about.html">How we know</a></h3>
          <p>Who runs this site, how we verify a figure, where the money comes from, and the four decades that produced today's industry.</p>
          <div class="tag-row"><span class="tag">Method</span><span class="tag">History</span></div>
        </article>
      </div>
    </div>
  </section>

  <!-- Trade strip -->
  <section class="section section-alt">
    <div class="container">
      <div class="section-head section-head-split">
        <div>
          <span class="eyebrow">Trade</span>
          <h2>Source the parts, not just the story</h2>
          <p>Five component categories, thirty-two supplier entries, one comparison view. Built for buyers who need a ratio and a lead time, not a press release.</p>
        </div>
        <a class="more-link" href="trade.html">Open Trade <span aria-hidden="true">&rarr;</span></a>
      </div>
      <div class="trade-strip">
        <a class="ts-row" href="trade/harmonic-reducers.html"><span class="ts-name">Harmonic reducers</span><span class="ts-meta">7 suppliers &middot; ratio, backlash, reducer vs actuator</span><span class="ts-arrow">&rarr;</span></a>
        <a class="ts-row" href="trade/planetary-roller-screws.html"><span class="ts-name">Planetary roller screws</span><span class="ts-meta">5 suppliers &middot; lead, diameter, European benchmark</span><span class="ts-arrow">&rarr;</span></a>
        <a class="ts-row" href="trade/force-torque-sensors.html"><span class="ts-name">Force &amp; tactile sensors</span><span class="ts-meta">8 suppliers &middot; six-axis, tactile skin, fingertip size</span><span class="ts-arrow">&rarr;</span></a>
        <a class="ts-row" href="trade/dexterous-hands.html"><span class="ts-name">Dexterous hands</span><span class="ts-meta">5 suppliers &middot; DOF, tactile sensing, sell vs in-house</span><span class="ts-arrow">&rarr;</span></a>
        <a class="ts-row" href="trade/integrated-joint-modules.html"><span class="ts-name">Integrated joint modules</span><span class="ts-meta">7 suppliers &middot; integration level, payload, drive</span><span class="ts-arrow">&rarr;</span></a>
      </div>
    </div>
  </section>
"""

CSS_ADD = """
/* Home: entry strip */
.trade-strip { border: 1px solid var(--line); border-radius: var(--radius); overflow: hidden; background: var(--bg-card); }
.ts-row { display: grid; grid-template-columns: 1.1fr 1.6fr auto; gap: 18px; align-items: center; padding: 15px 20px; border-bottom: 1px solid var(--line-soft); text-decoration: none; transition: background .15s ease; }
.ts-row:last-child { border-bottom: 0; }
.ts-row:hover { background: var(--bg-soft); }
.ts-name { font-weight: 700; color: var(--ink-900); font-size: 15px; }
.ts-meta { font-size: 13px; color: var(--ink-500); }
.ts-arrow { color: var(--ink-300); font-size: 15px; }
@media (max-width: 680px) {
  .ts-row { grid-template-columns: 1fr auto; gap: 6px 12px; }
  .ts-meta { grid-column: 1 / -1; font-size: 12.5px; }
}
"""


def main():
    html = P.read_text(encoding="utf-8")

    assert HERO_CTA_OLD in html, "hero CTA block not found"
    html = html.replace(HERO_CTA_OLD, HERO_CTA_NEW, 1)
    if HERO_META_OLD in html:
        html = html.replace(HERO_META_OLD, HERO_META_NEW, 1)

    start = html.index("<!-- Sections overview -->")
    end = html.index("</section>", html.index("Four lenses on one industry")) + len("</section>")
    html = html[:start] + ENTRY.strip() + html[end:]

    P.write_text(html, encoding="utf-8")

    css = ROOT / "css" / "style.css"
    c = css.read_text(encoding="utf-8")
    if ".trade-strip" not in c:
        c += CSS_ADD
        css.write_text(c, encoding="utf-8")

    print("index.html rebuilt; css appended:", ".trade-strip" in css.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
