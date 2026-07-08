# Example Runner: Claude Code Scheduled Routine

This is an **example execution wrapper**, not a core dependency of the repo.

## Why include it?

Because it is helpful to show one concrete autonomous-agent runner.
But workshop participants should understand that the architecture does **not** depend on Claude Code specifically.

## What this example is supposed to teach

- how a runner can call the literature-radar modules on a cadence
- how the runner stays thin
- how module boundaries remain the same even if the runner changes

## What it should not imply

- that Claude Code is required
- that the repo is "for Claude Code"
- that scheduling logic belongs inside the source/triage/sink modules

## Thin-runner rule

A Claude Code routine should mainly orchestrate:

1. source fetch
2. normalize + dedupe
3. prefilter
4. triage
5. sink outputs
6. later feedback refresh

If the runner starts absorbing workflow logic, the design is becoming less modular.
