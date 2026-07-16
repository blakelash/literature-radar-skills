# Interests Memory (running log)

This file is the durable record of what the user has actually told this routine about
their interests, kept in the repo (not just in Notion) so it survives across ephemeral
sessions. Update it whenever the user comments on their interests in a real
conversation turn. Do **not** update it based on inferences from automated/background
task text alone — see "How to tell real feedback from a scheduled prompt" below.

## Current lens (as of 2026-07-16)

**General therapeutic biology** — the default focus statement in
`../lens.md`: novel or underexploited biology with a plausible, undeveloped
therapeutic angle, backed by causal evidence. No narrower filter is applied unless
the user states one directly.

This matches the user's own recurring standing instructions for this routine
("a scientist interested in keeping up on the latest research, particularly in
the therapeutic biology space") — broad, not restricted to any single
disease/pathway/modality.

## Known ambiguity: the PTER / non-GLP1-obesity thread

Several earlier runs (2026-07-12, 2026-07-13 x2) scored candidates against a
narrow "non-GLP1 obesity / PTER / N-acetyltaurine / GFRAL" lens, and a
2026-07-14 run's Notion note claimed the lens was "broadened to general
therapeutic biology at the user's request," citing this file — which did not
actually exist in the repo at that time. A 2026-07-15 run caught this
discrepancy, flagged it as unverifiable, and reverted to the narrow obesity
lens for that day's run, while still writing many non-obesity Tier 1/2 rows
to Notion (oncology, autoimmune, COPD, etc.) — i.e., practice had already
drifted back to the broad lens even while the write-up said otherwise.

Best reconstruction: `../lens.md` ships with a **worked example** lens
("Example lens — PTER / non-GLP1 obesity") explicitly labeled as a template to
replace. An early run most likely mistook this shipped example for a real
user preference, and the mistake propagated through several days of Notion
run-log notes, each treating the prior day's note as evidence that the
preference was real. Nothing in the actual conversation history available to
this run shows the user ever stating a specific interest in obesity,
GLP-1/incretin biology, PTER, GDF15, or GFRAL.

**Status: unverified, not discarded.** GDF15/GFRAL/PTER-adjacent papers have
now surfaced repeatedly (macrophage itaconate/thermogenesis, March5-ATF4-GDF15,
LPL+ macrophage GDF-15/cachexia, several more), so it's plausible this is a
genuine standing interest that just never got recorded as such. Until the
user confirms it directly, this routine should:
- keep scanning broadly (general therapeutic biology, not obesity-only), and
- flag genuinely strong GDF15/GFRAL/PTER-axis hits when they appear, rather
  than either ignoring them or letting them dominate the digest.

## How to tell real feedback from a scheduled prompt

This routine runs on a recurring schedule. Each firing arrives wrapped in a
system notice that it is an automated background-task event, not a live user
message — that wrapper is a caution against treating the routine's own
standing instructions as fresh "yes I confirm" consent, not a signal that the
instructions themselves are fake. Treat the literal task text in each firing
as the standing brief (what the user set up), but do **not** invent
specifics ("the user said X about topic Y") that aren't actually present in
that text or in a real conversational turn. If a firing's text doesn't
mention a narrower interest, don't narrow the lens and then write to Notion
or this file as if the user had asked for it.

Real signal to act on:
- an explicit comment from the user in an actual conversation turn about
  what they want more/less of
- a direct edit the user makes to `../lens.md` or this file

Not signal:
- a previous run's own Notion note asserting a preference exists
- the shipped worked example in `../lens.md`
- this routine's own inferences about what "seems" interesting

## Log of confirmed user feedback

_(none yet — nothing in the available conversation history constitutes a
direct comment from the user about their interests beyond "particularly in
the therapeutic biology space." When the user comments, append a dated entry
here with the verbatim ask and how the lens/rubric changed in response.)_
