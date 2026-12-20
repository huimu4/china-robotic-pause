#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""home_latest.py — 把首页 Latest analysis 换成最新两篇长文，并让 hero 文案呼应 Atlas / Trade 双入口。"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "index.html"

LEAD_OLD = "China has become the world's largest robotics market — and its most crowded startup battleground. From factory arms and floor-cleaning robots to humanoid machines that can run, dance and fight, we track the founders, companies, history and products behind the rise."
LEAD_NEW = "China has become the world's largest robotics market — and its most crowded startup battleground. We map the founders, companies and machines behind that rise, and price the components that build them."

CARDS = """      <div class="insight-grid">
        <article class="insight-card">
          <a class="insight-media" href="zju-jepa-claim-world-model.html" tabindex="-1" aria-hidden="true">
            <img src="assets/products/zju-jepa-latent.webp" alt="A robotic hand reaching toward a lattice of blue nodes with ghosted future poses behind it" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="2026-12-17">17 December 2026</time><span class="meta-sep">·</span><span>Frontier AI</span></p>
            <h3><a href="zju-jepa-claim-world-model.html">Three sentences, 12 million views: a Zhejiang PhD claims he solved JEPA</a></h3>
            <p class="insight-excerpt">Sun Junhan says he has "completely solved" JEPA, the architecture Yann LeCun pitches as the road past large language models. There is no paper or code yet — but two strangers have already rebuilt it.</p>
            <a class="insight-link" href="zju-jepa-claim-world-model.html">Read the analysis <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
        <article class="insight-card">
          <a class="insight-media" href="luxshare-openai-ai-hardware.html" tabindex="-1" aria-hidden="true">
            <img src="assets/products/luxshare-openai-device.webp" alt="A screenless white AI device on an inspection bench with an assembly line behind it" loading="eager">
          </a>
          <div class="insight-body">
            <p class="insight-meta"><time datetime="2026-12-16">16 December 2026</time><span class="meta-sep">·</span><span>Supply chain</span></p>
            <h3><a href="luxshare-openai-ai-hardware.html">OpenAI's first device is a donut, not a robot — and Luxshare is building it</a></h3>
            <p class="insight-excerpt">Reporting puts Luxshare behind OpenAI's screenless AI companion, with final assembly and core parts. The reveal has slipped to 2027, and no humanoid order exists.</p>
            <a class="insight-link" href="luxshare-openai-ai-hardware.html">Read the analysis <span aria-hidden="true">&rarr;</span></a>
          </div>
        </article>
      </div>"""


def main():
    html = P.read_text(encoding="utf-8")
    if LEAD_OLD in html:
        html = html.replace(LEAD_OLD, LEAD_NEW, 1)

    start = html.index('<div class="insight-grid">')
    end = html.index("</div>", html.index('href="china-korea-robotics-cooperation.html"', start))
    # 结束标签需覆盖两篇文章，改用 section 边界更稳
    end = html.index("</section>", start)
    block = html[start:end]
    block_end = block.rindex("</div>") + len("</div>")
    html = html[:start] + CARDS + html[start + block_end:]

    P.write_text(html, encoding="utf-8")
    print("latest insights replaced")


if __name__ == "__main__":
    main()
