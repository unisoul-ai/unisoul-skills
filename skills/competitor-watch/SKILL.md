---
name: Competitor Watch
description: >-
  Use when running a weekly diff of competitor pages (pricing, features, titles
  and metas, new sitemap URLs) and the SERPs for target keywords, or when
  reviewing what changed and what to do about it.
---
# Competitor watch

A weekly, disk-backed snapshot of named competitors and the SERPs for a stable keyword set, then a short diff with recommended actions. Site-specific rules (competitor list, keyword set, storage path, tools and credit caps, claims policy) come from the Agent's memory and project notes. Read those first; they override this skill.

Related skills: `seo-content-refresh` (what to change on the site), `seo-article-writing`, `ai-answer-visibility`, `backlink-gap`, `hreflang-checker`.

## Hard limits
- Respect each competitor's robots.txt, rate-limit requests (at least one second between fetches; more if their robots file asks), and cache responses. This is a monitoring crawl, not a full-site scrape.
- Store titles, metas, H1s, visible prices, feature-list text, status codes, and URL lists. Do not save or quote substantial body copy. Do not republish or imitate a competitor's wording.
- Never change the site's robots, canonicals, noindex or redirects without the owner's explicit OK.
- Stay inside any credit cap for paid SERP or crawl tools; log which sources you used.

## Files to keep (per site)
Keep dated snapshots under a single watch directory, for example:

```
seo-watch/
  competitors/<host>/YYYY-MM-DD/
    sitemap-urls.txt
    pages.jsonl          # one JSON object per watched URL
  serps/<keyword-slug>/YYYY-MM-DD.json
  reports/YYYY-MM-DD.md
```

Each `pages.jsonl` row: url, final_url, status, title, meta, h1, extracted price or plan names, a short feature-section hash, fetched_at. Each SERP file: date, keyword, engine, top 10 URLs, title of each result, SERP features (AI Overview, featured snippet, PAA, video, local pack).

## 1. Confirm the watch list
1. Load the agreed competitor hosts and the URLs that matter on each: homepage, pricing, main product or feature pages, and any blog index or changelog if the site cares about content velocity.
2. Load the agreed keyword set (the same queries week to week). Version the list when it changes so older diffs stay readable.
3. If the owner has not named competitors, stop and ask; do not invent a list.

## 2. Snapshot competitor pages
1. Fetch `robots.txt` and the sitemap (and sitemap index). Save the URL list.
2. Diff sitemap URLs against last week's file: added, removed, and redirected-away pages. New URLs are the main source for "they published something."
3. Fetch each watched URL with a polite User-Agent. Record status, final URL, title, meta description, H1, and visible pricing or plan labels. Hash the pricing block and the main feature list so a wording tweak is distinguishable from a real change.
4. If a pricing page is a JavaScript app and the HTML is empty, use a rendered snapshot (headless browser) for that URL only, and say so in the report. Don't assume the raw HTML is what users or Google see.

Example fetch:

```bash
curl -sL -A "CompetitorWatch/1.0" -o /tmp/page.html "https://www.example.com/pricing"
```

```python
#!/usr/bin/env python3
import re, sys, json, pathlib
html = pathlib.Path(sys.argv[1]).read_text("utf-8", "ignore")

def meta(name):
    for pat in (
        rf'(?:name|property)=["\']{re.escape(name)}["\'][^>]*content=["\']([^"\']*)["\']',
        rf'content=["\']([^"\']*)["\'][^>]*(?:name|property)=["\']{re.escape(name)}["\']',
    ):
        m = re.search(pat, html, re.I)
        if m:
            return m.group(1)
    return ""

title = re.search(r"<title[^>]*>(.*?)</title>", html, re.I | re.S)
h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.I | re.S)
print(json.dumps({
    "title": title.group(1).strip() if title else "",
    "meta": meta("description"),
    "h1": re.sub(r"<[^>]+>", "", h1.group(1)).strip() if h1 else "",
}, ensure_ascii=False))
# Usage: python extract_meta.py /tmp/page.html
```

## 3. Snapshot the SERPs
1. Prefer an available SEO data MCP or SERP API (DataForSEO-style, or equivalent) for the keyword set in the site's primary market. If no API is available, use Search Console for the site's own positions and say clearly that competitor ranks were not fetched.
2. Do not scrape a search engine results page in a way that breaks its terms. A manual spot-check of a few queries is fine if labelled as such.
3. Record the top 10, SERP features, and whether the site and each competitor appear. Compare to last week: new entrants, drop-outs, position swings of three or more, and feature changes (a new AI Overview is as important as a rank change).

## 4. Diff and decide
Compare this week's files to the previous dated folder. Report only real changes:

- **Pricing or packaging**: new plan, price change, removed tier, trial length. Check the site's own pricing page for stale comparisons or claims. Propose a copy update; don't invent prices you didn't see dated today.
- **Features or positioning**: new feature, renamed product, messaging shift in title or H1. Decide whether the site should answer that intent on an existing page (`seo-content-refresh`) or ignore it.
- **New or killed pages**: sitemap additions that target the site's keywords may need a refresh or a gap note. Removed pages can free a SERP slot.
- **Title and meta changes**: useful if the competitor starts leading with a query the site also targets.
- **SERP movement**: pages of the site that fell, competitors that jumped, new SERP features that steal clicks.

Skip noise: CSS/JS churn, cookie-banner text, weekly blog posts outside the watched topics, and one-position wobble.

## 5. Report
A short markdown report in `reports/YYYY-MM-DD.md`: what changed | evidence (URL, before vs after, date) | why it matters | recommended action | needs owner OK (yes/no). Actions are proposals (refresh a page, add a comparison section, re-check a claim). No site changes, outreach, or paid spend in the same pass unless the owner already asked.
