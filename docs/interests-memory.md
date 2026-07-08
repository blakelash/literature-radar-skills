# Interests Memory — Blake's Literature Radar

This file is the running memory of what Blake actually cares about, derived from the
Notion `📖 Literature Radar` database (workspace: Blake Lash's Notion) and any direct
comments he leaves there. Read this before triaging, and update it whenever new
signal shows up (explicit `Verdict` / `My Comments`, or patterns in `Follow-up`).

## Status as of 2026-07-08

No rows yet carry `Verdict` or `My Comments` — Blake hasn't left explicit feedback in
Notion. The signal below is inferred from which of the 41 ingested rows he flagged
`Follow-up = Yes` vs `No`, plus the recurring rationale language already baked into
the `Why`/`Archetype` fields from prior runs. Treat this as a bootstrap prior, not a
substitute for real feedback — re-derive this section once `Verdict`/`My Comments`
start appearing (query pattern in
`skills/research/literature-radar/references/notion-feedback-query.md`).

## The core lens: "CCN3-style" axis

Prior runs repeatedly describe the ideal hit as fitting a **"CCN3-style" / "CCN3-like
axis"** lens — shorthand (not necessarily about the CCN3/NOV protein itself) for:

- a **secreted factor, receptor, or ligand-receptor axis that is genuinely
  underexploited therapeutically** (not just scientifically novel)
- a **clear, tractable intervention handle** sitting on that axis (small molecule,
  biologic, peptide, degrader, gene/RNA — modality itself is not the filter)
- **causal, in-vivo (or human interventional) evidence**, not correlation/-omics
- a **plausible disease mapping** that isn't already saturated with drug programs

This is the single most consistent theme across every `Why` field in the database —
keep using this exact framing when scoring.

## What gets `Follow-up = Yes` (positive signal, 8/41 rows so far)

- MAIT–IL-15–Treg axis restoring skin immune homeostasis (lupus) — novel immune
  circuit + topical MR1 agonist + in-vivo lesion resolution
- IL-18/DPP9-CARD8 inflammasome axis in checkpoint-pneumonitis — new causal
  toxicity mechanism + directly actionable cytokine blocker
- Pathway-biased P2Y1R inverse agonist — decouples platelet inflammation from
  bleeding risk (solves a known drug-class liability via selective pharmacology)
- Cochlear P2X2 purinergic receptor in hyperacusis — clean gain/loss + antagonist
  rescue, no existing targeted therapy
- RXFP1–relaxin structural model unlocking mini-protein agonists — reopens a
  hormone-receptor axis the field has repeatedly failed to drug
- VWF/ADAMTS13 axis in CTEPH — moves a biomarker to a causal, druggable driver
- Tau–LRP1 uptake interaction — first small molecules blocking prion-like tau
  spread via a specific, underexplored uptake mechanism
- Neuronal AHR-1 → gut microbiome axis — unexpected neuroendocrine control node
  (early/C. elegans, but conceptually novel and druggable)
- CDK4-selective degrader / Mcl1 AUTAC — differentiated **modality** solving a
  known liability (resistance, cardiotoxicity) on a crowded target: these get
  Follow-up=Yes even at Tier 2, so a strong modality-vs-liability story matters
  even without a virgin biological axis
- TOX transcription factor in tumor-infiltrating Tregs — clean genetic causal
  node opening a new immuno-oncology target class

## What reliably gets downweighted to Tier 2 / `Follow-up = No`

The single biggest reason a strong paper still misses the bar: **the target or
pathway is already crowded/developed**, even when the in-vivo data, translational
package, or medicinal chemistry is excellent. Recurring examples: TNF/TNFR1,
CB2R, ADORA2B, CD38, ASK1, NGF/TrkA, STING/SOCE, GPR39, KV1.3, galectin-9,
HBsAg antibodies, CD39, GARP–TGF-β, "hypoxia in a pill" (HIF axis). These are
still logged (they're real translational signal) but explicitly framed as
"differentiated angle on a known axis" rather than a strong new opportunity.

Other rejection/downweight reasons seen: descriptive-only correlation
(single-cell atlases, GWAS/pQTL lists with no validated single axis), in-vitro
only evidence without in-vivo rescue, and modality/rare-disease correction work
(exon skipping, RNA editing) where the achievement is technical execution rather
than a newly discovered therapeutic node.

## Working calibration rules

1. Score the *biology* first: is the axis genuinely underexploited, or is this
   "great work on a target 10 companies already have programs against"? Crowded
   targets cap at Tier 2 regardless of data quality.
2. Modality is not a filter — small molecule, antibody, peptide, degrader,
   gene/RNA, secreted factor have all made Tier 1. A differentiated modality
   that removes a known drug-class liability (selectivity, toxicity, resistance)
   can still earn Follow-up even on a known target.
3. Indication is broad — autoimmune/inflammatory, cardiovascular/thromboinflammatory,
   neuro, oncology, and even microbiome/host-defense biology have all qualified.
   Don't over-index on any one disease area.
4. Require causal evidence (in-vivo gain/loss/rescue, or human interventional
   data) before calling anything Tier 1. Human observational/-omics-only data,
   however large, caps at Tier 2.
5. Zero `Verdict`/`My Comments` feedback is expected right now — don't treat it
   as a workflow failure. Re-check for feedback each run and fold it in here.

## Update log

- 2026-07-08: Initial memory file created from the first 41 rows already in the
  Notion database (ingested 2026-06-22 through 2026-07-07, before this repo/session
  existed). No direct Verdict/My Comments feedback yet.
- 2026-07-08: First scan run from this repo/session. Screened ~65 candidates across
  bioRxiv (11 categories), medRxiv, and flagship-journal PubMed queries; ingested 13
  new rows (2 Tier 1, 11 Tier 2). Top hit was a paper literally about **CCN3** — a
  CCN3-derived peptide (BLR-200) blocking YAP-driven fibrosis — which confirms the
  "CCN3-style lens" language in prior rows refers to the real CCN3/NOV matricellular
  protein as the reference archetype, not just a metaphor. Still zero Verdict/My
  Comments feedback from Blake as of this run.
