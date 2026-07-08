# Repo Packaging for Literature Radar

Use this when turning the Literature Radar workflow into a portable Git repo for reuse across Hermes setups.

## What is safe to include

Include generic, non-secret setup material that another user can actually reuse:

- recommended Notion schema
- Notion API version note: `2025-09-03`
- schema rule: patch the schema on the **data source**, not only at database creation
- install instructions and placeholder env examples
- starter feed templates and generic RSS-ingestion scripts
- stage contracts and architecture docs
- runner examples stored separately from the core workflow docs

## What must never be committed

- live `NOTION_API_KEY`
- alternate Notion secrets/tokens
- user-specific workspace IDs or private database URLs
- runtime state files (`seen.json`, `candidates.json`, `scored.json`, `notion_db.json`)

## Recommended repo contents

- `skills/research/literature-radar/SKILL.md`
- `skills/research/literature-radar/references/`
- sibling skills for triage, Notion sync, recovery, and verification
- `docs/notion-context.md`
- `docs/modular-architecture.md`
- `docs/runner-examples.md`
- `templates/.env.example`
- `templates/candidate-schema.json`
- `templates/scored-schema.json`
- `templates/journal_feeds.json`
- `scripts/fetch_journal_rss.py`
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
- confirm the repo contains only generic setup material, not secrets or user-specific wiring
- confirm runner-specific examples are clearly separate from the architecture itself
