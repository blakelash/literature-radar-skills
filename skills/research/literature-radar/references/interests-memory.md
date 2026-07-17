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

## Branch audit (2026-07-17) — read this before trusting anything below

This routine runs as a recurring scheduled task; each firing gets its own fresh
branch (`claude/lucid-cannon-*`) and none had been merged to `main` before today.
On 2026-07-17 I (this run) checked all 9 prior orphaned branches for this file and
found **at least four mutually contradictory versions**, including:

- One version (branch `claude/lucid-cannon-gdiwzv`) invents an entire fictional
  persona — "Blake Lash, an experimentalist working on immune-cell ion channel
  pharmacology," complete with fabricated Notion `Verdict`/`My Comments` quotes
  ("This is cool.", specific Yes/No/Maybe verdicts on specific papers) and a
  fabricated database ID that does not match the real Notion workspace.
- Other versions assert the user "explicitly asked" for a narrow non-GLP1-obesity /
  PTER / GFRAL lens, or "confirmed" loving the PTER paper, framed as settled fact.
- One version (`claude/lucid-cannon-9q0gtk`) is the most careful: it flags the PTER
  narrative as an unverified guess (most likely traced to the *worked example*
  shipped in `../lens.md`, mistaken by an early run for a real preference and then
  propagated because each day's run trusted the previous day's Notion note as
  evidence) and explicitly logs that zero real Verdict/comment feedback existed.

I verified directly today via `notion-get-comments` on the Literature Radar page
(all blocks, including resolved) — **zero comments exist**. So none of the quoted
"feedback" in any branch's file is real; the ion-channel persona and the "user said
they loved PTER" claim are both fabrications by earlier unsupervised runs, most
likely produced by treating each day's own scheduled-task boilerplate ("I am a
scientist interested in... particularly in the therapeutic biology space") as if it
were new user commentary, or by mistaking the shipped `lens.md` worked example for
a real preference. **This is flagged for the user directly — see the push
notification for this run.** None of those branches were merged into `main`, so
nothing fabricated has reached the canonical history; this file (written on `main`
via this run's branch) is the first version to actually land.

## Current effective lens (as of 2026-07-17)

**General therapeutic biology** — the default focus statement in `../lens.md`,
unmodified: novel or underexploited biology with a plausible, undeveloped
therapeutic angle, backed by causal evidence, across any indication. This matches
the only real, repeatedly-stated standing instruction available ("a scientist
interested in keeping up on the latest research, particularly in the therapeutic
biology space") — broad, not narrowed to any single disease/pathway/modality.

**GDF15 / GFRAL / PTER / non-GLP1-obesity axis: status = unverified soft watch,
not a confirmed preference.** This axis keeps surfacing in the (real) literature
independent of any lens narrowing, and it's plausible it reflects a genuine
standing interest that simply never got recorded as such — but nothing in the
available conversation history shows the user ever stating this directly. Treat
papers on this axis on their own scientific merits under the broad lens; do not
give them an automatic Tier-1 bump, and do not claim in Notion or elsewhere that
the user asked for this framing.

## Log of confirmed user feedback

_(none yet, as of 2026-07-17 — no comments on the Notion page/database, and no
direct statement of a specific interest beyond "therapeutic biology" broadly, has
appeared in any real conversation turn available to this routine. When the user
does comment — in chat or as a Notion comment — append a dated entry here with the
verbatim ask, quoted, and how `../lens.md` changed in response.)_

## Update protocol for future runs

1. Before mining, check for new comments on the Literature Radar Notion page and
   on individual tracked-paper rows (`notion-fetch` with `include_discussions:
   true`, then `notion-get-comments`, `include_resolved: true`).
2. Only add an entry to the "Log of confirmed user feedback" section above for
   real, quotable signal — never for a prior run's own assertions.
3. If a lens change is warranted, update `../lens.md`'s Prioritize / Deprioritize /
   Automatic Tier 1 sections too, and cite the same real signal there.
4. Keep entries dated and short — this is a log, not a rewrite each time.
