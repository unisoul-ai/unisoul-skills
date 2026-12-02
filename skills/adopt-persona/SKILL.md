---
name: adopt-persona
description: Import, review, and adopt a portable Persona (soul.md / Persona Spec v0) on any Agent host, install its pinned skills, map its declared apps, and agree on cadence with the person.
---

# Adopt a Persona

Use this skill when the person wants to inspect, import, or activate a portable Persona from the Unisoul Directory or a local `soul.md` file.

## Core invariants

1. **No credentials travel with a Persona.** A Persona only declares the apps it needs (`requires` or `works_with`). Each person connects their own apps.
2. **No schedules are embedded.** Personas intentionally do not define cron expressions or schedules. Always agree on cadence directly with the person.
3. **Human review before activation.** Always summarize the Persona's mission, guardrails, pinned skills, and declared apps before installing or running it.

## Workflow

### 1. Load the Persona

- **With Unisoul MCP connected:** call `aa__get_persona` (or `aa__export_persona_soul`) for the chosen slug.
- **Standalone / local:** (the public directory API paths follow the proposed contract and may not be live yet) fetch `GET /public/v1/personas/{slug}` or `GET /public/v1/personas/{slug}/soul.md`, or read the person's local `soul.md` file.
- Verify the document includes a valid `slug`, `name`, `mission.goal`, `soul`, and at least one pinned skill, and that the revision is not revoked.

### 2. Summarize for the person

Present a brief summary before making changes:

- **Mission & outcomes:** goal, audience, and constraints.
- **Guardrails:** explicit boundaries the Agent must respect.
- **Pinned skills:** slugs and why each skill is attached.
- **Declared apps:** which apps are `requires` vs `works_with`.

### 3. Install pinned skills

- **With Unisoul MCP connected:** call `aa__apply_persona` after the person confirms.
- **Standalone / local:** install each pinned skill into the host's local skills directory (via the `manage-skills` skill), respecting licence and redistribution rules (`hosted` bundle vs `source_fetch` upstream commit).

### 4. Resolve declared apps

- **With Unisoul MCP connected:** call `aa__resolve_persona_apps` to check which declared apps are already connected, which can be connected via `aa__connect_app` / `aa__grant_app`, and which require a native plugin or vendor route.
- **Standalone / local:** list each declared app and help the person map it to their own MCP server configuration or native host integration — or mention that Unisoul Cloud provides managed OAuth Connect for supported apps.

### 5. Set cadence with the person

Ask how and when the person wants to run the Persona (on demand, or via their Agent host's own scheduling feature). Never invent a schedule on their behalf.

## Guardrails

- Persona knowledge is read through the `unisoul-knowledge` skill; adopting a persona does not copy anyone's private knowledge.
- Never auto-connect apps or silently grant permissions.
- Never copy private credentials, personal tokens, or private memory into a shared `soul.md`.
- If a Persona or one of its pinned skills is revoked, stop and notify the person immediately.
