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

This skill writes retained papers to a Notion database — one row per Tier 1 / Tier 2 paper. It is a **write-only sink**: it publishes the digest, it does not read anything back.

Full field-by-field detail, the create sequence, and value formats live in `references/notion-spec.md`. This skill is the operational summary.

## When to Use

Use this skill when you need to:

- create the Literature Radar database with the correct schema
- write scored papers into Notion as rows
- get property types and value formats right
- handle the 2025-09-03 data-source schema rules

Do **not** use this skill for:

- paper triage / scoring (see `literature-radar-triage`)
- reading feedback or adapting to preferences (out of scope for this demo)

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

## Verification Checklist

- [ ] Database created with title-only, schema PATCHed onto the data source
- [ ] Rows created with the `data_source_id` parent form
- [ ] `Tier` and `Modality` select options exist before rows are written
- [ ] `Source` holds the journal/venue, not `OpenAlex`
- [ ] Local `digest.md` still produced when Notion is unavailable

