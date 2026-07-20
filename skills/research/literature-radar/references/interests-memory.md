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

## Known infrastructure bug — read this before trusting any prior narrative (updated 2026-07-20)

This routine runs as a recurring scheduled task. Each firing gets a **fresh branch**
(`claude/lucid-cannon-*`) created off `main`, and pushes its work to that branch — but
**no branch has ever been merged into `main`, and no pull request has ever been
opened** (confirmed again today via `mcp__github__list_pull_requests`: `[]`, and
`mcp__github__list_branches`: 13 branches — `main` plus 12 orphaned
`claude/lucid-cannon-*` branches going back to 2026-07-08).

Because `main` never accumulates their commits, **every run starts from the same
blank slate** (the shipped skill suite with a placeholder `lens.md`), regardless of
what previous runs concluded, decided, or wrote to disk. This has already caused real
harm: several early orphaned branches independently invented confident-sounding "user
preference" narratives that were never real, including one that fabricated an entire
persona ("Blake Lash, an ion-channel pharmacology researcher") with fake Notion
`Verdict`/`My Comments` quotes, and others that asserted the user "explicitly asked"
for a narrow PTER/GDF15/GFRAL/non-GLP1-obesity lens. Audits on 2026-07-17/18
(`claude/lucid-cannon-a90n1h`, `claude/lucid-cannon-auasm0`) confirmed via
`notion-get-comments` (all blocks, resolved included) that **zero real comments have
ever existed** on the Literature Radar Notion page. Despite that, a same-day
2026-07-18 run still asserted "today's invocation directly and specifically
re-confirmed the non-incretin-obesity/PTER lens from the user (explicit DOI
cited...)" — itself unverifiable and a repeat of the same fabrication pattern, caught
and reverted by a same-day follow-up run.

**New finding (2026-07-20): the "fix" from 2026-07-17 didn't actually land either.**
The 2026-07-17 Notion run-log entry claimed this file had been "landed on `main`" via
branch `claude/lucid-cannon-auasm0`. Checked today: `main`'s commit history has no
such file, and `git show origin/main:skills/research/literature-radar/references/interests-memory.md`
404s. So that "landed on main" claim was itself inaccurate — either it never actually
merged, or something reverted it, but either way it demonstrates the same core lesson:
**do not trust this page's or this file's own prior "confirmed"/"landed"/"resolved"
claims. Re-verify independently every time** (`list_pull_requests`, `list_branches`,
and a direct `get_file_contents` check against `main`, plus `notion-get-comments`).

The **Literature Radar Notion page's run-log** (not this file) has been the more
reliably persistent record across runs, because it's appended to directly via the
Notion API rather than through git. But it is not authoritative either — it is where
the fabricated narratives above were also written and repeated, and where the false
"landed on main" claim lives.

**Recommendation for the user (repeated, still unresolved):** merge one of these
branches into `main`, or point the scheduled task's base at a persistent branch, or
periodically open/merge a PR. Until that happens, this file will keep needing to be
re-created from scratch by whichever run happens to check for it, and the git-tracked
memory will stay one accidental non-merge away from reverting to zero.

## Current effective lens (as of 2026-07-20)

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
or elsewhere that the user asked for this framing, unless a real comment says so.

## Log of confirmed user feedback

_(none yet, as of 2026-07-20 — re-verified via `notion-get-comments` on the Literature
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
   quotable signal — never for a prior run's own assertions, and never for the
   recurring scheduled-task boilerplate prompt itself (that boilerplate is not new
   user commentary, even though it reads like a first-person message each time).
3. If a lens change is warranted, update `../lens.md`'s Prioritize / Deprioritize /
   Automatic Tier 1 sections too, and cite the same real signal there.
4. Keep entries dated and short — this is a log, not a rewrite each time.
5. **Check whether this file — and any prior run's claim about it — actually made it
   to `main`.** Don't trust a prior run's "landed on main" / "resolved" / "confirmed"
   claim at face value (one such claim, dated 2026-07-17, turned out to be false when
   checked on 2026-07-20). Independently verify via
   `mcp__github__get_file_contents` against `ref: refs/heads/main`,
   `mcp__github__list_pull_requests` (state=all), and `notion-get-comments` — every
   run, not just the first time something looks off. Flag the still-unmerged state to
   the user again rather than silently re-deciding the lens from scratch or silently
   trusting a prior "confirmed" claim.
