---
title: "FuncFlow: Function-Aware Generative Protein Editing"
date: 2026-09-15
draft: false
tags: ["FuncFlow", "Flow Matching", "Protein Editing", "Functional Guardrails", "NeurIPS"]
description: "Structural plausibility is not functional integrity: 3D-aware variable-length protein editing with ProSeek residue-level functional conditioning."
---

<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 28px;">
  <span class="ba-badge ba-badge--amber">NeurIPS 2026 AI4DD Workshop · Submitted</span>
  <span class="ba-badge ba-badge--emerald">First Author · Anji Liu</span>
</div>

## Overview

Many generative protein-editing designs pass standard structural plausibility filters (high pLDDT, low self-consistency RMSD) while silently destroying catalytic or binding residues — **the fold survives, but the function is gone**.

**FuncFlow** introduces a **3D-aware variable-length protein generator** combining SaProt/GVP representations, conditional flow matching, and residue-level functional conditioning derived from [ProSeek](/en/projects/proseek/) via cross-attention.

## Key Contributions

- Systematically characterizes failure modes where structurally plausible edits lose key functional residues.
- Demonstrates that injecting residue-level interaction/functional conditioning into conditional flow matching serves as an effective guardrail beyond fold preservation.

## Citation

```bibtex
@inproceedings{liu2026funcflow,
  title     = {Structural Plausibility Is Not Functional Integrity: Functional Guardrails for Therapeutic Protein Editing},
  author    = {Liu, Anji and others},
  booktitle = {NeurIPS 2026 AI4DD Workshop (Submitted)},
  year      = {2026}
}
```
