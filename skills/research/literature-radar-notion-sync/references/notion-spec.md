# Notion Write Spec

Exactly how Literature Radar manages its Notion side: it provisions its own page + database on the first run, queries existing rows to avoid duplicates, then writes one row per new Tier 1 / Tier 2 paper. The only thing it reads back is existing rows for **deduplication** — it does not read human feedback into ranking (that is Demo 5).

## 1. Database schema (columns)

One database, one data source, these columns:

| Column | Notion property type | Source field | Notes |
|---|---|---|---|
| `Title` | `title` | `title` | The required title property. Every data source must have exactly one. |
| `DOI` | `rich_text` | `doi` | Plain string, e.g. `10.1038/s41586-024-07634-3`. Empty string if unknown. |
| `URL` | `url` | `url` | Canonical article URL. |
| `Source` | `select` | `source` | The **journal / publishing venue** (e.g. `Nature Biotechnology`), or the preprint server (`bioRxiv`). Never the literal `OpenAlex`. |
| `Journal` | `rich_text` | `journal` | Same venue string; kept as text for flexibility. |
| `Published` | `date` | `published` | ISO-8601 (`YYYY-MM-DD` or full timestamp). Omit if unknown. |
| `Tier` | `select` | `tier` | Options: `Tier 1`, `Tier 2`. |
| `Score` | `number` | `llm_score` | 0–10. |
| `Target` | `rich_text` | `target` | The molecule / node / axis. |
| `Indication` | `rich_text` | `indication` | Disease / intervention area. |
| `Modality` | `select` | `modality` | One of the fixed modality options (below). |
| `Archetype` | `rich_text` | `archetype` | One-line fit note. |
| `Why` | `rich_text` | `why` | 1–2 sentence rationale. |
| `Follow-up` | `checkbox` | `follow_up` | `true` for Tier 1. |

**`Tier` select options:** `Tier 1`, `Tier 2`.

**`Modality` select options:** `secreted/hormone`, `GPCR/receptor`, `small molecule`, `degrader`, `antibody/biologic`, `gene/RNA`, `peptide`, `other`, `unknown`.

> There is intentionally **no** `Verdict` / `My Comments` / `Verified` column. This demo is monitoring only — it writes a digest and dedupes against its own prior rows, but it does not read human feedback back into ranking (that is Demo 5).

## 1a. Self-provisioning and reuse

The routine owns its Notion home so nothing has to be pre-built by hand.

**First run:**
1. Create a child **page** under the shared parent (e.g. `Literature Radar`) as the routine's home.
2. Create the database inside that page (§2–3).
3. Persist ids to `notion_state.json`: `{ "page_id": "...", "database_id": "...", "data_source_id": "..." }`.

**Later runs:** read `notion_state.json` and reuse those ids — do **not** create a new page or database. If the state file is gone but a `Literature Radar` page/db already exists under the parent, discover it by title (`POST /v1/search`) and reuse it rather than duplicating.

## 1b. Query existing rows to dedupe (before writing)

Before creating any rows, list what's already recorded and skip duplicates.

```
POST https://api.notion.com/v1/data_sources/<DATA_SOURCE_ID>/query
Notion-Version: 2025-09-03
{ "page_size": 100 }
# paginate with start_cursor while has_more is true
```

From the returned pages, collect existing `DOI` values (fall back to `URL`, then normalized `Title`). For each candidate, **skip it if its DOI/URL/title is already present**; only POST rows for new papers. Zero existing rows on the first run is normal. This makes re-runs idempotent — no duplicate rows.

## 2. API version & the schema-on-data-source rule (critical)

Use Notion API version **`2025-09-03`** (send the `Notion-Version: 2025-09-03` header).

In this version a database can have multiple **data sources**, and **the schema lives on the data source, not the database**. The trap: if you `POST /v1/databases` with a full `properties` block, that schema can be silently ignored and you end up with only a default `Name` title.

Correct sequence:

1. **Create the database shell** with just the title property.
2. **PATCH the full schema onto the data source** (`data_sources[0].id` from the create response, or `POST /v1/data_sources` with `parent: { database_id }`).
3. **Create rows (pages)** with `parent: { "type": "data_source_id", "data_source_id": "<id>" }` — not `database_id`.

Keep both ids straight:
- `database_id` → the page/container URL you share with a human.
- `data_source_id` → what page-create and query calls target.

## 3. Create sequence (concrete)

