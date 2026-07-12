# Lens (edit me)

The **lens** is the one part of this repo you are meant to change. It states what the
radar should hunt for and what to ignore. The mining, ranking mechanics, and Notion
sink stay the same no matter what you put here — only this file changes per user.

Copy this file, edit the block below, and point your runner prompt at it (see the
Demo 4 routine prompt and `../literature-radar-triage/references/ranking-rubric.md`).

---

## Focus statement

New or underexploited biology with a plausible, undeveloped therapeutic angle, backed
by causal evidence. Not "good paper," not journal prestige.

## Prioritize

<!-- What you want surfaced. Be specific: mechanisms, axes, modalities, disease areas. -->

**Why I care:** I loved the PTER paper (Wei et al., *Nature* 2024,
[s41586-024-07801-6](https://doi.org/10.1038/s41586-024-07801-6)). PTER hydrolyzes
N-acetyltaurine, and blocking it (Pter knockout / NAT administration) suppresses
feeding and diet-induced obesity via GFRAL — an anti-obesity mechanism that is **not
GLP-1-based**. I want to track the non-GLP1 obesity frontier and, especially, anything
pushing this axis toward a drug.

- PTER inhibitors (bonus if oral); N-acetyltaurine / taurine-axis pharmacology
- GFRAL / GDF15 agonists and other central appetite / energy-balance targets
- novel, non-incretin obesity or feeding-control biology with causal evidence
- new secreted factors, hormones, receptors, or enzymes with a druggable handle in
  adipose biology, thermogenesis, or hypothalamic appetite circuits

## Deprioritize / exclude

<!-- What you do NOT want, even if it is high-profile. -->

- incremental GLP-1 / GIP / amylin analog papers, unless they reveal genuinely new biology
- reviews, perspectives, case reports
- pure methods / benchmark papers
- correlational / descriptive-omics with no intervention handle
- crowded targets with no genuinely new angle
- **modality/tooling advances on already-known biology** (e.g. a clever degrader or
  oligonucleotide chemistry applied to a target whose biology isn't new) — explicit
  feedback (see `user-interests.md`) marked two papers like this "No" even though the
  engineering was neat, because the underlying biology wasn't novel

## Automatic Tier 1 (optional)

<!-- Specific signals that should always float to the top for you. -->

- a credible step toward an oral PTER inhibitor
- any genuinely new non-incretin appetite/energy-balance axis with strong in-vivo
  causal evidence

---

See `user-interests.md` in this same directory for the running log of explicit
feedback and how this lens should evolve over time.

