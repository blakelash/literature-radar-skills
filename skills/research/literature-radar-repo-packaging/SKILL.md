---
name: literature-radar-repo-packaging
description: "Use when turning Literature Radar into a portable git repo: package all safe skills, include stable Notion metadata, exclude secrets/state, and verify local installation works."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [research, packaging, git, reuse, notion]
    related_skills: [literature-radar, hermes-agent-skill-authoring]
---

# Literature Radar Repo Packaging

## Overview

This skill packages the Literature Radar workflow into a reusable repository that can be moved across Hermes setups without leaking secrets or stale runtime state.

The goal is portability, not a frozen dump of one machine's working directory.

## When to Use

Use this skill when you need to:

- create or update a git repo for Literature Radar
- decide what safe Notion context belongs in source control
- ship a bundle of related skills together
- verify the repo can install into `~/.hermes/skills/`

Do **not** use this skill for:

- running the daily radar
- scoring candidates
- live Notion writes

## Safe to commit

Include stable, non-secret Notion context:

- Hermes Workspace page ID: `38a9cc47-9021-80f0-9e65-e718a2fd3d4a`
- Literature Radar database URL: `https://app.notion.com/p/db3a26ceb86b467b8fe8c796a37902f8`
- Notion API version note: `2025-09-03`
- the schema-on-data-source rule

## Never commit

- live `NOTION_API_KEY`
- alternate Notion secrets/tokens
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
```

## Installation check

A repo installer should copy the packaged research skills into:

```bash
~/.hermes/skills/research/
```

Verification should prove:

- skill files copy successfully
- references survive the copy
- no secrets were committed
- the repo remains readable as a standalone artifact

## Common Pitfalls

1. **Bundling runtime state.**
   That makes the repo stale immediately.
2. **Leaving installation logic too narrow.**
   If you ship multiple skills, install all of them, not just one directory.
3. **Committing secret-bearing examples.**
   Templates should use placeholders only.
4. **Assuming packaging is done before install verification.**
   Always perform a real copy test.

## Verification Checklist

- [ ] Repo contains all intended Literature Radar skills
- [ ] README explains the suite, not just one skill
- [ ] Installer copies the full research skill set into `~/.hermes/skills/research/`
- [ ] `.gitignore` excludes env files, logs, and runtime state
- [ ] No real Notion secret appears anywhere in tracked files
- [ ] A real install test was executed successfully
