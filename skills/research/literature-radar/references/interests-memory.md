# Interest Memory — Literature Radar (Blake)

Durable, git-tracked calibration memory for the daily Literature Radar scan. Not the
source of truth for state (the Notion database is), but a distilled summary of what
this reader actually wants, so a fresh session/runner can pick up context without
replaying the whole Notion history. Read this before triaging, and update it whenever
new signal shows up (explicit `Verdict`/`My Comments` feedback, or a direct comment
from Blake in chat).

**No secrets here.** Reference the Notion database generically where possible; the
live page/database ids below are needed operationally (to query/write) but are not
sensitive.

Last updated: 2026-07-11.

## Who this is for

Blake Lash (blash@futurehouse.org), an experimentalist working on immune-cell ion
channel pharmacology and engineered T-cell therapeutics. Lab context suggests active
work on:

- Ion channel pharmacology in T cells: KCNA3 (Kv1.3), KCNN4/SK channels (thallium
  flux / FluxOR assays), proliferation phenotypes
- T cell engineering: large pooled screens, mini-protein binders for T cell targeting
- Innate immune signaling: THP1 monocytes, NF-kB reporter lines
- Adjacent: CAR-T-style cell manufacturing/potency questions

Treat this as a *soft prior*, not an exclusive filter — the standing ask is a broad
daily scan of "the latest research, particularly in the therapeutic biology space,"
not a narrow ion-channel-only feed. Papers on ion channels/T-cell engineering/
immunometabolism/CAR-T get a slight thumb on the scale, but genuinely strong
therapeutic-biology hits outside that niche (oncology, fibrosis, neuro, infectious
disease, etc.) belong in the radar too.

## Calibration signal from actual Verdict/My Comments feedback (ground truth — weight heavily)

As of the 2026-07-11 run, 4 rows still carry explicit feedback (unchanged since
2026-07-10 — re-check this section every run in case new feedback lands):

1. **CCN3-derived peptide BLR-200 (YAP/fibrosis, Sfrp2+ fibroblasts)** — Verdict:
   **Yes**. Comment: *"This is cool."*
   - Signal: a genuinely new peptide blocking a defined mechanistic node (YAP
     activation) that also reveals a new fibroblast-state axis (Sfrp2+) — novel
     biology *and* a clear modality — is exactly the bar.
2. **Decoy oligonucleotide targeting U2AF1 splicing in leukemia** — Verdict: **No**.
   Comment: *"This is interesting, but more of a modality advance not newly
   uncovered biology that is ripe for therapeutic development."*
3. **De novo designed bifunctional proteins for targeted protein degradation** —
   Verdict: **No**. Comment: *"Also a modality advance, not really new biology.
   This would be interesting if they used it to screen for new E3 ligases and
   showed ones that are particularly good etc."*
4. **NIPSNAP2, lysosome integrity / ferroptosis** — Verdict: **Maybe**. Comment:
   *"Perhaps, the actual targeting molecule is a bit unclear, but the biology is
   interesting."*

### Working rule of thumb this implies

- **Reject/deprioritize**: papers whose main contribution is a new tool, delivery
  modality, chemistry platform, or engineering method applied to *already-understood*
  disease biology, no matter how technically impressive (base editors, phage
  assembly tools, new mouse-model generation methods, etc. all fall here by default).
- **Favor**: papers where the therapeutic handle (peptide, receptor, enzyme,
  antibody, cell-engineering lever) is *discovered alongside* or *is the vehicle
  for revealing* new mechanistic biology — new axis, new cell state, new causal
  node.
- **Watch/Tier-3 is fine**: don't force borderline "great biology, fuzzy handle"
  papers into Tier 1 or reject — a Tier 3/watch entry with an honest caveat in `Why`
  matches how Blake actually uses the tiering.
- Descriptive/correlative human data (biomarker cohorts, longitudinal profiling
  without a perturbation) caps at Tier 2/3 even when the topic is squarely on-lens
  (e.g. CAR-T toxicity biomarker papers) — flag them as watch items rather than
  Tier 1, but don't drop them if the topic is close to Blake's own work.

## Live Notion sink (operational, established — keep as-is)

- Database: **"📖 Literature Radar"**, `database_id = db3a26ce-b86b-467b-8fe8-c796a37902f8`,
  `data_source_id = 0e0b2614-fc5d-40c9-b8c9-355dab960845`, under the "Hermes Workspace"
  page.
