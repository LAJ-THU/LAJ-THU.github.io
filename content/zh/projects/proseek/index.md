---
title: "ProSeek：把相互作用预测做成蛋白设计的前置工具"
date: 2026-07-01
draft: false
tags: ["ProSeek", "蛋白设计", "GVP", "SaProt", "BoltzGen", "相互作用预测"]
description: "融合原子级与残基级 GVP 和 SaProt 表征的残基级相互作用预测模型，指导结合位点选择与前瞻性 binder 设计。"
---

<div class="ba-metrics" style="margin-bottom: 20px;">
  <div class="ba-metric"><strong>AP = 0.838</strong><span>2021 年后 2,640 条链界面测试</span></div>
  <div class="ba-metric"><strong>18 / 30</strong><span>PD-L1 前瞻性实测结合</span></div>
  <div class="ba-metric"><strong>47.1 / 62.6 / 72.7 nM</strong><span>进入 100 nM 以内</span></div>
</div>

<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 28px;">
  <span class="ba-badge ba-badge--accent">Nature Methods · 已投（2026）</span>
  <span class="ba-badge ba-badge--emerald">第一作者 · 刘安吉</span>
  <a href="https://github.com/LAJ-THU" target="_blank" rel="noopener" class="ba-btn ba-btn--secondary ba-btn--sm">代码开源筹备中</a>
  <!-- 后续部署好 proseek.bluearctic.top 或 /proseek/ 后取消下方注释即可 -->
  <!-- <a href="https://proseek.bluearctic.top" target="_blank" rel="noopener" class="ba-btn ba-btn--primary ba-btn--sm">打开 ProSeek 在线服务 →</a> -->
</div>

## 研究背景与核心思路

在蛋白与多肽的从头设计实战中，**“binder 应该结合靶点的哪一块区域”**一直缺少可靠、通用的前置指导。**ProSeek** 从零实现了原子级与残基级几何向量感知机（GVP），并与 **SaProt** 的序列–结构表征融合，对每个残基输出参与相互作用的概率，学到一套高度可迁移的蛋白质相互作用图谱。

## 核心实验结果

- **蛋白–蛋白界面预测**：在 2,640 条链、严格按时间划分的 2021 年后测试集上，ProSeek 取得 **AP = 0.838**，显著超越同等条件下的 **PeSTo（0.723）** 与 **ScanNet（0.677）**。
- **可迁移的多任务表征底座**：同一套表征经微调后迁移到四类下游任务，均优于各方向现有最强方法：
  - **隐蔽口袋（Cryptic Pocket）**预测
  - **抗体表位（Epitope）**预测：较 DiscoTope-3.0 提升约 **20%**
  - **外周膜蛋白（PMP）接触面**预测：较最强基线提升 **2 倍以上**
  - **酶结合位点**预测
- **前瞻性湿实验验证**：将 ProSeek 预测的 PD-L1 相互作用区域直接转化为 **BoltzGen** 的热点残基约束进行前瞻性设计——合成 30 个候选 binder，其中 **18 个实测具有结合活性**，3 个进入 100 nM 以内（K<sub>D</sub> 分别为 **47.1、62.6、72.7 nM**）。

## 生态延伸

ProSeek 的表征与代码库已成为后续多项研究的共同底座：
- **[ProSeek-Refine](/zh/projects/proseek-refine/)**：基于相互作用打分的模板化 binder 迭代优化。
- **[FuncFlow](/zh/projects/funcflow/)**：功能感知的可变长度蛋白生成编辑。
- **[ProSEEK-Water](/zh/projects/proseek-water/)**：晶体学 omit density 验证的结构水预测。

## 图表与在线 Demo 预留位

> *后续只需将论文主图放入 `content/zh/projects/proseek/images/`，并在顶部取消在线服务按钮注释，即可直接展示完整项目主页。*
