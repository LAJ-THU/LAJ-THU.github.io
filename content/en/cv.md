---
title: "Curriculum Vitae"
date: 2026-12-10
draft: false
layout: "cv"
description: "Curriculum Vitae of Anji Liu — Ph.D. Candidate in Biology at Tsinghua University focusing on AI for Protein and Peptide Design."
---

<div class="ba-cv-header">
  <div class="ba-cv-header__main">
    <img src="/images/me_at_Hangzhou.JPG" alt="Anji Liu" class="ba-cv-avatar">
    <div>
      <h1 style="margin: 0 0 4px; font-family: var(--font-display); font-size: 1.9rem; font-weight: 800; letter-spacing: -0.03em;">Anji Liu</h1>
      <p style="margin: 0 0 10px; color: var(--text-secondary); font-weight: 500;">
        Ph.D. Candidate in Biology · Tsinghua University · AI for Protein &amp; Peptide Design
      </p>
      <div style="display: flex; flex-wrap: wrap; gap: 8px 16px; font-size: 0.88rem; color: var(--text-muted);">
        <a href="mailto:laj22@mails.tsinghua.edu.cn">laj22@mails.tsinghua.edu.cn</a>
        <a href="https://github.com/LAJ-THU" target="_blank" rel="noopener">github.com/LAJ-THU</a>
        <span>Beijing, China</span>
      </div>
    </div>
  </div>
  <div class="no-print" style="display: flex; gap: 10px; flex-wrap: wrap;">
    <button onclick="window.print()" class="ba-btn ba-btn--primary ba-btn--sm" type="button">
      🖨️ Print / Save PDF
    </button>
    <a href="/zh/cv/" class="ba-btn ba-btn--secondary ba-btn--sm">中文简历</a>
  </div>
</div>

<!-- Research Profile -->
<section class="ba-cv-section">
  <h2 class="ba-cv-section__title">Research Profile</h2>
  <p style="margin: 0; color: var(--text-secondary); line-height: 1.75;">
    Ph.D. candidate at Tsinghua University developing AI methods from practical challenges in protein and peptide design. Built end-to-end computational workflows, identified needs for interaction-aware site selection and redesign, and developed <strong>ProSeek</strong> and <strong>ProSeek-Refine</strong> to address them — both validated in prospective wet-lab experiments.
  </p>
</section>

<!-- Education -->
<section class="ba-cv-section">
  <h2 class="ba-cv-section__title">Education</h2>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">Tsinghua University</div>
      <div class="ba-cv-item__date">2022 – Present (Expected 2027)</div>
    </div>
    <div class="ba-cv-item__org">Ph.D. Candidate in Biology · Advisor: Prof. Chuangye Yan · Beijing, China</div>
  </div>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">ShanghaiTech University</div>
      <div class="ba-cv-item__date">2018 – 2022</div>
    </div>
    <div class="ba-cv-item__org">B.Eng. in Biomedical Engineering · GPA: 3.86 / 4.00 · Rank: 1 / 35 · Shanghai, China</div>
  </div>
</section>

