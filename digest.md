# Literature Radar Digest — 2026-07-28

Lens: broad general-therapeutic-biology (novel/underexploited biology + tractable handle +
therapeutic angle + causal evidence). See `skills/research/literature-radar/references/lens.md`
and `skills/research/literature-radar/references/interests-memory.md` for why this run did not
narrow to the PTER/GDF15-GFRAL obesity framing that appears in some prior orphaned-branch history.

Sources scanned: PubMed (5 targeted queries, ~150 records screened, 2026-07-25 to 2026-07-28) +
bioRxiv (8 categories — pharmacology and toxicology, molecular biology, cell biology, immunology,
cancer biology, genetics, physiology, biochemistry — last 3 days, ~160 preprints screened).
Deduped against all 262 existing Notion rows before writing (by DOI, checked against the full
current database export).

Written to Notion (Literature Radar database, https://app.notion.com/p/169c0a9c0d97437ebe8ca31634059a8c):
4 new rows, all Tier 2, 0 Tier 1.

## Tier 2

1. **Therapeutic Gfral silencing via antisense oligonucleotides ameliorates cancer-associated
   cachexia and extends survival in tumor-bearing mice** — Cell Reports Medicine, 2026-07-27.
   [DOI](https://doi.org/10.1016/j.xcrm.2026.102939). Target: GFRAL. Indication: cancer-associated
   cachexia. Modality: gene/RNA (ASO). Score 6.8. ASO silencing of brainstem GFRAL extends survival
   in tumor-bearing mice — clean causal readout on a real unmet-need indication — but the
   GDF15-GFRAL axis itself is already heavily worked in this database (antibodies, minibinders,
   agonists), so it is not fresh biology, only a fresh angle on it.

2. **Genome-wide CRISPR Screening Reveals Cullin-1 as a Therapeutic Target Enhancing Efficacy of
   CD19-directed Immunotherapy** — bioRxiv, 2026-07-27.
   [DOI](https://doi.org/10.64898/2026.07.26.740751). Target: Cullin-1. Indication: CD19-CAR-T
   resistance in relapsed/refractory B-cell malignancies. Modality: other. Score 6.2. Unbiased
   screen names a concrete resistance node for a real clinical problem, but only genetic
   perturbation is shown — no chemical matter yet.

3. **Neuropilin-1 functions as a proviral and immunoregulatory host factor during Chikungunya
   virus infection** — bioRxiv, 2026-07-27. [DOI](https://doi.org/10.64898/2026.07.27.741004).
   Target: NRP1. Indication: Chikungunya virus infection (no approved antivirals). Modality:
   antibody/biologic. Score 5.8. A virus with zero approved therapies plus a host factor that
   already has blocking antibodies elsewhere is a good setup, but the evidence here is host-factor
   knockdown, not a demonstrated intervention.

4. **A gene-augmentation platform for early-stage autosomal recessive retinitis pigmentosa** —
   bioRxiv, 2026-07-26. [DOI](https://doi.org/10.64898/2026.07.25.740701). Target: multiple
   recessive RP genes. Indication: autosomal recessive retinitis pigmentosa. Modality: gene/RNA.
   Score 6.0. Extends a de-risked modality (AAV gene augmentation) to an indication class where
   only one such therapy has ever been approved; the innovation is platform scope, not new biology.

## Structural issue flagged again

No branch from this scheduled task has ever been merged to `main` (verified again today: 262
existing Notion rows prove daily runs have been happening for weeks, but `main` is still at the
2026-07-10 commit). This run's own memory/lens edits will be stranded on `claude/lucid-cannon-td927x`
exactly like every prior run's edits were stranded on their own branches, unless a human merges one
of these branches or repoints the scheduled task. See `interests-memory.md` for the full audit
trail; flagged directly to the user this time via push notification rather than only in-repo, since
in-repo flags for over a week have not led to a fix.
