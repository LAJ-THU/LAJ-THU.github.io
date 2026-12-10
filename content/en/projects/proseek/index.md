---
title: "ProSeek: Transferable Protein Interaction Landscapes for Binder Design"
date: 2026-07-01
draft: false
tags: ["ProSeek", "Protein Design", "GVP", "SaProt", "BoltzGen", "Interaction Prediction"]
description: "Residue-level protein interaction foundation model combining atom- and residue-level GVPs with SaProt to guide binding-site selection and prospective binder design."
---

<div class="ba-metrics" style="margin-bottom: 20px;">
  <div class="ba-metric"><strong>AP = 0.838</strong><span>Post-2021 Interface (2,640 chains)</span></div>
  <div class="ba-metric"><strong>18 / 30</strong><span>Prospective PD-L1 Binders</span></div>
  <div class="ba-metric"><strong>47.1 / 62.6 / 72.7 nM</strong><span>Sub-100 nM K<sub>D</sub> Hits</span></div>
</div>

<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 28px;">
  <!-- Replace href="#" with actual URLs once released -->
  <span class="ba-badge ba-badge--accent">Nature Methods · Submitted (2026)</span>
  <span class="ba-badge ba-badge--emerald">First Author · Anji Liu</span>
  <a href="https://github.com/LAJ-THU" target="_blank" rel="noopener" class="ba-btn ba-btn--secondary ba-btn--sm">Code (Release in Prep)</a>
  <!-- Uncomment when ProSeek web server is mounted at proseek.bluearctic.top or /proseek/ -->
  <!-- <a href="https://proseek.bluearctic.top" target="_blank" rel="noopener" class="ba-btn ba-btn--primary ba-btn--sm">Launch ProSeek Web Server →</a> -->
</div>

## Overview

In practical *de novo* protein and peptide design, choosing **where on a target surface a binder should engage** remains a critical bottleneck. **ProSeek** is a residue-level interaction foundation model that fuses independently implemented atom-level and residue-level Geometric Vector Perceptrons (GVPs) with **SaProt** structure-aware sequence representations to map transferable protein interaction landscapes.

## Key Results

- **Protein–Protein Interface Prediction**: On a matched post-2021 benchmark of **2,640 protein chains**, ProSeek achieves **AP = 0.838**, substantially outperforming **PeSTo (0.723)** and **ScanNet (0.677)** under identical evaluation splits.
- **Transferable Downstream Tasks**: Rather than acting as a single-task predictor, ProSeek's learned representation transfers cleanly via fine-tuning to four distinct tasks — **cryptic pockets**, **antibody epitopes** (~20% improvement over DiscoTope-3.0), **peripheral membrane protein (PMP) contact surfaces** (>2× over the strongest baseline), and **enzyme binding sites**.
- **Prospective Wet-Lab Binder Design**: Converting ProSeek-predicted PD-L1 interaction patches directly into hotspot constraints for **BoltzGen** yielded **18/30** experimentally verified binders, including three sub-100 nM hits (**K<sub>D</sub> = 47.1, 62.6, and 72.7 nM**).

## Architecture & Ecosystem

ProSeek's representation and codebase serve as the shared foundation for downstream projects:
- **[ProSeek-Refine](/en/projects/proseek-refine/)**: Interaction-guided iterative binder refinement.
- **[FuncFlow](/en/projects/funcflow/)**: Function-aware conditional flow matching for variable-length protein editing.
- **[ProSEEK-Water](/en/projects/proseek-water/)**: Crystallographically validated structured-water placement.

## Figures & Interactive Demo

> *Upload figure images into `content/en/projects/proseek/images/` (e.g. `overview.png`) and uncomment the web server link above once `proseek.bluearctic.top` is live.*

## Citation

```bibtex
@article{liu2026proseek,
  title   = {ProSeek maps transferable protein interaction landscapes for downstream prediction and binder design},
  author  = {Liu, Anji and Li, J. and Wu, Y. and Kong, F. and Yuan, Y. and Yan, Chuangye},
  journal = {Submitted to Nature Methods},
  year    = {2026}
}
```
