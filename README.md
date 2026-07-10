# Literature Radar Skills

A minimal, portable skill suite for a **literature monitoring routine**. This is the Demo 4 artifact: a stable, reusable workflow that watches for new papers, ranks them against a configurable lens, and writes a digest to Notion.

Three jobs, nothing more:

1. **Mine** for new papers (journal RSS + preprints + an indexed API)
2. **Rank** them (recall-first prefilter → precision-first LLM triage into Tier 1 / Tier 2 / reject)
3. **Write** the retained papers to Notion (one row per paper)

> Scope note: this repo is monitoring only. There is **no memory, feedback loop, or preference learning** here — that is Demo 5's job. This keeps the routine simple, inspectable, and reproducible.

## The lens (the one thing you configure)

Everything except the **lens** is fixed. The lens states what the radar hunts for and what to ignore — it lives in `skills/research/literature-radar/references/lens.md` and is the one file you edit per user.

Default focus statement:

> **New or underexploited biology with a plausible, undeveloped therapeutic angle, backed by causal evidence.**

Not "good paper," not journal prestige. The worked example shipped in `skills/research/literature-radar/references/lens.md` is a **PTER / non-GLP1 obesity** lens; swap it for your own. See `skills/research/literature-radar-triage/references/ranking-rubric.md` for how the lens feeds ranking.

## What is in this repo

Everything lives **inside the skill that owns it** — there are no top-level `docs/` or `templates/` folders. Each skill carries its own `references/` (docs), `assets/` (schemas, configs), and `scripts/`, following the Agent Skills convention.

```text
literature-radar-skills/
├── README.md
├── install_local.sh                         # installs the 3 skills into ~/.hermes/skills/research/
└── skills/research/
    ├── literature-radar/                     # umbrella: orchestrates mine → rank → write
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── lens.md                        # ★ the one file you edit — what to hunt for
    │   │   ├── data-sources.md                # RSS feeds, preprint APIs, OpenAlex
    │   │   ├── journal-rss.md                 # how the RSS fetcher works
    │   │   ├── modular-architecture.md        # module contracts + extension points
    │   │   └── runner-examples.md             # optional scheduler wrappers
    │   ├── assets/
    │   │   ├── journal_feeds.json             # source config (RSS + preprint + indexed)
    │   │   └── candidate-schema.json          # Stage-1 normalized candidate contract
    │   └── scripts/
    │       └── fetch_journal_rss.py           # stdlib-only RSS fetcher
    ├── literature-radar-triage/              # the ranking rubric, operationalized
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── ranking-rubric.md              # prefilter + tiering + scoring detail
    │   │   └── triage-calibration-examples.md # worked Tier 1 / 2 / reject cases
    │   └── assets/
    │       └── scored-schema.json             # Stage-2 scored-output contract
    └── literature-radar-notion-sync/         # the Notion write sink
        ├── SKILL.md
        └── references/
            └── notion-spec.md                 # exact schema, property types, create sequence
```

Each `SKILL.md` links to its own references/assets, so loading a skill pulls in exactly the material that skill needs — nothing scattered across the repo root.

## The pipeline

```text
sources ──► normalize + dedupe ──► prefilter (recall) ──► triage (precision) ──► Notion sink
(RSS / preprint / OpenAlex)                                                       (+ digest.md fallback)
```

1. **Mine** — pull candidates from the sources in `skills/research/literature-radar/references/data-sources.md`; normalize each into `skills/research/literature-radar/assets/candidate-schema.json`; dedupe by DOI → URL → title.
2. **Rank** — lexical prefilter cuts volume (recall-first), then LLM triage assigns `tier` + `llm_score` and drops rejects (`skills/research/literature-radar-triage/references/ranking-rubric.md`).
3. **Write** — push Tier 1 / Tier 2 rows to Notion per `skills/research/literature-radar-notion-sync/references/notion-spec.md`; always also write a local `digest.md`.

## Contracts

**Stage-1 candidate** (`skills/research/literature-radar/assets/candidate-schema.json`): `title`, `abstract`, `url`, `doi`, `journal`, `source`, `source_type`, `published`.

**Stage-2 scored** (`skills/research/literature-radar-triage/assets/scored-schema.json`): `tier`, `llm_score`, `target`, `indication`, `modality`, `archetype`, `why`, `follow_up`.

## Notion output (summary)

One row per retained paper. Columns: `Title`, `DOI`, `URL`, `Source`, `Journal`, `Published`, `Tier`, `Score`, `Target`, `Indication`, `Modality`, `Archetype`, `Why`, `Follow-up`. Full spec (types, formats, the 2025-09-03 data-source create sequence) in `skills/research/literature-radar-notion-sync/references/notion-spec.md`.

## Install into Hermes locally

```bash
cd literature-radar-skills
bash install_local.sh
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

- **Lens** — edit `skills/research/literature-radar/references/lens.md`. This is the main knob: what to prioritize, deprioritize, and treat as automatic Tier 1. The shipped example is a PTER / non-GLP1 obesity lens.
- **Sources** — edit `skills/research/literature-radar/assets/journal_feeds.json` (add/remove RSS feeds, adjust preprint/indexed config).
- **Rubric** — tune the boost/penalty terms and tier thresholds in `skills/research/literature-radar-triage/references/ranking-rubric.md`.
- **Runner** — RSS fetch → triage → Notion write can run under a Claude Code routine, Hermes cron, plain cron, or CI. See `skills/research/literature-radar/references/runner-examples.md`.

## Notes

- This repo is meant to be adapted, not copied blindly.
- Keep secrets and runtime state out of version control.
- GitHub push requires working auth (`gh auth login` or `GITHUB_TOKEN`).







