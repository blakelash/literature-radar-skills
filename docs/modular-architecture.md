# Modular Architecture

This repo is meant to teach a **replaceable module graph**, not a single monolithic automation.

## Design rule

Every component should have a clear contract.
A participant should be able to swap one layer without rewriting the others.

## Recommended module graph

```text
sources -> normalize -> dedupe -> prefilter -> triage -> sink
                                      ^                    |
                                      |                    v
                               recovery/state      feedback + verification
```

## Modules

### 1. Source adapters
Purpose: fetch raw paper candidates from one upstream family.

Examples:
- bioRxiv / medRxiv
- OpenAlex or similar indexed APIs
- journal RSS feeds

Expected behavior:
- source-specific fetch logic lives here
- upstream quirks stay here
- output is converted into a normalized candidate shape as early as possible

### 2. Normalizer
Purpose: force every source into the same candidate contract.

Minimum useful fields:
- `title`
- `abstract`
- `url`
- `doi`
- `journal`
- `source`
- `source_type`
- `published`

See `../templates/candidate-schema.json`.

### 3. Dedupe layer
Purpose: prevent duplicate candidates from different upstreams.

Recommended order:
1. DOI
2. canonical URL
3. title fallback

Rule of thumb:
- DOI is strongest
- URL normalization matters because feeds often add tracking params
- title-only dedupe should be a fallback, not the primary key

### 4. Prefilter
Purpose: cheap, high-recall filtering before expensive agent judgment.

This layer can be:
- lexical keywords
- hand-built rules
- simple classifier
- embedding similarity

The key is that it should be:
- cheap
- recall-oriented
- replaceable

### 5. Triage agent
Purpose: convert shortlisted candidates into structured decisions.

Expected outputs:
- `tier`
- `llm_score`
- `target`
- `indication`
- `modality`
- `archetype`
- `why`
- `follow_up`

See `../templates/scored-schema.json`.

### 6. Sink
Purpose: write results somewhere usable.

Possible sinks:
- Notion
- Markdown digest
- CSV or JSON
- SQLite / Postgres
- message/push summary

Important rule:
- the sink is optional and swappable
- failure of one sink should not destroy the run if another artifact can still be emitted

### 7. Feedback loop
Purpose: let human judgments improve future triage.

Minimal portable feedback fields:
- `Verdict`
- `My Comments`
- `Follow-up`

This can come from:
- Notion
- spreadsheet
- YAML/JSON notes
- issue tracker comments
- another custom store

### 8. Verification loop
Purpose: separate raw ingestion from trusted rows.

Portable verification fields:
- `Verified`
- `Verified On`
- `Verification Notes`

This matters because a row being present is not the same thing as a row being trusted.

### 9. Runner / scheduler
Purpose: call the modules on some cadence.

Important principle:
- this is **not** the architecture
- this is only the execution wrapper

Possible runners:
- Claude Code scheduled routine
- Hermes cron
- shell cron
- local Python loop
- CI job
- another autonomous agent

## What belongs where

| Concern | Module |
|---|---|
| scraping feed XML | source adapter |
| converting RSS/OpenAlex/preprint records into one schema | normalizer |
| DOI-first duplicate removal | dedupe |
| cheap keyword scoring | prefilter |
| novelty / therapeutic-angle judgment | triage agent |
| writing rows to Notion | sink |
| reading human comments back in | feedback loop |
| marking trusted rows | verification loop |
| daily execution timing | runner |

## What workshop users should customize first

1. source mix
2. feed list / journal list
3. triage lens
4. sink choice
5. runner choice

## Anti-patterns

### Bad
- one giant script that fetches, filters, scores, writes, and schedules itself
- docs centered on one author's chosen runner
- no contract between stages
- sink assumptions baked into triage logic

### Good
- each stage described independently
- normalized candidate contract documented
- scored output contract documented
- runner examples separated from core workflow docs
- optional integrations clearly labeled optional
