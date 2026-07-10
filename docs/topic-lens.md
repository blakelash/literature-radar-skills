# Topic Lens

The topic lens is the part of Literature Radar that should change the most over time.

It answers:

- what kinds of papers are we hoping to find?
- what counts as a strong fit?
- what patterns should be deprioritized or excluded?
- what journals, feeds, or source mixes deserve attention?
- what has recent human feedback taught us?

## Why write it down?

If your preferences live only in your head or in scattered Notion comments, the radar never really learns.
A simple editable file makes the lens:

- inspectable
- portable
- versionable
- easy to update after feedback

## Recommended workflow

1. Start with a simple seed lens in `templates/topic_lens.yaml`.
2. Run the radar and review results in Notion.
3. Read `Verdict`, `My Comments`, and `Follow-up` across recent rows.
4. Look for repeated themes, not one-off reactions.
5. Translate those themes into durable edits to the lens.

## Good things to encode in the lens

### Positive priorities
- disease areas you care about right now
- biology patterns you like
- modalities you find actionable
- source/journal preferences

### Negative priorities
- over-crowded targets or target classes
- evidence patterns you distrust
- paper types you do not want surfaced
- topics that are out of scope for the current phase

## Example comment -> lens update translations

| Repeated Notion feedback | Durable lens change |
|---|---|
| "too crowded" | add target/pathway class to `deprioritize.targets_or_patterns` |
| "interesting extracellular biology" | add extracellular/signaling motifs to `include.biology_patterns` |
| "no intervention handle" | strengthen required tractability language in `focus_statement` or `deprioritize.evidence_gaps` |
| "watch tissue repair more closely" | add tissue repair to `include.disease_areas` or `include.biology_patterns` |
| "good but mouse-only incremental" | add that pattern to `deprioritize.evidence_gaps` or `deprioritize.paper_types` |

## Update cadence

A good default is to update the topic lens:

- after a few days of comments
- after a clear shift in interests
- after repeatedly rejecting the same kind of paper
- before changing feed lists or prefilter rules

Do not overfit to one spicy comment. Promote only patterns that recur.

## Suggested file

Use `templates/topic_lens.yaml` as the canonical editable document.
You can copy it into your own working config location, but keep the structure simple enough that a human can edit it quickly.