<!-- Selected Research & Industry Experience -->
<section class="ba-cv-section">
  <h2 class="ba-cv-section__title">Selected Research &amp; Industry Experience</h2>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">Protein and Peptide Design — Computational Lead</div>
      <div class="ba-cv-item__date">2023 – Present</div>
    </div>
    <div class="ba-cv-item__org">Tsinghua University</div>
    <ul>
      <li>Built and ran end-to-end design workflows with <strong>RFdiffusion</strong>, <strong>ProteinMPNN</strong>, <strong>AlphaFold/Boltz</strong>, and <strong>BoltzGen</strong> across mini-proteins, nanobodies, and peptides; led scaffold selection, generation, structural filtering, and experimental prioritization.</li>
      <li>Designed IL-33-targeting nanobodies from curated stable VHH scaffolds; experimental validation by collaborators yielded a binder with <strong>K<sub>D</sub> = 8 nM</strong>. Also obtained functional binders across challenging membrane-protein targets (LRP1, SFXN1, NK2R, MCT1, B0AT1) with affinities in the hundred-nM to low-µM range.</li>
      <li>Practical design experience motivated two core questions: <em>where should a binder engage</em>, and <em>which residues should be retained or redesigned</em>? Addressed these through ProSeek interaction maps and guided refinement.</li>
    </ul>
  </div>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">ProSeek — Interaction Modeling to Guide Protein Design</div>
      <div class="ba-cv-item__date">2026.01 – 2026.07</div>
    </div>
    <div class="ba-cv-item__org">First Author · Tsinghua University</div>
    <ul>
      <li>Developed <strong>ProSeek</strong>, a residue-level interaction model combining independently implemented atom- and residue-level GVPs with <strong>SaProt</strong> representations to guide binding-site selection and residue prioritization.</li>
      <li>Achieved protein-interface <strong>AP = 0.838</strong> on a matched post-2021 benchmark of 2,640 chains, compared with <strong>0.723</strong> for PeSTo and <strong>0.677</strong> for ScanNet; fine-tuned the transferable representation for cryptic-pocket, epitope (~20% over DiscoTope-3.0), peripheral membrane contact (&gt;2× over best baseline), and enzyme binding-site prediction.</li>
      <li>Converted predicted PD-L1 interaction patches into hotspot constraints for <strong>BoltzGen</strong>; prospective wet-lab testing yielded 18/30 binders including three sub-100 nM hits with K<sub>D</sub> values of <strong>47.1, 62.6, and 72.7 nM</strong>.</li>
    </ul>
    <div class="ba-cv-note">First-author manuscript submitted to Nature Methods; code release in preparation.</div>
  </div>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">ProSeek-Refine — What to Preserve, Where to Redesign</div>
      <div class="ba-cv-item__date">2026.07 – 2026.09</div>
    </div>
    <div class="ba-cv-item__org">First Author · Tsinghua University</div>
    <ul>
      <li>Integrated ProSeek-derived interaction scores into <strong>template-based binder refinement</strong> to prioritize protected and editable positions, followed by sequence redesign, refolding, and candidate ranking.</li>
      <li>Implemented <strong>cumulative residue locking</strong> and <strong>shared-frontier beam search</strong>; analyzed gains in predicted interface confidence across mini-protein and peptide templates alongside computational cost.</li>
      <li>Designed and optimized an NK2R peptide with <strong>EC<sub>50</sub> = 30.65 nM</strong> and an NK1R/NK2R EC<sub>50</sub> ratio of <strong>4.69</strong>, as measured in receptor-response assays.</li>
    </ul>
    <div class="ba-cv-note">First-author manuscript in preparation.</div>
  </div>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">Macrocyclic Peptide Generative Modeling Intern</div>
      <div class="ba-cv-item__date">Jul – Sep 2026</div>
    </div>
    <div class="ba-cv-item__org">Syneron Bio (元思生肽)</div>
    <ul>
      <li>Developed a <strong>3D de novo generative framework</strong> for drug-like macrocyclic peptides, using structural priors from natural products and approved or clinical-stage macrocyclic therapeutics.</li>
      <li>Improved performance over foundation-model baselines on internal computational benchmarks.</li>
    </ul>
  </div>
</section>

<!-- Additional Research Experience -->
<section class="ba-cv-section">
  <h2 class="ba-cv-section__title">Additional Research Experience</h2>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">FuncFlow — Function-Aware Generative Protein Editing</div>
      <div class="ba-cv-item__date">2026.08 – 2026.09</div>
    </div>
    <div class="ba-cv-item__org">First Author · Tsinghua University</div>
    <ul>
      <li>Developed a <strong>3D-aware variable-length protein generator</strong> using SaProt/GVP representations, conditional flow matching, and ProSeek-derived residue-level conditioning through cross-attention.</li>
      <li>Analyzed editing failures in which designs lose catalytic residues while passing structural filters, motivating residue-level functional checks beyond fold preservation.</li>
    </ul>
  </div>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">ProSEEK-Water — Structured-Water Placement</div>
      <div class="ba-cv-item__date">2026.08 – 2026.09</div>
    </div>
    <div class="ba-cv-item__org">First Author · Tsinghua University</div>
    <ul>
      <li>Developed a <strong>3D U-Net</strong> using atomic, polarity, accessibility, and directional features; reached macro recall of <strong>0.643</strong> versus 0.370 for HydraProt and 0.118 for GalaxyWater-CNN at top-2K/1 Å (K: reference water count).</li>
      <li>Validated predictions against crystallographic omit density, with <strong>82.2%</strong> of learned placements supported at &gt; 3σ versus 4.5% for matched random placements; used R<sub>free</sub> as a secondary check.</li>
    </ul>
  </div>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">VenomSeek — Venom Peptide Scaffold Discovery</div>
      <div class="ba-cv-item__date">2025.12 – 2026.09</div>
    </div>
    <div class="ba-cv-item__org">Project Member · Tsinghua University</div>
    <ul>
      <li>Mined <strong>5,660 AlphaFold Database structures</strong> from ~400 venomous species; clustered 3,936 high-quality peptide structures into <strong>879 scaffold families</strong> using FoldMason.</li>
      <li>Derived framework/variable-region design constraints for ProteinMPNN and RFdiffusion; applied discovered scaffolds to NET-targeting disulfide-constrained peptide design, with best measured affinity of <strong>13.65 µM</strong>.</li>
    </ul>
  </div>
</section>

