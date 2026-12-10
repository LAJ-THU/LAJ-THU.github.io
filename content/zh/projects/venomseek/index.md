---
title: "VenomSeek：从天然毒素中挖掘多肽骨架库"
date: 2026-09-01
draft: false
tags: ["VenomSeek", "FoldMason", "多肽设计", "AlphaFold", "二硫键骨架"]
description: "从 400 种有毒物种的 5,660 个 AlphaFold 结构中聚类出 879 个多肽骨架家族，赋能二硫键约束多肽设计。"
---

<div class="ba-metrics" style="margin-bottom: 20px;">
  <div class="ba-metric"><strong>5,660</strong><span>AFDB 毒素结构挖掘</span></div>
  <div class="ba-metric"><strong>879</strong><span>FoldMason 骨架家族</span></div>
  <div class="ba-metric"><strong>13.65 µM</strong><span>NET 靶向最佳实测亲和力</span></div>
</div>

<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 28px;">
  <span class="ba-badge">清华大学 · 2025–2026</span>
</div>

## 研究概述

天然动物毒素多肽具有高稳定性、紧凑的二硫键拓扑与高靶点亲和力。**VenomSeek** 系统挖掘约 400 种有毒物种的 **5,660 个 AlphaFold Database 结构**，使用 **FoldMason** 将其中 3,936 个高质量多肽结构聚类为 **879 个可直接取用的多肽骨架家族**。

我们进一步从保守骨架区与可变环区自动提取设计约束，接入 **ProteinMPNN** 与 **RFdiffusion**，并应用于 **NET 靶向二硫键约束多肽**设计，实测最佳亲和力达到 **13.65 µM**。
