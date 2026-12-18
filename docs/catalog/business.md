# Business functions (sales, finance, legal, product, support)

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-18 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Knowledge-work plugins (Anthropic)](#knowledge-work-plugins-anthropic) | 🔵 recommended | plugin | low | none |
| [Slack, Notion, Linear, Asana, Atlassian](#slack-notion-linear-asana-atlassian) | 🟡 situational | plugin | medium | none |
| [alirezarezvani/claude-skills](#alirezarezvaniclaude-skills) | 🧺 cherry-pick | collection | low | none |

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
