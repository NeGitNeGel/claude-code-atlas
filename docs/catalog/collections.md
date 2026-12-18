# Large collections (cherry-pick only)

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-18 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [alirezarezvani/claude-skills](#alirezarezvaniclaude-skills) | 🧺 cherry-pick | collection | low | none |
| [awesome-claude-code-subagents](#awesome-claude-code-subagents) | 🧺 cherry-pick | collection | low | own folder |
| [claude-code-plugins-plus-skills](#claude-code-plugins-plus-skills) | 🧺 cherry-pick | collection | low | none |
| [claude-code-templates](#claude-code-templates) | 🧺 cherry-pick | collection | low | own folder |
| [everything-claude-code (ECC)](#everything-claude-code-ecc) | 🧺 cherry-pick | collection | high | settings / hooks / CLAUDE.md |
| [marketingskills (Corey Haines)](#marketingskills-corey-haines) | 🧺 cherry-pick | collection | low | settings / hooks / CLAUDE.md |
| [Open Design](#open-design) | 🧺 cherry-pick | collection | high | own folder |
| [wshobson/agents](#wshobsonagents) | 🧺 cherry-pick | collection | low | none |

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

### awesome-claude-code-subagents

🧺 cherry-pick · collection · community (VoltAgent) · ★ 27k (2026-12)

161+ subagents in 10 categories.

| | |
| --- | --- |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/VoltAgent/awesome-claude-code-subagents> |

```text
claude plugin marketplace add VoltAgent/awesome-claude-code-subagents
```

<sub>Evidence: [1](https://github.com/VoltAgent/awesome-claude-code-subagents)</sub>

### claude-code-plugins-plus-skills

🧺 cherry-pick · collection · community (jeremylongshore)

428 plugins and 2,716 skills in 19 categories.

| | |
| --- | --- |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/jeremylongshore/claude-code-plugins-plus-skills> |

```text
/plugin marketplace add jeremylongshore/claude-code-plugins
```

<sub>Evidence: [1](https://github.com/jeremylongshore/claude-code-plugins-plus-skills)</sub>

### claude-code-templates

🧺 cherry-pick · collection · community (davila7) · ★ 33k (2026-12)

~1,900 components — 890+ skills, 420+ agents, 100+ MCPs, hooks, mods, 14 project templates.

| | |
| --- | --- |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/davila7/claude-code-templates> |

```text
npx claude-code-templates@latest
```

<sub>Evidence: [1](https://github.com/davila7/claude-code-templates)</sub>

### everything-claude-code (ECC)

🧺 cherry-pick · collection · community (affaan-m) · ★ 315k (2026-12)

72 agents, 328 skills, hooks, rules, memory and AgentShield scanning.

| | |
| --- | --- |
| Avoid when | Superpowers is installed — two full methodologies conflict. |
| Context cost | **high** |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | superpowers |
| Source | <https://github.com/affaan-m/everything-claude-code> |

```text
/plugin marketplace add https://github.com/affaan-m/ECC
/plugin install ecc@ecc
```

<sub>Evidence: [1](https://github.com/affaan-m/everything-claude-code)</sub>

### marketingskills (Corey Haines)

🧺 cherry-pick · collection · community (Corey Haines) · ★ 64.0k (2026-12)

53 marketing skills — copywriting, marketing-psychology, schema (JSON-LD), CRO, SEO audits, pricing, cold email, ads and more — each with references and evals.

| | |
| --- | --- |
| Use when | Landing pages, pricing pages and launches that need conversion copy, honest persuasion and structured data. |
| Context cost | low |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | no |
| Needs your own machine | no |
| Notes | Strong picks are `copywriting` (diagnoses the brief, keeps claims supportable), `marketing-psychology` (biases and persuasion, with an honesty check) and `schema` (JSON-LD and rich-result eligibility). The skills cross-reference each other, so a few extra may be suggested. Overlaps with Anthropic's Marketing plugin; keep one as the default. `npx skills` writes into `.claude/skills/`. MIT. |
| Source | <https://github.com/coreyhaines31/marketingskills> |

```text
# pick only what you need:
npx skills add coreyhaines31/marketingskills --skill copywriting marketing-psychology schema -a claude-code
# or everything: /plugin marketplace add coreyhaines31/marketingskills && /plugin install marketing-skills
```

<sub>Evidence: [1](https://github.com/coreyhaines31/marketingskills) · [2](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copywriting/SKILL.md)</sub>

### Open Design

🧺 cherry-pick · collection · community (nexu-io) · ★ 76k (2026-12)

Open-source alternative to Claude Design — desktop app plus 300+ skills and 142 design systems.

| | |
| --- | --- |
| Use when | You need one specific skill from it (e.g. apple-hig, threejs, swiftui-design). |
| Avoid when | Installing the whole set — hundreds of skills land in the project. |
| Context cost | **high** |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/nexu-io/open-design> |

```text
npx skills add nexu-io/open-design --skill <name> --agent claude-code
```

<sub>Evidence: [1](https://claudemarketplaces.com/skills/nexu-io/open-design) · [2](https://hermesatlas.com/projects/nexu-io/open-design)</sub>

### wshobson/agents

🧺 cherry-pick · collection · community (wshobson) · ★ 42k (2026-12)

94 plugins, 202 agents, 185 skills, 105 commands — Python, JS/TS, review, security.

| | |
| --- | --- |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/wshobson/agents> |

```text
/plugin marketplace add wshobson/agents
/plugin install <plugin>@claude-code-workflows
```

<sub>Evidence: [1](https://github.com/wshobson/agents)</sub>
