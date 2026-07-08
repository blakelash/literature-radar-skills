# Runner Examples

These are **examples**, not requirements.

The workshop repo should teach a literature-radar architecture that works with many execution wrappers. The runner is just the thing that invokes the modules.

## Principle

Keep the runner thin.
It should mostly do some version of:

1. call Stage-1 fetchers
2. merge / normalize / dedupe
3. run prefilter
4. invoke triage agent
5. write outputs
6. optionally read feedback on later runs

## Example runner choices

| Runner | Good for | Trade-off |
|---|---|---|
| Claude Code scheduled routine | familiar autonomous coding-agent demo | not everyone uses Claude Code |
| Hermes cron | native Hermes scheduling | Hermes-specific |
| local cron + Python/shell | simplest portable automation | less agent-native |
| GitHub Actions | cloud execution / shared repo demo | CI overhead |
| another agent framework | users who already have one | extra integration work |

## Recommended teaching stance

Say explicitly:

> "This repo gives you the modules and contracts. Use whatever runner you already like."

## Example thin-runner pseudocode

```text
fetch_preprints()
fetch_indexed_journals()
fetch_journal_rss()
merge_and_normalize()
dedupe_candidates()
prefilter_for_recall()
agent_triage_shortlist()
write_sink_outputs()
refresh_feedback_context_for_next_run()
```

## Example: Claude Code scheduled routine

Use when you want a concrete demo of an agent runner.

What it should represent in the workshop:
- one valid runner choice
- not a required dependency of the architecture
- not the only supported execution model

## Example: Hermes cron

Use when teaching the same workflow inside Hermes.

What it should represent in the workshop:
- another wrapper around the same modules
- useful for people already inside Hermes
- still not the architecture itself

## Example: local script runner

Use when you want the lowest-friction workshop fallback.

What it should represent in the workshop:
- easiest thing for participants to understand
- good for showing module boundaries before adding heavy orchestration

## Advice for the repo

The repo should keep runner-specific content in a clearly separate place such as:

- `examples/runners/`
- `docs/runner-examples.md`

That keeps the architecture docs clean and prevents the scheduler example from becoming the implicit product.
