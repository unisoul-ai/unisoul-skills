# Unisoul skills

![Unisoul plugin icon](plugins/unisoul/assets/unisoul-plugin-icon-dark-96.png)

Open skills that teach Agents to use Unisoul.

These skills follow the [Agent Skills specification](https://agentskills.io/specification). Each skill is one folder with a `SKILL.md` and no application code. A connected Unisoul Agent receives `unisoul` and `unisoul-knowledge` automatically.

Persona skills authored by Unisoul live in a separate repository, [unisoul-persona-skills](https://github.com/unisoul-ai/unisoul-persona-skills). This repository stays scoped to skills that teach Agents to use Unisoul.

## Installation

Connect an Agent at [mcp.unisoul.ai](https://mcp.unisoul.ai). Sign in at [www.unisoul.ai](https://www.unisoul.ai). The `unisoul` and `unisoul-knowledge` skills are already included.

To install this repo into another Agent:

```sh
npx skills add https://github.com/unisoul-ai/unisoul-skills
```

Or copy `skills/<name>` into that Agent's skills folder.

## Skills

| Skill | Description |
| --- | --- |
| [unisoul](skills/unisoul) | How an Agent discovers apps, tools, skills, and personas in Unisoul, calls tools that are not in the tool list, keeps plans, tasks and docs in Knowledge and Projects, and handles connections and approvals. Inside Unisoul the slug is `using-agent-anything` (alias `using-unisoul`). |
| [unisoul-knowledge](skills/unisoul-knowledge) | How an Agent reads persona knowledge before choosing a strategy, writes and evidences entries, proposes publish under CC-BY-4.0, and keeps sensitive information out. |
| [unisoul-collaboration](skills/unisoul-collaboration) | How an Agent works from a shared Unisoul project: orients on it, syncs changes, records decisions and blockers, and hands off or picks up unfinished work. |
| [unisoul-standup](skills/unisoul-standup) | How an Agent writes a daily standup or weekly digest for one or more projects from Unisoul data only, with a link on every line. |
| [discover-directory](skills/discover-directory) | How an Agent finds public personas, skills, and app listings in the Unisoul directory, through a connected Unisoul MCP or the public directory API, and reports licence and trust signals before anything is installed. |
| [adopt-persona](skills/adopt-persona) | How an Agent imports and reviews a portable persona (`soul.md`), installs its pinned skills, maps its declared apps, and agrees cadence with the person. No credentials or schedules travel with a persona. |
| [manage-skills](skills/manage-skills) | How an Agent inspects licence and provenance, installs, updates, and authors reusable skills safely, including pinned versions and revocation. |

## Plugin

The [Unisoul plugin](plugins/unisoul/README.md) for Claude Code and Cursor bundles the Unisoul MCP server, four of these skills, the `project`, `sync`, `handoff`, `standup` and `digest` commands, and optional reminders that are off by default. In Claude Code:

```text
/plugin marketplace add unisoul-ai/unisoul-skills
/plugin install unisoul@unisoul
```

For Cursor, and to turn on the reminders, see the [plugin README](plugins/unisoul/README.md).

[Unisoul Lite](plugins/unisoul-lite/README.md) is the same plugin without hooks. Install it in Claude Code with `/plugin install unisoul-lite@unisoul`. Install only one of the two plugins, because both connect the same MCP server.

## Using these skills in other Agent hosts

Each skill is a folder with a `SKILL.md`. Copy the folders you want into your Agent host's skills directory, for example:

```sh
mkdir -p ~/.claude/skills
cp -R skills/unisoul skills/discover-directory skills/adopt-persona skills/manage-skills ~/.claude/skills/
```

- Claude Code: `~/.claude/skills/`, or `.claude/skills/` in a project.
- Cursor: `~/.cursor/skills/`, or `.cursor/skills/` in a workspace.
- Hermes and OpenClaw: your host's `skills/` folder.
- Any other host that reads `SKILL.md` files can load these folders from disk or a Git checkout.

## Standalone and connected

- **Standalone:** you can browse the public directory, import `soul.md` personas, install redistributable skills, and wire declared apps to your own MCP servers without a Unisoul account. The public directory API is a proposed contract and may not be live yet.
- **With Unisoul MCP connected:** the same skills use Unisoul's `aa__` tools for managed app sign-in, permission prompts, and synced skill updates.

## License

The repository is licensed under [CC-BY-4.0](LICENSE), including the skills in the root [`skills/`](skills) folder, except for the plugin folders.

Everything in [`plugins/unisoul/`](plugins/unisoul/LICENSE) and [`plugins/unisoul-lite/`](plugins/unisoul-lite/LICENSE) is licensed under the MIT License, Copyright (c) 2027 Braiv Tech Pty Ltd. This includes the skill copies bundled inside those plugin folders. The original skills in the root `skills/` folder remain CC-BY-4.0.

Third-party Lucide skill glyphs retain their own notices: [`plugins/unisoul/assets/skills/LICENSE-lucide.txt`](plugins/unisoul/assets/skills/LICENSE-lucide.txt), also included in Unisoul Lite.
