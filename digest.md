# Literature Radar Digest — 2026-07-23

Lens: general therapeutic biology (broad; see `skills/research/literature-radar/references/interests-memory.md` for why this lens, not a narrower one, is in effect).

Sources: bioRxiv (11 categories, 2026-07-20 → 2026-07-23, version 1 only, ~290 candidates screened) + medRxiv (same window, 0 hits) + 3 targeted PubMed queries (16 unique PMIDs screened, edat 2026-07-19→23). Journal RSS (16 flagship feeds) confirmed unreachable (HTTP 403) from this sandbox, consistent with every prior run.

164 existing rows checked before writing; 0 duplicates re-added.

## Tier 1

1. **Genetic and Pharmacologic Targeting of Eya3 in Macrophages Drives Anti-Tumor Immunity in Triple-Negative Breast Cancer** — bioRxiv, 2026-07-23. [10.64898/2026.07.22.739910](https://www.biorxiv.org/content/10.64898/2026.07.22.739910v1). Score 8.0. Macrophage-intrinsic Eya3 tyrosine phosphatase; genetic knockout and a novel allosteric inhibitor (LG1-34) both suppress TNBC growth and raise CD8+ infiltration in vivo. Held below the top only because the downstream mechanism in macrophages isn't fully worked out.

## Tier 2

2. **Legumain (asparaginyl endopeptidase) modulates extracellular matrix dynamics in pulmonary fibrosis** — bioRxiv, 2026-07-21. [10.64898/2026.07.20.739492](https://www.biorxiv.org/content/10.64898/2026.07.20.739492v1). Score 5.5. Legumain/cathepsin-V ECM-remodeling axis in IPF; genetic + pharmacological loss-of-function evidence, but ex vivo/in vitro only.
3. **Sulfur amino acid restriction prevents SAM-driven liver steatosis, HCC, and metabolic remodeling in high-fat-fed GNMT-null mice** — bioRxiv, 2026-07-22. [10.64898/2026.07.17.738958](https://www.biorxiv.org/content/10.64898/2026.07.17.738958v1). Score 5.0. Causal genetic model, real modality question (dietary, not yet a drug).
4. **Identification and functional assessment of GPCRs across human adipogenesis** — bioRxiv, 2026-07-23. [10.64898/2026.07.22.739785](https://www.biorxiv.org/content/10.64898/2026.07.22.739785v1). Score 4.5. Novel amylin response found in early human adipogenic precursors; mostly a descriptive atlas otherwise.
5. **A first-in-class multimodal organomercury compound... Acute Lymphoblastic Leukemia** — bioRxiv, 2026-07-20. [10.64898/2026.07.18.739301](https://www.biorxiv.org/content/10.64898/2026.07.18.739301v1). Score 4.0. Strong in-vivo efficacy vs. cytarabine, but organomercury chemistry carries an inherent toxicity-liability question.
6. **Single-dose therapeutic divalent siRNA targeting MECP2 prevents lethality in an MECP2 duplication mouse model** — Nature Communications, 2026-07-21. [10.1038/s41467-026-75611-7](https://doi.org/10.1038/s41467-026-75611-7). Score 5.0. Strong causal in-vivo rescue for a disease with no approved therapy; capped at Tier 2 because dosage-reduction-via-RNAi for this disease is an already-pursued strategy, not new biology.

## Rejected (near-misses worth noting)

- **IL-32 is a stress-responsive node ... MASLD to HCC transition** (bioRxiv, [10.64898/2026.07.21.739717](https://www.biorxiv.org/content/10.64898/2026.07.21.739717v1)) — the paper's own abstract states IL-32 has no canonical receptor or defined secretory pathway, so the tractable-intervention-handle question is weak.
- Two PubMed hits (GFRα2/TBI-bone-healing/osteoporosis; myoferlin/6-shogaol retinal vascular dysfunction) were already-tracked duplicates from prior runs and were skipped.

## Structural note (unresolved, flagged again)

This scheduled task pushes to a fresh `claude/lucid-cannon-*` branch every run; 15 such branches exist with zero PRs ever opened, so no git-tracked file (including `interests-memory.md`) persists past today unless a human merges a branch or repoints the task's base. See `skills/research/literature-radar/references/interests-memory.md` for the full audit trail.
