---
name: literature-radar
description: "Use when running or adapting a modular literature-radar workflow: fresh-paper mining from preprints, indexed sources, and major-journal RSS feeds; topic-lens-driven triage; optional sinks; and feedback-aware calibration."
version: 1.3.0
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

Literature Radar is a high-signal paper scouting workflow for a selective lens:

**new biology with a plausible therapeutic angle and enough evidence to be actionable.**

This skill is for running or adapting that workflow as a modular system. It encodes the mining flow, the judging rubric, the topic-lens concept, and the feedback loop that turns human comments into better future runs.

## Design stance

Treat the workflow as a set of **replaceable modules**, not one monolithic automation.

The runner or scheduler is just a wrapper. The important parts are:

- topic lens
- source adapters
- normalization + dedupe
- prefilter
- Stage-2 triage
- sink outputs
- feedback-aware calibration

## When to Use

Use this skill when you need to:

- scan fresh bioRxiv / medRxiv / indexed journals / major-journal RSS feeds for high-value therapeutic biology
- keep an explicit topic lens for what the radar should prioritize or ignore
- triage candidate papers into Tier 1 / Tier 2 / reject
- push retained papers into a sink such as Notion, Markdown, CSV, or another store
- calibrate triage using user feedback stored in a review system (`Verdict`, `My Comments`, `Follow-up`)
- explain the workflow as a modular pattern rather than one scheduler-specific setup

Do **not** use this skill for:

- generic lit review or broad field mapping
- crowded-target drug-news summaries
- pure methods / benchmark / descriptive-omics browsing
- low-verification “interesting paper” curation without a therapeutic angle

## Topic lens first

Before worrying about runners or sinks, write down the lens.

A useful lens should state:

- what kinds of biology you want more of
- what disease areas matter right now
- what intervention handles count as actionable
- what paper patterns should be deprioritized
- what repeated comments from prior review should become durable rules

This repo includes:

- `templates/topic_lens.yaml`
- `docs/topic-lens.md`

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

### 1. Topic lens
Maintain an editable statement of priorities and exclusions.

### 2. Source adapters
Typical inputs:
- bioRxiv / medRxiv
- OpenAlex or equivalent journal APIs
- direct journal RSS feeds

### 3. Normalize + dedupe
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

### 4. Prefilter
Use a cheap recall-oriented step before expensive agent judgment.

Typical behavior:
- score for novelty / druggability / therapeutic / in-vivo cues
- keep recall high
- avoid spending model calls on obvious rejects
- let the topic lens influence what gets boosted or penalized

### 5. Stage 2 — agent triage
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

### 6. Sink
The workflow may write to any useful destination:

- Notion
- Markdown digest
- CSV / JSON
- local DB
- message summary

Important rule:
- sinks are optional and swappable
- one sink failing should not erase all useful output

### 7. Feedback-aware calibration
Read prior feedback when available.

Minimal portable feedback fields:
- `Verdict`
- `My Comments`
- `Follow-up`

Use repeated feedback to update the topic lens over time.

## Output expectations

### Portable contracts
Keep the contracts in source control.
This repo includes:

- `templates/candidate-schema.json`
- `templates/scored-schema.json`
- `templates/journal_feeds.json`
- `templates/topic_lens.yaml`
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
- or any env var containing `NOTION` whose value looks like `ntn_...` or `secret_...`

### 2. API 2025-09-03 schema trap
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
- promote repeated patterns into `templates/topic_lens.yaml`

Zero feedback rows is **not** an error.

## State notes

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
7. topic-lens updates when feedback patterns repeat

## Common Pitfalls

1. **Keeping the topic lens implicit.**  
   If preferences only live in comments, the radar never really learns.
2. **Confusing novelty with usefulness.**  
   A paper can be therapeutically relevant without being a Tier 1 opportunity.
3. **Overvaluing crowded targets.**  
   Strong chemistry on a known target is often Tier 2, not Tier 1.
4. **Failing hard when one sink is down.**  
   The workflow should still produce fallback artifacts.
5. **Treating `OpenAlex` as the source label.**  
   Prefer the publishing venue/journal name when present.
6. **Letting the runner absorb workflow logic.**  
   Keep the scientific logic in the modules, not the scheduler wrapper.
7. **Ignoring user feedback.**  
   Verdict/comments/follow-up are the calibration loop; use them.

## Verification Checklist

- [ ] Candidate selection reflects a clear therapeutic-angle lens
- [ ] Stage boundaries are understandable and replaceable
- [ ] Candidates normalize into a shared contract before triage
- [ ] Tier 1 retained only for truly strong opportunities
- [ ] Tier 2 includes real translational/druggable value without overstating novelty
- [ ] Scored output includes the expected structured fields
- [ ] Feedback rows were queried when available, or skipped gracefully when unavailable
- [ ] Topic-lens updates capture repeated feedback patterns rather than one-off reactions
- [ ] Fallback artifacts were produced even if the preferred sink failed

