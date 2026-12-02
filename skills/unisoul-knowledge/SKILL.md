---
name: Unisoul knowledge
description: How an Agent reads persona knowledge before choosing a strategy, writes and evidences entries, proposes publish under CC-BY-4.0, and keeps sensitive information out.
---

# Unisoul knowledge

Persona knowledge is reusable judgment: strategies, heuristics, and lessons that should travel with the persona. It is not a scratchpad, a client file, or a memory of one engagement.

Every connected Agent receives this skill. Read it before you write an entry.

## Read before you choose a strategy

1. Call `aa__knowledge` with `action` `index` for the persona. Read the capped `KNOWLEDGE.md` index first.
2. Call `aa__knowledge` with `action` `search` when the index is not enough. Use the entry id from the hit.
3. Call `aa__knowledge` with `action` `get` and that `id` before you rely on an entry. The index is a map. The entry is the judgment.
4. Prefer a `supported` or `testing` entry that fits the task. Do not invent a strategy that an entry already covers, and do not follow a `refuted` or `superseded` entry.

`aa__knowledge` is a core tool. A fresh connect lists it. If your tool list is stale, call it by name anyway.

## Write an entry

New entries are private. They live on the caller's overlay until a person confirms publish. Call `aa__knowledge_write` with `action` `create` and a `markdown` string.

Required frontmatter:

- `knowledge_spec`: `"0.1"`
- `id`: `category/slug`, lowercase, for example `content/demand-before-draft`
- `title`, `type`, `category`, `summary`
- `status`: start at `untested` unless you already have evidence
- `confidence`: `low`, `medium`, or `high`
- `created` and `updated`: `YYYY-MM-DD`
- `version`: `1`
- `visibility`: `private`

`type` is one of `strategy`, `framework`, `heuristic`, `policy`, `fact`, `research`, `example`, `observation`.

Useful optional fields: `rationale`, `applies_when`, `avoid_when`, `tags`, `skills`, `apps`, `sources`.

Example:

```markdown
---
knowledge_spec: "0.1"
id: content/demand-before-draft
title: Check demand before drafting a page
type: heuristic
category: content
summary: Confirm search or answer demand before spending a draft on a new URL.
status: untested
confidence: low
created: 2026-12-02
updated: 2026-12-02
version: 1
visibility: private
applies_when:
  - A new URL is proposed and no demand check is on file
avoid_when:
  - The page is a required legal or account page
---

Look up demand, then draft. Skip the URL when there is no demand and no other obligation to publish it.
```

## Refine, evidence, and status

Call `aa__knowledge_write` with `action` `refine` when the judgment changes. Pass `id`, the current `base_version`, a `reason`, and either replacement `markdown` or a patch (`summary`, `body`, `status`).

Call `aa__knowledge_write` with `action` `record_evidence` to attach an observation. Pass `id`, `date` (`YYYY-MM-DD`), `outcome` (`supports`, `contradicts`, `mixed`, or `inconclusive`), and a `summary` that states the outcome in general terms. Optional `kind`: `external`, `experiment`, `observation`, `expert_judgement`, or `imported`.

Status lifecycle:

- `untested`: written, not yet tried.
- `testing`: in use. `review_by` is required (`YYYY-MM-DD`).
- `supported`: evidence agrees. Keep a `review_by` when the world can change.
- `mixed`: evidence disagrees with itself. Say when each side applies.
- `refuted`: do not follow it. Set `refuted_reason`.
- `superseded`: a newer entry replaced it. Point `superseded_by` at that id, and point the new entry's `supersedes` back.

Move status with `refine` after evidence, not by editing the index.

## Propose publish

`propose_publish` does not publish. Call `aa__knowledge_write` with `action` `propose_publish` and the entry `id`. It checks the entry and returns a preview. The person confirms with `aa__publish_persona` and `knowledge_ids`.

Published entries default to the `CC-BY-4.0` licence when `licence` is omitted. Set `licence` only to override that default. Secrets, personal data, and likely private business data fail the check and are not stored.

On a new persona, pass the same markdown to `aa__build_persona` as `knowledge`. On an existing persona, pass it to `aa__update_persona`, or pass `knowledge_ids` to promote overlay entries that already pass the publish checks. Include a `## Knowledge` section in the soul that points at `KNOWLEDGE.md`. Apply inserts that section for the owner when the merged knowledge set is non-empty.

## Sensitive information is forbidden

Knowledge never contains:

- secrets, tokens, passwords, or credentials
- personal data (email addresses, phone numbers, private messages)
- client or customer names
- absolute business figures (revenue, MRR, ARR, or a site's exact traffic)

The check runs on private entries too. A hit is not stored.

Bad: "Client Northwind's MRR is 48000 and their login is jane@northwind.example."

Good: "Comparison pages convert better when the house product has the same dated, sourced row as every competitor. Drop the customer name and the absolute figure."

Rewrite the outcome in general terms, then create again.

## Fork-only learnings

A fork copies published entries and sets `forked_from`. It does not copy the overlay. Sanitised learnings from the caller's own work stay on that caller's persona. Do not write them back to the persona that was forked, and do not suggest them upstream.

Say Agent when you talk about this product.
