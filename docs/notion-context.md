# Notion Setup for Literature Radar

## Goal

Use this document as the portable Notion setup guide for your own Literature Radar workspace.
It intentionally avoids hard-coding workspace IDs or database URLs.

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

These three fields are the core preference-memory loop. They let you capture:

- what the user liked
- what the user rejected
- what deserves deeper follow-up

## How feedback becomes memory

Do not leave good feedback trapped inside old rows.

At regular intervals, review the comments and promote repeated patterns into `templates/topic_lens.yaml`, for example:

- repeated `too crowded` comments -> add the target class to the deprioritized list
- repeated `interesting extracellular biology` comments -> strengthen extracellular signaling in the include list
- repeated `not enough causal evidence` comments -> raise the evidence threshold in the lens
- repeated `follow up on fibrosis / immune tolerance / tissue repair` comments -> add or raise those topic areas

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

