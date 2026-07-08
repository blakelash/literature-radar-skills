# Interest Memory — Literature Radar

This file is the durable, git-tracked memory of what the primary reader (Blake) cares about in the daily Literature Radar scan. It is meant to survive across ephemeral runner sessions (Claude Code routines, Hermes cron, or any other runner) so triage quality keeps compounding instead of resetting every run.

**Do not put secrets, API keys, or private workspace IDs here.** Reference the Notion database generically ("the Literature Radar database") rather than by URL/ID — see `docs/notion-context.md` for why.

## Protocol for any runner

1. **Before triaging**, read this file for standing interest notes below.
2. **Before triaging**, query the Notion data source for rows where `Verdict` is set or `My Comments` is non-empty (see `literature-radar-notion-sync` skill). Zero rows is fine — it just means no explicit feedback yet.
3. Use both signals to weight tiering decisions — explicit `Verdict`/`My Comments` feedback outranks anything inferred here.
4. **After a run**, if new explicit feedback (Verdict/My Comments, or a direct comment from Blake in chat) reveals a new standing preference, append it under "Confirmed interest notes" with a date, and update "Inferred emphasis" if it's superseded.
5. Keep entries short and falsifiable (name the axis/modality/indication, not vibes).

## Base lens (from the literature-radar skill)

New or underexploited biology + a clear druggable/intervention handle + a plausible therapeutic angle + causal (not just correlative) evidence. See `skills/research/literature-radar/SKILL.md` for the full rubric. Reject GWAS/proteomics-only, methods/benchmark papers, reviews, and crowded-target stories with no new angle.

## Confirmed interest notes

_(Nothing explicitly confirmed via Verdict/My Comments yet as of 2026-07-08 — the Notion database has 60 rows since 2026-06-22 but no `Verdict`/`My Comments` have been filled in yet. Once Blake starts leaving feedback on rows, log the durable conclusions here.)_

- 2026-07-08 — Blake asked (in chat) to keep scanning daily for therapeutic biology broadly, populate the shared Notion database, and use this repo to remember his interests as he comments on entries going forward.

## Inferred emphasis (from ~2.5 weeks of accepted Tier 1/2 picks, 2026-06-22 → 2026-07-08)

These are *inferred* from what has been retained/highlighted so far, not yet confirmed by explicit feedback. Treat as a soft prior, not a hard filter — revise or discard once real `Verdict`/`My Comments` data exists.

- **Matricellular protein / CCN-family signaling axes** — recurring specific lens. The single highest-scoring Tier 1 hit to date (2026-07-08, score 9.1) was explicitly framed as "the clearest CCN3-axis fit seen yet": a CCN3-derived peptide (BLR-200) blocking YAP-driven fibroblast activation in scleroderma. Worth actively watching for CCN1/CCN2/CCN3-family biology and other matricellular-protein-derived therapeutics.
- **Anti-fibrotic biology** generally — RXFP1/relaxin (cardiac/renal fibrosis), ASK1 in MASH/liver fibrosis, CCN3-YAP axis in skin fibrosis.
- **Targeted protein degradation** — CDK4 molecular glue degraders, Mcl1 tumor-selective AUTAC, de novo designed BCL-xL degrader via KLHL20 recruitment. Degrader modality gets consistent attention regardless of indication.
- **Biased/selective GPCR pharmacology** — pathway-selective P2Y1R inverse agonist (thrombo-inflammation without impairing hemostasis), GPR39/15-HETE axis in PAH, CB2R biologics, allosteric KV1.3 channel pocket. Selectivity/de-risking angle on GPCR & ion-channel targets is a recurring theme.
- **Immuno-oncology & autoimmune mechanism** — Treg/TOX in tumor immunosuppression, checkpoint-inhibitor pneumonitis (IL-18/DPP9-CARD8), MAIT-IL-15-Treg axis in cutaneous lupus, CD38+ autoreactive T cells in T1D prevention, BHLHE40/TL1A in IBD.
- **Host-directed anti-infective therapy** — TB (iron metabolism, CD39), chronic HBV functional cure, anti-biofilm (sTREM2-CsgA, H. pylori CrdRS), Lyme disease antibacterials. Preference for host-pathway interventions over direct-pathogen mechanisms is notable.
- **Neurodegeneration/rare genetic disease** — tau-LRP1 uptake blockade, ADAR-based correction of MECP2 nonsense mutation in Rett syndrome, NF1 exon-17 skipping, "hypoxia in a pill" for Leigh/Friedreich's/Parkinsonian neurodegeneration, engineered anti-prion cyclic peptides.
- **Cardiovascular/pulmonary vascular disease** — CTEPH (VWF/ADAMTS13), PAH (GPR39, E2F1 endothelial programming), heart-failure-linked circulating proteins, neprilysin-PLB-SERCA axis.

## Notion schema notes (established, non-default)

The live Notion database already deviates from the generic template in `docs/notion-context.md` in a couple of ways — keep these as-is rather than reverting to the generic schema:

- `Tier` options are `Tier 1 — strong axis`, `Tier 2 — druggable`, `Tier 3 — watch` (adds a "watch" tier beyond the skill's default Tier 1/Tier 2).
- No `Verified` / `Verified On` / `Verification Notes` columns exist yet. The verification loop described in `literature-radar-verification` has not been turned on for this instance — ask Blake before adding it, since it changes the review workflow.

## Open questions for Blake

- Confirm or correct the CCN3/matricellular-axis emphasis above — is that a real standing interest or just this triage agent's pattern-matching?
- Do you want the verification loop (`Verified`/`Verified On`/`Verification Notes`) turned on?
- Multiple runners may be writing to the same Notion database (this repo's skills are runner-agnostic, per `docs/runner-examples.md`). If more than one scheduled runner is active, make sure only one runs per day to avoid duplicate rows for the same DOI.
