# Modular Architecture

This repo is a small, replaceable module graph — not a monolithic script. Each module has a clear contract so you can swap one without rewriting the others.

## Module graph

```text
sources ──► normalize ──► dedupe ──► prefilter ──► triage ──► sink
(RSS/preprint/OpenAlex)                (recall)     (precision)  (Notion + digest.md)
```

Monitoring only — there is no feedback or memory module in this repo (that is Demo 5).

## Modules

### 1. Source adapters
Fetch raw candidates from one upstream family. See `references/data-sources.md`.
- **Journal RSS** — flagship venues; `scripts/fetch_journal_rss.py` + `assets/journal_feeds.json`.
- **Preprints** — bioRxiv / medRxiv details API (date-range browse, `version == "1"`).
- **Indexed** — OpenAlex works (filter by source id + date; reconstruct inverted-index abstracts).

Each adapter converts to the normalized candidate shape as early as possible.

### 2. Normalizer
Force every source into one contract (`assets/candidate-schema.json`):
`title`, `abstract`, `url`, `doi`, `journal`, `source`, `source_type`, `published`.

### 3. Dedupe
Order: DOI → canonical URL → title. DOI is strongest; normalize URLs (feeds add tracking params); title-only is a last resort.

### 4. Prefilter (recall-first)
Cheap lexical scoring to cut volume before spending model calls. Bias toward keeping borderline papers. Boost/penalty term groups live in `../literature-radar-triage/references/ranking-rubric.md`.

### 5. Triage (precision-first)
The four-question filter → `tier` + `llm_score` + structured fields, rejects dropped. See `../literature-radar-triage/references/ranking-rubric.md` and the `literature-radar-triage` skill. Output contract: `../literature-radar-triage/assets/scored-schema.json`.

### 6. Sink
Write retained papers to Notion (one row per paper) per `../literature-radar-notion-sync/references/notion-spec.md`, and always write a local `digest.md`. A failed Notion write must not lose the digest.

### 7. Runner / scheduler
Not the architecture — just the wrapper that calls the modules on a cadence. Claude Code routine, Hermes cron, shell cron, or CI. See `references/runner-examples.md`.

## What belongs where

| Concern | Module |
|---|---|
| scraping feed XML / hitting an API | source adapter |
| converting records into one schema | normalizer |
| DOI-first duplicate removal | dedupe |
| cheap keyword scoring | prefilter |
| novelty / therapeutic-angle judgment | triage |
| writing rows to Notion + digest | sink |
| execution timing | runner |

## What to customize first

1. sources (`assets/journal_feeds.json`)
2. rubric thresholds and terms (`../literature-radar-triage/references/ranking-rubric.md`)
3. runner (`references/runner-examples.md`)

## Anti-patterns

- one giant script that fetches, filters, scores, writes, and schedules itself
- no contract between stages
- sink assumptions baked into triage logic
- docs centered on one runner as if it were the product

## Good patterns

- each stage described independently with a contract
- normalized candidate + scored-output contracts documented (the skills' `assets/*.json`)
- Notion write fully specified (`../literature-radar-notion-sync/references/notion-spec.md`)
- runner examples kept separate from core workflow docs


