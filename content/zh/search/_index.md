---
title: "站内搜索"
description: "搜索 AI4S 文献解读、蛋白质设计工具、项目与标签。"
---

<div id="search-app" style="max-width: 960px;">
  <div class="ba-search-box">
    <input
      id="search-input"
      class="ba-search-input"
      type="text"
      placeholder="搜索文章标题、摘要、标签，例如 RFdiffusion、Binder、ProSeek…"
      autocomplete="off"
    >
    <span class="ba-search-kbd">/</span>
  </div>
  <div id="search-meta" style="font-size: 0.86rem; color: var(--text-muted); margin-bottom: 20px; font-family: var(--font-mono);"></div>
  <div id="search-results"></div>
</div>

<script src="/js/search.js?v=20261210"></script>
