---
title: "ProSEEK-Water: Crystallographically Validated Structured-Water Placement"
date: 2026-09-15
draft: false
tags: ["ProSEEK-Water", "3D U-Net", "Crystallography", "Drug Design", "NeurIPS"]
description: "Learning to place structured waters across protein surfaces and pockets, validated against crystallographic omit electron density."
---

<div class="ba-metrics" style="margin-bottom: 20px;">
  <div class="ba-metric"><strong>0.643</strong><span>Macro Recall @ top-2K / 1 Å</span></div>
  <div class="ba-metric"><strong>82.2%</strong><span>Supported at &gt; 3σ Omit Density</span></div>
  <div class="ba-metric"><strong>vs. 4.5%</strong><span>Matched Random Control</span></div>
</div>

<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 28px;">
  <span class="ba-badge ba-badge--amber">NeurIPS 2026 AI4DD Workshop · Submitted</span>
  <span class="ba-badge ba-badge--emerald">First Author · Anji Liu</span>
</div>

## Overview

Ordered water molecules play pivotal roles in ligand recognition, binding affinity, and protein–protein interfaces, yet are frequently omitted in standard structure-based design pipelines. **ProSEEK-Water** is a **3D U-Net** leveraging atomic, polarity, solvent accessibility, and directional features to predict structured water placements across protein surfaces and binding pockets.

## Key Results

- **Benchmark Performance**: Achieves **0.643** macro recall at top-2K / 1 Å (where K is the reference water count), compared with **0.370** for HydraProt and **0.118** for GalaxyWater-CNN.
- **Crystallographic Validation**: Going beyond coordinate metrics, we checked predicted sites directly against crystallographic **omit electron density maps**: **82.2%** of learned water placements are supported at **> 3σ**, versus only **4.5%** for matched random placements, corroborated by R<sub>free</sub> checks.

## Citation

```bibtex
@inproceedings{liu2026proseekwater,
  title     = {Learning to Place Structured Waters: Crystallographic Evidence for Solvent-Aware Drug Design},
  author    = {Liu, Anji and others},
  booktitle = {NeurIPS 2026 AI4DD Workshop (Submitted)},
  year      = {2026}
}
```
