# Notion Feedback Query Pattern

Use this when calibrating Literature Radar from prior user feedback.

## Goal
Read rows where the user has already marked a verdict or written comments, then bias future triage accordingly.

## Fields of interest

- `Verdict` — expected values: `Yes`, `Maybe`, `No`
- `My Comments` — free-text user notes

## Query shape

Hit the Literature Radar **data source** endpoint, not a generic database shortcut.

Example JSON body:

```json
{
  "filter": {
    "or": [
      {
        "property": "Verdict",
        "select": {
          "is_not_empty": true
        }
      },
      {
        "property": "My Comments",
        "rich_text": {
          "is_not_empty": true
        }
      }
    ]
  },
  "sorts": [
    {
      "timestamp": "last_edited_time",
      "direction": "descending"
    }
  ]
}
```

## Interpretation rules

- `Yes` = lean toward similar profiles or target classes next time
- `No` = downweight similar profiles unless today's paper is much stronger
- `Maybe` = potentially interesting, but likely needs a cleaner therapeutic story
- comments override simple select labels when they are specific

## Important behavior

- zero matching rows is a valid outcome
- feedback-query failure should not abort the daily radar
- never overwrite user feedback fields during push
