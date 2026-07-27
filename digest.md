# Literature Radar Digest — 2026-07-27

Lens: broad general-therapeutic-biology (novel/underexploited biology + tractable handle +
therapeutic angle + causal evidence). See `skills/research/literature-radar/references/interests-memory.md`
for why this lens, not a narrower one, is what actually has verified support.

Sources: PubMed only today (2 lanes: targeted queries + flagship-journal sweep, entry-date window
2026-07-24 → 2026-07-27, ~209 unique candidates screened, ~48 read in full). bioRxiv/medRxiv had a
genuine upstream API outage (JSON-parse errors across 14+ attempts) — no preprints could be mined.
Journal RSS (Nature/Science/Cell/NEJM) reconfirmed blocked (403/connection failure), consistent with
every prior run. All rows below are also written to the Notion "Literature Radar" database; this file
is the offline fallback copy per this skill's own rule to always produce a local artifact.

## Tier 1

1. **Obesity-driven microbial GABA depletion promotes metabolic rewiring and colorectal cancer
   progression** — *Nature Communications*, 2026-07-27. Score 8.0.
   Target: Bacteroides ovatus-derived GABA / epithelial GABAB-TPI1-PPP1CA-YAP axis. Indication:
   obesity-associated colorectal cancer. Modality: secreted/hormone.
   Why: A GABA-deficient bacterial mutant fails to rescue tumor suppression while oral GABA or
   wild-type recolonization does — clean, intervention-grade causal evidence. Held below the top
   because translating this into a deliverable human therapeutic is still undefined.
   DOI: 10.1038/s41467-026-76079-1

2. **Targeting FBXO48 with BC1618 promotes axon regeneration and alleviates symptoms of Parkinson's
   disease** — *Journal of Advanced Research*, 2026-07-25. Score 8.0.
   Target: FBXO48 (E3 ligase) / SERBP1. Indication: Parkinson's disease; optic nerve/axon injury.
   Modality: small molecule.
   Why: A screen-derived small molecule rescues dopaminergic neurons and promotes axon regeneration
   via a previously undrugged ligase-substrate pair. Held back — single tool compound, no PK/med-chem
   optimization yet.
   DOI: 10.1016/j.jare.2026.07.048

3. **Direct Small Molecule Modulation of LILRB4 (ILT3) Restores Antitumor Immunity In Vivo and in
   Patient-Derived Cells** — *ACS Chemical Biology*, 2026-07-26. Score 7.8.
   Target: LILRB4/ILT3. Indication: solid tumors and AML. Modality: small molecule.
   Why: First non-biologic modulator of a myeloid checkpoint previously only targeted by antibodies.
   Held back because LILRB4 antibodies are already in clinical development.
   DOI: 10.1021/acschembio.6c00486

4. **Trdn-as directs m6A-dependent transcriptional termination for accurate triadin isoform
   switching, preventing aberrant dyads and cardiomyopathy** — *Nature Communications*, 2026-07-25.
   Score 7.1.
   Target: TRDN-AS lncRNA / METTL3-Pol II termination. Indication: dilated cardiomyopathy/arrhythmia.
   Modality: gene/RNA.
   Why: Cross-species (iPSC/mouse/human) causal evidence for a new lncRNA splice-control mechanism
   with a clear ASO intervention point. Held back — no therapeutic rescue demonstrated yet.
   DOI: 10.1038/s41467-026-75985-8

## Tier 2

5. HELZ-BRCA2 complex resolves R-loops (synthetic-lethal helicase, ER+ breast cancer) — *Nat
   Commun*, 6.3 — 10.1038/s41467-026-75088-4
6. Chenodeoxycholic acid / TGR5 cDC1 cross-priming boosts anti-PD-1 — *Signal Transduct Target
   Ther*, 6.0 — 10.1038/s41392-026-02777-3
7. Stress/Piezo1/NETs arterial thrombosis axis — *J Thromb Haemost*, 5.8 — 10.1016/j.jtha.2026.07.019
8. BACH2-JUN-NCOA4 ferritinophagy in bronchopulmonary dysplasia — *Antioxid Redox Signal*, 5.7 —
   10.1177/15230864261471273
9. RIPK1-Csf3-JAK2/STAT3 microglial demyelination axis — *Brain Res Bull*, 5.5 —
   10.1016/j.brainresbull.2026.112056
10. ZC3H18/LDHA phase-separation feedback loop in lung cancer — *Oncogene*, 5.3 —
    10.1038/s41388-026-03817-6
11. Galectin-3/NF-kB macrophage axis in spinal cord injury — *Brain Res Bull*, 5.0 —
    10.1016/j.brainresbull.2026.112052
12. CNNM4 Mg2+ transporter dimer-of-dimers structure — *Cell*, 5.0 — 10.1016/j.cell.2026.06.039
13. Macrophage-based drug delivery design rule (microdrug vs. nanodrug loading) — *Sci Adv*, 4.8 —
    10.1126/sciadv.aec0429
14. Allosteric SplB protease target in MRSA — *Sci Adv*, 4.6 — 10.1126/sciadv.aeh5197

## Notable rejects (near-misses, not written to Notion)

- Disease-associated microglia in glioma (*Immunity*, 10.1016/j.immuni.2026.06.024) — descriptive/
  correlative profiling, no functional perturbation establishing causality (flagged inconsistently by
  the two mining lanes — one called it a weak Tier 2, one rejected it; went with reject given the
  shared weakness both cited).
- Fast nociceptors in mechanical pain (*Nat Commun*, 10.1038/s41467-026-75948-z) — strong causal
  circuit evidence but no molecular/druggable handle nominated (same split-verdict resolution).
- HSV-1 glycoprotein B structural paper (10.1126/sciadv.aed8023) — already tracked in Notion from a
  prior run; the flagship-sweep lane surfaced it again but it was caught at final dedup and excluded.
- HELZ2/PP5 and several real-world/pharmacovigilance or crowded-target-chemistry papers — see the
  two mining lanes' full notable_rejects for detail (not reproduced here for brevity).

## Duplicates skipped

1 (the HSV gB paper above, caught before writing — 0 duplicates were actually written).

## Housekeeping

- Wrote an honest `skills/research/literature-radar/references/interests-memory.md` (verified facts
  only — zero real Notion comments ever, zero PRs ever, no branch merged to `main`) on branch
  `claude/lucid-cannon-sk25bf`.
- Added 5 new Notion `Source` select options: Journal of Advanced Research, ACS Chemical Biology,
  Journal of Thrombosis and Haemostasis, Antioxidants and Redox Signaling, Oncogene.
- **Structural issue, still open:** no branch from this scheduled task has ever merged to `main`.
  Flagged directly to the user again.
