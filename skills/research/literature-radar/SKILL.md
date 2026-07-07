---
name: literature-radar
description: "Use when running or maintaining the Literature Radar workflow: daily scrape + CCN3-style therapeutic-angle triage of new biology papers, with Notion sync and feedback-aware calibration."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
prerequisites:
  env_vars: [NOTION_API_KEY]
metadata:
  hermes:
    tags: [research, literature, biorxiv, openalex, notion, drug-discovery, triage]
    related_skills: [notion, literature-radar-triage, literature-radar-notion-sync, literature-radar-recovery, literature-radar-repo-packaging, atlas-biology-scanner-verification]
---

# Literature Radar

## Overview

Literature Radar is a high-signal paper scouting workflow for one specific lens:

**newly discovered biology with a clear, not-yet-developed therapeutic angle.**

The archetype is the CCN3 osteogenic-hormone paper (Nature 2024, `s41586-024-07634-3`):
new endocrine factor or ligand-receptor axis → obvious indication → therapeutically underdeveloped handle.

This skill is for running, maintaining, or porting that workflow. It encodes the judging rubric, output format, Notion integration expectations, and failure modes that matter in practice.

## When to Use

Use this skill when you need to:

- scan fresh bioRxiv / medRxiv / journal papers for rare high-value therapeutic biology
- triage candidate papers into Tier 1 / Tier 2 / reject
- push retained papers into the Literature Radar Notion database
- calibrate triage using user feedback stored in Notion (`Verdict`, `My Comments`)
- recover from rerun/state issues without corrupting the daily shortlist

Do **not** use this skill for:

- generic lit review or broad field mapping
- crowded-target drug-news summaries
- pure methods / benchmark / descriptive-omics browsing
- low-verification "interesting paper" curation without a therapeutic angle

## Core filter

Every candidate should be judged against four questions:

1. **Novel biology?**
   Is this genuinely a new mechanism, factor, circuit, ligand-receptor axis, or vulnerability?
2. **Clear druggable node + modality?**
   Is there an obvious intervention handle: secreted factor, receptor, enzyme, degrader path, antibody, peptide, gene/RNA, etc.?
3. **Untapped therapeutic axis?**
   Is there a clear indication and is the axis still relatively undeveloped rather than already crowded?
4. **Causal evidence?**
   Is there in-vivo or gain/loss/rescue evidence, not just association or profiling?

## Tiering rubric

### Tier 1 — strong axis
Novel mechanism + clear modality + genuinely underdeveloped therapeutic opportunity.

- `follow_up = true`
- These are the rare hits worth explicit highlighting.

### Tier 2 — druggable
Real druggable or translationally useful result, but either:

- the target/axis is partly crowded,
- the biology is less de novo,
- or the intervention story is strong but not yet CCN3-level novel.

### Reject / drop
Reject papers that are primarily:

- GWAS / proteomics / correlation-only lists
- methods or AI benchmark papers
- reviews / perspectives / case reports
- crowded target stories with no distinctly new angle
- descriptive biology without a tractable intervention handle

## Workflow architecture

### Stage 1 — fetch + lexical prefilter
Typical behavior:

- pull ~24–48h of new papers from bioRxiv + medRxiv
- pull journal-sourced candidates from OpenAlex / CNS / translational venues
- dedupe against `seen.json`
- score for recall using novelty / druggability / therapeutic / in-vivo cues
- write `candidates.json`

The prefilter should be tuned for **recall**, not final precision.

### Stage 2 — agent triage
Read `candidates.json` and score each candidate with structured fields:

- `tier`
- `llm_score` (0–10)
- `target`
- `indication`
- `modality`
- `archetype`
- `why`
- `follow_up`

Keep only Tier 1 and Tier 2 in `scored.json`.

Suggested modality values:

- `secreted/hormone`
- `GPCR/receptor`
- `small molecule`
- `degrader`
- `antibody/biologic`
- `gene/RNA`
- `peptide`
- `other`
- `unknown`

## Output expectations

### Notion
The workflow writes to the user's Literature Radar database in Notion.

Stable reference URL:
<https://app.notion.com/p/db3a26ceb86b467b8fe8c796a37902f8>

Expected user-feedback fields:

- `Verdict` — Yes / Maybe / No
- `My Comments` — free-text feedback
- `Follow-up` — user tick box for targets worth deeper pursuit

### Fallback artifacts
Always produce fallback artifacts even if Notion is unavailable:

- `digest.md`
- `push_summary.txt`

## Notion integration rules

### 1. Token handling
Do not assume only `NOTION_API_KEY` exists. Robust detection should consider:

- `NOTION_API_KEY`
- `NOTION_TOKEN`
- `NOTION_API_TOKEN`
- `NOTION_KEY`
- `NOTION_SECRET`
- `BL_NOTION`
- or any env var containing `NOTION` whose value looks like `ntn_...` or `secret_...`

### 2. API 2025-09-03 schema trap
This is the most important implementation pitfall.

Do **not** assume a database created with a full properties payload will retain that schema.
Correct pattern:

1. create the database/data source shell with the title property
2. patch the real schema onto the **data source**
3. create pages using the `data_source_id` parent form when required by your implementation

### 3. Feedback-aware calibration
Before daily scoring, if Notion is available and the state cache includes the database linkage:

- read the cached ids
- query the data source for rows where `Verdict` is set or `My Comments` is non-empty
- use those rows to refine the current day's triage

Zero feedback rows is **not** an error.

## State and recovery

Typical state dir:

```bash
~/.hermes/litradar/
```

Typical files:

- `seen.json`
- `candidates.json`
- `scored.json`
- `notion_db.json`
- `digest.md`
- `push_summary.txt`

### Rerun pitfall
Re-running Stage 1 against the same state on the same day can zero out the shortlist because `seen.json` already consumed those DOIs.

Safe recovery pattern:

1. copy or recreate a temporary state dir
2. use an empty or isolated `seen.json`
3. regenerate candidates there
4. inspect and copy the recovered `candidates.json` / final `scored.json` back only when satisfied

See `references/rerun-recovery.md`.

## Journal-day heuristic
Nature's main issue tends to matter most on Wednesdays; Science on Thursdays.
On those days, give extra weight to strong journal-sourced flagship papers from those venues.

## Common Pitfalls

1. **Confusing novelty with usefulness.**
   A paper can be therapeutically relevant without being a Tier 1 undeveloped axis.
2. **Overvaluing crowded targets.**
   Strong chemistry on a known target is often Tier 2, not Tier 1.
3. **Failing hard when Notion is down.**
   The workflow should still produce the digest and push summary.
4. **Treating `OpenAlex` as the source label.**
   Prefer the publishing venue/journal name when present.
5. **Corrupting state with same-day reruns.**
   Use a temp state dir when recovering or debugging.
6. **Ignoring user feedback in Notion.**
   Verdict/comments are the calibration loop; use them.

## Verification Checklist

- [ ] Candidate selection reflects the CCN3-style novelty + undeveloped-therapeutic-angle lens
- [ ] Tier 1 retained only for truly strong axes
- [ ] Tier 2 includes real translational/druggable value without overstating novelty
- [ ] `scored.json` includes the expected structured fields
- [ ] Notion feedback rows were queried when available, or skipped gracefully when unavailable
- [ ] Fallback digest artifacts were produced even if Notion sync failed
- [ ] Reruns avoided mutating production `seen.json` during debugging
