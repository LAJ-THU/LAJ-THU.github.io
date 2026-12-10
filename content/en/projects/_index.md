---
title: "Research & Projects"
date: 2026-12-10
draft: false
description: "Interaction-aware AI systems, generative protein/peptide design frameworks, and open scientific tools."
hide_list: true
---

<div class="ba-bento" style="margin-top: 8px;">

  <article id="proseek" class="ba-card ba-card--featured ba-card--span-12">
    <div>
      <div class="ba-card__top">
        <span class="ba-badge ba-badge--accent">Flagship · Nature Methods (Submitted)</span>
        <span class="ba-badge ba-badge--emerald">Prospective Wet-Lab Validated</span>
      </div>
      <h2 class="ba-card__title" style="border: none; margin: 0 0 10px; padding: 0; font-size: 1.45rem;">ProSeek — Transferable Protein Interaction Landscapes</h2>
      <p class="ba-card__body">
        Independently implemented atom- and residue-level Geometric Vector Perceptrons (GVPs) fused with SaProt sequence–structure representations to predict residue-level interaction propensity. Beyond achieving <strong>AP = 0.838</strong> on a strict post-2021 benchmark (2,640 chains; PeSTo 0.723, ScanNet 0.677), the same representation transfers to cryptic pockets, antibody epitopes (~20% over DiscoTope-3.0), peripheral membrane contacts (&gt;2× over best baseline), and enzyme binding sites. Prospective PD-L1 hotspot-guided BoltzGen design produced <strong>18/30</strong> verified binders including three sub-100 nM hits (<strong>47.1, 62.6, 72.7 nM</strong>).
      </p>
      <div class="ba-metrics">
        <div class="ba-metric"><strong>AP = 0.838</strong><span>Interface Benchmark</span></div>
        <div class="ba-metric"><strong>18 / 30</strong><span>PD-L1 Wet-Lab Hits</span></div>
        <div class="ba-metric"><strong>47.1 nM</strong><span>Best PD-L1 K<sub>D</sub></span></div>
      </div>
    </div>
    <div class="ba-card__footer">
      <div class="ba-tags">
        <span class="ba-tag">GVP</span><span class="ba-tag">SaProt</span><span class="ba-tag">BoltzGen</span><span class="ba-tag">Code Release in Prep</span>
      </div>
      <a href="/en/projects/proseek/" class="ba-btn ba-btn--primary ba-btn--sm">Project Page →</a>
    </div>
  </article>

  <article id="proseek-refine" class="ba-card ba-card--span-6">
    <div>
      <div class="ba-card__top">
        <span class="ba-badge ba-badge--violet">Manuscript in Prep · First Author</span>
        <span class="ba-badge ba-badge--emerald">NK2R Selective Agonist</span>
      </div>
      <h2 class="ba-card__title" style="border: none; margin: 0 0 10px; padding: 0;">ProSeek-Refine</h2>
      <p class="ba-card__body">
        Template-based binder refinement guided by ProSeek interaction scores. Combines <strong>cumulative residue locking</strong> with <strong>shared-frontier beam search</strong> across mini-protein and peptide templates, achieving <strong>EC<sub>50</sub> = 30.65 nM</strong> on NK2R with a <strong>4.69×</strong> NK1R/NK2R selectivity ratio.
      </p>
    </div>
    <div class="ba-card__footer">
      <div class="ba-tags"><span class="ba-tag">Binder Refinement</span><span class="ba-tag">Beam Search</span></div>
      <a href="/en/projects/proseek-refine/" class="ba-btn ba-btn--secondary ba-btn--sm">Project Page →</a>
    </div>
  </article>

  <article id="funcflow" class="ba-card ba-card--span-6">
    <div>
      <div class="ba-card__top">
        <span class="ba-badge ba-badge--amber">NeurIPS 2026 AI4DD · Submitted</span>
      </div>
      <h2 class="ba-card__title" style="border: none; margin: 0 0 10px; padding: 0;">FuncFlow</h2>
      <p class="ba-card__body">
        3D-aware variable-length protein generator built on SaProt/GVP and conditional flow matching with ProSeek residue-level cross-attention. Demonstrates why structural plausibility alone fails to preserve catalytic residues and establishes residue-level functional guardrails.
      </p>
    </div>
    <div class="ba-card__footer">
      <div class="ba-tags"><span class="ba-tag">Flow Matching</span><span class="ba-tag">Protein Editing</span></div>
      <a href="/en/projects/funcflow/" class="ba-btn ba-btn--secondary ba-btn--sm">Project Page →</a>
    </div>
  </article>

  <article id="proseek-water" class="ba-card ba-card--span-6">
    <div>
      <div class="ba-card__top">
        <span class="ba-badge ba-badge--amber">NeurIPS 2026 AI4DD · Submitted</span>
      </div>
      <h2 class="ba-card__title" style="border: none; margin: 0 0 10px; padding: 0;">ProSEEK-Water</h2>
      <p class="ba-card__body">
        3D U-Net predicting structured-water placements across protein surfaces and pockets. Reaches <strong>0.643</strong> macro recall at top-2K/1 Å (vs. 0.370 HydraProt, 0.118 GalaxyWater-CNN), with <strong>82.2%</strong> validated at &gt; 3σ in crystallographic omit density maps.
      </p>
    </div>
    <div class="ba-card__footer">
      <div class="ba-tags"><span class="ba-tag">3D U-Net</span><span class="ba-tag">Crystallography</span></div>
      <a href="/en/projects/proseek-water/" class="ba-btn ba-btn--secondary ba-btn--sm">Project Page →</a>
    </div>
  </article>

  <article id="venomseek" class="ba-card ba-card--span-6">
    <div>
      <div class="ba-card__top">
        <span class="ba-badge">Scaffold Mining · Tsinghua</span>
      </div>
      <h2 class="ba-card__title" style="border: none; margin: 0 0 10px; padding: 0;">VenomSeek</h2>
      <p class="ba-card__body">
        Mined 5,660 AlphaFold Database structures from ~400 venomous species and clustered 3,936 high-quality peptides into <strong>879 scaffold families</strong> via FoldMason. Applied to NET-targeting disulfide-constrained peptide design (best measured affinity: <strong>13.65 µM</strong>).
      </p>
    </div>
    <div class="ba-card__footer">
      <div class="ba-tags"><span class="ba-tag">FoldMason</span><span class="ba-tag">Disulfide Peptides</span></div>
      <a href="/en/projects/venomseek/" class="ba-btn ba-btn--secondary ba-btn--sm">Project Page →</a>
    </div>
  </article>

  <article id="glycoviewer" class="ba-card ba-card--span-12">
    <div>
      <div class="ba-card__top">
        <span class="ba-badge ba-badge--accent">Web Tool · Live on BlueArctic</span>
      </div>
      <h2 class="ba-card__title" style="border: none; margin: 0 0 10px; padding: 0;">GlycoViewer</h2>
      <p class="ba-card__body">
        Lightweight browser-based tool hosted directly under <code>bluearctic.top/tool/glycoviewer/</code> for interactive glycan &amp; biomolecular inspection.
      </p>
    </div>
    <div class="ba-card__footer">
      <div class="ba-tags"><span class="ba-tag">Web Tool</span><span class="ba-tag">Static Hosting</span></div>
      <a href="/tool/glycoviewer/" class="ba-btn ba-btn--primary ba-btn--sm">Launch GlycoViewer →</a>
    </div>
  </article>

</div>
