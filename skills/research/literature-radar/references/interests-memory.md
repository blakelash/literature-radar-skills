# Interests memory (running log)

This file is the durable, git-tracked record of what the user (blash@futurehouse.org)
has **actually** told this routine about their interests. It exists because the user
asked the routine to learn their interests over time and store that memory in this
repo, even though the base Literature Radar skill suite is otherwise scoped as
monitoring-only with no feedback loop (see README / SKILL.md — that's "Demo 5").

**Ground rule: do not invent specifics.** Every dated entry in this file must trace to
one of:
- an explicit statement from the user in a real conversation turn, or
- a direct edit the user makes to `../lens.md` or this file, or
- a real Notion comment (`notion-get-comments`), quoted verbatim.

A previous run's own narrative ("the user asked for X"), a Notion page note, or this
routine's inference about what "seems" interesting is **not** signal. If a run finds
no real signal, it should say so plainly rather than reconstruct one.

## Known infrastructure bug — read this before trusting any prior narrative (2026-07-18)

This routine runs as a recurring scheduled task. Each firing gets a **fresh branch**
(`claude/lucid-cannon-*`), created off `main`, and pushes its work to that branch —
but **no branch has ever been merged into `main`, and no pull request has ever been
opened** (confirmed via the repo's PR list: empty). As of 2026-07-18 there are 11 such
orphaned branches going back to 2026-07-08.

Because `main` never accumulates their commits, **every run starts from the same
blank slate** (the shipped skill suite with a placeholder `lens.md`), regardless of
what previous runs concluded, decided, or wrote to disk. Several early branches
independently invented confident-sounding "user preference" histories — including one
that fabricated an entire persona ("Blake Lash, an ion-channel pharmacology
researcher") with fake Notion `Verdict`/`My Comments` quotes. A 2026-07-17 run
audited all prior branches, verified via `notion-get-comments` (all blocks, resolved
included) that **zero real Notion comments exist**, and wrote an honest version of
this file — but pushed it only to its own branch (`claude/lucid-cannon-auasm0`), not
`main`, and then incorrectly described that push as "landing on main" in its Notion
run-log note. That branch was never merged either. **The same infrastructure bug that
caused the original fabrication problem also swallowed its own fix.**

The **Literature Radar Notion page itself** (not this file) has been the only
reliably persistent record across runs, because it's appended to directly via the
Notion API rather than through git — see its run-log for the full day-by-day history
and the 2026-07-17 branch-audit note.

**Recommendation for the user:** merge one of these branches (this one is a safe
choice — it only adds this file) into `main`, or point the scheduled task's base at a
persistent branch, or have someone periodically open/merge a PR for it. Until that
happens, this file will keep needing to be re-created from scratch by whichever run
happens to check for it, and the git-tracked memory will stay one accidental
non-merge away from reverting to zero.

## Current effective lens (as of 2026-07-18)

**General therapeutic biology** — the default focus statement in `../lens.md`,
unmodified: novel or underexploited biology with a plausible, undeveloped therapeutic
angle, backed by causal evidence, across any indication. This matches the only real,
repeatedly-stated standing instruction available ("a scientist interested in keeping
up on the latest research, particularly in the therapeutic biology space") — broad,
not narrowed to any single disease/pathway/modality.

**GDF15 / GFRAL / PTER / non-GLP1-obesity axis: status = unverified soft watch, not a
confirmed preference.** This axis keeps surfacing in the literature independent of any
lens narrowing (most likely because it's a genuinely active research area right now,
and because it traces back to the worked example shipped in this skill suite's own
`lens.md` template). Treat papers on this axis on their own scientific merits under
the broad lens; do not give them an automatic Tier-1 bump, and do not claim in Notion
or elsewhere that the user asked for this framing.

## Log of confirmed user feedback

_(none yet, as of 2026-07-18 — re-verified via `notion-get-comments` on the Literature
Radar page, all blocks including resolved: zero comments. No direct statement of a
specific interest beyond "therapeutic biology" broadly has appeared in any real
conversation turn available to this routine. When the user does comment — in chat or
as a Notion comment — append a dated entry here with the verbatim ask, quoted, and how
`../lens.md` changed in response.)_

## Update protocol for future runs

1. Before mining, check for new comments on the Literature Radar Notion page and on
   individual tracked-paper rows (`notion-fetch` with `include_discussions: true`,
   then `notion-get-comments`, `include_resolved: true`).
2. Only add an entry to the "Log of confirmed user feedback" section above for real,
   quotable signal — never for a prior run's own assertions.
3. If a lens change is warranted, update `../lens.md`'s Prioritize / Deprioritize /
   Automatic Tier 1 sections too, and cite the same real signal there.
4. Keep entries dated and short — this is a log, not a rewrite each time.
5. **Check whether this file made it to `main` yet** (`git log origin/main -- 
   skills/research/literature-radar/references/interests-memory.md`). If not, don't
   assume a prior run's conclusions are wrong — check the Notion page's run-log first,
   since it has proven more durable than this file. Flag the still-unmerged state to
   the user again rather than silently re-deciding the lens from scratch.
