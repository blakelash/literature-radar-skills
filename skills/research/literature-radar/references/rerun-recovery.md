# Rerun Recovery

## Problem
A same-day rerun of Stage 1 can yield `candidate_count: 0` because `seen.json` already marked the day's DOIs as consumed.

## Safe recovery workflow

1. Create a temporary state dir.
2. Seed it with an empty `seen.json`.
3. Rerun Stage 1 against that temp state.
4. Inspect the regenerated `candidates.json` there.
5. Only after verification, copy the recovered shortlist back into the main state dir.
6. Write the final `scored.json` deliberately; do not blindly overwrite production files during debugging.

## Example sketch

```bash
export TMP_STATE=~/tmp/litradar-recovery
mkdir -p "$TMP_STATE"
printf '[]\n' > "$TMP_STATE/seen.json"
LITRADAR_STATE="$TMP_STATE" python3 run_radar.py 2 40
```

## Why this matters
The state mutation is not a paper-discovery failure; it is a dedupe artifact. Treat it as a recovery problem, not a signal that there were no papers.
