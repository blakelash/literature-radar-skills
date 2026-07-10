# Literature Radar Skills

A minimal, portable skill suite for a **literature monitoring routine**. This is the Demo 4 artifact: a stable, reusable workflow that watches for new papers, ranks them against a fixed rubric, and writes a digest to Notion.

Three jobs, nothing more:

1. **Mine** for new papers (journal RSS + preprints + an indexed API)
2. **Rank** them (recall-first prefilter → precision-first LLM triage into Tier 1 / Tier 2 / reject)
3. **Write** the retained papers to Notion (one row per paper)

> Scope note: this repo is monitoring only. There is **no memory, feedback loop, or preference learning** here — that is Demo 5's job. This keeps the routine simple, inspectable, and reproducible.

## The lens (the one thing you configure)

Everything except the **lens** is fixed. The lens states what the radar hunts for and what to ignore — it lives in `templates/lens.md` and is the one file you edit per user.

Default focus statement:

> **New or underexploited biology with a plausible, undeveloped therapeutic angle, backed by causal evidence.**

Not "good paper," not journal prestige. The worked example shipped in `templates/lens.md` is a **PTER / non-GLP1 obesity** lens; swap it for your own. See `docs/ranking-rubric.md` for how the lens feeds ranking.

## What is in this repo

| Path | Purpose |
|---|---|
| `skills/research/literature-radar/` | umbrella skill: orchestrates mine → rank → write |
| `skills/research/literature-radar-triage/` | the ranking rubric, operationalized |
| `skills/research/literature-radar-notion-sync/` | the Notion write sink |
| `docs/data-sources.md` | concrete RSS feeds, preprint APIs, and OpenAlex references |
| `docs/ranking-rubric.md` | prefilter + tiering + scoring detail |
| `docs/notion-spec.md` | exact Notion schema, property types, value formats, create sequence |
| `docs/modular-architecture.md` | module contracts and extension points |
| `docs/journal-rss.md` | how the RSS fetcher works |
| `docs/runner-examples.md` | optional runner/scheduler examples |
| `templates/journal_feeds.json` | editable source config (RSS + preprint + indexed) |
| `templates/lens.md` | the editable lens (what to hunt for) — the one file you customize |
| `templates/candidate-schema.json` | normalized Stage-1 candidate contract |
| `templates/scored-schema.json` | Stage-2 scored-output contract |
| `scripts/fetch_journal_rss.py` | stdlib-only RSS fetcher |
| `scripts/install_local.sh` | installs the skills into `~/.hermes/skills/research/` |
| `examples/runners/` | runner examples, not required infrastructure |

## The pipeline

```text
sources ──► normalize + dedupe ──► prefilter (recall) ──► triage (precision) ──► Notion sink
(RSS / preprint / OpenAlex)                                                       (+ digest.md fallback)
```

1. **Mine** — pull candidates from the sources in `docs/data-sources.md`; normalize each into `templates/candidate-schema.json`; dedupe by DOI → URL → title.
2. **Rank** — lexical prefilter cuts volume (recall-first), then LLM triage assigns `tier` + `llm_score` and drops rejects (`docs/ranking-rubric.md`).
3. **Write** — push Tier 1 / Tier 2 rows to Notion per `docs/notion-spec.md`; always also write a local `digest.md`.

## Contracts

**Stage-1 candidate** (`templates/candidate-schema.json`): `title`, `abstract`, `url`, `doi`, `journal`, `source`, `source_type`, `published`.

**Stage-2 scored** (`templates/scored-schema.json`): `tier`, `llm_score`, `target`, `indication`, `modality`, `archetype`, `why`, `follow_up`.

## Notion output (summary)

One row per retained paper. Columns: `Title`, `DOI`, `URL`, `Source`, `Journal`, `Published`, `Tier`, `Score`, `Target`, `Indication`, `Modality`, `Archetype`, `Why`, `Follow-up`. Full spec (types, formats, the 2025-09-03 data-source create sequence) in `docs/notion-spec.md`.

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

On Hermes' Modal terminal backend, pass the key through:

```yaml
terminal:
  env_passthrough: [NOTION_API_KEY]
```

Notion is preferred but not required — if auth is unavailable the run still writes `digest.md`.

## What to customize

- **Lens** — edit `templates/lens.md`. This is the main knob: what to prioritize, deprioritize, and treat as automatic Tier 1. The shipped example is a PTER / non-GLP1 obesity lens.
- **Sources** — edit `templates/journal_feeds.json` (add/remove RSS feeds, adjust preprint/indexed config).
- **Rubric** — tune the boost/penalty terms and tier thresholds in `docs/ranking-rubric.md`.
- **Runner** — RSS fetch → triage → Notion write can run under a Claude Code routine, Hermes cron, plain cron, or CI. See `docs/runner-examples.md`.

## Notes

- This repo is meant to be adapted, not copied blindly.
- Keep secrets and runtime state out of version control.
- GitHub push requires working auth (`gh auth login` or `GITHUB_TOKEN`).




