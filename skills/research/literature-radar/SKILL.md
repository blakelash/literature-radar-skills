---
name: literature-radar
description: "Use when running or adapting the literature monitoring routine: mine fresh papers from journal RSS / preprints / OpenAlex, rank them into Tier 1 / Tier 2 against a fixed therapeutic-biology rubric, and write a digest to Notion."
version: 2.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
prerequisites:
  env_vars: [NOTION_API_KEY]
metadata:
  hermes:
    tags: [research, literature, biorxiv, openalex, notion, drug-discovery, triage]
    related_skills: [notion, literature-radar-triage, literature-radar-notion-sync]
---

# Literature Radar

## Overview

Literature Radar is a monitoring routine: it mines new papers, ranks them for one lens, and writes the survivors to Notion. This is the Demo 4 artifact — a stable, reusable, inspectable workflow.

**Scope:** monitoring only. No memory, no feedback loop, no preference learning (that is Demo 5). Keeping it write-only makes the routine simple and reproducible.

The lens is the one thing you configure (`references/lens.md`). Default focus:

**new or underexploited biology with a plausible, undeveloped therapeutic angle, backed by causal evidence.**

Read the lens before ranking; a user lens can narrow it (the shipped example targets PTER / non-GLP1 obesity).

If a live deployment has accumulated runtime calibration (explicit user feedback, standing preferences learned across runs), it lives in `references/interests-memory.md` — read it before triaging and update it after the run. This file is deployment-specific runtime state, not part of the portable skill definition; the shipped repo does not include one until a deployment creates it.

## When to Use

Use this skill when you need to:

- scan journal RSS / bioRxiv / medRxiv / OpenAlex for high-value therapeutic biology
- rank candidates into Tier 1 / Tier 2 / reject against the fixed rubric
- write retained papers to Notion as a digest
- run this on a schedule as a reusable routine

Do **not** use this skill for:

- generic lit review or broad field mapping
- reading human feedback or adapting preferences over time (out of scope)
- pure methods / benchmark / descriptive-omics browsing

## Pipeline

```text
sources → normalize + dedupe → prefilter (recall) → triage (precision) → Notion sink (+ digest.md)
```

### 1. Mine
Pull candidates from the sources in `references/data-sources.md`:
- **Journal RSS** (flagship venues; config in `assets/journal_feeds.json` → `journal_rss`; fetch with `scripts/fetch_journal_rss.py`)
- **Preprints** (bioRxiv / medRxiv details API; date-range browse only, `version == "1"`, windows ≤ 3 days)
- **Indexed** (OpenAlex works; filter by journal source id + date; reconstruct inverted-index abstracts)

Normalize every item into the candidate contract, then dedupe by **DOI → canonical URL → title**.

Candidate fields (`assets/candidate-schema.json`):
`title`, `abstract`, `url`, `doi`, `journal`, `source`, `source_type`, `published`.

### 2. Rank
Two stages (full detail in `../literature-radar-triage/references/ranking-rubric.md`):

- **Prefilter (recall-first):** cheap keyword scoring cuts volume; keep borderline papers, never make a final call here.
- **Triage (precision-first):** apply the four-question filter, assign tier + `llm_score`, drop rejects.

Four questions: novel biology? tractable handle? therapeutic angle? causal evidence?
- Q1/Q2 weak → reject. Q3 weak → Tier 2. Q4 weak → not Tier 1.

Scored fields (`../literature-radar-triage/assets/scored-schema.json`):
`tier`, `llm_score`, `target`, `indication`, `modality`, `archetype`, `why`, `follow_up`.

Order the digest by tier, then `llm_score` descending.

### 3. Write
Use the `literature-radar-notion-sync` skill. On the first run it creates its own Notion page + database and saves the ids; on later runs it reuses them. Before writing, it **queries existing rows and skips papers already recorded** (dedupe by DOI → URL → title), then adds one row per new Tier 1 / Tier 2 paper per `../literature-radar-notion-sync/references/notion-spec.md`. Always also write a local `digest.md` so a run produces a useful artifact even if Notion auth is unavailable.

## Notion output (summary)

One row per retained paper. Columns: `Title`, `DOI`, `URL`, `Source`, `Journal`, `Published`, `Tier`, `Score`, `Target`, `Indication`, `Modality`, `Archetype`, `Why`, `Follow-up`.

Critical API rule (2025-09-03): create the database shell with the title only, **PATCH the schema onto the data source**, then create rows with the `data_source_id` parent. See `../literature-radar-notion-sync/references/notion-spec.md`.

## Runner principle

The routine is a thin wrapper. Any of these can drive it:
- Claude Code scheduled routine
- Hermes cron
- plain shell / Python cron
- CI job

Keep the scientific logic in the modules (mine / rank / write), not in the scheduler. See `references/runner-examples.md`.

## Common Pitfalls

1. **Prefiltering too aggressively.** Stage 1 is recall-first; let triage reject.
2. **Confusing novelty with usefulness.** Therapeutically relevant ≠ Tier 1.
3. **Overvaluing crowded targets.** Strong chemistry on a known node is usually Tier 2.
4. **Writing the schema at DB creation instead of the data source.** Silent failure — you get only a `Title` column.
5. **Writing `OpenAlex` as the source.** Use the journal / publishing venue.
6. **Failing hard when Notion is down.** Always emit `digest.md`.

## Verification Checklist

- [ ] Candidates pulled from RSS + preprints + indexed API and normalized to one contract
- [ ] Deduped by DOI → URL → title
- [ ] Prefilter kept recall high; triage applied the four-question filter
- [ ] Tier 1 used sparingly; every retained paper has structured fields
- [ ] Digest ordered by tier, then `llm_score`
- [ ] Notion rows written via the data_source_id path; `digest.md` produced as fallback



