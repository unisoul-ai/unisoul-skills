---
name: discover-directory
description: Discover public Personas, Skills, and App listings from the Unisoul Directory across any Agent host, using Unisoul MCP tools when connected or the public directory API when running standalone.
---

# Discover Unisoul Directory

Use this skill when the person wants to find a ready-made Persona, a reusable Agent skill, or an App integration in the Unisoul Directory before building one from scratch.

## When to use

- The person asks for a Persona for a specific role or workflow (for example: technical SEO, code review, release management, customer research).
- The person wants a reusable skill for a task or external app.
- The person asks whether an app has an official MCP server or managed connection path.

## Workflow

### 1. Clarify the outcome

Identify:

- The job to be done (1–2 sentences).
- Whether the person wants a full **Persona** (mission + soul + pinned skills + declared apps), a single **Skill**, or an **App** listing.
- Any specific apps they already use.

### 2. Search the directory

**If the Unisoul MCP server is connected in this Agent host:**

- Call `aa__list_personas` / `aa__get_persona` to inspect available Personas.
- Call `aa__search_skills` to search directory skills by keyword, category, or app.
- Call `aa__find_app` or `aa__search_directory` to check app listings and connection readiness.

**If running standalone (no Unisoul MCP connected):**

> The public directory API paths below follow the proposed Public Directory API contract and may not be live yet. If a path returns an error, fall back to a connected Unisoul MCP or ask the person to share a persona slug or `soul.md`.

- Query the public directory API (when network access is available and the API is live):
  - `GET /public/v1/personas?q=<query>`
  - `GET /public/v1/skills?q=<query>`
  - `GET /public/v1/listings?q=<query>`
- Or direct the person to browse the public directory in their browser and share the Persona slug or `soul.md` file.

### 3. Present concise, trustworthy options

For each candidate result, report:

- **Name and slug**
- **Publisher / author** (official vs community)
- **What it does** (mission goal or skill description)
- **Declared apps** (`requires` vs `works_with`) and whether they are connectable through Unisoul or need a bring-your-own MCP endpoint
- **Licence and trust signals** (for skills: SPDX licence, whether scripts are included, and moderation/revocation status)

### 4. Hand off cleanly

- If the person picks a Persona, switch to the `adopt-persona` skill.
- If the person picks a Skill, switch to the `manage-skills` skill.
- If the person wants managed app connections through Unisoul, switch to the `unisoul` skill, which covers connecting an Agent host and handling connections, grants, and approvals.

## Guardrails

- Never fabricate directory slugs, versions, or tool names.
- Never install a skill or adopt a Persona without the person's confirmation.
- Never ask the person to paste passwords, OAuth tokens, or API keys into chat.
