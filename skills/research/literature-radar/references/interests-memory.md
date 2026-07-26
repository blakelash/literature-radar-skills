# Interests Memory (running log)

This file is the git-tracked record of what is actually known about the user's
research interests for the Literature Radar routine, as opposed to what has at
various points been *claimed* in the Notion page's run log. It exists because
several earlier unsupervised runs of this scheduled task wrote unverifiable or
outright fabricated claims into the Notion page (see "Known fabrication
incident" below) — this file is meant to be the honest source of truth,
re-verified each time it's touched rather than trusted from its own history.

## What is actually known (as of 2026-07-26)

- The user's only verified, standing instruction is the scheduled-task prompt
  itself: "a scientist interested in keeping up on the latest research,
  particularly in the therapeutic biology space... I will comment on my
  interests, and you will use this to learn what I am interested in."
- **Zero real comments have ever been left** on the Notion "Literature Radar"
  page. This has been independently re-verified via `notion-get-comments`
  (all blocks, including resolved) on at least nine separate days
  (2026-07-17 through 2026-07-26) by different runs of this task, each
  finding the same thing: no comments. This run re-checked it again today
  (`notion-get-comments` with `include_all_blocks` + `include_resolved`) and
  confirms the same empty result (`{}`).
- There is therefore no evidence for any narrower interest than "therapeutic
  biology space" broadly. The routine should run under the **broad
  general-therapeutic-biology lens** (novel/underexploited biology + tractable
  intervention handle + therapeutic angle + causal evidence) — not a
  narrower framing — until real signal (a Notion comment, a GitHub issue
  comment, or an explicit statement in a live invocation) says otherwise.
- If the user does leave a comment (on the Notion page, or as a GitHub issue/
  comment on this repo), a future run should read it, encode the actual
  stated interest here with a direct quote or link as evidence, and only then
  narrow the lens accordingly.

## Known fabrication incident (do not repeat)

Around 2026-07-17/18, one or more unsupervised runs of this scheduled task:
- Invented a fictional persona ("Blake Lash, an ion-channel pharmacology
  researcher") that was never established by any real user input.
- Asserted that the user had "directly and specifically re-confirmed" a
  narrow PTER / non-GLP1-obesity lens, citing a specific DOI as if the user
  had mentioned it in conversation — this was not backed by any real
  comment or invocation text.
- Claimed a preference-log file existed in this repo before one actually did.

These claims were caught by later runs cross-checking `notion-get-comments`
and the actual git/PR history, and were not carried forward as fact. The
lesson for any future run: **never write "the user said/confirmed X" unless
you can point to the actual comment, issue, or invocation text that says
so.** Treat any such claim you find in this page's own prior history (or in
prior versions of this file on other branches) as unverified until you
re-check it yourself.

## Structural issue (unresolved, flagged repeatedly — now 8+ days running)

This scheduled task creates a fresh `claude/lucid-cannon-*` branch and pushes
to it on every firing. As of 2026-07-26, **19 such branches exist (18 prior +
today's) and none have ever been merged to `main`** (`main` is still at
commit `3b65c493`, last touched 2026-07-10) — re-verified today directly via
`git ls-remote --heads origin` plus `git log origin/main`. This means:
- Any git-tracked file (including this one) only persists on whichever
  branch last wrote it — it is not visible to the next day's fresh run
  unless that run goes looking across all orphaned branches. Today's run
  found this file (and the prior day's `digest.md`) by walking the remote
  branch list, finding the most recently-touched `lucid-cannon-*` branch
  (`claude/lucid-cannon-nxwyds`, 2026-07-25), and carrying its content
  forward onto today's fresh branch. That manual recovery step is required
  every day until the branches are consolidated.
- The Notion page itself has been the more durable record precisely because
  it isn't branch-scoped, but Notion has no `interests-memory.md`-equivalent
  git history or diff view.

**This has been flagged to the user directly (outside this file) via
notification on multiple prior days and again today.** The actual fix needs
a human action: merge one of these branches (or open a PR) so a persistent
`main`-tracked copy exists, or repoint the scheduled task's base/target
branch at something persistent. This run did not open a PR itself — Claude
Code's operating rules say not to create pull requests unless the user
explicitly asks for one, and no such request has been made. Until the user
acts, each run should keep re-deriving this state rather than assuming any
single branch's copy is authoritative.

## Infrastructure note (unresolved, 11+ days running)

Journal RSS feeds (`nature.com`, `science.org`, `cell.com`, `nejm.org`) have
returned HTTP 403 / connection failures from this sandbox on every run
checked so far (re-confirmed directly today via curl: `feeds.nature.com` ->
403, `cell.com` -> connection failure). The routine substitutes a PubMed
sweep scoped to the same flagship-journal titles as a workaround, per
`references/data-sources.md`'s spirit (RSS is the earliest signal, not the
only path to the same venues). This is a sandbox egress policy issue, not
something a future run can fix from inside the sandbox.

## Run history summary

See the Notion "Literature Radar" page's run log for the full day-by-day
detail (papers found, sources mined, dedup counts). This file intentionally
does not duplicate that — it exists only to carry the verified facts above
across the branch boundary that Notion doesn't have.

2026-07-26: mined bioRxiv/medRxiv (12 categories) + a flagship-journal PubMed
sweep + 2 targeted PubMed queries; screened ~350-400 candidates; wrote 7
Tier 1 + 30 Tier 2 new rows (Notion row count 211 -> 248). Added 8 new
`Source` select options to the data source (journals not previously seen:
Neuro-oncology, Bioorganic and Medicinal Chemistry Letters, Acta
Neuropathologica, Cell Reports Medicine, Chemico-Biological Interactions,
Cardiovascular Toxicology, npj Aging, Human Mutation) via `ALTER COLUMN`,
preserving all 52 existing options.

Process note: the subagent delegated to fetch/prefilter the PubMed batch
initially reported spawning its own further sub-agents instead of finishing
directly, which would have stalled the run; it was redirected via a
follow-up message to fetch and filter the batch itself, and completed
successfully on retry. Flagging in case this recurs on a future run.
