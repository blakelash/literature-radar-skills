# Interests memory (learned, not shipped)

This file is the routine's running memory of what the user actually cares about. It
is out of scope for the base Literature Radar skill (see README: "no memory ... that
is Demo 5's job"), but the user has explicitly asked for it: they will comment on
their interests over time (in Notion, on tracked papers, or in conversation), and
each run should fold anything new into this file and, where it changes what should
be surfaced, into `lens.md`.

**Update protocol for future runs:**
1. Before mining, check for new comments on the Literature Radar Notion page and on
   individual tracked-paper rows (`notion-fetch` with `include_discussions: true`,
   then `notion-get-comments` on any discussion ids found).
2. Fold anything that reveals a preference (a target, mechanism, modality, disease
   area to chase or to stop surfacing) into the dated log below, then update
   `lens.md`'s Prioritize / Deprioritize / Automatic Tier 1 sections to match.
3. Keep entries dated and short — this file is a log, not a rewrite each time.

---

## 2026-07-14 — initial setup

- User (blash@futurehouse.org) asked for a daily literature scan across
  "the therapeutic biology space" broadly — general interest, not a single axis.
  Set the lens's default scope to broad therapeutic biology (the shipped default
  rubric: novel/underexploited biology + tractable handle + therapeutic angle +
  causal evidence).
- Standing prior interest, confirmed in this same Notion workspace from an earlier
  session: the **PTER / N-acetyltaurine / GFRAL non-GLP1 obesity axis** (the user
  said they "loved" the PTER paper, Wei et al., *Nature* 2024,
  [10.1038/s41586-024-07801-6](https://doi.org/10.1038/s41586-024-07801-6)). Kept as
  an automatic-Tier-1 trigger in `lens.md` rather than the sole focus.
- No other specific priorities/exclusions have been stated yet. Nothing to narrow
  beyond the above until the user comments further.
