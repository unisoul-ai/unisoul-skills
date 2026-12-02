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
| [hreflang-checker](skills/hreflang-checker) | Audit hreflang and alternate tags on a multi-locale site: return links, x-default, locale codes, sitemaps, and Search Console locale mismatches. |
| [internal-linker](skills/internal-linker) | Find internal-link opportunities (orphans, thin inbound, striking-distance queries) and propose anchors and source paragraphs. |
| [competitor-watch](skills/competitor-watch) | Run a weekly diff of competitor pages and target-keyword SERPs, then recommend actions. Site rules stay in memory. |
| [backlink-gap](skills/backlink-gap) | Find domains that link to competitors but not to the site, score prospects, and draft pitches only. Never send outreach without the owner's OK. |
| [video-vo-script](skills/video-vo-script) | Write a punchy, timed voiceover script for a short product promo or explainer, as one continuous story. |
| [explainer-music-prompts](skills/explainer-music-prompts) | Turn a video script and beat timings into text-to-music prompts and a cue sheet. |
| [brand-kit-to-hyperframes](skills/brand-kit-to-hyperframes) | Turn a Figma brand kit into on-brand HyperFrames storyboard frames or a composition, without inventing brand tokens. |

## License

[CC-BY-4.0](LICENSE).
