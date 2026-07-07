# Literature Radar Skills

Portable Hermes skill repo for the **Literature Radar** workflow: daily paper discovery, CCN3-style therapeutic-angle triage, and Notion sync/context.

## What is in this repo

A full Literature Radar skill suite:

- `skills/research/literature-radar/` — umbrella/orchestration skill
- `skills/research/literature-radar-triage/` — Stage 2 scoring and CCN3-style judgment
- `skills/research/literature-radar-notion-sync/` — Notion feedback + push rules
- `skills/research/literature-radar-recovery/` — rerun/state recovery workflow
- `skills/research/literature-radar-repo-packaging/` — safe repo packaging rules
- `skills/research/atlas-biology-scanner-verification/` — verify ATLAS scanner rows in Notion
- `skills/research/literature-radar/references/` — supporting references
- `docs/notion-context.md` — stable workspace/database context
- `templates/.env.example` and `templates/verification-notes-template.md` — safe templates
- `scripts/install_local.sh` — installs the full research skill suite into `~/.hermes/skills/research/`

## Embedded Notion context

This repo intentionally includes **safe, non-secret** Notion configuration details that matter to the workflow:

- Hermes Workspace page ID: `38a9cc47-9021-80f0-9e65-e718a2fd3d4a`
- Literature Radar database URL: <https://app.notion.com/p/db3a26ceb86b467b8fe8c796a37902f8>
- Notion API version note: `2025-09-03`
- Critical schema rule: patch schema on the **data source**, not only at DB creation

It does **not** store any API secret.

## Install into Hermes locally

```bash
cd /root/work/literature-radar-skills
bash scripts/install_local.sh
```

Or manually:

```bash
mkdir -p ~/.hermes/skills/research
cp -R skills/research/* ~/.hermes/skills/research/
```

## Expected env

```bash
export NOTION_API_KEY=***
```

If you are using Hermes' Modal terminal sandbox, pass the key through from the host config:

```yaml
terminal:
  env_passthrough: [NOTION_API_KEY]
```

## Notes

- This repo was created from the recovered working Literature Radar skill/spec and related Notion context.
- GitHub push requires working auth (`gh auth login` or `GITHUB_TOKEN`).
