---
title: "个人简历"
date: 2026-12-10
draft: false
layout: "cv"
description: "刘安吉（蓝极）个人简历 — 清华大学生物学博士生，研究方向为蛋白与多肽从头设计及 AI 方法。"
---

<div class="ba-cv-header">
  <div class="ba-cv-header__main">
    <img src="/images/me_at_Hangzhou.JPG" alt="刘安吉" class="ba-cv-avatar">
    <div>
      <h1 style="margin: 0 0 4px; font-family: var(--font-display); font-size: 1.9rem; font-weight: 800; letter-spacing: -0.02em;">刘安吉 <span style="font-weight: 500; font-size: 1.15rem; color: var(--text-muted);">Anji Liu</span></h1>
      <p style="margin: 0 0 10px; color: var(--text-secondary); font-weight: 500;">
        清华大学 生物学博士研究生 · 蛋白与多肽从头设计 / AI4S
      </p>
      <div style="display: flex; flex-wrap: wrap; gap: 8px 16px; font-size: 0.88rem; color: var(--text-muted);">
        <a href="mailto:laj22@mails.tsinghua.edu.cn">laj22@mails.tsinghua.edu.cn</a>
        <a href="https://github.com/LAJ-THU" target="_blank" rel="noopener">github.com/LAJ-THU</a>
        <span>北京 · 清华大学</span>
      </div>
    </div>
  </div>
  <div class="no-print" style="display: flex; gap: 10px; flex-wrap: wrap;">
    <button onclick="window.print()" class="ba-btn ba-btn--primary ba-btn--sm" type="button">
      🖨️ 打印 / 导出 PDF
    </button>
    <a href="/en/cv/" class="ba-btn ba-btn--secondary ba-btn--sm">English CV</a>
  </div>
</div>

<!-- 研究概述 -->
<section class="ba-cv-section">
  <h2 class="ba-cv-section__title">研究概述</h2>
  <p style="margin: 0; color: var(--text-secondary); line-height: 1.8;">
    清华大学生物学博士生，研究方向是<strong>蛋白与多肽的从头设计</strong>，以及支撑设计的 <strong>AI 方法</strong>。主导搭建了从靶点分析、骨架生成到实验优先级排序的完整计算流程；在设计实践中发现“结合位点怎么选、残基怎么取舍”缺少可靠依据，为此开发 <strong>ProSeek</strong> 与 <strong>ProSeek-Refine</strong>，两者都已回到设计流程中经湿实验验证。
  </p>
</section>

<!-- 教育背景 -->
<section class="ba-cv-section">
  <h2 class="ba-cv-section__title">教育背景</h2>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">清华大学 · 北京</div>
      <div class="ba-cv-item__date">2022 – 至今（预计 2027 年毕业）</div>
    </div>
    <div class="ba-cv-item__org">生物学博士研究生 · 导师：闫创业教授</div>
  </div>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">上海科技大学 · 上海</div>
      <div class="ba-cv-item__date">2018 – 2022</div>
    </div>
    <div class="ba-cv-item__org">生物医学工程工学学士 · GPA：3.86 / 4.00 · 专业排名：1 / 35</div>
  </div>
</section>