```
# Step 1 — create the database shell (title only), parented to a page you shared with the integration
POST https://api.notion.com/v1/databases
Notion-Version: 2025-09-03
{
  "parent": { "type": "page_id", "page_id": "<PARENT_PAGE_ID>" },
  "title": [{ "type": "text", "text": { "content": "Literature Radar" } }],
  "initial_data_source": {
    "properties": { "Title": { "title": {} } }
  }
}
# -> capture database.id and database.data_sources[0].id
```

```
# Step 2 — PATCH the real schema onto the data source
PATCH https://api.notion.com/v1/data_sources/<DATA_SOURCE_ID>
Notion-Version: 2025-09-03
{
  "properties": {
    "DOI":        { "rich_text": {} },
    "URL":        { "url": {} },
    "Source":     { "select": {} },
    "Journal":    { "rich_text": {} },
    "Published":  { "date": {} },
    "Tier":       { "select": { "options": [
                      { "name": "Tier 1", "color": "green" },
                      { "name": "Tier 2", "color": "yellow" } ] } },
    "Score":      { "number": { "format": "number" } },
    "Target":     { "rich_text": {} },
    "Indication": { "rich_text": {} },
    "Modality":   { "select": { "options": [
                      { "name": "secreted/hormone" }, { "name": "GPCR/receptor" },
                      { "name": "small molecule" }, { "name": "degrader" },
                      { "name": "antibody/biologic" }, { "name": "gene/RNA" },
                      { "name": "peptide" }, { "name": "other" }, { "name": "unknown" } ] } },
    "Archetype":  { "rich_text": {} },
    "Why":        { "rich_text": {} },
    "Follow-up":  { "checkbox": {} }
  }
}
```

```
# Step 3 — create one row per retained paper
POST https://api.notion.com/v1/pages
Notion-Version: 2025-09-03
{
  "parent": { "type": "data_source_id", "data_source_id": "<DATA_SOURCE_ID>" },
  "properties": {
    "Title":      { "title":     [{ "text": { "content": "A novel osteogenic hormone ..." } }] },
    "DOI":        { "rich_text": [{ "text": { "content": "10.1038/s41586-024-07634-3" } }] },
    "URL":        { "url": "https://www.nature.com/articles/s41586-024-07634-3" },
    "Source":     { "select": { "name": "Nature" } },
    "Journal":    { "rich_text": [{ "text": { "content": "Nature" } }] },
    "Published":  { "date": { "start": "2024-07-10" } },
    "Tier":       { "select": { "name": "Tier 1" } },
    "Score":      { "number": 8.7 },
    "Target":     { "rich_text": [{ "text": { "content": "CCN3" } }] },
    "Indication": { "rich_text": [{ "text": { "content": "osteoporosis" } }] },
    "Modality":   { "select": { "name": "secreted/hormone" } },
    "Archetype":  { "rich_text": [{ "text": { "content": "novel secreted factor, open indication" } }] },
    "Why":        { "rich_text": [{ "text": { "content": "New endocrine factor with clean in-vivo rescue and an obvious osteoporosis indication. Held just below the top only because the receptor is not yet identified." } }] },
    "Follow-up":  { "checkbox": true }
  }
}
```

## 4. Value-format rules

- **rich_text / title** → array of rich-text objects: `[{ "text": { "content": "..." } }]`. Never a bare string.
- **select** → `{ "name": "..." }`. The option must exist (create it in the schema PATCH). New options can be added in a later PATCH, but **you cannot recolor an existing option** via API — colors only stick when the option is first created.
- **number** → a bare JSON number.
- **date** → `{ "start": "YYYY-MM-DD" }` (or full ISO timestamp). Omit the property entirely if unknown; do not send an empty string.
- **checkbox** → bare `true` / `false`.
- **url** → bare string.

## 5. Auth & sandbox

- Header: `Authorization: Bearer <NOTION_API_KEY>` plus `Notion-Version: 2025-09-03`.
- The **parent page must be shared with the integration**, or every call 404s.
- On Hermes' Modal terminal backend, pass the key into the sandbox via host config:
  ```yaml
  terminal:
    env_passthrough: [NOTION_API_KEY]
  ```
  Verify inside the sandbox with `echo ${NOTION_API_KEY:+present}`.

## 6. Fallback

If Notion auth is unavailable, still write the local digest (`digest.md`) so the run produces a useful artifact. Notion is the preferred sink, not a hard dependency.

## 7. Safety

Never commit the real token, live workspace/page IDs, or private database URLs to this repo. The spec uses placeholders (`<PARENT_PAGE_ID>`, `<DATA_SOURCE_ID>`) on purpose.



