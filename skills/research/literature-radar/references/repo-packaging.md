# Repo Packaging for Literature Radar

Use this when turning the Literature Radar workflow into a portable Git repo for reuse across Hermes setups.

## What is safe to include

Include stable, non-secret Notion context that future runs need:

- Hermes Workspace page ID: `38a9cc47-9021-80f0-9e65-e718a2fd3d4a`
- Literature Radar database URL: `https://app.notion.com/p/db3a26ceb86b467b8fe8c796a37902f8`
- Notion API version note: `2025-09-03`
- Schema rule: patch the schema on the **data source**, not only at database creation

## What must never be committed

- live `NOTION_API_KEY`
- alternate Notion secrets/tokens
- runtime state files (`seen.json`, `candidates.json`, `scored.json`, `notion_db.json`)

## Recommended repo contents

- `skills/research/literature-radar/SKILL.md`
- `skills/research/literature-radar/references/`
- sibling skills for triage, Notion sync, recovery, and verification
- `docs/notion-context.md`
- `templates/.env.example`
- `scripts/install_local.sh`
- `.gitignore` covering env files, logs, and state outputs

## Install pattern

A portable installer script should copy the packaged skill tree into:

```bash
~/.hermes/skills/research/
```

Minimal pattern:

```bash
mkdir -p ~/.hermes/skills/research
cp -R skills/research/* ~/.hermes/skills/research/
```

## Verification

Before calling the repo ready:

- confirm the skill frontmatter validates
- install the skills into `~/.hermes/skills/research/`
- verify the reference files are present after install
- confirm the repo contains only safe Notion metadata, not secrets