<!-- 科研与产业经历 -->
<section class="ba-cv-section">
  <h2 class="ba-cv-section__title">科研与产业经历</h2>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">蛋白与多肽设计 · 计算负责人</div>
      <div class="ba-cv-item__date">2023 – 至今</div>
    </div>
    <div class="ba-cv-item__org">清华大学</div>
    <ul>
      <li>搭建覆盖小蛋白、纳米抗体与多肽的从头设计流程，串联 <strong>RFdiffusion</strong>、<strong>ProteinMPNN</strong>、<strong>AlphaFold/Boltz</strong>、<strong>BoltzGen</strong> 等工具；负责骨架选择、序列生成、结构筛选以及送实验的优先级排序。</li>
      <li>从头设计靶向 IL-33 的纳米抗体，合作组湿实验验证得到结合分子，<strong>K<sub>D</sub> = 8 nM</strong>。在 LRP1、SFXN1、NK2R、MCT1、B0AT1 等更难的膜蛋白靶点上同样拿到了可用的结合分子，亲和力普遍落在百 nM 级到个位数 µM。</li>
      <li>设计做多了，两个问题反复出现：<em>binder 该结合靶点的哪一块？模板残基里哪些必须保住、哪些可以放开重设计？</em> ProSeek 与 ProSeek-Refine 就是为回答它们做的。</li>
    </ul>
  </div>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">ProSeek：把相互作用预测做成设计的前置工具</div>
      <div class="ba-cv-item__date">2026.01 – 2026.07</div>
    </div>
    <div class="ba-cv-item__org">第一作者 · 清华大学</div>
    <ul>
      <li>构建残基级相互作用预测模型 <strong>ProSeek</strong>：从零实现原子级与残基级 GVP，与 <strong>SaProt</strong> 的序列–结构表征融合，对每个残基输出参与相互作用的可能性，用来选结合区域、排残基优先级。</li>
      <li>在 2,640 条链、统一划分的 2021 年后测试集上，蛋白–蛋白界面预测 <strong>AP = 0.838</strong>；同等条件下 PeSTo 为 0.723、ScanNet 为 0.677。</li>
      <li>ProSeek 学到的是一套可迁移的相互作用表征：微调后接到隐蔽口袋、抗体表位（较 DiscoTope-3.0 提升约 20%）、外周膜蛋白（PMP）接触面（较最强基线提升 2 倍以上）和酶结合位点四类下游任务，均优于各任务现有最好方法。</li>
      <li>将 ProSeek 预测的 PD-L1 相互作用区域直接转成 BoltzGen 的热点残基约束做前瞻性设计：合成 30 个 binder，其中 <strong>18 个实测有结合</strong>、亲和力在百 nM 级，3 个进入 100 nM 以内（K<sub>D</sub> 分别为 <strong>47.1、62.6、72.7 nM</strong>）。</li>
    </ul>
    <div class="ba-cv-note">第一作者论文已投 Nature Methods；代码整理中，准备开源。ProSeek 的表征与代码后来成了 ProSeek-Refine、FuncFlow、ProSEEK-Water 的共同底座。</div>
  </div>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">ProSeek-Refine：哪些残基保住，哪里重设计</div>
      <div class="ba-cv-item__date">2026.07 – 2026.09</div>
    </div>
    <div class="ba-cv-item__org">第一作者 · 清华大学</div>
    <ul>
      <li>在已有模板上做 binder 优化：用 ProSeek 的相互作用分数把残基分成“要保住的”和“可以改的”，再做序列重设计、重折叠和候选排序，构成可迭代的优化循环。</li>
      <li>实现两个关键机制：<strong>残基锁定逐轮累积</strong>，保住的位点不会在后续轮次被改回；<strong>多条模板共享同一搜索前沿的 beam search</strong>，避免各自重复搜索。在小蛋白与多肽模板上量化了界面置信度的提升与算力代价。</li>
      <li>用这套流程设计并优化 NK2R 多肽，受体响应实验测得 <strong>EC<sub>50</sub> = 30.65 nM</strong>，NK1R/NK2R 的 EC<sub>50</sub> 比值 <strong>4.69</strong>，对 NK2R 具有选择性。</li>
    </ul>
    <div class="ba-cv-note">第一作者论文撰写中。</div>
  </div>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">环肽生成模型 · 算法实习生</div>
      <div class="ba-cv-item__date">2026.07 – 2026.09</div>
    </div>
    <div class="ba-cv-item__org">元思生肽（Syneron Bio）</div>
    <ul>
      <li>开发面向高成药性大环肽的三维从头生成框架，从天然产物和已上市／临床阶段的大环分子中学习结构先验。</li>
      <li>内部计算评测中优于公司已有的基础模型基线。</li>
    </ul>
  </div>
