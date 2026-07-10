---
name: literature-radar-notion-sync
description: "Use when syncing Literature Radar outputs to Notion, reading prior Verdict/My Comments feedback, and turning repeated comments into durable preference updates."
version: 1.2.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
prerequisites:
  env_vars: [NOTION_API_KEY]
metadata:
  hermes:
    tags: [research, notion, sync, feedback, databases]
    related_skills: [literature-radar, notion, literature-radar-triage]
---

# Literature Radar Notion Sync

## Overview

This skill handles the Notion side of Literature Radar: locating the right workspace objects, querying feedback rows, pushing new paper rows, and failing gracefully when Notion auth is unavailable.

The workflow should remain portable. Do not hard-code one user's page IDs, table names, or database URLs into the shared skill.

## When to Use

Use this skill when you need to:

- read Notion feedback before scoring
- query the Literature Radar data source
- push new scored rows into Notion
- preserve user-authored `Verdict`, `My Comments`, and `Follow-up`
- turn repeated comments into durable preference updates outside Notion
- debug API-version and schema issues

Do **not** use this skill for:

- paper-quality triage itself
- repo packaging

## Recommended schema

### Core ingestion fields

- `Title`
- `DOI`
- `URL`
- `Source`
- `Journal`
- `Published`
- `Tier`
- `Score`
- `Target`
- `Indication`
- `Modality`
- `Why`

### Feedback fields

- `Verdict` — select (`Yes`, `Maybe`, `No`)
- `My Comments` — rich text
- `Follow-up` — checkbox

## Token detection

Do not hard-code only `NOTION_API_KEY`.

Look for, in order:

- `NOTION_API_KEY`
- `NOTION_TOKEN`
- `NOTION_API_TOKEN`
- `NOTION_KEY`
- `NOTION_SECRET`
- any env var containing `NOTION` whose value looks like `ntn_...` or `secret_...`

If no usable token is found:

- skip feedback-query steps
- still produce `digest.md` and `push_summary.txt`
- report Notion unavailability succinctly rather than treating the whole run as failed

## Feedback query

If `notion_db.json` exists and contains the linkage ids:

1. read `data_source_id`
2. query for rows where `Verdict` is set or `My Comments` is non-empty
3. use those rows as calibration input for future triage

Zero matching rows is a valid result.

See `references/notion-feedback-query.md` in the main Literature Radar skill for the JSON pattern.

## Preference-memory loop

Notion comments are not just archival notes.
Treat them as raw material for the next version of the topic lens.

Good workflow:

1. query rows with `Verdict`, `My Comments`, or `Follow-up`
2. summarize repeated likes / dislikes / follow-up requests
3. update the persistent topic-lens file (`templates/topic_lens.yaml` or your working copy)
4. use the updated lens on later runs

Examples:

- repeated `too crowded` comments -> add that class to deprioritized patterns
- repeated `interesting extracellular biology` comments -> strengthen extracellular signaling in the include list
- repeated `follow up on fibrosis` comments -> raise that area in the priority list

## Schema rule: data source first

For Notion API `2025-09-03`, do not assume schema passed at database creation is sufficient.

Correct pattern:

1. create shell database / data source with title field
2. patch the full properties schema onto the **data source**
3. create/query rows using the appropriate `data_source_id` flow

If you skip step 2, you can silently end up with only the default title field.

## Write-back rules

- never overwrite `Verdict`
- never overwrite `My Comments`
- preserve `Follow-up` as a user signal
- use the journal / publishing venue for the source label when present
- do not write the literal API source name like `OpenAlex` when a journal is available

## Sandbox note

When Hermes uses the Modal terminal backend, the token has to be passed through from the host configuration.
Durable pattern:

```yaml
terminal:
  env_passthrough: [NOTION_API_KEY]
```

And on the host:

```bash
NOTION_API_KEY=...
```

## Common Pitfalls

1. **Failing the whole workflow because feedback query returned zero rows.**  
   Zero rows is normal when the user has not curated anything yet.
2. **Confusing `database_id` with `data_source_id`.**  
   Keep straight which one is used for URLs vs API calls.
3. **Trying to recolor old select options by API.**  
   Existing option colors are sticky and often need UI changes.
4. **Writing the API source instead of the publishing venue.**  
   Use journal name when available.
5. **Treating missing Notion auth as a fatal error.**  
   It is a degraded mode, not a reason to skip digest generation.
6. **Leaving useful preference patterns trapped in old comments.**  
   Promote repeated themes into the topic lens.

## Verification Checklist

- [ ] Token detection covers multiple Notion env names
- [ ] Feedback rows were queried when auth and ids were available
- [ ] Zero feedback rows were handled as non-fatal
- [ ] Schema logic targeted the data source, not only database creation
- [ ] Push logic preserved user feedback fields
- [ ] Repeated feedback themes were promoted into the topic lens
- [ ] Fallback digest artifacts were still produced when Notion was unavailable

