# Literature Radar Skills

Portable repo for building a **modular literature-radar workflow**.

The goal is not to ship one person's fixed automation. The goal is to package the minimal reusable pieces needed to:

1. **mine for papers**
2. **judge / rank them**
3. **populate Notion**
4. **learn preferences over time from `Verdict`, `My Comments`, and `Follow-up`**

## Core idea

A good literature-radar system is a small graph of replaceable parts:

| Layer | Job | Replaceable? |
|---|---|---|
| Topic lens | define what you care about and what to ignore | Yes |
| Source adapters | fetch from preprints, APIs, or RSS | Yes |
| Normalizer | convert raw items into one candidate shape | Yes |
| Prefilter | cheap recall-oriented filtering | Yes |
| Triage agent | judge novelty, tractability, therapeutic angle, evidence | Yes |
| Sink | write to Notion, Markdown, CSV, DB, etc. | Yes |
| Feedback loop | read verdict/comments and refine future runs | Yes |
| Runner / scheduler | decide when the workflow runs | Yes |

The runner is intentionally not the product. It is just the wrapper around the module graph.

## What is in this repo

| Path | Purpose |
|---|---|
| `skills/research/literature-radar/` | umbrella skill for mining + orchestration + topic-lens usage |
| `skills/research/literature-radar-triage/` | Stage-2 scoring and ranking |
| `skills/research/literature-radar-notion-sync/` | Notion sink + feedback/preferences loop |
| `docs/modular-architecture.md` | module contracts and extension points |
| `docs/notion-context.md` | generic Notion setup and minimal schema |
| `docs/journal-rss.md` | how to use journal RSS as a Stage-1 source |
| `docs/topic-lens.md` | how to define and evolve the topics/preferences over time |
| `docs/runner-examples.md` | optional runner/scheduler examples |
| `templates/candidate-schema.json` | starter normalized candidate contract |
| `templates/scored-schema.json` | starter Stage-2 output contract |
| `templates/journal_feeds.json` | editable starter pack of RSS feeds |
| `templates/topic_lens.yaml` | editable topic and preference configuration |
| `templates/verification-notes-template.md` | optional QA template if you later add a second-pass review |
| `scripts/fetch_journal_rss.py` | stdlib-only RSS fetcher with best-effort metadata enrichment |
| `scripts/install_local.sh` | installs the packaged skills into `~/.hermes/skills/research/` |
| `examples/runners/` | runner examples, not required infrastructure |

## Minimal contracts

### Stage-1 normalized candidate
Every upstream source should normalize into roughly this shape:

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

## Minimal Notion review schema

| Purpose | Recommended columns |
|---|---|
| Ingestion | `Title`, `DOI`, `URL`, `Source`, `Journal`, `Published`, `Tier`, `Score`, `Target`, `Indication`, `Modality`, `Why` |
| User feedback | `Verdict`, `My Comments`, `Follow-up` |

If you want a stricter second-pass QA layer later, you can add verification fields, but they are not required for the core repo.

## Topic lens philosophy

The topic lens should be editable over time.

Start with a simple file that states:

- what kinds of biology you want more of
- what disease areas or mechanisms matter most
- what journals or feeds you care about
- what to deprioritize or exclude
- what repeated user comments should turn into durable rules

See:

- `docs/topic-lens.md`
- `templates/topic_lens.yaml`

## Runner philosophy

This repo should work with many execution models:

- Claude Code scheduled routine
- Hermes cron job
- local shell/Python cron
- GitHub Actions
- another coding/research agent

The runner should stay thin:

1. fetch sources
2. normalize + dedupe
3. prefilter
4. triage
5. write outputs
6. read feedback on later runs
7. update the topic lens when repeated comments justify a durable preference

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

- topic lens
- source mix
- journal feed list
- lexical prefilter rules
- triage lens
- output sink
- runner / scheduler

## Notes

- This repo is meant to be adapted, not copied blindly.
- The architecture matters more than any single runner.
- Feedback comments are not just annotations; they are the raw material for the next version of the topic lens.
- GitHub push requires working auth (`gh auth login` or `GITHUB_TOKEN`).

