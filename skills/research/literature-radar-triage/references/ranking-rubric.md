# Ranking Rubric

How Literature Radar decides which papers survive and how they are ordered. Two stages: a cheap lexical **prefilter** (recall-first), then an LLM **triage** (precision-first) that assigns a tier and a score.

The **lens** is the one configurable input (it lives in `../literature-radar/references/lens.md`). Its default focus statement:

> **New or underexploited biology with a plausible, undeveloped therapeutic angle, backed by causal evidence.**

Not "good paper." Not "high-impact journal." Novel biology + a druggable handle + an indication nobody has developed yet. Your lens can narrow this further (the shipped example targets PTER / non-GLP1 obesity) — its prioritize / deprioritize / automatic-Tier-1 entries adjust the boosts, penalties, and thresholds below.

---

## Stage 1 — Lexical prefilter (recall-first)

Purpose: cut a few hundred candidates/day down to a few dozen without spending model calls on obvious rejects. Tune for **recall** — it is fine to pass borderline papers through; Stage 2 does the real judging.

Score each candidate by keyword signals, then keep everything above a low threshold.

**Boost signals** (each hitting term adds weight):

| Signal group | Example terms |
|---|---|
| Novelty | novel, previously uncharacterized, unexpected, first, uncover, identify a new |
| Druggable node | secreted, ligand, receptor, GPCR, enzyme, kinase, protease, transporter, surface, degrader, antibody, peptide |
| Therapeutic angle | therapeutic, treatment, drug target, indication, disease, restores, rescues, ameliorates |
| Causal / in-vivo | in vivo, knockout, knockdown, gain-of-function, loss-of-function, overexpression, rescue, dosing, parabiosis |

**Penalty signals** (each subtracts weight):

| Signal group | Example terms |
|---|---|
| Descriptive-only | atlas, landscape, survey, catalog, association, correlated with, GWAS, profiling |
| Methods / tooling | benchmark, framework, pipeline, we present a method, toolkit, deep learning model |
| Non-primary | review, perspective, commentary, case report, protocol |

Keep the threshold low (recall-first). Optionally cap per-day volume by keeping the top-N by prefilter score. The prefilter never makes a final decision — it only decides what is worth an LLM look.

---

## Stage 2 — LLM triage (precision-first)

For every surviving candidate, answer the **four-question filter** in order:

1. **Novel biology?** — genuinely new mechanism, factor, circuit, ligand–receptor axis, or vulnerability?
2. **Tractable intervention handle?** — secreted factor, receptor, enzyme, degrader path, antibody, peptide, gene/RNA, or another credible modality?
3. **Meaningful therapeutic angle?** — a plausible indication and enough tractability to matter beyond basic science?
4. **Causal evidence?** — in-vivo or gain/loss/rescue evidence, not just association or profiling?

Decision logic:
- If **Q1 or Q2 is weak → usually reject.**
- If **Q1–Q2 strong but Q3 weak → usually Tier 2.**
- If **Q4 weak → do not call it Tier 1.**

### Tiers

**Tier 1 — strong opportunity** (all must hold):
- biology is genuinely fresh or underexploited
- therapeutic mapping is obvious enough to act on
- intervention handle is clear
- evidence is causal enough to justify follow-up
- the story is differentiated enough to deserve special attention
- set `follow_up: true`

**Tier 2 — promising but limited** — real actionability, but exactly one of these holds it back:
- target/pathway is partly crowded
- novelty is meaningful but not strong
- evidence is promising but not decisive
- modality is plausible rather than de-risked

**Reject** — primarily correlational, descriptive omics, methods/benchmark, review/perspective/case report, crowded target with no new angle, or interesting biology with no intervention handle. Rejected papers are dropped, not written to the sink.

### Score (`llm_score`, 0–10)

The score orders papers **within** a tier for the digest. Rough anchoring:

| Range | Meaning |
|---|---|
| 8.5–10 | textbook Tier 1: new axis + clear modality + strong in-vivo causality + open indication |
| 7.0–8.4 | solid Tier 1: strong on all four questions, minor caveats |
| 5.5–6.9 | strong Tier 2: real handle, one clear limiter (crowding / evidence / novelty) |
| 4.0–5.4 | weak Tier 2: interesting but the intervention path is fuzzy |
| < 4.0 | reject (do not retain) |

Order the digest by tier first, then `llm_score` descending.

### Positive signals (push up)
- secreted factor or extracellular checkpoint with disease leverage
- new ligand–receptor or intercellular signaling axis
- clean genetic or dosing perturbation with phenotype rescue
- clear disease map to a tractable handle
- underexploited biology with an obvious next experiment or modality

### Negative signals (push down / reject)
- target already in many drug programs
- biomarker-only story with no perturbation
- excitement high, mechanism low
- strong chemistry on an old node with no new disease angle
- compelling basic science with no therapeutic foothold

---

## Structured output per retained paper

Each Tier 1 / Tier 2 paper carries (see `assets/scored-schema.json`):

- `tier` — `Tier 1` | `Tier 2`
- `llm_score` — 0–10
- `target` — the molecule / node / axis
- `indication` — the disease or intervention area
- `modality` — one of: `secreted/hormone`, `GPCR/receptor`, `small molecule`, `degrader`, `antibody/biologic`, `gene/RNA`, `peptide`, `other`, `unknown`
- `archetype` — one-line fit note (why it matches the lens)
- `why` — 1–2 sentences that name the strongest reason it survived **and** the exact reason it did not rank higher
- `follow_up` — boolean (true for Tier 1)

### `why` writing rule
Two sentences max. Sentence one: the strongest positive. Sentence two: the limiting caveat. Example: *"New secreted factor with clean KO/rescue in vivo and an obvious osteoporosis indication. Held below the top of Tier 1 only because the receptor is not yet identified."*

---

## Worked examples

See `skills/research/literature-radar/references/triage-calibration-examples.md` for concrete Tier 1 / Tier 2 / reject cases.


