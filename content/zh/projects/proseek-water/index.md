---
title: "ProSEEK-Water：经晶体学验证的结构水位置预测"
date: 2026-09-15
draft: false
tags: ["ProSEEK-Water", "3D U-Net", "晶体学", "药物设计", "NeurIPS"]
description: "基于 3D U-Net 预测蛋白表面与口袋中的结构水位点，并用晶体学 omit density 电子密度图进行严格反查验证。"
---

<div class="ba-metrics" style="margin-bottom: 20px;">
  <div class="ba-metric"><strong>0.643</strong><span>top-2K / 1 Å 宏平均召回率</span></div>
  <div class="ba-metric"><strong>82.2%</strong><span>获 &gt; 3σ omit density 支持</span></div>
  <div class="ba-metric"><strong>vs. 4.5%</strong><span>随机对照位点</span></div>
</div>

<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 28px;">
  <span class="ba-badge ba-badge--amber">NeurIPS 2026 AI4DD Workshop · 已投</span>
  <span class="ba-badge ba-badge--emerald">第一作者 · 刘安吉</span>
</div>

## 研究概述

蛋白表面与结合口袋中的有序结构水分子深度参与配体识别和结合自由能贡献。**ProSEEK-Water** 使用包含原子类型、极性、溶剂可及性与方向性特征的 **3D U-Net**，精准预测结构水位置。

## 核心亮点

- **基准评测领先**：在 top-2K / 1 Å 判据下（K 为该结构的参考水分子数）宏平均召回率达到 **0.643**，大幅领先 HydraProt（0.370）与 GalaxyWater-CNN（0.118）。
- **不止于跑指标**：采用晶体学 **omit density** 电子密度图直接反查模型预测位点，**82.2%** 的预测水分子获得 **> 3σ** 的电子密度支持（随机对照位点仅 4.5%），并以 R<sub>free</sub> 作为辅助验证。
