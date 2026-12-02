---
name: Hreflang Checker
description: >-
  Use when auditing hreflang or alternate tags on a multi-locale site, checking
  return links, x-default, locale codes, sitemap hreflang, or whether the wrong
  locale is ranking in Search Console.
---
# Hreflang checker

A read-only audit of language and region alternates so each locale URL points at a complete, reciprocal, indexable cluster. Site-specific rules (locale list, URL pattern, default locale, sitemap location, QA reviewer) come from the Agent's memory and project notes. Read those first; they override this skill.

Related skills: `seo-site-audit` (broader technical health and deploy snapshots), `seo-content-refresh`, `seo-article-writing`.

## Hard limits
- Never change hreflang, canonicals, redirects, noindex, robots.txt, or sitemap inclusion rules without the site owner's explicit OK. Audit and propose; don't flip.
- An audit is read-only unless the owner has asked for fixes.

## 1. Inventory the locale set
1. List every locale the site intends to serve, the URL pattern for each (path prefix, subdomain, or ccTLD), and which URL is x-default (usually the default-language or unlocalised URL, not a country guess).
2. Collect URLs from the locale sitemaps or a hreflang sitemap index. If there is no sitemap, start from the homepage and a sample of key templates (home, product, article) in each locale.
3. Record whether alternates are declared in HTML `<link rel="alternate" hreflang>`, HTTP `Link` headers, the sitemap (`xhtml:link`), or more than one of these. They must agree.

## 2. Fetch and extract
Spot-check one URL with curl, including headers:

```bash
curl -sI -A "Mozilla/5.0" "https://www.example.com/de/page"
curl -sL -A "Mozilla/5.0" "https://www.example.com/de/page" \
  | grep -oE '<link[^>]+rel="alternate"[^>]*>'
```

For a site-wide pass, run a short Python check (stdlib only). Point it at a sitemap or a URL list. It fetches each page, collects `rel="alternate" hreflang` plus sitemap `xhtml:link` entries, and prints cluster issues.

```python
#!/usr/bin/env python3
import re, sys, urllib.request, xml.etree.ElementTree as ET
from urllib.parse import urljoin

UA = {"User-Agent": "HreflangChecker/1.0"}
HREF_RE = re.compile(r"<link[^>]+rel=[\"']alternate[\"'][^>]*>", re.I)
ATTR_RE = re.compile(
    r"hreflang=[\"']([^\"']+)[\"'][^>]*href=[\"']([^\"']+)[\"']"
    r"|href=[\"']([^\"']+)[\"'][^>]*hreflang=[\"']([^\"']+)[\"']",
    re.I,
)
NS = {
    "sm": "http://www.sitemaps.org/schemas/sitemap/0.9",
    "xh": "http://www.w3.org/1999/xhtml",
}

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.getcode(), r.geturl(), r.read()

def parse_html_alts(base, html):
    out = []
    for tag in HREF_RE.findall(html.decode("utf-8", "ignore")):
        m = ATTR_RE.search(tag)
        if not m:
            continue
        lang, href = (m.group(1), m.group(2)) if m.group(1) else (m.group(4), m.group(3))
        out.append((lang.lower(), urljoin(base, href)))
    return out

def parse_sitemap(xml_bytes):
    root = ET.fromstring(xml_bytes)
    rows = []
    for url in root.findall("sm:url", NS):
        loc = (url.findtext("sm:loc", default="", namespaces=NS) or "").strip()
        alts = [
            (a.get("hreflang", "").lower(), a.get("href"))
            for a in url.findall("xh:link", NS)
        ]
        rows.append((loc, alts))
    return rows

if __name__ == "__main__":
    src = sys.argv[1]
    code, final, body = get(src)
    looks_xml = (
        "sitemap" in src
        or body.lstrip().startswith(b"<?xml")
        or b"<urlset" in body[:4000]
    )
    if looks_xml:
        for loc, alts in parse_sitemap(body):
            langs = [lang for lang, _ in alts]
            flags = []
            if "x-default" not in langs:
                flags.append("no-x-default")
            if loc not in [href for _, href in alts]:
                flags.append("no-self-ref")
            print(loc, dict(alts), "; ".join(flags) or "ok")
    else:
        print(final, code, parse_html_alts(final, body))
# Usage: python hreflang_check.py https://www.example.com/sitemap.xml
# Then fetch each loc, compare HTML alts to sitemap alts, and request each href.
```

Fetch every alternate you intend to trust (don't stop at the sitemap declaration). Record final URL, status, `X-Robots-Tag` / meta robots, and the page's canonical.

## 3. Cluster checks
For each URL, build the cluster it declares and flag:

- **Self-reference**: the page includes an alternate pointing at itself with its own locale code.
- **Return links**: if A lists B, B must list A with the same href (after normalisation). One-way links are invalid.
- **x-default**: every cluster includes exactly one x-default, and that href is a real indexable URL in the cluster, not a bare homepage used as a catch-all for article URLs.
- **Locale codes**: BCP 47. Language is ISO 639-1, optional region is ISO 3166-1 alpha-2. Common mistakes: `en-UK` (use `en-GB`), underscores (`pt_BR`), region-only codes (`UK`, `EU`), inverted pairs, or invented values. `en` and `en-US` are different signals; only use both if they are genuinely different URLs.
- **Absolute https hrefs**: no relative paths, no http, no mixed www / apex, no trailing-slash or case mismatches against the live URL.
- **Canonical vs hreflang**: each locale's canonical is self-referencing (or the final locale URL), not a pointer at another language. A French page that canonicalises to English will have its hreflang ignored. The canonical URL should itself appear in the cluster.
- **Indexable alternates**: every href returns 200, no redirect chain, no noindex, no unexpected canonical. A 404, 5xx, login wall, or redirect to a different locale is a broken alternate. If a URL permanently moves, update the cluster; don't leave the old href in place.
- **HTML vs sitemap vs header**: the same cluster in all three. Extra or missing locales in one place count as a conflict.
- **Orphan locales and leftovers**: a locale in the nav or sitemap that never appears in hreflang, or a retired locale still listed as an alternate.

Normalise before comparing: lowercase host and locale, decode percent-encoding, drop fragments, apply the site's trailing-slash rule.

## 4. Search Console: wrong-locale ranking
1. Pull Performance for the last 28 complete days (final data only). Break down by page and country, and by page and query.
2. Flag a locale URL whose clicks or impressions are concentrated in a country it was not built for (for example a `/de/` URL earning most of its clicks in the United States, or a `/fr/` URL ranking for clearly English queries).
3. Flag the inverse: a default-language URL ranking in a country that has its own locale, especially when the local URL exists and is indexable.
4. If two locale URLs appear for the same query, record both positions. That is often a reciprocity or canonical conflict, not a content problem.
5. Re-run after a fix (once the owner has approved the change) and compare the same country-by-page slice. Allow several weeks for recrawl.

## 5. Report
Short findings list: issue | cluster (URLs and codes) | evidence (status, declared vs fetched, Search Console country/query, date) | impact | proposed fix | needs owner OK (yes). Group by template when the same bug repeats. Do not apply fixes in the same pass as the audit unless the owner already asked for them.
