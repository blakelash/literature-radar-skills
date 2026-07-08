# Journal RSS as a Stage-1 Source

Use this when you want Literature Radar to watch major journals directly rather than depending only on preprints or bibliographic APIs.

## Why it helps

Journal RSS feeds often expose enough metadata to make a triage decision even when the full text is paywalled:

- title
- article URL
- DOI
- publication date
- description / abstract / issue blurb

That is usually enough to decide whether an item deserves lexical prefiltering and Stage-2 scoring.

## Practical rule

Treat RSS as a **supplementary Stage-1 source**:

- preprints = breadth
- OpenAlex = broad indexed journals
- journal RSS = fast direct visibility into flagship venues

## Default fields to normalize

Each RSS item should be normalized into a radar-friendly shape such as:

- `title`
- `abstract`
- `url`
- `doi`
- `journal`
- `source`
- `source_type = journal_rss`
- `published`
- `feed_url`

## Caveats

- Some feeds include true abstracts; others only include a short issue blurb.
- Article-page metadata enrichment is best effort and may fail on bot-protected sites.
- Dedupe by DOI first, then URL/title, because the same paper may also appear through OpenAlex.
- Prefer online-now / in-press feeds where possible if you want the earliest signal.
