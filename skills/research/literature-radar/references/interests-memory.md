# Interests memory (running log)

This file is **out of the base repo's stated scope** (the README and SKILL.md
describe this suite as monitoring-only, with no memory or feedback loop — that
is "Demo 5"). It exists because the user running the daily routine explicitly
asked for it: they comment on their interests over time, and asked that those
comments be turned into a persisted memory in this repo so the routine gets
better calibrated to them instead of re-deriving the lens from scratch every
run. Treat this file as an addendum layered on top of the monitoring pipeline,
not a change to the pipeline's own design contract.

Each dated entry below is append-only. When the lens changes, add a new entry
rather than editing history, so the reasoning trail stays intact.

## Current effective lens (as of 2026-07-15)

**Broadened general therapeutic biology**, not the narrow PTER/non-GLP1-obesity
example the repo ships by default:

> New or underexploited biology with a plausible, undeveloped therapeutic
> angle, backed by causal evidence — across any indication, not restricted to
> obesity/metabolic disease.

**Standing automatic-Tier-1 interest (carried over from the original lens, not
dropped):** the non-GLP1 obesity / energy-balance axis, specifically:
- PTER inhibitors (bonus if oral); N-acetyltaurine / taurine-axis pharmacology
- GFRAL / GDF15 agonists and antagonists, and anything upstream that controls
  GDF15 production (e.g. a new cellular/metabolic driver of GDF15 secretion),
  even outside strict obesity framing (e.g. cachexia) — still flagged as
  automatic-Tier-1-adjacent
- other central appetite / energy-balance targets that are non-incretin

**Deprioritize / reject even when high-profile:**
- reviews, perspectives, commentaries, case reports (very common false-positive
  in PubMed searches using terms like "novel therapeutic target" or
  "ligand-receptor axis" — many hits are review articles, not primary data;
  check `article_types` / journal format before scoring)
- real-world / pharmacovigilance / retrospective studies of already-approved
  drugs (e.g. FAERS safety studies, real-world efficacy of an approved agent) —
  these are not new biology
- incremental chemistry or engineering on an already-crowded target (EZH2,
  FLT3, Pol theta, KRAS, GLP-1/GIP incretins) unless the paper reveals genuinely
  new biology, not just a better molecule
- descriptive/correlative human-data or multi-omics papers with no
  perturbation (knockout, knockdown, gain-of-function, pharmacological rescue)

## History

**2026-07-12 → 2026-07-13 (pre-broadening):** Ran under the shipped example
lens verbatim — PTER / N-acetyltaurine / GFRAL / non-GLP1-obesity only.
Quiet days; few candidates cleared the narrow lens (see the Notion page's
run log for specifics — near-misses were mostly off-indication causal papers
or incretin-adjacent incremental engineering).

**2026-07-14:** User asked to broaden the lens from the narrow PTER/obesity
example to general therapeutic biology, while keeping the PTER/GFRAL/GDF15
non-GLP1-obesity axis as a standing automatic-Tier-1 interest rather than the
sole focus. First run under the broadened lens surfaced 15 new Tier 1/2
candidates spanning oncology, immunology/autoimmunity, obesity/energy-balance,
proteostasis, lung repair, viral-lymphoma metabolism, cardiac regeneration, and
glioma immunotherapy. This file was referenced from the Notion page's content
at that point but the actual commit to this repo did not happen — reconstructed
here on 2026-07-15 from the Notion page/database content (run log + all
tracked rows) so the memory survives across sessions/branches.

**2026-07-15:** Continued scanning under the broadened lens + standing GDF15
axis. 14 new Tier 1/2 candidates. Query-tuning notes for future runs:
- The PubMed query `(secreted factor OR ligand-receptor axis OR "novel
  receptor") AND (disease OR therapeutic)` is too broad and returns mostly
  reviews; needs either narrower phrasing or a post-filter on `article_types`
  before spending triage effort on results.
- bioRxiv mining should keep enforcing `version == "1"` strictly — a handful of
  otherwise-interesting hits (GLUT1 restoration in GLUT1-DS, a KCNQ2-uORF
  epilepsy mechanism, an EZH2/osteoarthritis paper) were excluded this run
  purely because they were v2+ revisions of older preprints, per the
  data-sources.md rule to only surface genuinely new (v1) papers.

## Open questions to resolve via future user comments

- Confirm whether the user wants the GDF15/GFRAL standing interest to keep
  including cachexia-framed papers (not just obesity/appetite framing), or to
  narrow back to strict energy-balance/appetite context only.
- No Notion row- or page-level comments from the user have been left yet as of
  this run (checked via `notion-get-comments` on the main page, including
  child blocks and resolved threads) — once comments start arriving, fold
  their substance into a new dated entry above and reflect any resulting lens
  changes in `../lens.md` too.
