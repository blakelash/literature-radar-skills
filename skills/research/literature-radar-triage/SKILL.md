---
name: literature-radar-triage
description: "Use when scoring Literature Radar candidates for novelty, tractability, therapeutic relevance, and causal evidence into Tier 1 / Tier 2 / reject."
version: 2.0.0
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

This skill is the judgment step: decide which candidates survive Stage 2, assign a tier and score, and produce the structured fields the sink needs.

The lens is the one configurable input (`../literature-radar/references/lens.md`). Its default focus:

**new or underexploited biology with a plausible, undeveloped therapeutic angle, backed by causal evidence.**

Not "good paper." Not journal prestige. A user lens can narrow this (the shipped example targets PTER / non-GLP1 obesity); read it before scoring and let its prioritize / deprioritize / automatic-Tier-1 entries steer the tiers.

## When to Use

Use this skill when you need to:

- score a candidate list into Tier 1 / Tier 2 / reject
- explain why a paper is or is not a strong radar hit
- produce structured fields (`tier`, `llm_score`, `target`, `indication`, `modality`, `archetype`, `why`, `follow_up`)
- order a digest of retained papers

Do **not** use this skill for:

- broad domain reviews
- bibliographic cleanup
- Notion schema work (see `literature-radar-notion-sync`)

## Two-stage flow

1. **Lexical prefilter (recall-first)** — cheap keyword scoring cuts hundreds of candidates to a few dozen. Bias toward keeping borderline papers; the prefilter never makes a final call. See the boost/penalty term groups in `references/ranking-rubric.md`.
2. **LLM triage (precision-first)** — apply the four-question filter below to each survivor, assign tier + score, drop rejects.

## Four-question filter

For every candidate, answer in order:

1. **Novel biology?** New factor, mechanism, receptor-ligand axis, circuit, or vulnerability?
2. **Tractable intervention handle?** Secreted factor, receptor, enzyme, antibody path, degrader path, peptide, gene/RNA, or another credible modality?
3. **Meaningful therapeutic angle?** Clear disease or intervention value, not just biological curiosity?
4. **Causal evidence?** In-vivo or intervention-grade evidence, not descriptive association?

- Q1 or Q2 weak → usually reject.
- Q1–Q2 strong but Q3 weak → usually Tier 2.
- Q4 weak → do not call it Tier 1.

## Tiers

### Tier 1 — strong opportunity
All of: fresh/underexploited biology, obvious therapeutic mapping, clear intervention handle, causal evidence, differentiated story. Set `follow_up: true`.

### Tier 2 — promising but limited
Real actionability, held back by exactly one of: partly crowded target, meaningful-but-not-strong novelty, promising-but-not-decisive evidence, or a plausible-not-de-risked modality.

### Reject
Primarily correlational, descriptive omics, methods/benchmark, review/perspective/case report, crowded target with no new angle, or interesting biology with no intervention handle. Rejects are dropped, not written to the sink.

## Score (`llm_score`, 0–10)

Orders papers within a tier. Anchors:

| Range | Meaning |
|---|---|
| 8.5–10 | textbook Tier 1 |
| 7.0–8.4 | solid Tier 1 |
| 5.5–6.9 | strong Tier 2 |
| 4.0–5.4 | weak Tier 2 |
| < 4.0 | reject |

Order the digest by tier, then `llm_score` descending.

## Output schema

Each retained item (see `assets/scored-schema.json`):

- `tier` — `Tier 1` | `Tier 2`
- `llm_score` — 0–10
- `target`
- `indication`
- `modality` — `secreted/hormone`, `GPCR/receptor`, `small molecule`, `degrader`, `antibody/biologic`, `gene/RNA`, `peptide`, `other`, `unknown`
- `archetype` — one-line fit note
- `why` — 1–2 sentences: strongest positive + limiting caveat
- `follow_up` — boolean (true for Tier 1)

## Scoring heuristics

**Positive:** secreted factor / extracellular checkpoint with disease leverage; new ligand-receptor axis; clean perturbation with rescue; clear disease map to a tractable handle; underexploited biology with an obvious next modality.

**Negative:** crowded target; biomarker-only with no perturbation; high excitement / low mechanism; strong chemistry on an old node with no new indication; basic science with no therapeutic foothold.

## `why` writing rule

Two sentences max. Sentence one names the strongest positive; sentence two names the exact reason it did not rank higher.

## Common Pitfalls

1. **Letting journal prestige stand in for novelty.** Nature/Science/Cell papers are rejected all the time.
2. **Calling crowded-target chemistry Tier 1.** Great med-chem is usually Tier 2.
3. **Overreading descriptive human data.** No perturbation → be skeptical.
4. **Prefiltering too aggressively.** Stage 1 is recall-first; let Stage 2 reject.

## Verification Checklist

- [ ] Every retained paper passed the four-question filter
- [ ] Tier 1 used sparingly and only for truly strong opportunities
- [ ] Tier 2 papers have a concrete intervention handle
- [ ] Rejected papers were not kept just because they were high-profile
- [ ] `why` states both the strongest positive and the limiting caveat
- [ ] Digest ordered by tier, then `llm_score`