</section>

<!-- 其他科研经历 -->
<section class="ba-cv-section">
  <h2 class="ba-cv-section__title">其他科研经历</h2>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">FuncFlow：让生成模型编辑蛋白时不丢功能</div>
      <div class="ba-cv-item__date">2026.08 – 2026.09</div>
    </div>
    <div class="ba-cv-item__org">第一作者 · 清华大学</div>
    <ul>
      <li>构建三维感知、可变长度的蛋白生成模型：SaProt/GVP 表征加条件流匹配，并通过交叉注意力把 ProSeek 的残基级打分作为条件注入。</li>
      <li>揭示不少编辑后的设计能通过结构筛选，却把催化残基弄丢了——“结构对了，功能没了”，主张在“折叠保持”之外再加一道残基级功能校验。</li>
    </ul>
  </div>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">ProSEEK-Water：预测结构水的位置</div>
      <div class="ba-cv-item__date">2026.08 – 2026.09</div>
    </div>
    <div class="ba-cv-item__org">第一作者 · 清华大学</div>
    <ul>
      <li>用 3D U-Net 预测蛋白表面与口袋中的结构水位点，输入包含原子类型、极性、可及性和方向性特征。top-2K/1 Å 判据下宏平均召回率 <strong>0.643</strong>，同等条件下 HydraProt 为 0.370、GalaxyWater-CNN 为 0.118。</li>
      <li>用晶体学 omit density 反查预测位点，<strong>82.2%</strong> 的预测水有 &gt; 3σ 的电子密度支持，随机对照位点只有 4.5%；另以 R<sub>free</sub> 作辅助验证。</li>
    </ul>
  </div>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">VenomSeek：从毒素里挖多肽骨架</div>
      <div class="ba-cv-item__date">2025.12 – 2026.09</div>
    </div>
    <div class="ba-cv-item__org">项目成员 · 清华大学</div>
    <ul>
      <li>从约 400 种有毒物种中收集 <strong>5,660 个 AlphaFold Database 结构</strong>，用 FoldMason 把其中 3,936 个高质量多肽结构聚成 <strong>879 个骨架家族</strong>，形成可直接取用的多肽骨架库。</li>
      <li>从骨架区与可变区分别提取设计约束，接到 ProteinMPNN 和 RFdiffusion 上；用于 NET 靶向的二硫键约束多肽设计，最佳实测亲和力 <strong>13.65 µM</strong>。</li>
    </ul>
  </div>
</section>

<!-- 论文发表 -->
<section class="ba-cv-section" id="manuscripts">
  <h2 class="ba-cv-section__title">论文发表与在投</h2>
  <ol style="margin: 0; padding-left: 20px; color: var(--text-secondary); line-height: 1.8; font-size: 0.94rem;">
    <li style="margin-bottom: 12px;">
      <strong>Anji Liu</strong>, J. Li, Y. Wu, F. Kong, Y. Yuan, C. Yan.
      <em>ProSeek maps transferable protein interaction landscapes for downstream prediction and binder design.</em>
      已投 <strong>Nature Methods</strong>，2026。<span class="ba-badge ba-badge--emerald">第一作者</span>
    </li>
    <li style="margin-bottom: 12px;">
      <strong>Anji Liu</strong>, Z. Chen, Y. Yuan, C. Yan.
      <em>ProSeek-Refine: Exploring Interaction-Guided Refinement of Protein Binders.</em>
      撰写中，2026。<span class="ba-badge ba-badge--emerald">第一作者</span>
    </li>
    <li style="margin-bottom: 12px;">
      <strong>Anji Liu</strong>, et al.
      <em>Structural Plausibility Is Not Functional Integrity: Functional Guardrails for Therapeutic Protein Editing.</em>
      已投 <strong>NeurIPS 2026 AI4DD Workshop</strong>。<span class="ba-badge ba-badge--emerald">第一作者</span>
    </li>
    <li style="margin-bottom: 12px;">
      <strong>Anji Liu</strong>, et al.
      <em>Learning to Place Structured Waters: Crystallographic Evidence for Solvent-Aware Drug Design.</em>
      已投 <strong>NeurIPS 2026 AI4DD Workshop</strong>。<span class="ba-badge ba-badge--emerald">第一作者</span>
    </li>
    <li>
      Y. Zhang, X. Zhang, Y. Ren, T. Lin, X. Wang, <strong>Anji Liu</strong>, J. Ma, X. Liu, Y. Yuan, B. Tian.
      <em>A community benchmark reveals limitations in AI design of selective NK2R agonists.</em>
      已投 <strong>Nature Methods</strong>，2026。
    </li>
  </ol>
