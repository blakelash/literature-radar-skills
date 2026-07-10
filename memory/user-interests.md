# User Interest Memory — Literature Radar (Blake)

This file is durable calibration memory for the Literature Radar workflow. It is not the source of truth for state (the Notion database is), but a distilled, human-and-agent-readable summary of what this reader actually wants, so a fresh session/runner can pick up context without replaying the whole Notion history.

Last updated: 2026-07-10, after the first fully-automated daily run.

## Who this is for

Blake Lash (blash@futurehouse.org / blakelash@gmail.com), an experimentalist working on immune-cell ion channel pharmacology and engineered T-cell therapeutics. Lab notebook context (from Notion daily-blog pages) shows active work on:

- Ion channel pharmacology in T cells: KCNA3 (Kv1.3), KCNN4/SK channels (thallium flux / FluxOR assays), proliferation phenotypes
- T cell engineering: large pooled screens, mini-protein binders for T cell targeting
- Innate immune signaling: THP1 monocytes, NF-kB reporter lines
- Adjacent: CAR-T-style cell manufacturing/potency questions

Treat this as a *soft prior*, not an exclusive filter — the standing ask is a broad daily scan of "the latest research, particularly in the therapeutic biology space," not a narrow ion-channel-only feed. Papers on ion channels/T-cell engineering/immunometabolism should get a slight thumb on the scale, but genuinely strong therapeutic-biology hits outside that niche (oncology, fibrosis, neuro, infectious disease, etc.) belong in the radar too.

## Calibration signal from actual Verdict/My Comments feedback (ground truth — weight this heavily)

Read from the `📖 Literature Radar` Notion database (data source `0e0b2614-fc5d-40c9-b8c9-355dab960845`) on 2026-07-10. As of this run, 4 rows carried feedback:

1. **CCN3-derived peptide BLR-200 (YAP/fibrosis, Sfrp2+ fibroblasts)** — Verdict: **Yes**. Comment: *"This is cool."*
   - Signal: a genuinely new peptide blocking a defined mechanistic node (YAP activation) that also reveals a new fibroblast-state axis (Sfrp2+) — novel biology *and* a clear modality — is exactly the bar.

2. **Decoy oligonucleotide targeting U2AF1 splicing in leukemia** — Verdict: **No**. Comment: *"This is interesting, but more of a modality advance not newly uncovered biology that is ripe for therapeutic development."*
   - Signal: a clever new *tool/modality* applied to already-known biology is not enough. The paper must reveal something new about disease mechanism, not just a new way to hit a known node.

3. **De novo designed bifunctional proteins for targeted protein degradation** — Verdict: **No**. Comment: *"Also a modality advance, not really new biology. This would be interesting if they used it to screen for new E3 ligases and showed ones that are particularly good etc."*
   - Signal: reinforces #2. Also tells us what *would* have flipped the verdict — using a new modality/platform to discover new biology (e.g., screening for novel E3 ligases) would count. The platform itself is not radar-worthy; a platform-enabled *biological discovery* is.

4. **Nerve Injury-Induced Protein 2 (NIPSNAP2), lysosome integrity / ferroptosis** — Verdict: **Maybe**. Comment: *"Perhaps, the actual targeting molecule is a bit unclear, but the biology is interesting."*
   - Signal: genuinely interesting new biology can still be a "Maybe" rather than "Yes" if there's no clear druggable handle yet. Novelty alone isn't sufficient either — needs a visible path to an intervention, even if early.

### Working rule of thumb this implies

- **Reject/deprioritize**: papers whose main contribution is a new tool, delivery modality, chemistry platform, or engineering method applied to *already-understood* disease biology, no matter how technically impressive.
- **Favor**: papers where the therapeutic handle (peptide, receptor, enzyme, antibody, cell-engineering lever) is *discovered alongside* or *is the vehicle for revealing* new mechanistic biology — new axis, new cell state, new causal node.
- **Watch/Maybe tier is fine**: don't force borderline "great biology, fuzzy handle" papers into Tier 1 or Reject — a Tier 2/"watch" entry with an honest caveat in `Why` is the right call and matches how Blake actually uses the Verdict column.

## Workshop/demo context

This repo (`literature-radar-skills`) is explicitly a portable teaching artifact (see `README.md` / `docs/modular-architecture.md`) — Blake built it for a workshop on agentic literature scanning, and is now also running it for real as his own daily research radar. Both things are true simultaneously: keep the skills/docs generic and portable, but this memory file is allowed to be Blake-specific since it's a runtime calibration aid, not the shared skill definition.

## Operational notes for future runs

- Live sink: Notion database "📖 Literature Radar" (`db3a26ce-b86b-467b-8fe8-c796a37902f8`, data source `0e0b2614-fc5d-40c9-b8c9-355dab960845`), under the "Hermes Workspace" page in Blake's Notion.
- Dedupe by DOI against existing rows before pushing (`notion-query-data-sources` view-mode query against the default view is more reliable than SQL-mode, which has timed out in practice — see Common Pitfalls below).
- Before scoring, always pull current Verdict/My Comments rows first and re-read this file — recalibrate the `why` language and tier bar against the latest feedback, not just the examples above.
- Common pitfall hit in practice: `notion-query-data-sources` in **SQL mode** timed out repeatedly against this data source; **view mode** (`mode: "view"`, using the default view URL) worked reliably and returned all rows with feedback fields intact. Prefer view mode first.
- Notion checkbox properties (`Follow-up`) must be passed as the strings `"__YES__"` / `"__NO__"`, not JSON booleans, when using `notion-create-pages`. Date properties must use the expanded key `date:Date:start` (not `Date`). The URL property is namespaced `userDefined:URL` (not `URL`) in this data source.
