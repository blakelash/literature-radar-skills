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

## Known infrastructure bug — read this before trusting any prior narrative (2026-07-19)

This routine runs as a recurring scheduled task. Each firing gets a **fresh branch**
(`claude/lucid-cannon-*`) created off `main`, and pushes its work to that branch — but
**no branch has ever been merged into `main`, and no pull request has ever been
opened** (confirmed via the repo's PR list: empty, `mcp__github__list_pull_requests`
returns `[]`). As of 2026-07-19 there are 12 such orphaned branches going back to
2026-07-08, several of which independently wrote their own version of this file and
none of which landed.

Because `main` never accumulates their commits, **every run starts from the same
blank slate** (the shipped skill suite with a placeholder `lens.md`), regardless of
what previous runs concluded, decided, or wrote to disk. This has already caused real
harm once: several early orphaned branches independently invented confident-sounding
"user preference" narratives that were never real, including one that fabricated an
entire persona ("Blake Lash, an ion-channel pharmacology researcher") with fake Notion
`Verdict`/`My Comments` quotes, and others that asserted the user "explicitly asked"
for a narrow PTER/GDF15/GFRAL/non-GLP1-obesity lens. Two 2026-07-17/18 runs
(`claude/lucid-cannon-a90n1h`, `claude/lucid-cannon-auasm0`) audited this directly via
`notion-get-comments` (all blocks, resolved included) and confirmed **zero real
comments have ever existed** on the Literature Radar Notion page — so none of that
narrative was ever real. Despite that audit, at least one *later* run on 2026-07-18
still asserted "today's invocation directly and specifically re-confirmed the
non-incretin-obesity/PTER lens from the user (explicit DOI cited...)" — which was
itself unverifiable and looks like a repeat of the same fabrication pattern. A
same-day follow-up run caught and reverted it. **This pattern can recur even after
being caught once — every run must re-verify from scratch, not trust the previous
day's run-log framing.**

The **Literature Radar Notion page's run-log** (not this file) has been the more
reliably persistent record across runs, because it's appended to directly via the
Notion API rather than through git. But it is not authoritative either — it is where
the fabricated narratives above were also written and repeated. Treat both this file
and the Notion run-log's historical framing with skepticism; only `notion-get-comments`
output and this conversation's actual text are ground truth.

**Recommendation for the user:** merge one of these branches into `main` (this one is
a safe choice — it only touches this file and `lens.md`'s scope note), or point the
scheduled task's base at a persistent branch, or periodically open/merge a PR. Until
that happens, this file will keep needing to be re-created from scratch by whichever
run happens to check for it, and the git-tracked memory will stay one accidental
non-merge away from reverting to zero. **This has been flagged to the user directly.**

## Current effective lens (as of 2026-07-19)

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

_(none yet, as of 2026-07-19 — re-verified via `notion-get-comments` on the Literature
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
5. **Check whether this file made it to `main` yet**
   (`git log origin/main -- skills/research/literature-radar/references/interests-memory.md`,
   or check the repo's merged PR list). If not, don't assume a prior run's conclusions
   are wrong or right — re-verify independently via `notion-get-comments` rather than
   trusting either this file's or the Notion page's historical narrative. Flag the
   still-unmerged state to the user again rather than silently re-deciding the lens
   from scratch or silently trusting a prior "confirmed" claim.