- `Tier` options are **`Tier 1 — strong axis`, `Tier 2 — druggable`, `Tier 3 — watch`**
  (adds a "watch" tier beyond the generic skill's default Tier 1/Tier 2 — use these
  exact labels, not the generic ones, when writing rows to this specific database).
- `Source` select options are a fixed journal/venue list; when a new flagship venue
  shows up (e.g. "Nature Immunology" was missing as of 2026-07-11), add it via
  `ALTER COLUMN "Source" SET SELECT(...)` (include all existing options plus the new
  one) rather than failing the write.
- No `Verified`/`Verified On`/`Verification Notes` columns exist — the verification
  loop is not turned on for this instance; ask Blake before adding it.
- Multiple runners could in principle write to the same database — make sure only
  one run happens per day per date window to avoid duplicate rows for the same DOI
  (some pre-existing duplicate DOIs are already in the table from earlier sessions;
  leave them rather than unilaterally deleting rows).

## Operational notes for future runs

- Dedupe by DOI against existing rows before pushing. Pull the full existing DOI list
  with a SQL-mode query (`SELECT "DOI" FROM "collection://<id>"`) — this has been
  reliable in practice.
- Before scoring, always re-read this file and re-check for new `Verdict`/
  `My Comments` feedback — recalibrate the `why` language and tier bar against the
  latest feedback, not just the examples above.
- Checkbox properties (`Follow-up`) must be passed as the strings `"__YES__"` /
  `"__NO__"`, not JSON booleans. Date properties use the expanded key
  `date:Date:start` (not `Date`). The URL property is namespaced `userDefined:URL`
  (not `URL`) in this data source.
- PubMed's `[Journal]` + `[pdat]` date-range search returns News/Editorial/Comment/
  Erratum items alongside real research articles for Nature/Science-family journals
  — filter to `article_types` containing `"Journal Article"` and excluding
  `News`/`Comment`/`Editorial`/`Published Erratum`/`Letter`, and require a real
  abstract, before triaging.
- A 3-day trailing bioRxiv/medRxiv window (per source's own "windows ≤ 3 days" rule)
  routinely re-surfaces papers already ingested the previous run — dedupe handles
  this, but expect a majority-overlap on the newest 1-2 days of preprints.

## Update log

- 2026-07-08: Initial memory file created from the first 41 rows already in the
  Notion database (ingested 2026-06-22 through 2026-07-07). No Verdict/My Comments
  feedback yet at that point.
- 2026-07-08: First scan run from a session/repo. ~65 candidates screened across
  bioRxiv/medRxiv/PubMed; 13 new rows ingested (2 Tier 1, 11 Tier 2).
- 2026-07-10: First fully-automated daily run (per a prior session's memory file);
  4 rows had picked up real Verdict/My Comments feedback by this point (see
  calibration section above). Rows ingested through published date 2026-07-10
  (86 rows total in the database as of 2026-07-10).
- 2026-07-11: Repo consolidated to the current 3-skill layout (mine /
  literature-radar, rank / literature-radar-triage, write /
  literature-radar-notion-sync) on branch `main`; this memory file ported into
  the new `references/` location so it survives the refactor. Ran the daily scan
  for a 2026-07-08→2026-07-11 window across bioRxiv (9 categories), medRxiv, and
  11 flagship-journal PubMed queries (~500 raw candidates before filtering). Most
  of the newest bioRxiv preprints were already ingested on 2026-07-10 (dedupe
  caught them). Added 9 new rows: 5 Tier 1 (T-cell stemness/LEF1, SCARF2 as an
  intracellular HBV receptor, a nociceptor-CGRP-TLS axis in lung cancer, ALOX15 as
  a host-directed anti-influenza target, and a CH25H/p62 competitive-binding
  mechanism in Parkinson's), 2 Tier 2 (an AML chemoresistance splicing network, and
  a cytokine-driven reframing of lupus nephritis T cell activation), and 2 Tier 3/
  watch (a genuinely novel "ruptoblast" cytotoxic cell type with no mammalian
  handle yet, and a myeloid-compartment biomarker axis for CAR-T neurotoxicity —
  flagged despite being descriptive-only because it sits directly in Blake's own
  CAR-T/cell-engineering domain). No new Verdict/My Comments feedback since
  2026-07-10 as of this run.
