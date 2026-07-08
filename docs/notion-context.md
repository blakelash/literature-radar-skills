# Notion Setup for Literature Radar

## Goal

Use this document as the portable Notion setup guide for your own Literature Radar workspace.
It intentionally avoids hard-coding one person's workspace IDs or database URLs.

## Recommended database columns

### Core ingestion fields

- `Title` — title property
- `DOI` — rich text or URL
- `URL` — URL
- `Source` — select or rich text
- `Journal` — select or rich text
- `Published` — date
- `Tier` — select
- `Score` — number
- `Target` — rich text
- `Indication` — rich text
- `Modality` — select
- `Why` — rich text

### User feedback fields

- `Verdict` — select (`Yes`, `Maybe`, `No`)
- `My Comments` — rich text
- `Follow-up` — checkbox

### Verification fields

These are worth carrying over from stricter diary/verification workflows:

- `Verified` — checkbox
- `Verified On` — date
- `Verification Notes` — rich text

## Why keep the verification fields?

They let you separate **ingestion** from **trust**.
A row can exist in the database before it has been checked carefully against the paper.
That is useful if you want a second pass to confirm DOI/title/journal/date accuracy or catch summary overreach.

## Important API notes

- Use Notion API version `2025-09-03`.
- In this API generation, the schema must be patched onto the **data source**.
- Keep straight the two IDs:
  - `database_id` — useful for the page/container URL
  - `data_source_id` — needed for query and page-creation API operations

## Sandbox/env notes

For Hermes' Modal terminal backend, the Notion token must be available inside the sandbox. Durable pattern:

1. Put `NOTION_API_KEY=...` in `~/.hermes/.env` on the host.
2. Add to host `~/.hermes/config.yaml`:

```yaml
terminal:
  env_passthrough: [NOTION_API_KEY]
```

3. Restart the session and verify inside the sandbox with:

```bash
echo ${NOTION_API_KEY:+present}
```

## Safety rule

Do **not** commit the real Notion token, live workspace IDs, or user-specific database URLs into this repository.
