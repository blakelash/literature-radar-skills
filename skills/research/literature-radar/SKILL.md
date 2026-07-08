---
name: literature-radar
description: "Use when running or adapting a modular literature-radar workflow: fresh-paper discovery from preprints, indexed sources, and major-journal RSS feeds; therapeutic-angle triage; optional sinks; and feedback-aware calibration."
version: 1.2.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
prerequisites:
  env_vars: [NOTION_API_KEY]
metadata:
  hermes:
    tags: [research, literature, biorxiv, openalex, notion, drug-discovery, triage]
    related_skills: [notion, literature-radar-triage, literature-radar-notion-sync, literature-radar-recovery, literature-radar-repo-packaging, literature-radar-verification]
---

# Literature Radar

## Overview

Literature Radar is a high-signal paper scouting workflow for a selective lens:

**new biology with a plausible therapeutic angle and enough evidence to be actionable.**

This skill is for running, maintaining, or porting that workflow. It encodes the judging rubric, output format, modular architecture, and integration expectations that matter in practice.

## Design stance

Treat the workflow as a set of **replaceable modules**, not one monolithic automation.

The runner or scheduler is just one wrapper around the modules. A Claude Code scheduled routine may be a good example, but it should never be treated as the architecture itself.

## When to Use

Use this skill when you need to:

- scan fresh bioRxiv / medRxiv / indexed journals / major-journal RSS feeds for rare high-value therapeutic biology
- triage candidate papers into Tier 1 / Tier 2 / reject
- push retained papers into a sink such as Notion, Markdown, CSV, or another store
- calibrate triage using user feedback stored in a review system (`Verdict`, `My Comments`)
- verify or correct rows after ingestion
- recover from rerun/state issues without corrupting the daily shortlist
- explain the workflow to workshop users as a modular pattern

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
   Is there an obvious intervention handle: secreted factor, receptor, enzyme, degrader path, antibody, peptide, gene/RNA, and so on?
3. **Meaningful therapeutic angle?**  
   Is there a plausible indication and enough tractability to matter beyond pure basic science?
4. **Causal evidence?**  
   Is there in-vivo or gain/loss/rescue evidence, not just association or profiling?

## Tiering rubric

### Tier 1 — strong opportunity
Novel or underexploited biology + clear modality + credible therapeutic mapping + causal evidence.

- `follow_up = true`
- These are the rare hits worth explicit highlighting.

### Tier 2 — promising but limited
Real translational or druggability signal, but one or more of the following is weaker:

- novelty
- tractability
- evidence depth
- therapeutic differentiation

### Reject / drop
Reject papers that are primarily:

- GWAS / proteomics / correlation-only lists
- methods or AI benchmark papers
- reviews / perspectives / case reports
- crowded target stories with no distinctly new angle
- descriptive biology without a tractable intervention handle

## Workflow architecture

Think in modules.

### 1. Source adapters
Typical inputs:
- bioRxiv / medRxiv
- OpenAlex or equivalent journal APIs
- direct journal RSS feeds

### 2. Normalize + dedupe
Every source should normalize into a shared candidate contract before downstream filtering.

Minimum useful fields:
- `title`
- `abstract`
- `url`
- `doi`
- `journal`
- `source`
- `source_type`
- `published`

Dedupe by DOI first, then URL/title.

### 3. Prefilter
Use a cheap recall-oriented step before expensive agent judgment.

Typical behavior:
- score for novelty / druggability / therapeutic / in-vivo cues
- keep recall high
- avoid spending model calls on obvious rejects

### 4. Stage 2 — agent triage
Read normalized candidates and score each retained candidate with structured fields:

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

### 5. Sink
The workflow may write to any useful destination:

- Notion
- Markdown digest
- CSV / JSON
- local DB
- message summary

Important rule:
- sinks are optional and swappable
- one sink failing should not erase all useful output

### 6. Feedback + verification
Recommended portable feedback fields:

- `Verdict`
- `My Comments`
- `Follow-up`

Recommended portable verification fields:

- `Verified`
- `Verified On`
- `Verification Notes`

## Output expectations

### Portable contracts
For a workshop-friendly implementation, keep the contracts in source control.
This repo includes:

- `templates/candidate-schema.json`
- `templates/scored-schema.json`
- `templates/journal_feeds.json`
- `references/journal-rss.md`

### Fallback artifacts
Always produce fallback artifacts even if your preferred sink is unavailable:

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
Before daily scoring, if a feedback store is available and state cache includes the linkage:

- read the cached ids/handles
- query rows where `Verdict` is set or `My Comments` is non-empty
- use those rows to refine the current day's triage

Zero feedback rows is **not** an error.

### 4. Post-ingestion verification
If your workflow includes human or cron review, keep a second-pass verification loop using:

- `Verified`
- `Verified On`
- `Verification Notes`

That gives you a clean way to distinguish tentative ingestion from trusted rows.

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

## Direct-journal RSS notes
Major-journal RSS feeds are valuable because they can surface titles, DOIs, publication dates, and often abstract-like summaries even when the article itself is not fully open access.

Best practice:

- use RSS as a supplementary source
- normalize RSS items into the same candidate shape as other Stage-1 inputs
- dedupe by DOI first, then URL/title
- prefer online-now / in-press / AOP feeds where available if you want the earliest signal
- tolerate best-effort metadata enrichment failures rather than failing the whole run

See `references/journal-rss.md`.

## Runner principle

Possible runners include:

- Claude Code scheduled routine
- Hermes cron
- local shell or Python cron
- CI job
- another autonomous agent

The runner should stay thin and mostly just trigger:

1. source fetch
2. normalize + dedupe
3. prefilter
4. triage
5. sink outputs
6. later feedback refresh

## Common Pitfalls

1. **Confusing novelty with usefulness.**  
   A paper can be therapeutically relevant without being a Tier 1 opportunity.
2. **Overvaluing crowded targets.**  
   Strong chemistry on a known target is often Tier 2, not Tier 1.
3. **Failing hard when one sink is down.**  
   The workflow should still produce fallback artifacts.
4. **Treating `OpenAlex` as the source label.**  
   Prefer the publishing venue/journal name when present.
5. **Corrupting state with same-day reruns.**  
   Use a temp state dir when recovering or debugging.
6. **Letting the runner absorb workflow logic.**  
   Keep the scientific logic in the modules, not the scheduler wrapper.
7. **Ignoring user feedback and verification state.**  
   Verdict/comments/verification are the calibration loop; use them.

## Verification Checklist

- [ ] Candidate selection reflects a clear therapeutic-angle lens
- [ ] Stage boundaries are understandable and replaceable
- [ ] Candidates normalize into a shared contract before triage
- [ ] Tier 1 retained only for truly strong opportunities
- [ ] Tier 2 includes real translational/druggable value without overstating novelty
- [ ] Scored output includes the expected structured fields
- [ ] Feedback rows were queried when available, or skipped gracefully when unavailable
- [ ] Verification columns are present if the user wants a trusted-row workflow
- [ ] Fallback artifacts were produced even if the preferred sink failed
- [ ] Reruns avoided mutating production `seen.json` during debugging
