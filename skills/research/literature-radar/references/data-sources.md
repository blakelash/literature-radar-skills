# Data Sources

Concrete references for where Literature Radar gets candidate papers. All sources normalize into the same candidate contract (`assets/candidate-schema.json`) before ranking.

There are three source families. Use them together for coverage; dedupe by DOI first, then canonical URL, then title.

---

## 1. Journal RSS feeds (flagship venues)

RSS gives the earliest, cheapest signal from top journals. Even when the full paper is paywalled, feeds usually expose **title, article URL, DOI, publication date, and an abstract-like summary** — enough to rank.

The starter feed list lives in `assets/journal_feeds.json` under `journal_rss`. Current defaults:

| Journal | Feed URL |
|---|---|
| Nature | `http://feeds.nature.com/nature/rss/current` |
| Nature Biotechnology | `http://feeds.nature.com/nbt/rss/current` |
| Nature Medicine | `http://feeds.nature.com/nm/rss/current` |
| Nature Immunology | `http://feeds.nature.com/ni/rss/current` |
| Nature Genetics | `http://feeds.nature.com/ng/rss/current` |
| Nature Cell Biology | `http://feeds.nature.com/ncb/rss/current` |
| Nature Chemical Biology | `http://feeds.nature.com/nchembio/rss/current` |
| Nature Communications | `http://feeds.nature.com/ncomms/rss/current` |
| Science | `https://www.science.org/action/showFeed?type=etoc&feed=rss&jc=science` |
| Science Translational Medicine | `https://www.science.org/action/showFeed?type=etoc&feed=rss&jc=stm` |
| Cell | `https://www.cell.com/cell/current.rss` |
| Cancer Cell | `https://www.cell.com/cancer-cell/current.rss` |
| Immunity | `https://www.cell.com/immunity/current.rss` |
| Cell Stem Cell | `https://www.cell.com/cell-stem-cell/current.rss` |
| Cell Metabolism | `https://www.cell.com/cell-metabolism/current.rss` |
| NEJM | `https://www.nejm.org/action/showFeed?type=etoc&feed=rss&jc=nejm` |

**Finding more feeds:**
- **Nature** family: `http://feeds.nature.com/<journal-code>/rss/current` (e.g. `nrd` = Nature Reviews Drug Discovery). Journal codes are on each journal's homepage.
- **Cell Press** family: `https://www.cell.com/<journal-slug>/current.rss` (also `/inpress.rss` for online-ahead-of-print on many titles).
- **Science / AAAS**: `https://www.science.org/action/showFeed?type=etoc&feed=rss&jc=<code>` (e.g. `sciadv`, `sciimmunol`, `scisignal`).
- Most publishers expose an RSS icon on the journal's TOC page — copy that URL into `journal_rss`.

**Fetcher:** `scripts/fetch_journal_rss.py` reads `journal_rss`, pulls entries, extracts the candidate fields, optionally enriches short blurbs from article-page metadata, dedupes, and writes normalized JSON. Prefer `inpress` / online-now feeds when you want the earliest signal.

---

## 2. Preprint servers (breadth, earliest)

Preprints are the broadest net and often the first appearance of new biology.

Config lives under `preprint_api` in `assets/journal_feeds.json`.

- **bioRxiv details API:** `https://api.biorxiv.org/details/biorxiv/{start_date}/{end_date}/{cursor}`
- **medRxiv details API:** `https://api.biorxiv.org/details/medrxiv/{start_date}/{end_date}/{cursor}`

Rules that matter:
- Dates are `YYYY-MM-DD`; the API is **date-range browse only — there is no keyword search**, so filter client-side.
- Keep windows **≤ 3 days** per pull.
- Keep only `version == "1"` to surface genuinely new papers and skip revisions.
- No API key required.

---

## 3. Indexed API (published journals at scale)

For broad coverage of *published* journal articles beyond the flagship RSS list.

Config lives under `indexed_api`.

- **OpenAlex works:** `https://api.openalex.org/works`
- Example: filter by journal source id + date —
  `https://api.openalex.org/works?filter=from_publication_date:2026-01-01,primary_location.source.id:SOURCE_ID&per-page=100`

Rules that matter:
- Filter by `primary_location.source.id` (the journal) + `from_publication_date`.
- Abstracts come back as an **inverted index** — reconstruct them into plain text before ranking.
- Add a `mailto=you@example.com` param to use the polite pool (faster, more reliable). No API key required.
- **Source label = the journal name**, not the literal string "OpenAlex".

---

## Normalization

Whatever the source, each item becomes one candidate:

```json
{
  "title": "...",
  "abstract": "...",
  "url": "https://...",
  "doi": "10.1038/...",
  "journal": "Nature Biotechnology",
  "source": "Nature Biotechnology",
  "source_type": "journal_rss | biorxiv | medrxiv | openalex",
  "published": "2026-01-15T00:00:00Z"
}
```

See `assets/candidate-schema.json` for the full contract, then hand the deduped candidate list to the ranking step (`../literature-radar-triage/references/ranking-rubric.md`).

