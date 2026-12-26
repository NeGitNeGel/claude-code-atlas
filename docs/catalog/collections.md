# Large collections (cherry-pick only)

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [gstack](#gstack) | 🟡 situational | collection | medium | settings / hooks / CLAUDE.md |
| [Agency Agents](#agency-agents) | 🧺 cherry-pick | collection | high | own folder |
| [agent-skills (Addy Osmani)](#agent-skills-addy-osmani) | 🧺 cherry-pick | collection | low | none |
| [alirezarezvani/claude-skills](#alirezarezvaniclaude-skills) | 🧺 cherry-pick | collection | low | none |
| [awesome-claude-code-subagents](#awesome-claude-code-subagents) | 🧺 cherry-pick | collection | low | own folder |
| [claude-code-plugins-plus-skills](#claude-code-plugins-plus-skills) | 🧺 cherry-pick | collection | low | none |
| [claude-code-templates](#claude-code-templates) | 🧺 cherry-pick | collection | low | own folder |
| [everything-claude-code (ECC)](#everything-claude-code-ecc) | 🧺 cherry-pick | collection | high | settings / hooks / CLAUDE.md |
| [marketingskills (Corey Haines)](#marketingskills-corey-haines) | 🧺 cherry-pick | collection | low | settings / hooks / CLAUDE.md |
| [Open Design](#open-design) | 🧺 cherry-pick | collection | high | own folder |
| [Skills for Real Engineers (Matt Pocock)](#skills-for-real-engineers-matt-pocock) | 🧺 cherry-pick | collection | medium | none |
| [wshobson/agents](#wshobsonagents) | 🧺 cherry-pick | collection | low | none |

### gstack

🟡 situational · collection · community (Garry Tan) · ★ 145.3k (2026-12)

77 skills that run a product team's loop: planning, design review, browser QA, security review, a destructive-command guard and shipping PRs.

| | |
| --- | --- |
| Use when | A solo builder wants one opinionated end-to-end process and no other methodology is installed. |
| Context cost | medium |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | no |
| Needs your own machine | yes |
| Requires | Git, Bun |
| Conflicts with | superpowers, everything-claude-code, mattpocock-skills, addyosmani-agent-skills |
| Notes | Adds a SessionStart hook. The README says telemetry is opt-in, while the update check and second-model reviews are on by default. MIT. |
| Source | <https://github.com/garrytan/gstack> |

```text
/plugin marketplace add garrytan/gstack
/plugin install gstack@gstack
```

<sub>Evidence: [1](https://github.com/garrytan/gstack) · [2](https://github.com/garrytan/gstack/blob/main/docs/privacy.md)</sub>

### Agency Agents

🧺 cherry-pick · collection · community (Michael Sitarzewski) · ★ 178k (2026-12)

284 subagent prompts in 18 groups, from engineering, security and testing to marketing, sales and finance. Each file gives Claude a role, a workflow and example deliverables.

| | |
| --- | --- |
| Use when | You want two or three specific roles, such as a code reviewer or a codebase onboarding guide, and will read and trim the files first. |
| Context cost | **high** |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Requires | Bash (Git Bash or WSL on Windows), or copy the agent files by hand |
| Notes | Never install the whole set. Claude sees every installed agent's name and description, about 17,000 tokens for all 284 (estimated from their length), and overlapping roles make its choice hard to predict. With two or three agents the cost is low. 267 of the 284 files set no tool limit, so those agents can edit files and run commands; add a tools line to any that should only read. By default the script installs for all projects; add --path .claude/agents to keep them in one. Some files assume a Laravel project and a capture script the repository does not include. One tester found a separate reviewer role useful, but the character voice wasted context and the desktop app's automatic updates changed prompts outside code review. The installer copies files and keeps your edits. MIT. |
| Source | <https://github.com/msitarzewski/agency-agents> |

```text
git clone https://github.com/msitarzewski/agency-agents
# from the clone; pick only the agents you need
./scripts/install.sh --tool claude-code --agent engineering-code-reviewer,engineering-codebase-onboarding-engineer
```

<sub>Evidence: [1](https://github.com/msitarzewski/agency-agents) · [2](https://dev.to/chloe_chen/i-tried-agency-agents-on-a-tailwind-v4-component-library-and-hit-two-snags-2f17) · [3](https://buildladder.com/blog/agency-agents-github)</sub>

### agent-skills (Addy Osmani)

🧺 cherry-pick · collection · community (Addy Osmani) · ★ 126.1k (2026-12)

26 production-engineering skills: API design, debugging, CI/CD, accessibility, deprecation, ADRs, browser testing and five-axis code review.

| | |
| --- | --- |
| Use when | You need one specific engineering practice, such as accessibility or deprecation work. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | superpowers, everything-claude-code, mattpocock-skills, gstack |
| Notes | Install by name with --skill; the full set overlaps with Superpowers. MIT. |
| Source | <https://github.com/addyosmani/agent-skills> |

```text
npx skills add addyosmani/agent-skills --skill code-review-and-quality debugging-and-error-recovery -a claude-code
```

<sub>Evidence: [1](https://github.com/addyosmani/agent-skills)</sub>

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
| Conflicts with | superpowers, mattpocock-skills, addyosmani-agent-skills, gstack |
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
| Notes | Strong picks are `copywriting` (diagnoses the brief, keeps claims supportable), `marketing-psychology` (biases and persuasion, with an honesty check) and `schema` (JSON-LD and rich-result eligibility). The skills cross-reference each other, so a few extra may be suggested. Overlaps with Anthropic's Marketing plugin; keep one as the default. The skills CLI writes into the project's skills folder. MIT. |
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

### Skills for Real Engineers (Matt Pocock)

🧺 cherry-pick · collection · community (Matt Pocock) · ★ 354.6k (2026-12)

39 engineering skills, including grilling a plan before coding, domain modelling, bug diagnosis, code review, handoffs and prototypes.

| | |
| --- | --- |
| Use when | You want small, separate engineering skills instead of a full methodology. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | superpowers, everything-claude-code, addyosmani-agent-skills, gstack |
| Notes | Good single picks: grill-me, diagnosing-bugs, handoff. Listed in Anthropic's official marketplace. MIT. |
| Source | <https://github.com/mattpocock/skills> |

```text
/plugin install mattpocock-skills@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/mattpocock/skills) · [2](https://github.com/anthropics/claude-plugins-official)</sub>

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