</section>

<!-- 技术能力 -->
<section class="ba-cv-section">
  <h2 class="ba-cv-section__title">技术能力</h2>
  <div style="display: grid; gap: 14px;">
    <div>
      <strong style="display: block; font-size: 0.88rem; margin-bottom: 6px; color: var(--text-primary);">编程与计算</strong>
      <div class="ba-tags">
        <span class="ba-tag">Python</span><span class="ba-tag">PyTorch</span><span class="ba-tag">Linux</span><span class="ba-tag">Git</span><span class="ba-tag">SLURM</span>
      </div>
    </div>
    <div>
      <strong style="display: block; font-size: 0.88rem; margin-bottom: 6px; color: var(--text-primary);">机器学习</strong>
      <div class="ba-tags">
        <span class="ba-tag">几何深度学习</span><span class="ba-tag">GVP</span><span class="ba-tag">蛋白语言模型</span><span class="ba-tag">表征学习</span><span class="ba-tag">流匹配</span><span class="ba-tag">扩散模型</span><span class="ba-tag">微调</span>
      </div>
    </div>
    <div>
      <strong style="display: block; font-size: 0.88rem; margin-bottom: 6px; color: var(--text-primary);">蛋白与生物分子 AI</strong>
      <div class="ba-tags">
        <span class="ba-tag">AlphaFold</span><span class="ba-tag">Boltz</span><span class="ba-tag">BoltzGen</span><span class="ba-tag">ProteinMPNN</span><span class="ba-tag">RFdiffusion</span><span class="ba-tag">ESM</span><span class="ba-tag">SaProt</span><span class="ba-tag">Foldseek</span><span class="ba-tag">FoldMason</span>
      </div>
    </div>
  </div>
</section>

<!-- 学术组织与科学传播 -->
<section class="ba-cv-section">
  <h2 class="ba-cv-section__title">学术组织与科学传播</h2>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">2025 多肽设计竞赛 · 共同组织者</div>
      <div class="ba-cv-item__date">2025</div>
    </div>
    <div class="ba-cv-item__org">清华大学</div>
    <ul>
      <li>共同组织面向 NK2R 靶向多肽优化的前瞻性设计竞赛，所有参赛设计统一做实验功能评价；参与撰写总结论文，已投 <em>Nature Methods</em>。</li>
    </ul>
  </div>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">蓝极随笔 · 创始人及主编 · 技术公众号</div>
      <div class="ba-cv-item__date">2024 – 至今</div>
    </div>
    <div class="ba-cv-item__org">独立运营科学传播平台</div>
    <ul>
      <li>写 AI4S、蛋白设计与 AI 制药方向的论文精读与方法解析；累计 <strong>130 篇原创</strong>，订阅约 <strong>7,000 人</strong>，读者以科研人员与产业从业者为主。</li>
      <li>行业分析文章阅读量通常 2,000 以上，单篇最高 <strong>1.1 万</strong>；一篇被《知识分子》转载，阅读量 <strong>1.5 万</strong>。</li>
    </ul>
  </div>
</section>
