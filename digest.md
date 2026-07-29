# Literature Radar Digest — 2026-07-29

Lens: broad general therapeutic biology (novel/underexploited biology + tractable handle +
therapeutic angle + causal evidence). See `skills/research/literature-radar/references/interests-memory.md`
for why this lens is used instead of the PTER/non-GLP1-obesity framing seen in some historical
run-log entries.

Sources: bioRxiv (11 categories, recent_days=3, version 1 only, ~240 candidates) + medRxiv
(recent_days=3, no hits) + 4 targeted PubMed queries (novel-target/first-in-class/novel-mechanism,
secreted-factor/ligand-receptor-axis, 16-journal flagship sweep, standing GDF15/GFRAL/PTER watch;
~75 unique PMIDs with full abstracts screened). Journal RSS and the direct OpenAlex API were both
re-confirmed unreachable from this sandbox (HTTP 403 / CONNECT-tunnel-failed).

Written to Notion: https://app.notion.com/p/169c0a9c0d97437ebe8ca31634059a8c (5 new Tier 1, 5 new
Tier 2; 0 duplicates against the 266-row existing DOI list).

## Tier 1

1. **Soluble TREM2 drives atherosclerosis via HSP90β-dependent myeloid inflammation** — *Circulation
   Research*, DOI 10.1161/CIRCRESAHA.125.327491. sTREM2 binds HSP90β to activate IKK/NF-κB in
   myeloid cells; 3-bromopyruvate disrupts this and reduces plaque burden in ApoE-/- mice.
2. **Molecular basis of the HPV E7-ZER1 axis reveals a ligandable vulnerability in HPV-positive
   cancers** — *Cell Reports*, DOI 10.1016/j.celrep.2026.117740. Structural basis of E7 hijacking
   ZER1 to degrade Rb; first-in-class small molecule blocks the interface and suppresses HPV+ tumor
   growth in vivo.
3. **Spatial modulation of RAF by RAF/MEK glue enables full-dose combination with pan-RAF
   inhibitor** — bioRxiv, DOI 10.64898/2026.07.24.740654. Molecular glue exploits MEK's
   cytosolic-only localization to spare normal cells while suppressing RAS-mutant tumor MAPK
   signaling, enabling full-dose combination therapy.
4. **Tumor-infiltrating plasma cell profiling after PD-1 blockade reveals tumor-specific
   antibodies** — *Cancer Cell*, DOI 10.1016/j.ccell.2026.07.001. NSCLC TIL plasma cells yield
   antibodies against citrullinated cell-surface antigens; CAR-T built from the lead clone kills
   tumor cells in vivo, PADI2-dependent.
5. **STING agonists + epigenetic drugs potentiate ZNFX1-driven necroptosis in TP53-mutated AML** —
   bioRxiv, DOI 10.64898/2026.07.27.741029. TP53-mutant AML is selectively hypersensitive to STING
   agonism; combination with decitabine reduces leukemia burden in humanized mouse models.

## Tier 2

6. AAV gene therapy disrupting AKAP6β-CaMKII-IKKβ signalosomes in a swine HFpEF model — bioRxiv,
   10.64898/2026.07.23.740435.
7. Orforglipron alleviates aortic aneurysm/dissection via WNT5A noncanonical signaling —
   *Biochemical Pharmacology*, 10.1016/j.bcp.2026.118294.
8. Osteocyte-derived GDF15 promotes paclitaxel resistance in prostate cancer — *Current Issues in
   Molecular Biology*, 10.3390/cimb48070716.
9. Adipocyte β3-adrenergic receptor mediates cardiac protection from high-fat diet — bioRxiv,
   10.64898/2026.07.27.739389.
10. Cross-species (mouse-to-horse) combinatorial IL-1Ra+PRG4 gene therapy for osteoarthritis pain
    and structure — bioRxiv, 10.64898/2026.07.27.740924.

## Rejected / near-miss (not written)

- LILRB4 small-molecule modulator, FBXO48/BC1618 Parkinson's, Cullin-1 CD19-immunotherapy
  resistance, GFRAL-ASO cachexia, and a recessive-RP gene-augmentation platform all resurfaced
  across today's PubMed/bioRxiv sweep but are already tracked in the database from 2026-07-24
  through 2026-07-28 — skipped as duplicates, not re-added.
- CD83/asthma (Mendelian-randomization target nomination only, no functional intervention — weak
  Q4), Imeglimin/sarcopenia (repurposed approved drug, mechanism not new), Salvianolic-Acid-A/NSCLC
  ferroptosis (elaborates an already-known SRC/YAP/GPX4 axis) — rejected as Tier-2-at-best or
  below the bar.

## Structural note (repeating, unresolved since 2026-07-17)

No branch of this repo has ever been merged to `main`; `main` is still at commit `3b65c49`
(2026-07-10). This means git-tracked memory (`interests-memory.md`) is rewritten from scratch on a
new orphaned branch every day rather than actually persisting. See
`skills/research/literature-radar/references/interests-memory.md` for the full audit trail. This
needs a human action (merge a branch, or repoint the scheduled task's base branch at `main`) to fix.
