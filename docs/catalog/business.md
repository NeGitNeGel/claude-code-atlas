# Business functions (sales, finance, legal, product, support)

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Knowledge-work plugins (Anthropic)](#knowledge-work-plugins-anthropic) | 🔵 recommended | plugin | low | none |
| [doc-coauthoring (Anthropic example skill)](#doc-coauthoring-anthropic-example-skill) | 🟡 situational | skill | low | none |
| [Slack, Notion, Linear, Asana, Atlassian](#slack-notion-linear-asana-atlassian) | 🟡 situational | plugin | medium | none |
| [alirezarezvani/claude-skills](#alirezarezvaniclaude-skills) | 🧺 cherry-pick | collection | low | none |
| [PM Skills Marketplace](#pm-skills-marketplace) | 🧺 cherry-pick | collection | low | none |

### Knowledge-work plugins (Anthropic)

🔵 recommended · plugin · Anthropic (Anthropic)

productivity, sales, customer-support, product-management, finance, legal, enterprise-search, bio-research.

| | |
| --- | --- |
| Use when | Install only the function you work in. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/knowledge-work-plugins> |

```text
/plugin marketplace add anthropics/knowledge-work-plugins
/plugin install <name>@knowledge-work-plugins
```

<sub>Evidence: [1](https://github.com/anthropics/knowledge-work-plugins)</sub>

### doc-coauthoring (Anthropic example skill)

🟡 situational · skill · Anthropic (Anthropic)

Structured workflow for writing specs, proposals and decision docs with Claude — gathers context, drafts section by section, then tests the doc against a fresh reader.

| | |
| --- | --- |
| Use when | Writing technical specs, RFCs, proposals or decision documents that other people must act on. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Ships inside the example-skills plugin (12 skills). Loads only when you start a documentation task. |
| Source | <https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring> |

```text
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

<sub>Evidence: [1](https://github.com/anthropics/skills/blob/main/skills/doc-coauthoring/SKILL.md)</sub>

### Slack, Notion, Linear, Asana, Atlassian

🟡 situational · plugin · official vendor (each vendor)

Official integrations for team chat, notes, tasks and tickets.

| | |
| --- | --- |
| Use when | Only the apps the team actually uses. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install <slack|notion|linear|asana|atlassian>@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### alirezarezvani/claude-skills

🧺 cherry-pick · collection · community (Alireza Rezvani) · ★ 29k (2026-12)

~398 skills across 20 domains — engineering, product, marketing, finance, compliance, research.

| | |
| --- | --- |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/alirezarezvani/claude-skills> |

```text
/plugin marketplace add alirezarezvani/claude-skills
/plugin install <domain>-skills@claude-code-skills
```

<sub>Evidence: [1](https://github.com/alirezarezvani/claude-skills)</sub>

### PM Skills Marketplace

🧺 cherry-pick · collection · community (Paweł Huryn) · ★ 28.9k (2026-12)

72 product-management skills in nine plugins: discovery, strategy, PRDs, research, analytics and go-to-market.

| | |
| --- | --- |
| Use when | Product discovery, PRDs or roadmap work. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Install one plugin at a time. MIT. |
| Source | <https://github.com/phuryn/pm-skills> |

```text
claude plugin marketplace add phuryn/pm-skills
claude plugin install pm-product-discovery@pm-skills
```

<sub>Evidence: [1](https://github.com/phuryn/pm-skills)</sub>
