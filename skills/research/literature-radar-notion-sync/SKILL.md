---
name: literature-radar-notion-sync
description: "Use when writing Literature Radar Tier 1 / Tier 2 papers to a Notion database: schema, property types, value formats, and the 2025-09-03 data-source create/write sequence."
version: 2.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
prerequisites:
  env_vars: [NOTION_API_KEY]
metadata:
  hermes:
    tags: [research, notion, sync, databases]
    related_skills: [literature-radar, notion, literature-radar-triage]
---

# Literature Radar Notion Sync

## Overview

This skill manages the Notion side of Literature Radar: it **provisions its own page + database** the first time, **checks what's already there to avoid duplicates**, then writes one row per new Tier 1 / Tier 2 paper.

It does **not** read human feedback or preferences back into ranking (that is Demo 5). The only thing it reads is existing rows, and only to dedupe — so a re-run never posts the same paper twice.

Full field-by-field detail, the create sequence, and value formats live in `references/notion-spec.md`. This skill is the operational summary.

## When to Use

Use this skill when you need to:

- create the routine's own Notion page + Literature Radar database (first run)
- reuse that page/database on later runs instead of making new ones
- query existing rows and skip papers already recorded
- write new scored papers into Notion as rows
- get property types and value formats right
- handle the 2025-09-03 data-source schema rules

Do **not** use this skill for:

- paper triage / scoring (see `literature-radar-triage`)
- reading feedback or adapting ranking to preferences (out of scope for this demo)

## Self-provisioning (make your own home in Notion)

The routine should own its workspace object so a human doesn't have to pre-build anything.

First run:

1. Under the parent page shared with the integration, **create a fresh child page** for the routine (e.g. titled `Literature Radar`) to act as its home.
2. Create the Literature Radar **database** inside that page (see the schema sequence below).
3. **Persist the ids** to local state (`notion_state.json`: `page_id`, `database_id`, `data_source_id`) so the next run reuses them.

Later runs:

- Read `notion_state.json` and reuse the existing page/database. **Do not create a new page or database if one already exists.**
- If the state file is missing but a `Literature Radar` page/db already exists under the parent, prefer discovering and reusing it (search by title) over making a duplicate.

## Dedupe before writing (check what's already there)

Before adding rows, **query the existing database and skip anything already recorded**:

1. Query the data source for current rows; collect their `DOI` values (fall back to `URL`, then normalized `Title`).
2. For each candidate to write, skip it if its DOI (or URL/title) is already present.
3. Only create rows for genuinely new papers.

This keeps the routine **idempotent** — running it twice in a day, or re-running after a crash, does not create duplicates. Zero existing rows is a normal first-run state, not an error.

See `references/notion-spec.md` for the query request shape.

## Column schema

| Column | Type | From |
|---|---|---|
| `Title` | title | `title` |
| `DOI` | rich_text | `doi` |
| `URL` | url | `url` |
| `Source` | select | `source` (journal/venue) |
| `Journal` | rich_text | `journal` |
| `Published` | date | `published` |
| `Tier` | select (`Tier 1`, `Tier 2`) | `tier` |
| `Score` | number | `llm_score` |
| `Target` | rich_text | `target` |
| `Indication` | rich_text | `indication` |
| `Modality` | select (fixed options) | `modality` |
| `Archetype` | rich_text | `archetype` |
| `Why` | rich_text | `why` |
| `Follow-up` | checkbox | `follow_up` |

`Modality` options: `secreted/hormone`, `GPCR/receptor`, `small molecule`, `degrader`, `antibody/biologic`, `gene/RNA`, `peptide`, `other`, `unknown`.

## Critical: schema lives on the data source (API 2025-09-03)

POSTing `/databases` with a full `properties` block can be silently ignored. Do this instead:

1. Create the database shell with only the `Title` property.
2. **PATCH the full schema onto the data source** (`data_sources[0].id`).
3. Create rows with `parent: { "type": "data_source_id", "data_source_id": "<id>" }`.

Keep the ids straight: `database_id` for the shareable URL, `data_source_id` for page-create calls.

See `references/notion-spec.md` for exact request bodies.

## Value formats (common mistakes)

- rich_text / title → `[{ "text": { "content": "..." } }]`, never a bare string
- select → `{ "name": "..." }`; the option must already exist in the schema
- number → bare number; date → `{ "start": "YYYY-MM-DD" }` (omit if unknown)
- checkbox → bare `true`/`false`; url → bare string
- you **cannot recolor an existing select option** via API — colors stick only at creation

## Source labeling

`Source` is the **publishing venue** (journal name), or the preprint server for preprints. Never write the literal `OpenAlex`.

## Auth & sandbox

- `Authorization: Bearer $NOTION_API_KEY` + `Notion-Version: 2025-09-03`
- The parent page must be shared with the integration or calls 404.
- Modal backend: pass the key through with `terminal.env_passthrough: [NOTION_API_KEY]`.

## Fallback

If Notion auth is unavailable, still write `digest.md` locally so the run produces a useful artifact. Notion is preferred, not required.

## Common Pitfalls

1. **Passing the schema at database creation instead of PATCHing the data source.** Silent — you end up with only a `Title` column.
2. **Confusing `database_id` with `data_source_id`.** URL vs API-call target.
3. **Sending bare strings for rich_text/select.** Wrap them in the required object shapes.
4. **Writing the API source name (`OpenAlex`) as `Source`.** Use the journal.
5. **Treating missing auth as fatal.** Fall back to the local digest.
6. **Creating a new page/database every run.** Persist and reuse the ids in `notion_state.json`; only provision on the first run.
7. **Writing without deduping.** Query existing DOIs first or you will post duplicates on every re-run.

## Verification Checklist

- [ ] On first run, created the routine's own page + database and saved `page_id` / `database_id` / `data_source_id`
- [ ] On later runs, reused the existing page/database instead of making new ones
- [ ] Queried existing rows and skipped papers already recorded (dedupe by DOI → URL → title)
- [ ] Database created with title-only, schema PATCHed onto the data source
- [ ] Rows created with the `data_source_id` parent form
- [ ] `Tier` and `Modality` select options exist before rows are written
- [ ] `Source` holds the journal/venue, not `OpenAlex`
- [ ] Local `digest.md` still produced when Notion is unavailable



