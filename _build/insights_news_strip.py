#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""insights_news_strip.py — 在 de/ko 的 articles 页补一条指向新闻流的入口带。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

T = {
    "de": ("News-Depeschen",
           "Kurze, datierte Meldungen zu Finanzierung, Marktstart und Politik — der Rohstoff hinter diesen Analysen"),
    "ko": ("뉴스 브리핑",
           "투자, 출시, 정책에 관한 짧고 날짜가 붙은 소식 — 이 분석들의 원료"),
}

OLD = """  <section class="section">
    <div class="container">
      <div class="card-grid">"""

TPL = """  <section class="section" style="padding-bottom:0;">
    <div class="container">
      <div class="trade-strip">
        <a class="ts-row" href="news.html">
          <span class="ts-name">{name}</span>
          <span class="ts-meta">{desc}</span>
          <span class="ts-arrow">→</span>
        </a>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="card-grid">"""

for lang, (name, desc) in T.items():
    p = ROOT / lang / "articles.html"
    txt = p.read_text(encoding="utf-8")
    if 'href="news.html"' in txt and "ts-row" in txt:
        print(f"[{lang}] already has strip, skipped")
        continue
    if txt.count(OLD) != 1:
        print(f"[{lang}] anchor count = {txt.count(OLD)}, aborted")
        continue
    txt = txt.replace(OLD, TPL.format(name=name, desc=desc), 1)
    p.write_text(txt, encoding="utf-8")
    print(f"[{lang}] strip inserted")
