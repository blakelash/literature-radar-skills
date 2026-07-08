# Literature Radar Skills

Portable workshop repo for building a **personal literature-radar agent**.

The point of this repo is **not** "here is my one blessed automation." The point is:

> here is a modular pattern for building *your own* paper-radar agent.

A Claude Code scheduled routine may be one runner. Hermes cron may be another. A local Python script, GitHub Action, or some other agent loop may be another. The repo should teach the architecture, interfaces, and judgment rubric so people can swap the runner without rewriting the whole system.

## Core idea

A good literature-radar agent is made of separable modules:

| Layer | Job | Replaceable? |
|---|---|---|
| Source adapters | Fetch from preprints, indexed APIs, or RSS | Yes |
| Normalizer | Convert all raw items into one shared candidate shape | Yes |
| Prefilter | Cheap lexical / rule-based recall filter | Yes |
| Triage agent | Judge novelty, tractability, therapeutic angle, and evidence | Yes |
| Sink | Write to Notion, CSV, Markdown, database, etc. | Yes |
| Feedback loop | Read verdict/comments and calibrate later runs | Yes |
| Verification loop | Separate ingestion from trusted rows | Yes |
| Runner / scheduler | Decide when and where the workflow runs | Yes |

The **runner is intentionally the least important part** of the workshop artifact. It is just the thing that calls the modules.

## What is in this repo

| Path | Purpose |
|---|---|
| `skills/research/literature-radar/` | umbrella/orchestration skill |
| `skills/research/literature-radar-triage/` | Stage 2 scoring and therapeutic-angle judgment |
| `skills/research/literature-radar-notion-sync/` | optional Notion sink + feedback loop |
| `skills/research/literature-radar-recovery/` | rerun/state recovery workflow |
| `skills/research/literature-radar-repo-packaging/` | rules for keeping the repo portable |
| `skills/research/literature-radar-verification/` | second-pass verification workflow |
| `skills/research/literature-radar/references/` | supporting references |
| `docs/modular-architecture.md` | stage-by-stage contracts and extension points |
| `docs/runner-examples.md` | examples of swappable runner/scheduler choices |
| `docs/notion-context.md` | generic Notion setup + schema guidance |
| `docs/journal-rss.md` | how to use journal RSS as a Stage-1 source |
| `templates/candidate-schema.json` | starter normalized candidate contract |
| `templates/scored-schema.json` | starter Stage-2 output contract |
| `templates/journal_feeds.json` | editable starter pack of major-journal RSS feeds |
| `templates/verification-notes-template.md` | verification-note template |
| `scripts/fetch_journal_rss.py` | stdlib-only RSS fetcher with best-effort metadata enrichment |
| `memory/interests.md` | this deployment's living interest memory — any runner should read it before triaging and update it as feedback comes in |
| `scripts/install_local.sh` | installs the skill suite into `~/.hermes/skills/research/` |
| `examples/runners/` | example runner patterns, not required infrastructure |

## Design goal

This repo is intentionally **self-contained, portable, and modular**.
It should help someone answer:

1. what modules exist?
2. what data contract passes between them?
3. what can I replace with my own implementation?
4. what is optional versus essential?

If a new user feels forced into one scheduler, one storage backend, or one author's private workflow, the repo is not modular enough.

## Recommended contracts

### Stage-1 normalized candidate
Every upstream source should normalize into roughly this shape before filtering or LLM scoring:

- `title`
- `abstract`
- `url`
- `doi`
- `journal`
- `source`
- `source_type`
- `published`

See `templates/candidate-schema.json`.

### Stage-2 scored output
Each retained paper should carry:

- `tier`
- `llm_score`
- `target`
- `indication`
- `modality`
- `archetype`
- `why`
- `follow_up`

See `templates/scored-schema.json`.

## Recommended review schema

If you want a useful human review loop, keep three layers of columns:

| Purpose | Recommended columns |
|---|---|
| Ingestion | `Title`, `DOI`, `URL`, `Source`, `Journal`, `Published`, `Tier`, `Score`, `Target`, `Indication`, `Modality`, `Why` |
| User feedback | `Verdict`, `My Comments`, `Follow-up` |
| Verification | `Verified`, `Verified On`, `Verification Notes` |

Those verification fields are generic and worth keeping in almost any radar.

## Runner philosophy

This repo should work with many execution models:

- Claude Code scheduled routine
- Hermes cron job
- local shell/Python cron
- GitHub Actions or another CI runner
- another coding/research agent entirely

The runner should be treated as a **thin wrapper** around the module graph:

1. fetch sources
2. normalize + dedupe
3. prefilter
4. triage
5. write outputs
6. ingest feedback on later runs
7. verify selectively when needed

## Install into Hermes locally

```bash
cd literature-radar-skills
bash scripts/install_local.sh
```

Or manually:

```bash
mkdir -p ~/.hermes/skills/research
cp -R skills/research/* ~/.hermes/skills/research/
```

## Expected env

```bash
export NOTION_API_KEY=ntn_your_key_here
```

If you are using Hermes' Modal terminal sandbox, pass the key through from the host config:

```yaml
terminal:
  env_passthrough: [NOTION_API_KEY]
```

Notion is optional. If auth is unavailable, the workflow should still emit local artifacts like `digest.md` and `push_summary.txt`.

## What should stay customizable

Workshop users should feel free to swap:

- source mix
- journal feed list
- lexical prefilter rules
- triage lens
- output sink
- review schema details
- runner / scheduler

## Notes

- This repo is meant to be adapted, not copied blindly.
- The architecture matters more than any single implementation choice.
- The runner is an example, not the product.
- GitHub push requires working auth (`gh auth login` or `GITHUB_TOKEN`).
