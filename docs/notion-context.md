# Notion Context for Literature Radar

## Stable workspace references

- **Hermes Workspace page ID:** `38a9cc47-9021-80f0-9e65-e718a2fd3d4a`
- **Literature Radar database URL:** <https://app.notion.com/p/db3a26ceb86b467b8fe8c796a37902f8>
- **Notebook note:** the user has Notion set up already; this workflow is intended to sync into that existing workspace.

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

Do **not** commit the real Notion token into this repository.
