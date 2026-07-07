---
name: literature-radar-recovery
description: "Use when Literature Radar reruns, dedupe state, or same-day recovery work risk corrupting candidates.json or seen.json; recover safely with isolated state."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [research, recovery, state, debugging, reruns]
    related_skills: [literature-radar, literature-radar-triage]
---

# Literature Radar Recovery

## Overview

This skill is for the failure mode where the radar appears to "find nothing" because state mutation, not discovery failure, emptied the shortlist.

The classic case is a same-day rerun: `seen.json` has already consumed the DOIs, so rerunning Stage 1 against the same state overwrites `candidates.json` with zero candidates.

## When to Use

Use this skill when you need to:

- recover a same-day shortlist after an accidental rerun
- debug Stage 1 without mutating production state
- inspect whether `seen.json` caused the apparent failure
- rebuild `candidates.json` safely

Do **not** use this skill for:

- routine daily runs
- Notion sync issues
- paper scoring itself

## Recovery principle

**Never debug Stage 1 against the production state dir if you suspect rerun mutation.**

Instead, create an isolated temporary state and regenerate there first.

## Safe recovery workflow

1. Create a temporary state directory.
2. Seed it with an empty or isolated `seen.json`.
3. Run Stage 1 against the temporary state.
4. Inspect the regenerated `candidates.json` there.
5. Copy recovered files back only after verifying they are the intended replacements.

Minimal sketch:

```bash
export TMP_STATE=~/tmp/litradar-recovery
mkdir -p "$TMP_STATE"
printf '[]\n' > "$TMP_STATE/seen.json"
LITRADAR_STATE="$TMP_STATE" python3 run_radar.py 2 40
```

## What to inspect

After the rerun, compare:

- `raw_count`
- `window_days`
- `candidate_count`
- specific missing DOIs or titles you expected to survive

If the temporary rerun recovers candidates, the problem was state/dedupe, not source freshness.

## Copy-back discipline

Do not blindly copy every temp file back.

Usually the only safe outputs to promote are:

- recovered `candidates.json`
- final, intentionally written `scored.json`

Be careful with `seen.json`; it is easy to regress dedupe behavior if you replace it casually.

## Common Pitfalls

1. **Assuming zero candidates means zero papers.**
   It often means the rerun consumed the day twice.
2. **Debugging in place.**
   That can destroy the evidence you needed to inspect.
3. **Replacing `seen.json` casually.**
   This can create repeat surfacing or future confusion.
4. **Skipping before/after comparison.**
   If you do not compare counts and titles, you can copy back the wrong thing.

## Verification Checklist

- [ ] Recovery work used an isolated temp state dir
- [ ] Production `seen.json` was not mutated during debugging
- [ ] Recovered `candidates.json` was inspected before copy-back
- [ ] Only intended files were promoted back into production state
- [ ] The root cause was recorded as state/dedupe vs true source emptiness
