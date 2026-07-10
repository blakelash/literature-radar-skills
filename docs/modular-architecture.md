# Modular Architecture

This repo teaches a **replaceable module graph**, not a monolithic automation.

## Design rule

Every component should have a clear contract.
A user should be able to swap one layer without rewriting the others.

## Recommended module graph

```text
topic lens -> sources -> normalize -> dedupe -> prefilter -> triage -> sink
                                                           ^             |
                                                           |             v
                                                     feedback loop   local outputs
```

## Modules

### 0. Topic lens
Purpose: define what the radar should hunt for and what it should ignore.

This is the persistent, editable layer that should evolve over time.
It should capture:

- priority biology patterns
- preferred disease areas
- promising modalities
- exclusions / deprioritized patterns
- feed/journal preferences
- durable lessons extracted from repeated human comments

See `../templates/topic_lens.yaml` and `topic-lens.md`.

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
- configurable by the topic lens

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

The important move is to translate repeated feedback into durable topic-lens changes.

### 8. Runner / scheduler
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
| changing what topics matter this month | topic lens |
| scraping feed XML | source adapter |
| converting RSS/OpenAlex/preprint records into one schema | normalizer |
| DOI-first duplicate removal | dedupe |
| cheap keyword scoring | prefilter |
| novelty / therapeutic-angle judgment | triage agent |
| writing rows to Notion | sink |
| reading human comments back in | feedback loop |
| daily execution timing | runner |

## What users should customize first

1. topic lens
2. source mix
3. feed list / journal list
4. triage lens
5. sink choice
6. runner choice

## Anti-patterns

### Bad
- one giant script that fetches, filters, scores, writes, and schedules itself
- docs centered on one author's chosen runner
- no contract between stages
- sink assumptions baked into triage logic
- leaving preferences trapped in comments instead of promoting them into a reusable lens

### Good
- topic lens written down in one editable file
- each stage described independently
- normalized candidate contract documented
- scored output contract documented
- runner examples separated from core workflow docs
- optional integrations clearly labeled optional

