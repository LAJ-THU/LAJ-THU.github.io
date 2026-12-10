---
title: "研究与项目"
date: 2026-12-10
draft: false
description: "围绕蛋白与多肽从头设计构建的相互作用建模、生成优化与开放科研工具。"
hide_list: true
---

<div class="ba-bento" style="margin-top: 8px;">

  <article id="proseek" class="ba-card ba-card--featured ba-card--span-12">
    <div>
      <div class="ba-card__top">
        <span class="ba-badge ba-badge--accent">代表作 · Nature Methods 在投</span>
        <span class="ba-badge ba-badge--emerald">前瞻性湿实验验证</span>
      </div>
      <h2 class="ba-card__title" style="border: none; margin: 0 0 10px; padding: 0; font-size: 1.45rem;">ProSeek — 把相互作用预测做成设计的前置工具</h2>
      <p class="ba-card__body">
        从零实现原子级与残基级 GVP，并与 SaProt 序列–结构表征融合，输出残基级相互作用概率图谱。在 2,640 条链的 2021 年后严格测试集上，蛋白界面预测 <strong>AP = 0.838</strong>（PeSTo 0.723，ScanNet 0.677）；同一套可迁移表征在隐蔽口袋、抗体表位（较 DiscoTope-3.0 提升 ~20%）、外周膜蛋白接触面（提升 2× 以上）与酶结合位点全面领先。将预测的 PD-L1 热点残基直接约束 BoltzGen 做前瞻性设计，30 个合成候选中 <strong>18 个实测结合</strong>，3 个进入 100 nM 以内（<strong>47.1、62.6、72.7 nM</strong>）。
      </p>
      <div class="ba-metrics">
        <div class="ba-metric"><strong>AP = 0.838</strong><span>蛋白界面预测</span></div>
        <div class="ba-metric"><strong>18 / 30</strong><span>PD-L1 实测结合</span></div>
        <div class="ba-metric"><strong>47.1 nM</strong><span>PD-L1 最佳 K<sub>D</sub></span></div>
      </div>
    </div>
    <div class="ba-card__footer">
      <div class="ba-tags">
        <span class="ba-tag">GVP</span><span class="ba-tag">SaProt</span><span class="ba-tag">BoltzGen</span><span class="ba-tag">代码开源筹备中</span>
      </div>
      <a href="/zh/projects/proseek/" class="ba-btn ba-btn--primary ba-btn--sm">进入项目主页 →</a>
    </div>
  </article>

  <article id="proseek-refine" class="ba-card ba-card--span-6">
    <div>
      <div class="ba-card__top">
        <span class="ba-badge ba-badge--violet">第一作者 · 撰稿中</span>
        <span class="ba-badge ba-badge--emerald">NK2R 选择性实测</span>
      </div>
      <h2 class="ba-card__title" style="border: none; margin: 0 0 10px; padding: 0;">ProSeek-Refine</h2>
      <p class="ba-card__body">
        基于 ProSeek 相互作用打分的模板化 binder 迭代优化框架。通过<strong>残基锁定逐轮累积</strong>与<strong>多模板共享前沿 beam search</strong>，在 NK2R 多肽优化中实测获得 <strong>EC<sub>50</sub> = 30.65 nM</strong>、NK1R/NK2R 选择性比值 <strong>4.69</strong>。
      </p>
    </div>
    <div class="ba-card__footer">
      <div class="ba-tags"><span class="ba-tag">模板优化</span><span class="ba-tag">Beam Search</span></div>
      <a href="/zh/projects/proseek-refine/" class="ba-btn ba-btn--secondary ba-btn--sm">进入项目主页 →</a>
    </div>
  </article>

  <article id="funcflow" class="ba-card ba-card--span-6">
    <div>
      <div class="ba-card__top">
        <span class="ba-badge ba-badge--amber">NeurIPS 2026 AI4DD · 在投</span>
      </div>
      <h2 class="ba-card__title" style="border: none; margin: 0 0 10px; padding: 0;">FuncFlow</h2>
      <p class="ba-card__body">
        三维感知、可变长度的条件流匹配蛋白编辑模型，通过交叉注意力注入 ProSeek 残基级打分；系统分析“结构合理但催化残基丢失”的编辑失败案例，提出残基级功能护栏。
      </p>
    </div>
    <div class="ba-card__footer">
      <div class="ba-tags"><span class="ba-tag">Flow Matching</span><span class="ba-tag">功能感知编辑</span></div>
      <a href="/zh/projects/funcflow/" class="ba-btn ba-btn--secondary ba-btn--sm">进入项目主页 →</a>
    </div>
  </article>

  <article id="proseek-water" class="ba-card ba-card--span-6">
    <div>
      <div class="ba-card__top">
        <span class="ba-badge ba-badge--amber">NeurIPS 2026 AI4DD · 在投</span>
      </div>
      <h2 class="ba-card__title" style="border: none; margin: 0 0 10px; padding: 0;">ProSEEK-Water</h2>
      <p class="ba-card__body">
        用 3D U-Net 预测蛋白表面与口袋中的结构水，top-2K/1 Å 宏平均召回率达 <strong>0.643</strong>（HydraProt 0.370），晶体学 omit density 反查 <strong>82.2%</strong> 预测水获 &gt; 3σ 电子密度支持。
      </p>
    </div>
    <div class="ba-card__footer">
      <div class="ba-tags"><span class="ba-tag">3D U-Net</span><span class="ba-tag">Omit Density</span></div>
      <a href="/zh/projects/proseek-water/" class="ba-btn ba-btn--secondary ba-btn--sm">进入项目主页 →</a>
    </div>
  </article>

  <article id="venomseek" class="ba-card ba-card--span-6">
    <div>
      <div class="ba-card__top">
        <span class="ba-badge">多肽骨架库 · 清华大学</span>
      </div>
      <h2 class="ba-card__title" style="border: none; margin: 0 0 10px; padding: 0;">VenomSeek</h2>
      <p class="ba-card__body">
        从约 400 种有毒物种中收集 5,660 个 AlphaFold Database 结构，经 FoldMason 聚类构建 <strong>879 个多肽骨架家族</strong>；用于 NET 靶向二硫键约束多肽设计，最佳实测亲和力 <strong>13.65 µM</strong>。
      </p>
    </div>
    <div class="ba-card__footer">
      <div class="ba-tags"><span class="ba-tag">FoldMason</span><span class="ba-tag">毒素多肽骨架</span></div>
      <a href="/zh/projects/venomseek/" class="ba-btn ba-btn--secondary ba-btn--sm">进入项目主页 →</a>
    </div>
  </article>

  <article id="glycoviewer" class="ba-card ba-card--span-12">
    <div>
      <div class="ba-card__top">
        <span class="ba-badge ba-badge--accent">在线工具 · 直接挂载于本站</span>
      </div>
      <h2 class="ba-card__title" style="border: none; margin: 0 0 10px; padding: 0;">GlycoViewer</h2>
      <p class="ba-card__body">
        挂载在 <code>bluearctic.top/tool/glycoviewer/</code> 的轻量级前端可视化工具，演示静态 Web 工具直接挂载到主站子路径的能力。
      </p>
    </div>
    <div class="ba-card__footer">
      <div class="ba-tags"><span class="ba-tag">Web Tool</span><span class="ba-tag">子路径挂载</span></div>
      <a href="/tool/glycoviewer/" class="ba-btn ba-btn--primary ba-btn--sm">打开 GlycoViewer →</a>
    </div>
  </article>

</div>
