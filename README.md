# Literature Radar Skills

Portable Hermes skill repo for building a **personal literature-radar agent**: discover fresh papers from preprints, indexed journals, and major-journal RSS feeds; triage for therapeutic relevance; sync to Notion if desired; and verify/refine the table over time.

## What is in this repo

A workshop-friendly Literature Radar skill suite:

- `skills/research/literature-radar/` — umbrella/orchestration skill
- `skills/research/literature-radar-triage/` — Stage 2 scoring and therapeutic-angle judgment
- `skills/research/literature-radar-notion-sync/` — optional Notion sync and feedback loop
- `skills/research/literature-radar-recovery/` — rerun/state recovery workflow
- `skills/research/literature-radar-repo-packaging/` — safe repo packaging rules
- `skills/research/literature-radar-verification/` — verify rows already written into the radar table
- `skills/research/literature-radar/references/` — supporting references
- `docs/notion-context.md` — generic Notion setup + schema guidance
- `docs/journal-rss.md` — how to use RSS feeds from major journals as a Stage-1 source
- `templates/journal_feeds.json` — editable starter pack of major-journal RSS feeds
- `templates/verification-notes-template.md` — verification-note template
- `scripts/fetch_journal_rss.py` — stdlib-only RSS fetcher with best-effort abstract enrichment
- `scripts/install_local.sh` — installs the full research skill suite into `~/.hermes/skills/research/`

## Design goal

This repo is intentionally **self-contained and portable** for teaching.
It shows people how to build a radar agent for *their own* workflow rather than baking in one user's workspace IDs, diary names, or reference papers.

## Recommended Notion columns

If you want a useful review loop, the most important columns are:

| Purpose | Recommended columns |
|---|---|
| Ingestion | `Title`, `DOI`, `URL`, `Source`, `Journal`, `Published`, `Tier`, `Score`, `Target`, `Indication`, `Modality`, `Why` |
| User feedback | `Verdict`, `My Comments`, `Follow-up` |
| Verification | `Verified`, `Verified On`, `Verification Notes` |

These three verification fields are worth keeping from earlier verification workflows, but they are generic enough to belong in any literature-radar table.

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
export NOTION_API_KEY=...
```

If you are using Hermes' Modal terminal sandbox, pass the key through from the host config:

```yaml
terminal:
  env_passthrough: [NOTION_API_KEY]
```

Notion is optional. If auth is unavailable, the workflow should still emit local artifacts like `digest.md` and `push_summary.txt`.

## Notes

- This repo is meant to be adapted, not copied blindly.
- Change the triage lens, journals, or feedback schema to fit your own scientific taste.
- GitHub push requires working auth (`gh auth login` or `GITHUB_TOKEN`).
