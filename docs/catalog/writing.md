# Writing, notes and documentation

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-25 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Obsidian skills](#obsidian-skills) | 🔵 recommended | plugin | low | none |
| [Academic Research Skills](#academic-research-skills) | 🟡 situational | plugin | medium | own folder |
| [draw.io skill](#drawio-skill) | 🟡 situational | skill | low | none |
| [Humanizer](#humanizer) | 🟡 situational | skill | low | none |
| [Notion skills](#notion-skills) | 🟡 situational | skill | low | none |

### Obsidian skills

🔵 recommended · plugin · official vendor (Obsidian) · ★ 59.5k (2026-12)

Obsidian Markdown, Bases, JSON Canvas and the Obsidian CLI.

| | |
| --- | --- |
| Use when | Notes or documentation live in an Obsidian vault. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | MIT. |
| Source | <https://github.com/obsidianmd/obsidian-skills> |

```text
/plugin marketplace add obsidianmd/obsidian-skills
/plugin install obsidian@obsidian-skills
```

<sub>Evidence: [1](https://github.com/obsidianmd/obsidian-skills)</sub>

### Academic Research Skills

🟡 situational · plugin · community (Cheng-I Wu) · ★ 61.4k (2026-12)

Research, drafting, peer-review simulation and revision pipeline for academic papers.

| | |
| --- | --- |
| Use when | Writing or reviewing an academic paper. |
| Context cost | medium |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Notes | CC BY-NC 4.0: non-commercial use only. Installs hooks. Check your institution's and journal's AI policy. |
| Source | <https://github.com/Imbad0202/academic-research-skills> |

```text
/plugin marketplace add Imbad0202/academic-research-skills
/plugin install academic-research-skills
```

<sub>Evidence: [1](https://github.com/Imbad0202/academic-research-skills)</sub>

### draw.io skill

🟡 situational · skill · community (Agents365-ai) · ★ 11.4k (2026-12)

Creates editable draw.io diagrams from descriptions, code, Terraform, Compose files or SQL.

| | |
| --- | --- |
| Use when | Diagrams that teammates will edit in draw.io. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | archify, diagram-design |
| Notes | jgraph, the maker of draw.io, publishes its own plugin at jgraph/drawio-mcp; compare first. MIT. |
| Source | <https://github.com/Agents365-ai/drawio-skill> |

```text
npx skills add Agents365-ai/drawio-skill -a claude-code
```

<sub>Evidence: [1](https://github.com/Agents365-ai/drawio-skill) · [2](https://github.com/jgraph/drawio-mcp)</sub>

### Humanizer

🟡 situational · skill · community (Siqi Chen) · ★ 83.2k (2026-12)

Edits text to remove common signs of machine writing.

| | |
| --- | --- |
| Use when | Editing your own prose so it reads naturally. |
| Avoid when | Hiding AI use where disclosure is required. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | It edits style, not facts. MIT. |
| Source | <https://github.com/blader/humanizer> |

```text
/plugin marketplace add blader/humanizer
/plugin install humanizer@humanizer
```

<sub>Evidence: [1](https://github.com/blader/humanizer)</sub>

### Notion skills

🟡 situational · skill · official vendor (Notion) · ★ 195 (2026-12)

Working with Notion through its CLI, and building Notion apps.

| | |
| --- | --- |
| Use when | Docs or tasks live in Notion and you prefer a CLI to the MCP server. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Requires | a Notion workspace |
| Notes | MIT. The Notion MCP plugin is in the official marketplace as `notion`. |
| Source | <https://github.com/makenotion/skills> |

```text
npx skills add makenotion/skills --skill notion-cli -a claude-code
```

<sub>Evidence: [1](https://github.com/makenotion/skills)</sub>
