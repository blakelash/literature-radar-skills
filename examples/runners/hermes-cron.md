# Example Runner: Hermes Cron

This is an **example execution wrapper**, not a mandatory deployment target.

## Why include it?

It shows how the same literature-radar modules can run natively inside Hermes.

## What this example is supposed to teach

- the runner can change without changing the source/triage/sink contracts
- scheduling is orthogonal to the radar architecture
- Hermes users can adopt the repo without forcing that choice on everyone else

## Thin-runner rule

A Hermes cron job should mostly just trigger the pipeline and deliver outputs.
It should not become the place where the scientific logic lives.
