---
name: Internal Linker
description: >-
  Use when finding internal-link opportunities: orphan pages, pages with few
  inbound links, or queries in positions 8-20 that need link equity, and when
  proposing anchors and source paragraphs.
---
# Internal linker

Find places where a contextual link would help a useful page, and propose a precise insertion. Do not spray links. Site-specific rules (crawl method, off-limits templates, branch and QA process, anchor style) come from the Agent's memory and project notes. Read those first; they override this skill.

Related skills: `seo-content-refresh` (one change per page, change log, verdicts), `seo-article-writing`, `seo-site-audit`.

## Hard limits
- Propose links; don't ship them in the same pass unless the owner asked for the edit.
- Never change canonicals, noindex, robots.txt or redirects without the owner's explicit OK.
- Don't invent copy just to host a link. If the source page has no natural mention, drop that pairing.

This skill overlaps the "Internal links" move in `seo-content-refresh`. Use this one to build the opportunity list; use that one to pick a single change, ship it, and judge it.

## 1. Build the link graph
1. Collect indexable URLs from the sitemap(s). Fetch each page (or a crawl export if the site already has one) and extract in-body `<a href>` targets that stay on-host. Resolve redirects and normalise to the final URL.
2. Ignore or separately count sitewide chrome: header, footer, nav, language switcher, cookie banner, and "related posts" blocks that appear on every article. The equity that usually needs work is **contextual body links**.
3. For each URL record: inbound contextual links (count and source URLs), outbound contextual links, whether it appears in the sitemap, HTTP status, canonical, indexability.
4. Pull Search Console for the last 28 complete days (or 3 months on a small site): queries, pages, impressions, clicks, average position.

A compact extract of body links (adjust the main-content selector to the site's template):

```python
#!/usr/bin/env python3
import re, sys
from urllib.parse import urljoin, urlparse
import urllib.request

url = sys.argv[1]
host = urlparse(url).netloc
html = urllib.request.urlopen(
    urllib.request.Request(url, headers={"User-Agent": "InternalLinker/1.0"}),
    timeout=20,
).read().decode("utf-8", "ignore")
block = re.search(r"<(?:main|article)\b[^>]*>(.*)</(?:main|article)>", html, re.I | re.S)
body = block.group(1) if block else html
for href, text in re.findall(r"<a\b[^>]*href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>", body, re.I | re.S):
    target = urljoin(url, href.split("#")[0])
    if urlparse(target).netloc == host:
        anchor = re.sub(r"<[^>]+>", "", text).strip()
        print(f"{target} | {anchor}")
```

## 2. Pick targets
Rank pages that would benefit from a new inbound link:

- **Orphans**: in the sitemap or earning impressions, but zero contextual inlinks from other indexable pages. Nav-only pages can still be orphans for this purpose.
- **Thin inbound**: one or two contextual inlinks, especially important product, feature, or money pages.
- **Striking distance**: average position about 8 to 20 with real impressions, and a head query that matches the page's intent. These are the priority when the goal is rankings. (Positions 4 to 7 are already covered by the refresh loop; don't stack a link change on a pending title test.)
- Exclude: noindex, redirected, canonicalised-away, pending a verdict from a change in the last 21 days, or off-topic for the site's current focus.

Cap the working set to a short list (about 5 to 15 targets) so the proposals stay careful.

## 3. Match sources
For each target, find source pages that already talk about the same thing:

1. Shared queries in Search Console (the source ranks or earns impressions for the target's head terms, or close variants).
2. Overlap in title, H1 or H2 tokens, and obvious topical closeness (a guide that explains a task, linking to the tool that does it).
3. Prefer strong, indexable, already-visited pages: higher impressions, more existing inlinks, not a thin sibling that would cannibalise the target.
4. Never link a page to itself, to a 301, or to a competing URL that targets the same head query.

## 4. Propose the insertion
For every accepted pair, quote the exact source paragraph and suggest an anchor:

- Link only a rendered body paragraph. Never a heading, the first sentence of the intro, an FAQ question, a button, or a breadcrumb.
- Don't wrap an existing link or nest a link in a heading later in the same section.
- **Anchors**: descriptive and natural in the sentence. Prefer partial or branded phrases over exact-match repetition of the target's title. Across the site, vary the anchors that point at the same URL; a run of identical exact-match anchors is a miss.
- One new link to a given target per source page. Cap **3 to 5 new links per source page** in a cycle, and skip the source if it is already densely linked.
- If no unlinked natural mention exists, skip the pair. Do not add a clunky clause to force the link.

Output a table: target | why (orphan / thin inbound / position and query) | source URL | quoted paragraph | proposed anchor | notes (existing link to avoid, cap, QA).

## 5. Ship and judge
When the owner wants the links applied, follow `seo-content-refresh`: one change type per page per cycle where a verdict is needed, site branch and QA rules, live check that the new links render as `<a>` tags, change-log row, verdict at live + 21 days. A page can receive several inbound links in one cycle if they are the change being tested; don't also rewrite its title in the same window.
