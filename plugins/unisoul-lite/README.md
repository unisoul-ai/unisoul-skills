# Unisoul Lite plugin for Claude Code and Cursor

![Unisoul plugin icon](assets/unisoul-plugin-icon-dark-96.png)

Connects an Agent to [Unisoul](https://www.unisoul.ai) and teaches it to work from shared Knowledge and Projects. Unisoul Lite includes the same MCP server, skills, commands and icons as the Unisoul plugin, without hooks.

| Part | What you get |
| --- | --- |
| MCP server | `https://mcp.unisoul.ai` over HTTP. You sign in through the browser. The plugin contains no tokens. |
| Skills | `unisoul`, `unisoul-knowledge`, `unisoul-collaboration`, `unisoul-standup` |
| Commands | `project`, `sync`, `handoff`, `standup`, `digest` |
| Hooks | None |

## Install in Claude Code

```text
/plugin marketplace add unisoul-ai/unisoul-skills
/plugin install unisoul-lite@unisoul
```

Start a new session or run `/reload-plugins`. Then run `/mcp`, choose the `unisoul` server and sign in through the browser.

To try it from a checkout without installing: `claude --plugin-dir ./plugins/unisoul-lite`.

Install only one of Unisoul and Unisoul Lite, because both connect the same MCP server.

## Install in Cursor

**Local plugin folder.** Copy the plugin into Cursor's local plugins folder:

```sh
git clone https://github.com/unisoul-ai/unisoul-skills
mkdir -p ~/.cursor/plugins/local
cp -R unisoul-skills/plugins/unisoul-lite ~/.cursor/plugins/local/unisoul-lite
```

Restart Cursor, then sign in to the `unisoul` server in Cursor's MCP settings. Some organizations turn local plugins off. Copy the folder again to update.

**By hand.** If you cannot use plugins, set up the parts you want:

1. Add the server to `~/.cursor/mcp.json`, or `.cursor/mcp.json` in a project, and sign in when Cursor asks:

   ```json
   {
     "mcpServers": {
       "unisoul": {
         "url": "https://mcp.unisoul.ai"
       }
     }
   }
   ```

2. Copy the folders in `skills/` to `~/.cursor/skills/`.
3. Copy the files in `commands/` to `~/.cursor/commands/`.

## Included skills and icons

| Skill | Small icon, light | Small icon, dark |
| --- | --- | --- |
| unisoul | ![Using Unisoul, light](assets/skills/small/unisoul-skill-using-unisoul-light-small.png) | ![Using Unisoul, dark](assets/skills/small/unisoul-skill-using-unisoul-dark-small.png) |
| unisoul-collaboration | ![Collaboration, light](assets/skills/small/unisoul-skill-collaboration-light-small.png) | ![Collaboration, dark](assets/skills/small/unisoul-skill-collaboration-dark-small.png) |
| unisoul-knowledge | ![Knowledge, light](assets/skills/small/unisoul-skill-knowledge-light-small.png) | ![Knowledge, dark](assets/skills/small/unisoul-skill-knowledge-dark-small.png) |
| unisoul-standup | ![Standup, light](assets/skills/small/unisoul-skill-standup-light-small.png) | ![Standup, dark](assets/skills/small/unisoul-skill-standup-dark-small.png) |

Light and dark versions of the plugin and skill icons are shown in the [icon collection](assets/README.md).

## Commands

| Command | What it does | Example input |
| --- | --- | --- |
| `project` | Reads the goal, open tasks, decisions and open handoffs. Changes nothing. | `DEV` |
| `sync` | Shows what others changed, saves your changes, reports in three lines. | `DEV since 2027-01-04` |
| `handoff` | Writes a handoff for unfinished work, or picks one up. | `pick up DEV-123` |
| `standup` | Daily standup with a link on every line. | `DEV, OPS` |
| `digest` | Weekly digest: goal, sprint, decisions, risks, stale tasks. | `DEV` |

In Claude Code, type `/unisoul-lite:project DEV`. In Cursor, type `/` and pick the command. Cursor may not pass text typed after a command into the prompt. If the Agent misses it, name the project in your next message.

You can also just ask, for example "hand this off in Unisoul". The skills cover the same flows.

## Maintain the plugin

This folder is generated from `plugins/unisoul/`, without its hooks. Don't edit it directly.
Edit skills in [`skills/`](../../skills) at the root of the repository, and edit the rest of
the plugin in `plugins/unisoul/`. Then run:

```sh
scripts/check-plugin-skills.sh --write   # refresh the copies
scripts/check-plugin-skills.sh           # fail if a copy differs
```

## License

Everything in this plugin folder is licensed under the [MIT License](LICENSE), Copyright (c) 2027 Braiv Tech Pty Ltd, including the bundled copies of the skills in `skills/`.

The rest of the repository, including the original skills in the root `skills/` folder, is licensed under [CC-BY-4.0](../../LICENSE). Third-party Lucide skill glyphs retain their own [licence notices](assets/skills/LICENSE-lucide.txt).
