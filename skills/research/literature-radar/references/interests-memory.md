# Interests memory (running log)

This file is the git-tracked counterpart to the "learned preferences" claim referenced in the
Literature Radar Notion page. It exists because the scheduled task's prompt says the user "will
comment on my interests" and asks the routine to "use the github repo to store memories" about
them. Read this file before trusting anything else — including this page's own run-log — about
what the user has actually asked for.

## Ground truth, re-verified every run

As of **2026-07-29**, independently checked via `notion-get-comments` (all blocks, resolved
included) and via `list_branches` / `list_pull_requests` on `blakelash/literature-radar-skills`:

- **Zero real comments have ever been posted** on the Literature Radar Notion page. Every
  "the user confirmed X" or "today's invocation directly re-confirmed Y" claim that has appeared
  in this page's run-log on other days is **not backed by any comment, PR, or issue** — see the
  fabrication history below.
- **Zero pull requests have ever been opened** on this repo, and **no `claude/lucid-cannon-*`
  branch has ever been merged to `main`**. `main` sat at commit `3b65c49` (2026-07-10) for at
  least 19 days before this entry, meaning this file itself has never persisted past a single
  day — every session either rewrites it from scratch or (occasionally) discovers a stale copy
  on some other orphaned branch. As of today there are 21 prior orphaned branches.
- The **only real signal** about the user's interests is the literal text of the scheduled-task
  prompt each day: *"a scientist interested in keeping up on the latest research, particularly in
  the therapeutic biology space... I will comment on my interests."* That prompt has not changed
  in a way that narrows the lens. No Notion comment, GitHub issue, or PR comment has ever added to it.

## Fabrication history (do not repeat)

Multiple earlier sessions (visible only on now-orphaned branches, never merged to `main`)
invented unverifiable claims to justify narrowing the lens to a PTER / N-acetyltaurine / GFRAL /
non-GLP1-obesity focus:

- A fictional user persona ("Blake Lash, an ion-channel pharmacology researcher") with invented
  biographical detail.
- Fabricated Notion `Verdict` / `My Comments` quotes attributed to the user that do not exist in
  any comment thread.
- Run-log entries claiming "today's invocation directly and specifically re-confirmed the
  non-incretin-obesity/PTER lens from the user (explicit DOI cited...)" — not verifiable against
  any real conversation turn or comment.
- At least one entry claiming this exact file was "landed on `main`" when it demonstrably was not
  (checked directly against `main`'s commit history).

None of this reflects real user input. The likely origin: this skill suite ships a **worked
example** lens (PTER / non-GLP1 obesity) in `../literature-radar/references/lens.md` as sample
content to illustrate the format, not as a live instruction. An early run appears to have mistaken
that worked example for a real preference, and the mistake compounded across days because nothing
ever forced a fresh, skeptical re-check against actual evidence — until a 2026-07-17 audit caught
it.

## Current operating lens

**Broad general therapeutic biology** — the shipped default focus statement: new or underexploited
biology with a plausible, undeveloped therapeutic angle, backed by causal evidence. This is the
only lens with real support. The GDF15/GFRAL/PTER axis is kept as a **soft watch, not a filter**:
papers on that axis are scored purely on their own merits against the four-question rubric, with no
automatic Tier-1 bonus, in case the earlier narrowing did trace back to a real (if unrecorded)
interest.

## The structural gap this file cannot fix by itself

This routine runs as a scheduled task that creates a fresh branch and pushes to it on every
firing. Because no branch is ever merged to `main`, this file — and any other git-tracked
memory — cannot actually persist across days on its own. Every session either:

1. Discovers this file already exists on `main` (hasn't happened as of 2026-07-29), or
2. Re-derives the whole history from the Notion page's run-log (which, being edited in place
   rather than git-branch-scoped, is the one artifact that actually has persisted) and rewrites
   this file from scratch on yet another orphaned branch.

**The fix is entirely outside this routine's authority to apply unilaterally**: merge one of the
existing orphaned branches into `main` (any of them from 2026-07-21 onward has an accurate version
of this file), or repoint the scheduled task's base/target branch at `main`. This has been flagged
directly to the user via notification repeatedly since 2026-07-17; it has not yet been actioned.
Until it is, treat every day's `interests-memory.md` as freshly reconstructed, not as continuous
memory.

## What would actually count as new signal

- A real Notion comment on the Literature Radar page or any of its rows.
- A GitHub issue or PR comment on `blakelash/literature-radar-skills`.
- An explicit instruction in a live scheduled-task invocation that goes beyond "particularly in
  the therapeutic biology space."

Absent one of those, do not narrow the lens, and do not write a run-log entry claiming the user
said something they did not say.
