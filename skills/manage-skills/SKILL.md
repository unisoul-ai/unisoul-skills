---
name: manage-skills
description: Search, inspect, import, save, and update reusable Agent skills across any host while checking licences, provenance, security scan status, and version pins.
---

# Manage Agent Skills

Use this skill when the person wants to inspect, install, create, update, or remove reusable Agent skills (`SKILL.md` bundles) locally or via the Unisoul Directory.

## Workflow

### 1. Inspect before installing

Before installing any skill from the directory or a GitHub URL, check and report:

- **Slug, name, and revision**
- **Publisher & provenance** (official vs community, upstream repository and commit SHA when applicable)
- **Licence & distribution:**
  - `hosted`: redistributable open-source licence; whole version bundle can be downloaded directly.
  - `source_fetch`: metadata indexed in the directory; fetch bytes directly from the publisher's pinned commit.
  - `link_only`: restricted licence; do not redistribute or mirror — link the person to the upstream source.
- **Security & scripts:** note whether the bundle contains executable scripts (`contains_scripts`) or any scan flags, and verify the version is not revoked.

### 2. Install or update a skill

- **With Unisoul MCP connected:**
  - Search with `aa__search_skills` or inspect with `aa__get_skill` / `aa__get_skill_files`.
  - Install with `aa__install_skill`, save a private skill with `aa__save_skill`, or update with `aa__update_skill` (updates stay pinned until approved via `aa__approve_skill_update`).
- **Standalone / local:**
  - (The public directory API paths follow the proposed contract and may not be live yet.) Download redistributable bundles via `GET /public/v1/skills/{slug}/versions/{revision}/bundle` and verify `X-Manifest-Sha256`.
  - Write files into the Agent host's skills folder (`~/.claude/skills/<slug>/`, `~/.cursor/skills/<slug>/`, or the host's configured skills directory).
  - Never overwrite a person's modified local skill without showing the diff and getting confirmation.

### 3. Authoring a clean `SKILL.md`

When helping the person author or refine a skill:

- Start with valid YAML frontmatter containing `name` and a concise, trigger-friendly `description`.
- Keep instructions concrete, host-neutral, and free of hardcoded secrets, tokens, or private personal data.
- Declare required or compatible apps cleanly so Personas can reference the skill accurately.

## Guardrails

- Never install a revoked skill version.
- Never bypass licence restrictions by copying `link_only` skills into a public repository.
- Never publish a skill whose licence does not allow redistribution; link to its source instead.
- Never embed API keys, passwords, or private account identifiers inside a skill file.
