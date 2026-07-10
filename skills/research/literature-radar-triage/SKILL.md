---
name: literature-radar-triage
description: "Use when scoring Literature Radar candidates for novelty, tractability, therapeutic relevance, and causal evidence."
version: 1.2.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [research, literature, triage, drug-discovery, scoring]
    related_skills: [literature-radar, literature-radar-notion-sync]
---

# Literature Radar Triage

## Overview

This skill covers the judgment step of Literature Radar: deciding which candidates survive Stage 2 and why.

The bar is not merely "good paper." The bar is:

**new or underexploited biology with a plausible therapeutic angle.**

The exact emphasis should be steered by the current topic lens and by repeated feedback from prior reviewed rows.

## When to Use

Use this skill when you need to:

- score `candidates.json` into Tier 1 / Tier 2 / reject
- explain why a paper is or is not a strong radar hit
- produce structured fields for `scored.json`
- calibrate scoring language so the output is consistent day to day
- apply the current topic lens during ranking

Do **not** use this skill for:

- broad domain reviews
- bibliographic cleanup only
- Notion schema work

## Topic-lens input

Before scoring, review the current topic lens.

At minimum, know:

- what disease areas or biology patterns are currently prioritized
- what intervention handles count as especially attractive
- what topics or evidence patterns are being deprioritized
- what recent comment patterns should change the bar

If the lens is unclear, scoring will drift.

## Four-question filter

For every candidate, answer these in order:

1. **Novel biology?**  
   New factor, mechanism, receptor-ligand axis, circuit, or vulnerability?
2. **Tractable intervention handle?**  
   Secreted factor, receptor, enzyme, antibody path, degrader path, peptide, gene/RNA, or another credible modality?
3. **Meaningful therapeutic angle?**  
   Clear disease or intervention value, not just biological curiosity?
4. **Causal evidence?**  
   In-vivo or intervention-grade evidence rather than descriptive association?

If the answer to 1 or 2 is weak, the paper usually dies.
If 1–2 are strong but 3 is weak, that is often Tier 2.
If 4 is weak, be skeptical of any Tier 1 claim.

## Tier definitions

### Tier 1 — strong opportunity
Use only when all of the following are true:

- biology is genuinely fresh or underexploited
- therapeutic mapping is obvious enough to act on
- intervention handle is clear
- evidence is causal enough to justify follow-up
- the story is differentiated enough to be worth special attention

Set `follow_up: true`.

### Tier 2 — promising but limited
Use when there is real actionability, but one of the following prevents Tier 1:

- target/pathway is partly crowded
- novelty is mechanistically meaningful but not strong enough
- evidence is promising but not yet decisive enough
- modality story is plausible rather than de-risked

### Reject
Reject when the paper is mainly:

- correlational
- descriptive omics
- methods / AI benchmark
- review / perspective / case report
- crowded target with no new angle
- biologically interesting but not intervention-ready

## Output schema

Each retained item should include:

- `tier`
- `llm_score` (0–10)
- `target`
- `indication`
- `modality`
- `archetype`
- `why`
- `follow_up`

Recommended modality labels:

- `secreted/hormone`
- `GPCR/receptor`
- `small molecule`
- `degrader`
- `antibody/biologic`
- `gene/RNA`
- `peptide`
- `other`
- `unknown`

## Scoring heuristics

### Positive signals

- secreted factor or extracellular checkpoint with disease leverage
- new ligand-receptor or intercellular signaling axis
- clean genetic or dosing perturbation with phenotype rescue
- clear disease map to a tractable handle
- underexploited biology with an obvious next experiment or modality

### Negative signals

- target already in many drug programs
- biomarker-only story with no perturbation
- high excitement but low mechanism
- strong structural chemistry on an old node without a new disease angle
- compelling basic science with no therapeutic foothold

## Writing style for `why`

Keep `why` to 1–2 sharp sentences.

Good `why` language does two things:

1. names the strongest reason the paper survived
2. names the exact reason it failed to rank higher

## Preference-learning posture

When you notice repeated comments like:

- "too crowded"
- "interesting extracellular biology"
- "no intervention handle"
- "follow this disease area more"

translate those patterns into future topic-lens edits rather than treating them as one-off commentary.

## Common Pitfalls

1. **Scoring without checking the topic lens first.**  
   The same paper can rank differently under a different lens.
2. **Calling crowded-target chemistry Tier 1.**  
   Great medicinal chemistry is often Tier 2.
3. **Letting journal prestige substitute for novelty.**  
   Nature/Science/Cell can still be rejects.
4. **Overreading descriptive human data.**  
   If the perturbation story is absent, be skeptical.

## Verification Checklist

- [ ] The current topic lens was reviewed before scoring
- [ ] Every retained paper passed the four-question filter
- [ ] Tier 1 was used sparingly and only for truly strong opportunities
- [ ] Tier 2 papers have a concrete intervention handle
- [ ] Rejected papers were not kept just because they were high-profile
- [ ] `why` states both the strongest positive and the limiting caveat

