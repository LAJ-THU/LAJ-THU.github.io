---
title: "FuncFlow：让生成模型编辑蛋白时不丢功能"
date: 2026-09-15
draft: false
tags: ["FuncFlow", "Flow Matching", "蛋白编辑", "功能护栏", "NeurIPS"]
description: "三维感知、可变长度的条件流匹配蛋白编辑模型，在折叠保持之外建立残基级功能校验护栏。"
---

<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 28px;">
  <span class="ba-badge ba-badge--amber">NeurIPS 2026 AI4DD Workshop · 已投</span>
  <span class="ba-badge ba-badge--emerald">第一作者 · 刘安吉</span>
</div>

## 研究概述

在观察大量生成式蛋白编辑结果后，我们发现一个普遍但容易被忽视的失效模式：许多编辑后的设计能顺利通过结构筛选指标（高 pLDDT、低 scRMSD），却把关键的**催化残基**给弄丢了——**结构对了，功能没了**。

**FuncFlow** 构建了一个三维感知、可变长度的蛋白生成模型，结合 SaProt/GVP 表征与条件流匹配（Conditional Flow Matching），并通过交叉注意力将 [ProSeek](/zh/projects/proseek/) 的残基级功能打分作为条件注入生成过程，主张在“折叠保持”之外加上一道残基级功能护栏。
