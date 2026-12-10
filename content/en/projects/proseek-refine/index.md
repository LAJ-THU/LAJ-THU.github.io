---
title: "ProSeek-Refine: Interaction-Guided Refinement of Protein Binders"
date: 2026-09-01
draft: false
tags: ["ProSeek-Refine", "Binder Optimization", "Beam Search", "Peptide Design", "NK2R"]
description: "What to preserve, where to redesign: iterative template-based binder refinement combining cumulative residue locking and shared-frontier beam search."
---

<div class="ba-metrics" style="margin-bottom: 20px;">
  <div class="ba-metric"><strong>EC<sub>50</sub> = 30.65 nM</strong><span>NK2R Peptide Agonist</span></div>
  <div class="ba-metric"><strong>4.69×</strong><span>NK1R / NK2R Selectivity</span></div>
</div>

<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 28px;">
  <span class="ba-badge ba-badge--violet">Manuscript in Preparation (2026)</span>
  <span class="ba-badge ba-badge--emerald">First Author · Anji Liu</span>
</div>

## Overview

When optimizing an existing mini-protein or peptide template, naive sequence redesign often mutates critical anchor residues while wasting sampling budget on uninformative regions. **ProSeek-Refine** uses residue-level interaction scores from [ProSeek](/en/projects/proseek/) to partition template residues into **protected** and **editable** positions within an iterative redesign–refold–rank loop.

## Core Mechanisms

1. **Cumulative Residue Locking**: High-confidence interface positions discovered in earlier rounds are progressively locked so subsequent iterations never undo beneficial contacts.
2. **Shared-Frontier Beam Search**: Multiple templates share a unified search frontier rather than running isolated trajectories, maximizing interface confidence gains per unit of compute.

## Experimental Validation

Applied to selective **NK2R** peptide optimization, ProSeek-Refine produced a binder validated in receptor-response assays with **EC<sub>50</sub> = 30.65 nM** and an **NK1R/NK2R EC<sub>50</sub> selectivity ratio of 4.69**.

## Citation

```bibtex
@article{liu2026proseekrefine,
  title   = {ProSeek-Refine: Exploring Interaction-Guided Refinement of Protein Binders},
  author  = {Liu, Anji and Chen, Z. and Yuan, Y. and Yan, Chuangye},
  journal = {Manuscript in preparation},
  year    = {2026}
}
```
