---
name: Backlink Gap
description: >-
  Use when finding domains that link to competitors but not to the site, scoring
  outreach prospects, spotting unlinked brand mentions, or listing linkable-asset
  ideas. Draft pitches only; never send outreach without the owner's explicit OK.
---
# Backlink gap

Find realistic link prospects from a competitor gap, unlinked mentions, and assets worth linking to. Stop at a shortlist and drafted pitches. Site-specific rules (competitor list, brand-name variants, tools and credit caps, outreach permissions, claims policy) come from the Agent's memory and project notes. Read those first; they override this skill.

Related skills: `competitor-watch`, `ai-answer-visibility` (citation / listicle shortlists), `seo-article-writing`, `seo-content-refresh`.

## Hard limits
- **Never send outreach.** Do not email, submit a form, post, comment, DM, or pitch anyone, and do not use a sequencer or MCP to send. Draft only, then hand the shortlist to the owner. An Agent's approval is not the owner's approval.
- Never change robots, canonicals, noindex or redirects without the owner's explicit OK.
- Stay inside any credit cap for paid SEO data tools; log what you could and could not pull.
- Don't scrape or store a prospect's full article text. Keep URL, title, snippet, and why it matters.

## 1. Collect link data
1. Confirm the competitor hosts the owner wants compared. If none are named, stop and ask.
2. Pull referring domains for the site and for each competitor from an available SEO data MCP (openseo, a DataForSEO-style API, or equivalent). Export: source domain, source URL, target URL, anchor, dofollow/nofollow, first-seen if the tool provides it.
3. If no paid or MCP source is available, say so and fall back to lighter signals: the competitor's public "as featured in" or press pages, Search Console's external-link report for the site itself, and web search for the brand name in quotes. These will miss most of the gap; label the shortlist as incomplete.
4. Normalise domains (strip `www`, lowercase) and drop the site's own hosts, the competitors' own hosts, and obvious link networks if the tool flags them.

## 2. Build the gap
A **gap prospect** is a domain that links to one or more competitors and does not link to the site.

Score each prospect (simple 1 to 5, plus a note):

- **Relevance**: same industry, adjacent how-to or comparison topics, or a real editorial page. Directories, coupon farms, and affiliate-spam lists score low or get dropped.
- **Overlap**: links to two or more competitors is a stronger tell than a single mention.
- **Link quality**: dofollow editorial in a body paragraph beats a nofollow footer, a profile, or a roundup of 80 tools with no commentary.
- **Authority / traffic** if the tool provides a domain-rank or similar. Treat third-party scores as a tie-break, not a target.
- **Fit to an asset**: whether the site already has a page, free tool, or data post the prospect could fairly cite.

Drop: adult or clearly toxic domains, paid-link marketplaces, and anything the owner has already ruled out. A toxic-looking domain that already links to the site is a note for a later review, not an outreach target.

## 3. Unlinked brand mentions
1. Search the web for the site's brand name, product names, and common misspellings, plus phrases such as "alternative to <brand>".
2. Keep pages that name the site (or product) and do not already link to it: listicles, reviews, forums, docs, news. Skip the site's own properties and unofficial mirrors.
3. Record URL, quoted mention, date seen, and a one-line reason it would be fair to ask for a link (or a correction, if the mention is wrong).
4. These often convert better than cold gap domains because the author already knows the product. They still need the owner's OK before anyone is contacted.

## 4. Linkable-asset ideas
If the gap shows a pattern (people cite a competitor's free tool, calculator, original dataset, or comparison), list assets the site could publish or already has:

- Free tools or utilities that already exist on the site and should be cited more clearly (indexable, with a plain-language description and a stable URL).
- Original, aggregated data the site can publish as percentages or rounded totals, never exact internal counts or internal system names.
- A genuinely useful guide or comparison that would deserve a citation, written to `seo-article-writing`.

This is a backlog for the owner, not a promise to build. No purchases or paid placements.

## 5. Draft pitches, don't send
For the top prospects (a short list, usually 10 to 20):

- Page URL, contact guess only if it is already public (an author byline or a documented press address). Don't harvest or scrape personal inboxes.
- Why this page, why this asset, and a draft of a short, specific email or comment. One ask, no attachments, no exaggerated claims, no "we'd love to guest post" filler.
- If the mention is factually wrong, the draft should lead with the correction and a live URL, not a link request.

Hand the table and drafts to the owner. Stop. Outreach, digital PR, and "can you update this link" requests stay on hold until the owner approves a specific recipient and a specific message.

## 6. Report
Gap size (domains linking to competitors but not to the site) | top scored prospects | unlinked mentions | asset ideas | drafts attached | data source and its limits | confirmation that nothing was sent.
