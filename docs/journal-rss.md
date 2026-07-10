# Journal RSS Ingestion for Literature Radar

## Why add RSS?

Preprints and OpenAlex are good broad nets, but they can miss the **very first appearance** of high-value papers in flagship journals.
RSS gives the radar a direct line into major-journal tables of contents and online-now streams.

That matters because many journals expose at least:

- title
- article URL
- publication date
- DOI
- short description or abstract-like summary

Even when the full paper is not open access, the feed or article metadata is often enough to decide whether the paper deserves Stage 2 triage.

## What the starter script does

`scripts/fetch_journal_rss.py`:

- reads feed definitions from `templates/journal_feeds.json`
- fetches RSS/Atom entries from major journals
- extracts `title`, `abstract`, `url`, `doi`, `journal`, and `published`
- optionally enriches short feed blurbs by scraping article-page metadata (`citation_abstract`, `og:description`, etc.)
- dedupes by DOI first, then URL/title
- writes normalized JSON to `state/journal_rss_items.json`

## Recommended workflow placement

Use RSS as an **additional Stage-1 source**, not a replacement:

1. fetch preprints
2. fetch OpenAlex journal candidates
3. fetch journal RSS items
4. merge + dedupe
5. run the lexical prefilter for recall
6. send the shortlisted items into Stage 2 agent triage

## Default journals in the template

The default feed template includes a conservative biology/medicine set:

- Nature
- Science
- Cell
- Nature Biotechnology
- Nature Medicine
- Nature Immunology
- Nature Genetics
- Cancer Cell
- Immunity
- Cell Stem Cell
- Cell Metabolism
- NEJM

This is only a starter pack. For a real radar, edit the `journal_rss` list in `templates/journal_feeds.json` to fit the journals you care about (see `docs/data-sources.md`).

## Important caveats

- Some journals provide rich abstracts in RSS; others provide only short issue blurbs.
- Article-page enrichment is **best effort** and may fail on some domains due to bot protection.
- `current.rss` / current-issue feeds are useful, but if you want the earliest possible signal you may prefer each journal's `inpress`, `online now`, or `AOP` feed where available.
- RSS should improve recall and timeliness, but it will add more noise; keep the downstream prefilter strict enough.

## Example usage

```bash
cd /path/to/literature-radar-skills
python3 scripts/fetch_journal_rss.py --days 14 --limit-per-feed 10 --preview 8
```

The output file is ignored by git through `state/` in `.gitignore`.


