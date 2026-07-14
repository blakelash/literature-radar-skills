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

**Current scope (as of 2026-07-14):** general therapeutic biology — the user is a
scientist who wants to stay current across the field, not one narrow axis. Run the
default rubric broadly. See `interests-memory.md` in this same directory for what has
been learned about specific preferences so far, and narrow/adjust this lens as that
memory grows from the user's comments on Notion.

## Prioritize

<!-- What you want surfaced. Be specific: mechanisms, axes, modalities, disease areas. -->

- new or underexploited mechanisms, targets, or ligand-receptor axes with a credible
  path to a drug (small molecule, biologic, degrader, gene/RNA, peptide)
- known standing interest: the PTER / N-acetyltaurine / GFRAL non-GLP1 obesity axis
  (see the worked example below) — surface anything advancing this specific axis as
  an automatic Tier 1 candidate, but do not narrow the whole lens to obesity

## Deprioritize / exclude

<!-- What you do NOT want, even if it is high-profile. -->

- reviews, perspectives, case reports
- pure methods / benchmark papers
- correlational / descriptive-omics with no intervention handle
- crowded targets with no genuinely new angle

## Automatic Tier 1 (optional)

<!-- Specific signals that should always float to the top for you. -->

- a credible step toward an oral PTER inhibitor, or other N-acetyltaurine/GFRAL-axis
  drug progress

---

## Example lens — PTER / non-GLP1 obesity

> This is the worked example used in the Demo 4 walkthrough. Replace it with your own.

**Why I care:** I loved the PTER paper (Wei et al., *Nature* 2024,
[s41586-024-07801-6](https://doi.org/10.1038/s41586-024-07801-6)). PTER hydrolyzes
N-acetyltaurine, and blocking it (Pter knockout / NAT administration) suppresses
feeding and diet-induced obesity via GFRAL — an anti-obesity mechanism that is **not
GLP-1-based**. I want to track the non-GLP1 obesity frontier and, especially, anything
pushing this axis toward a drug.

**Prioritize:**
- PTER inhibitors (bonus if oral); N-acetyltaurine / taurine-axis pharmacology
- GFRAL / GDF15 agonists and other central appetite / energy-balance targets
- novel, non-incretin obesity or feeding-control biology with causal evidence

**Deprioritize:**
- incremental GLP-1 / GIP / amylin analog papers, unless they reveal genuinely new biology

**Automatic Tier 1:**
- a credible step toward an oral PTER inhibitor