<!-- Selected Manuscripts -->
<section class="ba-cv-section" id="manuscripts">
  <h2 class="ba-cv-section__title">Selected Manuscripts</h2>
  <ol style="margin: 0; padding-left: 20px; color: var(--text-secondary); line-height: 1.75; font-size: 0.94rem;">
    <li style="margin-bottom: 12px;">
      <strong>Anji Liu</strong>, J. Li, Y. Wu, F. Kong, Y. Yuan, C. Yan.
      <em>ProSeek maps transferable protein interaction landscapes for downstream prediction and binder design.</em>
      Submitted to <strong>Nature Methods</strong>, 2026. <span class="ba-badge ba-badge--emerald">First Author</span>
    </li>
    <li style="margin-bottom: 12px;">
      <strong>Anji Liu</strong>, Z. Chen, Y. Yuan, C. Yan.
      <em>ProSeek-Refine: Exploring Interaction-Guided Refinement of Protein Binders.</em>
      Manuscript in preparation, 2026. <span class="ba-badge ba-badge--emerald">First Author</span>
    </li>
    <li style="margin-bottom: 12px;">
      <strong>Anji Liu</strong>, et al.
      <em>Structural Plausibility Is Not Functional Integrity: Functional Guardrails for Therapeutic Protein Editing.</em>
      Submitted to the <strong>NeurIPS 2026 AI4DD Workshop</strong>. <span class="ba-badge ba-badge--emerald">First Author</span>
    </li>
    <li style="margin-bottom: 12px;">
      <strong>Anji Liu</strong>, et al.
      <em>Learning to Place Structured Waters: Crystallographic Evidence for Solvent-Aware Drug Design.</em>
      Submitted to the <strong>NeurIPS 2026 AI4DD Workshop</strong>. <span class="ba-badge ba-badge--emerald">First Author</span>
    </li>
    <li>
      Y. Zhang, X. Zhang, Y. Ren, T. Lin, X. Wang, <strong>Anji Liu</strong>, J. Ma, X. Liu, Y. Yuan, B. Tian.
      <em>A community benchmark reveals limitations in AI design of selective NK2R agonists.</em>
      Submitted to <strong>Nature Methods</strong>, 2026.
    </li>
  </ol>
</section>

<!-- Technical Skills -->
<section class="ba-cv-section">
  <h2 class="ba-cv-section__title">Technical Skills</h2>
  <div style="display: grid; gap: 14px;">
    <div>
      <strong style="display: block; font-size: 0.88rem; margin-bottom: 6px; color: var(--text-primary);">Programming &amp; Computing</strong>
      <div class="ba-tags">
        <span class="ba-tag">Python</span><span class="ba-tag">PyTorch</span><span class="ba-tag">Linux</span><span class="ba-tag">Git</span><span class="ba-tag">SLURM</span>
      </div>
    </div>
    <div>
      <strong style="display: block; font-size: 0.88rem; margin-bottom: 6px; color: var(--text-primary);">Machine Learning</strong>
      <div class="ba-tags">
        <span class="ba-tag">Geometric Deep Learning</span><span class="ba-tag">GVPs</span><span class="ba-tag">Protein Language Models</span><span class="ba-tag">Representation Learning</span><span class="ba-tag">Flow Matching</span><span class="ba-tag">Diffusion Models</span><span class="ba-tag">Fine-Tuning</span>
      </div>
    </div>
    <div>
      <strong style="display: block; font-size: 0.88rem; margin-bottom: 6px; color: var(--text-primary);">Protein &amp; Biomolecular AI</strong>
      <div class="ba-tags">
        <span class="ba-tag">AlphaFold</span><span class="ba-tag">Boltz</span><span class="ba-tag">BoltzGen</span><span class="ba-tag">ProteinMPNN</span><span class="ba-tag">RFdiffusion</span><span class="ba-tag">ESM</span><span class="ba-tag">SaProt</span><span class="ba-tag">Foldseek</span><span class="ba-tag">FoldMason</span>
      </div>
    </div>
  </div>
</section>

<!-- Academic Leadership & Science Communication -->
<section class="ba-cv-section">
  <h2 class="ba-cv-section__title">Academic Leadership &amp; Science Communication</h2>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">Organizer, 2025 Peptide Design Competition</div>
      <div class="ba-cv-item__date">2025</div>
    </div>
    <div class="ba-cv-item__org">Tsinghua University</div>
    <ul>
      <li>Co-organized a prospective NK2R peptide-design competition with unified experimental functional evaluation; co-authored the benchmark manuscript submitted to <em>Nature Methods</em>.</li>
    </ul>
  </div>

  <div class="ba-cv-item">
    <div class="ba-cv-item__head">
      <div class="ba-cv-item__role">Founder and Editor, Lanji Notes (蓝极随笔)</div>
      <div class="ba-cv-item__date">2024 – Present</div>
    </div>
    <div class="ba-cv-item__org">Independent Science-Communication Platform</div>
    <ul>
      <li>Independently operate a technical WeChat Official Account focused on AI4S, protein design, and AI drug discovery; <strong>130+ original articles</strong> and ~<strong>7,000 subscribers</strong> across academia and industry.</li>
      <li>Industry analysis pieces regularly exceed 2,000 views (top single piece: <strong>11,000+ views</strong>); one article was republished by <em>The Intellectual (知识分子)</em> with <strong>15,000+ views</strong>.</li>
    </ul>
  </div>
</section>
