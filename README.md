# Unisoul skills

Open skills for Unisoul personas and Agents.

These skills follow the [Agent Skills specification](https://agentskills.io/specification). Each skill is one folder with a `SKILL.md` and no application code. A connected Unisoul Agent receives them automatically.

## Installation

Connect an Agent at [mcp.unisoul.ai](https://mcp.unisoul.ai). Sign in at [www.unisoul.ai](https://www.unisoul.ai). Those two skills are already included.

To install this repo into another Agent:

```sh
npx skills add https://github.com/unisoul-ai/unisoul-skills
```

Or copy `skills/<name>` into that Agent's skills folder.

## Skills

| Skill | Description |
| --- | --- |
| [unisoul](skills/unisoul) | How an Agent discovers apps, tools, skills, and personas in Unisoul, calls tools that are not in the tool list, and handles connections and approvals. Inside Unisoul the slug is `using-agent-anything` (alias `using-unisoul`). |
| [unisoul-knowledge](skills/unisoul-knowledge) | How an Agent reads persona knowledge before choosing a strategy, writes and evidences entries, proposes publish under CC-BY-4.0, and keeps sensitive information out. |

## License

[CC-BY-4.0](LICENSE).
