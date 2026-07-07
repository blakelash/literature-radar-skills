---
name: atlas-biology-scanner-verification
description: "Use when verifying entries in the ATLAS biology scanner / Therapeutic Biology Diary: DOI/title/content checks, Notion verification fields, and every-other-day cron-friendly review."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
prerequisites:
  env_vars: [NOTION_API_KEY]
metadata:
  hermes:
    tags: [research, verification, notion, doi, cron]
    related_skills: [literature-radar-notion-sync, notion]
---

# ATLAS Biology Scanner Verification

## Overview

This skill verifies rows already written into the ATLAS biology scanner table (Therapeutic Biology Diary) for structural accuracy and content faithfulness.

It is a verification skill, not a discovery skill. The job is to check whether an existing row matches the source paper closely enough to trust.

## When to Use

Use this skill when you need to:

- review new ATLAS scanner rows every other day
- resolve DOI metadata and compare title/journal/date
- inspect whether the summary or therapeutic framing overreaches the source paper
- mark rows as verified and note what had to be corrected
- support a cron-based verification loop

Do **not** use this skill for:

- finding fresh papers from scratch
- deciding Tier 1 vs Tier 2 for Literature Radar
- packaging a repo

## Known table context

Previously identified Notion object:

- table: **Therapeutic Biology Diary** under **ATLAS Agent**
- data source id: `36a9cc47-9021-81bd-bf3d-000b986c473d`

Expected verification fields:

- `Verified` — checkbox
- `Verified On` — date
- `Verification Notes` — rich text

## Verification pass

For each candidate row:

1. resolve DOI metadata if DOI is present
2. compare title against source title
3. compare journal / venue and publication date
4. compare summary text against abstract/full-source claims when available
5. flag therapeutic overreach, wrong organism/domain framing, or material omissions
6. mark verification fields and leave concise correction notes

## What counts as a finding

Typical findings include:

- DOI mismatch or malformed DOI
- title punctuation/wording drift that changes meaning
- wrong publication date
- wrong journal / venue
- content overgeneralization beyond the paper
- domain mismatch (for example, plant immunity framed like human therapeutic biology)
- summary certainty stronger than the evidence supports

## Write-back discipline

Verification notes should be short and concrete:

- what was checked
- what differed
- what was corrected or what remains uncertain

If source metadata is incomplete, say so explicitly instead of pretending content was fully verified.

## Cron posture

An every-other-day cron should:

- pull unverified or recently added rows
- verify a manageable batch
- mark verified rows
- append notes on corrections
- fail loudly on persistent write-back problems rather than silently drifting

If the environment is flaky, pause the cron rather than allowing repeated silent failures.

## Common Pitfalls

1. **Treating row existence as proof of correctness.**
   Verification is independent of ingestion.
2. **Overwriting with confidence when source metadata is missing.**
   Mark uncertainty honestly.
3. **Ignoring organism/domain mismatch.**
   This can create fake therapeutic relevance.
4. **Leaving a flaky cron active.**
   A paused job is better than silent bad writes.

## Verification Checklist

- [ ] DOI/title/journal/date were checked when available
- [ ] Summary fidelity was reviewed against the source text or metadata
- [ ] Therapeutic overreach was flagged where present
- [ ] Verified fields were updated only after the check actually happened
- [ ] Notes distinguish confirmed corrections from unresolved uncertainty
- [ ] Cron was paused if the environment could not write back reliably
