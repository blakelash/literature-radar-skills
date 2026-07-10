#!/usr/bin/env python3
"""Fetch recent papers from major-journal RSS feeds for Literature Radar.

Stdlib-only so workshop users can run it anywhere Hermes can run Python.
"""
from __future__ import annotations

import argparse
import datetime as dt
import email.utils
import html
import json
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)
META_PATTERNS = [
    r'<meta[^>]+name=["\']citation_abstract["\'][^>]+content=["\']([^"\']+)',
    r'<meta[^>]+name=["\']dc.Description["\'][^>]+content=["\']([^"\']+)',
    r'<meta[^>]+property=["\']og:description["\'][^>]+content=["\']([^"\']+)',
    r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']+)',
]
DOI_RE = re.compile(r'10\.\d{4,9}/[-._;()/:A-Z0-9]+', re.I)


def fetch_text(url: str, timeout: int = 30) -> str:
    req = urllib.request.Request(
        url,
        headers={
            'User-Agent': USER_AGENT,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read()
        charset = resp.headers.get_content_charset() or 'utf-8'
    return raw.decode(charset, 'ignore')


def local(tag: str) -> str:
    return tag.rsplit('}', 1)[-1]


def clean_text(text: str) -> str:
    if not text:
        return ''
    text = re.sub(r'<br\s*/?>', '\n', text, flags=re.I)
    text = re.sub(r'</p\s*>', '\n', text, flags=re.I)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = html.unescape(text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def parse_date(text: str | None) -> str | None:
    if not text:
        return None
    text = text.strip()
    if not text:
        return None
    try:
        d = email.utils.parsedate_to_datetime(text)
        if d.tzinfo is None:
            d = d.replace(tzinfo=dt.timezone.utc)
        return d.astimezone(dt.timezone.utc).isoformat()
    except Exception:
        pass
    try:
        fixed = text.replace('Z', '+00:00')
        d = dt.datetime.fromisoformat(fixed)
        if d.tzinfo is None:
            d = d.replace(tzinfo=dt.timezone.utc)
        return d.astimezone(dt.timezone.utc).isoformat()
    except Exception:
        return None


def extract_link(item: ET.Element) -> str:
    for child in item:
        if local(child.tag) != 'link':
            continue
        href = (child.attrib.get('href') or '').strip()
        if href:
            return href
        txt = (child.text or '').strip()
        if txt:
            return txt
    return ''


def extract_texts(item: ET.Element) -> dict[str, str]:
    out: dict[str, str] = {}
    for child in item:
        key = local(child.tag)
        txt = (child.text or '').strip()
        if txt and key not in out:
            out[key] = txt
    return out


def extract_doi(fields: dict[str, str], link: str) -> str:
    candidates = [
        fields.get('doi', ''),
        fields.get('identifier', ''),
        fields.get('dc_identifier', ''),
        link,
    ]
    for c in candidates:
        m = DOI_RE.search(c or '')
        if m:
            return m.group(0)
    return ''


def canonicalize_url(url: str) -> str:
    if not url:
        return url
    parsed = urllib.parse.urlsplit(url)
    query = '' if any(k in parsed.query for k in ('rss=', 'af=')) else parsed.query
    return urllib.parse.urlunsplit((parsed.scheme, parsed.netloc, parsed.path, query, ''))


def extract_meta_abstract(url: str) -> str:
    if not url:
        return ''
    try:
        text = fetch_text(url, timeout=25)
    except Exception:
        return ''
    for pat in META_PATTERNS:
        m = re.search(pat, text, re.I)
        if m:
            return clean_text(m.group(1))
    return ''


def should_keep(item: dict, cutoff: dt.datetime | None) -> bool:
    if cutoff is None:
        return True
    published = item.get('published')
    if not published:
        return True
    try:
        ts = dt.datetime.fromisoformat(published.replace('Z', '+00:00'))
    except Exception:
        return True
    if ts.tzinfo is None:
        ts = ts.replace(tzinfo=dt.timezone.utc)
    return ts >= cutoff


def parse_feed(feed_name: str, feed_url: str, limit: int, enrich: bool) -> list[dict]:
    xml_text = fetch_text(feed_url)
    root = ET.fromstring(xml_text)
    nodes = root.findall('.//{*}item') or root.findall('.//{*}entry')
    items: list[dict] = []
    for node in nodes[:limit]:
        fields = extract_texts(node)
        title = clean_text(fields.get('title', ''))
        link = canonicalize_url(extract_link(node))
        summary = clean_text(fields.get('description') or fields.get('summary') or fields.get('encoded') or '')
        doi = extract_doi(fields, link)
        published = parse_date(
            fields.get('pubDate')
            or fields.get('publicationDate')
            or fields.get('updated')
            or fields.get('date')
            or fields.get('issued')
        )
        abstract = summary
        if enrich and (len(abstract) < 140):
            enriched = extract_meta_abstract(link)
            if len(enriched) > len(abstract):
                abstract = enriched
        items.append({
            'title': title,
            'abstract': abstract,
            'url': link,
            'doi': doi,
            'journal': feed_name,
            'source': feed_name,
            'source_type': 'journal_rss',
            'published': published,
            'feed_url': feed_url,
        })
    return items


def load_feeds(path: Path) -> list[dict]:
    data = json.loads(path.read_text())
    if isinstance(data, dict):
        feeds = data.get('journal_rss') or data.get('feeds') or []
    else:
        feeds = data
    assert isinstance(feeds, list), 'feeds config must be a list or {"journal_rss": [...]}'
    return feeds


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--feeds', default='assets/journal_feeds.json', help='feed config JSON path (relative to the skill dir)')
    ap.add_argument('--output', default='state/journal_rss_items.json', help='output JSON path')
    ap.add_argument('--days', type=int, default=14, help='keep items published within this many days when dates exist')
    ap.add_argument('--limit-per-feed', type=int, default=25, help='max entries to parse per feed')
    ap.add_argument('--preview', type=int, default=10, help='print this many items to stdout')
    ap.add_argument('--no-enrich', action='store_true', help='skip article-page metadata enrichment')
    args = ap.parse_args()

    feeds_path = Path(args.feeds)
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=args.days) if args.days else None

    feed_defs = load_feeds(feeds_path)
    all_items: list[dict] = []
    errors: list[dict] = []
    for feed in feed_defs:
        name = feed['name']
        url = feed['url']
        try:
            all_items.extend(parse_feed(name, url, args.limit_per_feed, enrich=not args.no_enrich))
        except Exception as e:
            errors.append({'name': name, 'url': url, 'error': f'{type(e).__name__}: {e}'})

    deduped: list[dict] = []
    seen: set[str] = set()
    for item in all_items:
        key = (item.get('doi') or item.get('url') or item.get('title') or '').lower()
        if not key or key in seen:
            continue
        seen.add(key)
        if should_keep(item, cutoff):
            deduped.append(item)

    deduped.sort(key=lambda x: x.get('published') or '', reverse=True)
    payload = {
        'generated_at': dt.datetime.now(dt.timezone.utc).isoformat(),
        'feed_count': len(feed_defs),
        'raw_count': len(all_items),
        'item_count': len(deduped),
        'days': args.days,
        'errors': errors,
        'items': deduped,
    }
    out_path.write_text(json.dumps(payload, indent=2))

    print(f"Wrote {len(deduped)} items from {len(feed_defs)} feeds to {out_path}")
    if errors:
        print(f"Encountered {len(errors)} feed errors", file=sys.stderr)
        for err in errors[:5]:
            print(f"  - {err['name']}: {err['error']}", file=sys.stderr)
    for item in deduped[: args.preview]:
        abstract = item.get('abstract', '')
        if len(abstract) > 140:
            abstract = abstract[:137] + '...'
        print(f"- [{item.get('journal')}] {item.get('title')}\n  {item.get('published') or 'unknown'}\n  {abstract}\n  {item.get('url')}\n")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())


