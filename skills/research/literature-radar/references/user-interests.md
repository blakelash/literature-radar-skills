# User Interests Memory (Blake)

Running log of what the routine has learned about Blake's taste, distinct from the
lens statement itself (`lens.md`). Update this file whenever Blake comments on a
paper or states a new interest; periodically fold durable, general signals back into
`lens.md`'s Prioritize / Deprioritize / Automatic Tier 1 lists.

## Current operative lens (as of 2026-07-12)

Non-GLP1 / non-incretin obesity, appetite, and energy-balance biology, seeded by the
PTER paper (Wei et al., *Nature* 2024, 10.1038/s41586-024-07801-6). This is what the
routine's live Notion database (`🔬 Literature Radar` page, database `Literature
Radar`, https://app.notion.com/p/169c0a9c0d97437ebe8ca31634059a8c) has been scoring
against since at least 2026-07-08. See `lens.md` for the full prioritize/deprioritize
list.

## Explicit feedback signals (from a related, adjacent Notion tracker — "Tracked
Papers" under the "Non-GLP Anti-Obesity Literature Radar" / "Hermes Workspace" page,
which runs a broader, non-obesity-restricted feed with a Verdict + My Comments loop)

These are real Verdict/comment pairs Blake left, and they generalize beyond the
obesity lens — treat them as durable taste signals, not one-off reactions:

- **Likes novel biology with a therapeutic angle, even outside obesity.** "CCN3-derived
  peptide BLR-200 impairs YAP activation and attenuates bleomycin-induced skin
  fibrosis" — Verdict: Yes. Comment: *"This is cool."* (fibrosis / CCN3 axis, not
  obesity — confirms the underlying taste is broader than the current lens keyword list.)
- **Downgrades modality/tooling advances on already-known biology, even when the
  engineering is clever.** Two "No" verdicts:
  - "Targeting the 3' splice site by a decoy oligonucleotide... inhibits leukemia" —
    *"This is interesting, but more of a modality advance not newly uncovered biology
    that is ripe for therapeutic development."*
  - "De novo designed bifunctional proteins for targeted protein degradation" —
    *"Also a modality advance, not really new biology. This would be interesting if
    they used it to screen for new E3 ligases and showed ones that are particularly
    good etc."* — i.e. a modality paper becomes interesting to Blake if it's used to
    *discover new biology* (like a novel E3 ligase), not just to demonstrate the tool.
  - This is the strongest, most generalizable signal so far and has been folded into
    `lens.md`'s Deprioritize list.
- **"Maybe" verdicts hinge on target clarity.** "Nerve Injury-Induced Protein 2 Is
  Necessary for Lysosome Membrane Integrity... Ferroptosis" — Verdict: Maybe. Comment:
  *"Perhaps, the actual targeting molecule is a bit unclear, but the biology is
  interesting."* — reinforces the four-question filter's Q2 (tractable intervention
  handle) as a real swing factor for Blake, independent of Q1/Q4 strength.

## Open questions to resolve with Blake

- Should this repo's routine (Demo 4, obesity-lens-only) expand its lens to match the
  broader taste evidenced above (novel secreted-factor/peptide/enzyme biology across
  *any* indication, not just obesity), or should obesity stay the dedicated focus and
  the broader net stay in the separate "Non-GLP Anti-Obesity Literature Radar" /
  "Tracked Papers" system?
- There appear to be **three** Literature-Radar-shaped Notion databases in the
  workspace right now:
  1. `Literature Radar` (169c0a9c…) — this repo's own provisioned home, obesity-lens,
     Tier 1/Tier 2 only, no feedback columns. **This is the one this routine writes to.**
  2. `📖 Literature Radar` (db3a26ce…, directly under "Hermes Workspace") — has
     Verdict/My Comments/3-tier scheme, includes a literal "OpenAlex" source option
     (the pitfall this repo's spec explicitly warns against) — looks like leftover
     state from an earlier, pre-simplification version of this same skill.
  3. `Tracked Papers` (f33a9349…, under "Non-GLP Anti-Obesity Literature Radar") — the
     active feedback-loop tracker with real Verdict/My Comments data (source of the
     signals above).
  Worth asking Blake whether (2) is stale and safe to archive, or still in use.

## Log

- 2026-07-12: First run under this repo's routine (Demo 4, monitoring-only). Reused
  the existing `Literature Radar` Notion database rather than creating a new one.
  Scanned PubMed + bioRxiv/medRxiv for papers published 2026-07-08 through 2026-07-12
  against the non-GLP1-obesity lens; zero new Tier 1/Tier 2 candidates cleared the
  bar (quiet day). Two near-misses rejected: a Tetherin/BST2 adipocyte immunometabolic
  checkpoint (weak druggable handle) and hepatic SCD1/bile-acid-FXR axis (causal and
  druggable, but indication is T1D glycemic control, not obesity/appetite). Mined the
  explicit feedback above from the adjacent "Tracked Papers" database and folded the
  "modality advance vs. new biology" distinction into `lens.md`.
