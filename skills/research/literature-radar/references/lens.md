# Lens (edit me)

The **lens** is the one part of this repo you are meant to change. It states what the
radar should hunt for and what to ignore. The mining, ranking mechanics, and Notion
sink stay the same no matter what you put here — only this file changes per user.

Copy this file, edit the block below, and point your runner prompt at it (see the
Demo 4 routine prompt and `../literature-radar-triage/references/ranking-rubric.md`).

---

## Active lens — PTER / non-GLP1 obesity (confirmed live, 2026-07-13)

> Confirmed as the real, in-use lens by cross-referencing the live "🔬 Literature Radar"
> Notion page (self-provisioned 2026-07-10, run again 2026-07-12 and 2026-07-13) — its
> own description states this lens verbatim, and its 11 tracked rows are all non-GLP1
> obesity/energy-balance papers. This is no longer just the worked example; it is the
> operative lens until Blake changes it. Do not replace it with a generic "therapeutic
> biology" scan.

**Why I care:** I loved the PTER paper (Wei et al., *Nature* 2024,
[s41586-024-07801-6](https://doi.org/10.1038/s41586-024-07801-6)). PTER hydrolyzes
N-acetyltaurine, and blocking it (Pter knockout / NAT administration) suppresses
feeding and diet-induced obesity via GFRAL — an anti-obesity mechanism that is **not
GLP-1-based**. I want to track the non-GLP1 obesity frontier and, especially, anything
pushing this axis toward a drug.

## Focus statement

Novel or underexploited non-incretin obesity / appetite / energy-balance biology with a
plausible, undeveloped therapeutic angle, backed by causal evidence. Not "good paper,"
not journal prestige.

## Prioritize

- PTER inhibitors (bonus if oral); N-acetyltaurine / taurine-axis pharmacology
- GFRAL / GDF15 agonists and other central appetite / energy-balance targets
- novel, non-incretin obesity or feeding-control biology with causal evidence
- adjacent obesity-metabolic-disease mechanisms even without a direct appetite angle,
  when the target is fresh/underexploited (e.g. hepatic/adipose metabolic-enzyme axes,
  novel adipokines/myokines/hepatokines, E3-ligase or trafficking nodes in
  adipogenesis/insulin sensitivity) — precedent: ASS1 urea-cycle (Tier 1), IMPA2
  thermogenesis (Tier 1), PP5 degrader (Tier 1), FBXO2-insulin receptor (Tier 2)

## Deprioritize / exclude

- reviews, perspectives, case reports
- pure methods / benchmark papers
- correlational / descriptive-omics with no intervention handle
- crowded targets with no genuinely new angle
- incremental GLP-1 / GIP / amylin analog papers, unless they reveal genuinely new
  biology (a new receptor-bearing cell type, a new endogenous mechanism, etc.) —
  pure receptor-engineering/agonist-vs-antagonist comparisons do not qualify

## Automatic Tier 1

- a credible step toward an oral PTER inhibitor
- a first-in-class degrader, agonist, or gene-therapy approach with in vivo body-weight
  or feeding rescue on a genuinely new, druggable node

---

## Other Notion artifacts observed in the workspace (do not touch, do not duplicate)

There is a separate, more elaborate system already in the workspace: a "Non-GLP
Anti-Obesity Literature Radar" page with a "Tracked Papers" database (columns include
`Verdict`, `My Comments`, `Needs Discussion`, `Priority`, `Deep-Dive Instructions`,
`Computational Project Instructions`). It looks like a Demo-5-style feedback-loop
artifact built on a broader, less-curated candidate pool (many entries are Watch/New
with no lens filter applied yet). As of 2026-07-13 it has no real Verdict/My Comments
feedback from Blake yet (only one seeded "Yes"). This repo's skills are monitoring-only
(Demo 4) and own the separate "🔬 Literature Radar" page/database — leave the Tracked
Papers system alone; it is not this routine's to manage. If Blake starts filling in
Verdict/My Comments there, a future run should read it as a genuine preference signal.

