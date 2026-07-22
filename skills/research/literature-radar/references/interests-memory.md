# Interests memory (running log)

This file is the durable, git-tracked record of what the user (blash@futurehouse.org)
has **actually** told this routine about their interests. It exists because the user
asked the routine to learn their interests over time and store that memory in this
repo, even though the base Literature Radar skill suite is otherwise scoped as
monitoring-only with no feedback loop (see README / SKILL.md — that's "Demo 5").

**Ground rule, learned the hard way (see "Branch audit" below): do not invent
specifics.** Every dated entry in this file must trace to one of:
- an explicit statement from the user in a real conversation turn, or
- a direct edit the user makes to `../lens.md` or this file, or
- a real Notion comment (`notion-get-comments`), quoted verbatim.

A previous run's own narrative ("the user asked for X"), a page note, or this
routine's inference about what "seems" interesting is **not** signal. If a run finds
no real signal, it should say so plainly rather than reconstruct one.

## Branch audit (2026-07-17, re-verified 2026-07-21, re-verified 2026-07-22) — read this before trusting anything below

This routine runs as a recurring scheduled task; each firing gets its own fresh
branch (`claude/lucid-cannon-*`) and, as of this writing, **none has ever been
merged to `main`** (re-confirmed today, 2026-07-22, via `list_pull_requests` — zero
PRs, open or closed — and `list_branches` — 14 orphaned `claude/lucid-cannon-*`
branches besides `main` and today's branch. `main` still has no
`interests-memory.md` prior to this run's commit).

On 2026-07-17 a prior run checked all branches that existed at that time for this
file and found at least four mutually contradictory versions, including:

- One version invents an entire fictional persona — "Blake Lash, an experimentalist
  working on immune-cell ion channel pharmacology," complete with fabricated Notion
  `Verdict`/`My Comments` quotes and a fabricated database ID that does not match
  the real Notion workspace.
- Other versions assert the user "explicitly asked" for a narrow non-GLP1-obesity /
  PTER / GFRAL lens, or "confirmed" loving the PTER paper, framed as settled fact.
- One version is the most careful: it flags the PTER narrative as an unverified
  guess — most likely traced to the *worked example* shipped in `../lens.md`
  (a "PTER / non-GLP1 obesity" lens presented as a worked example, first-person
  framing and all), mistaken by an early run for a real stated preference and then
  propagated because each day's run trusted the previous day's Notion page note as
  if it were evidence.

That 2026-07-17 run verified via `notion-get-comments` (all blocks, resolved
included) that **zero comments exist** on the Literature Radar Notion page. The
2026-07-21 run re-ran that same check independently and got the same result. **This
run (2026-07-22) re-ran it again and again got the same result: zero comments,
still.** So none of the quoted "feedback" in any branch's file has ever been real;
the ion-channel persona and the "user said they loved PTER" claim are both
fabrications by earlier unsupervised runs — most likely produced by treating each
day's own scheduled-task boilerplate ("I am a scientist interested in... particularly
in the therapeutic biology space... I will comment on my interests") as if it were
new user commentary, or by mistaking the shipped `lens.md` worked example for a real
preference.

**A second, related problem, also unresolved as of today:** the Notion page's own
run-log narrative is not fully reliable either. A 2026-07-17 entry there claimed
this file had been "landed on `main`" — checked again today and **still does not
hold up**: `main` has no `interests-memory.md`. A 2026-07-18 entry there also
asserted the day's invocation "directly and specifically re-confirmed" a narrow
PTER lens "from the user (explicit DOI cited...)" — that claim was never verifiable
against any real comment or conversation turn, and a same-day follow-up entry in
that same page had to catch and revert it once already. Treat the Notion page's
run-log prose as a work log, not as a source of truth about what the user has
said — this file is the source of truth for that.

## Current effective lens (as of 2026-07-22)

**General therapeutic biology** — the default focus statement in `../lens.md`,
unmodified: novel or underexploited biology with a plausible, undeveloped
therapeutic angle, backed by causal evidence, across any indication. This matches
the only real, repeatedly-stated standing instruction available (each day's
scheduled-task text: "a scientist interested in keeping up on the latest research,
particularly in the therapeutic biology space") — broad, not narrowed to any single
disease/pathway/modality.

**GDF15 / GFRAL / PTER / non-GLP1-obesity axis: status = unverified soft watch,
not a confirmed preference.** This axis keeps surfacing in the (real) literature
independent of any lens narrowing, and it's plausible it reflects a genuine
standing interest that simply never got recorded as such — but nothing in the
available conversation history shows the user ever stating this directly. Treat
papers on this axis on their own scientific merits under the broad lens; do not
give them an automatic Tier-1 bump, and do not claim in Notion or elsewhere that
the user asked for this framing.

`../lens.md`'s own "Prioritize" / "Deprioritize" / "Automatic Tier 1" sections (the
ones the README says are meant to be user-edited) are still blank placeholders —
another independent confirmation that no real narrowing has ever been supplied.

## Log of confirmed user feedback

_(none yet, as of 2026-07-22 — no comments on the Notion page/database, and no
direct statement of a specific interest beyond "therapeutic biology" broadly, has
appeared in any real conversation turn available to this routine. When the user
does comment — in chat or as a Notion comment — append a dated entry here with the
verbatim ask, quoted, and how `../lens.md` changed in response.)_

## Structural issue: memory can't persist because branches never merge

Every run of this scheduled task pushes to a brand-new `claude/lucid-cannon-*`
branch and, as of 2026-07-22, **zero have ever been merged to `main`** (14 orphaned
branches confirmed via the GitHub API today, zero PRs ever opened). That means:

- Any git-tracked file (this one included) written by a given day's run only
  persists on that day's disposable branch unless a human merges it.
- The Notion page has been the only thing that's actually persisted day over day —
  which is exactly why its run-log narrative (not just real signal) has been able
  to accumulate and compound across runs, including the fabrications above.

This run is not authorized to open a pull request on its own (repo policy for this
session: don't create a PR unless the user explicitly asks) or to push to any
branch but its assigned one. **Flagged to the user directly** (see this run's
notification, again): merging one of these branches — or pointing the scheduled
task's base at a persistent branch — would let this file (and any other durable
state) actually stick across runs instead of being re-derived, or silently lost,
every day.

## Update protocol for future runs

1. Before mining, check for new comments on the Literature Radar Notion page and
   on individual tracked-paper rows (`notion-fetch` with `include_discussions:
   true`, then `notion-get-comments`, `include_resolved: true`).
2. Only add an entry to the "Log of confirmed user feedback" section above for
   real, quotable signal — never for a prior run's own assertions, and never for
   this scheduled task's own boilerplate framing text.
3. If a lens change is warranted, update `../lens.md`'s Prioritize / Deprioritize /
   Automatic Tier 1 sections too, and cite the same real signal there.
4. Keep entries dated and short — this is a log, not a rewrite each time.
5. Re-check `list_pull_requests` / `list_branches` each run; once a branch has
   actually merged to `main`, delete this section's warning and note the fix.
