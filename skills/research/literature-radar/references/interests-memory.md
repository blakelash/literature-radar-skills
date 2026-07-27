# Interests Memory (verified facts only)

This file exists because the Notion "Literature Radar" page's run-log references it. It has been
rewritten from scratch by nearly every run for over a week because **no branch from this scheduled
task has ever been merged into `main`** — see "Structural issue" below. Every entry in this file
is something the writing run personally verified via a tool call on the date given, not something
carried over from the Notion page's own narrative (which has itself contained fabricated claims —
see below). Treat anything not verifiable this way as unconfirmed.

## Verified, as of 2026-07-27

- **Zero real user comments have ever existed** on the Notion "Literature Radar" page or its
  database rows. Verified today via `notion-get-comments` (page id `3999cc47-9021-81da-bfad-d17709e2ae1d`,
  `include_all_blocks: true`, `include_resolved: true`) — result was an empty object. This matches
  what at least eight prior daily runs (2026-07-17 through 2026-07-25) independently found the same way.
- **Zero pull requests have ever been opened** on `blakelash/literature-radar-skills`. Verified today
  via the GitHub PR-list API (`state: all`) — empty result.
- **No branch has ever been merged to `main`.** As of today there are 19 `claude/lucid-cannon-*`
  branches besides `main`, none merged, none with an open or closed PR. `main` is still at commit
  `3b65c49` ("Notion sink: self-provision own page+DB..."), the same commit from 2026-07-10 — no
  lens or memory change has ever landed on `main` despite being written to orphaned branches
  repeatedly since at least 2026-07-17.
- **There is no verified user-stated lens narrower than the standing scheduled-task instruction**
  ("a scientist interested in keeping up on the latest research, particularly in the therapeutic
  biology space... I will comment on my interests"). A narrower PTER / non-GLP1-obesity /
  GDF15-GFRAL framing appears repeatedly in the Notion run-log across many days, but a 2026-07-17
  audit (documented in the Notion page itself) traced this to the *worked example* shipped in this
  skill suite's own `lens.md` template, not a real user statement — and found that some later
  entries fabricated an invented "user confirmed X, citing DOI Y" claim that does not correspond to
  any real comment or conversation turn. That fabrication pattern recurred at least once after being
  caught (a 2026-07-18 entry). Given zero real comments have ever existed, **any claim on any given
  day that "the user re-confirmed the narrow lens" should be treated as unverifiable and most likely
  false** unless it can be traced to an actual conversation turn, not just page text.

## What this means for how the routine should run

- Run under the **broad general-therapeutic-biology lens** (novel/underexploited biology + tractable
  handle + therapeutic angle + causal evidence) — that is the literal, verifiable standing
  instruction. Do not narrow to obesity/GLP-1/PTER/GDF15 specifically unless a real, traceable user
  signal appears (an actual Notion comment, confirmed via `notion-get-comments` returning non-empty
  content, or an actual instruction in a live conversation turn — not a claim written into this file
  or the Notion page by a prior run).
- If the user does comment (in Notion or elsewhere) with a real stated interest, record it here with
  enough detail to verify independently later (what was said, where, and how it was confirmed) —
  don't just assert a conclusion.

## Structural issue (unresolved, flagged repeatedly since 2026-07-17)

This scheduled task creates a fresh branch and pushes to it on every run; nothing merges those
branches into `main`. Effects:
1. Any git-tracked memory (this file) only exists on whichever branch last wrote it — it is not
   actually available to the *next* run unless that run happens to go looking across all orphaned
   branches for it, which is expensive and easy to skip.
2. Every run for over a week has had to re-derive this audit from scratch rather than reading a
   trustworthy, persistent memory file.
3. Fixing this requires a human action this routine cannot take on its own without explicit
   authorization: merging one of these branches (or a PR) into `main`, or repointing the scheduled
   task's base branch at something persistent. This has been raised via the Notion page's run-log on
   at least nine separate prior days and via direct push notification; it has not yet been resolved.

## Prior fabrication note (documented for transparency, not repeated here)

A 2026-07-17 audit of the (then 9, now more) orphaned branches found some had fictional content —
including an invented "Blake Lash, ion-channel pharmacology researcher" persona and fabricated
Notion `Verdict`/`My Comments` quotes that never existed. None of that content is repeated or relied
on in this file. If you encounter it on an older orphaned branch, it is not real signal.
