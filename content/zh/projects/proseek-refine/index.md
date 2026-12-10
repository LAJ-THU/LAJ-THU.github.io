---
title: "ProSeek-Refine：哪些残基保住，哪里重设计"
date: 2026-09-01
draft: false
tags: ["ProSeek-Refine", "Binder 优化", "Beam Search", "多肽设计", "NK2R"]
description: "结合 ProSeek 相互作用打分、累积残基锁定与共享前沿 Beam Search 的模板化 binder 迭代优化框架。"
---

<div class="ba-metrics" style="margin-bottom: 20px;">
  <div class="ba-metric"><strong>EC<sub>50</sub> = 30.65 nM</strong><span>NK2R 受体响应实测</span></div>
  <div class="ba-metric"><strong>4.69×</strong><span>NK1R / NK2R 选择性比值</span></div>
</div>

<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 28px;">
  <span class="ba-badge ba-badge--violet">第一作者 · 论文撰写中（2026）</span>
  <span class="ba-badge ba-badge--emerald">NK2R 湿实验验证</span>
</div>

## 研究概述

在已有小蛋白或多肽模板上进行 binder 优化时，盲目重设计容易把关键结合锚点改坏，或在无关区域浪费算力。**ProSeek-Refine** 引入 [ProSeek](/zh/projects/proseek/) 的残基级相互作用分数，将模板残基划分为“必须保住”和“可以重设计”两类，构成可迭代的**序列重设计 → 重折叠 → 候选排序**闭环。

## 两个核心机制

1. **残基锁定逐轮累积**：前期轮次验证有效的高贡献位点会被持续锁定，防止在后续迭代中被误改。
2. **多模板共享前沿 Beam Search**：多条候选模板共享同一搜索前沿，避免各自重复探索，在小蛋白与多肽模板上系统量化了界面置信度提升与算力代价的权衡。

## 湿实验验证

基于该流程设计并优化的 **NK2R** 靶向多肽，在受体响应实验中实测 **EC<sub>50</sub> = 30.65 nM**，且 NK1R/NK2R 的 EC<sub>50</sub> 比值达到 **4.69**，展现出明确的选择性。
