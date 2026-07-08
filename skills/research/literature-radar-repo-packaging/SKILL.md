---
name: literature-radar-repo-packaging
description: "Use when turning Literature Radar into a portable git repo: package all safe skills, include generic setup docs, exclude secrets/state, and verify local installation works."
version: 1.1.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [research, packaging, git, reuse, notion]
    related_skills: [literature-radar, hermes-agent-skill-authoring, literature-radar-verification]
---

# Literature Radar Repo Packaging

## Overview

This skill packages the Literature Radar workflow into a reusable repository that can be moved across Hermes setups without leaking secrets or stale runtime state.

The goal is portability, not a frozen dump of one machine's working directory.

## When to Use

Use this skill when you need to:

- create or update a git repo for Literature Radar
- decide what Notion context belongs in source control
- ship a bundle of related skills together
- verify the repo can install into `~/.hermes/skills/`

Do **not** use this skill for:

- running the daily radar
- scoring candidates
- live Notion writes

## Safe to commit

Include generic, non-secret setup material:

- recommended Notion schema
- Notion API version note: `2025-09-03`
- the schema-on-data-source rule
- install instructions
- example env placeholders
- starter feed templates and generic RSS-ingestion scripts

## Never commit

- live `NOTION_API_KEY`
- alternate Notion secrets/tokens
- user-specific workspace IDs or private database URLs
- `seen.json`
- `candidates.json`
- `scored.json`
- `notion_db.json`
- ephemeral logs or local scratch outputs

## Recommended repo shape

```text
skills/research/<skill-name>/SKILL.md
skills/research/<skill-name>/references/
docs/
templates/
scripts/
.gitignore
README.md
# e.g. templates/journal_feeds.json + scripts/fetch_journal_rss.py
```

## Installation check

A repo installer should copy the packaged research skills into:

```bash
~/.hermes/skills/research/
```

Verification should prove:

- skill files copy successfully
- references survive the copy
- no secrets or user-specific IDs were committed
- the repo remains readable as a standalone artifact

## Common Pitfalls

1. **Bundling runtime state.**  
   That makes the repo stale immediately.
2. **Leaving installation logic too narrow.**  
   If you ship multiple skills, install all of them, not just one directory.
3. **Committing secret-bearing examples.**  
   Templates should use placeholders only.
4. **Hard-coding one person's Notion workspace.**  
   Workshop repos should teach the pattern, not leak private wiring.
5. **Assuming packaging is done before install verification.**  
   Always perform a real copy test.

## Verification Checklist

- [ ] Repo contains all intended Literature Radar skills
- [ ] README explains the suite, not just one skill
- [ ] Installer copies the full research skill set into `~/.hermes/skills/research/`
- [ ] Docs describe generic Notion setup rather than user-specific IDs
- [ ] `.gitignore` excludes env files, logs, and runtime state
- [ ] No real Notion secret appears anywhere in tracked files
- [ ] A real install test was executed successfully
