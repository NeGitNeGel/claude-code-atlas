# Essentials for any project

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [find-skills](#find-skills) | 🟢 core | skill | low | own folder |
| [claude-code-setup](#claude-code-setup) | 🔵 recommended | plugin | low | none |
| [claude-md-management](#claude-md-management) | 🔵 recommended | plugin | low | settings / hooks / CLAUDE.md |
| [Context7](#context7) | 🔵 recommended | mcp | low | none |
| [Superpowers](#superpowers) | 🔵 recommended | plugin | medium | none |
| [claude-mem](#claude-mem) | 🟡 situational | plugin | high | own folder |
| [Elephant-Goldfish Model (EGM)](#elephant-goldfish-model-egm) | 🟡 situational | plugin | low | project files |
| [feature-dev](#feature-dev) | 🟡 situational | plugin | low | none |
| [GitHub](#github) | 🟡 situational | plugin | medium | none |
| [gstack](#gstack) | 🟡 situational | collection | medium | settings / hooks / CLAUDE.md |
| [hookify](#hookify) | 🟡 situational | plugin | low | settings / hooks / CLAUDE.md |
| [mcp-server-dev](#mcp-server-dev) | 🟡 situational | plugin | low | none |
| [Planning with Files](#planning-with-files) | 🟡 situational | plugin | high | project files |
| [skill-creator](#skill-creator) | 🟡 situational | plugin | low | own folder |
| [task-observer](#task-observer) | 🟡 situational | skill | high | settings / hooks / CLAUDE.md |
| [agent-skills (Addy Osmani)](#agent-skills-addy-osmani) | 🧺 cherry-pick | collection | low | none |
| [Skills for Real Engineers (Matt Pocock)](#skills-for-real-engineers-matt-pocock) | 🧺 cherry-pick | collection | medium | none |

### find-skills

🟢 core · skill · official vendor (Vercel)

Searches the skills.sh directory and ranks skills by installs, source reputation and stars before suggesting one.

| | |
| --- | --- |
| Use when | Starting any project, or when a task might already have a skill. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/vercel-labs/skills> |

```text
npx skills add https://github.com/vercel-labs/skills --skill find-skills
```

<sub>Evidence: [1](https://mcpservers.org/agent-skills/vercel/find-skills)</sub>

### claude-code-setup

🔵 recommended · plugin · Anthropic (Anthropic)

Scans a repository read-only and recommends hooks, skills, MCP servers and subagents for it.

| | |
| --- | --- |
| Use when | Joining an existing codebase for the first time. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install claude-code-setup@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### claude-md-management

🔵 recommended · plugin · Anthropic (Anthropic)

Audits CLAUDE.md files for quality and folds what was learned in a session back into project memory.

| | |
| --- | --- |
| Use when | The project has a CLAUDE.md that several people or many sessions rely on. |
| Context cost | low |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | no |
| Needs your own machine | no |
| Notes | Its purpose is editing CLAUDE.md, so review the diff. |
| Source | <https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-md-management> |

```text
/plugin install claude-md-management@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-md-management)</sub>

### Context7

🔵 recommended · mcp · official vendor (Upstash)

Injects current, version-specific library documentation so the model stops inventing APIs.

| | |
| --- | --- |
| Use when | Any code that uses fast-moving libraries or frameworks. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/upstash/context7> |

```text
/plugin install context7@claude-plugins-official
# or: claude mcp add --scope user context7 -- npx -y @upstash/context7-mcp
```

<sub>Evidence: [1](https://dev.to/skillgild/best-mcp-servers-for-claude-code-3kpm)</sub>

### Superpowers

🔵 recommended · plugin · community (obra (Jesse Vincent)) · ★ 329k (2026-12)

A complete development methodology as skills — brainstorming, plans, TDD, systematic debugging, subagent-driven development, code review.

| | |
| --- | --- |
| Use when | Software projects where you want planned, test-driven, reviewed work. |
| Avoid when | One-off scripts, non-code work, or a project already running another full methodology pack. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | everything-claude-code, feature-dev, mattpocock-skills, addyosmani-agent-skills, gstack |
| Notes | Injects an instruction at session start that makes skills mandatory; that is the point, but it lengthens short tasks. |
| Source | <https://github.com/obra/superpowers> |

```text
/plugin install superpowers@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/obra/superpowers)</sub>

### claude-mem

🟡 situational · plugin · community (Alex Newman (thedotmack)) · ★ 122.1k (2026-12)

Records what Claude does through lifecycle hooks, compresses it with an observer model into a local SQLite store, and injects relevant memories into later sessions.

| | |
| --- | --- |
| Use when | Long-running projects where you keep re-explaining past decisions and debugging history to Claude. |
| Avoid when | Short or one-off projects, cloud sessions, or when CLAUDE.md and project docs already carry the context. |
| Context cost | **high** |
| Writes to | own folder |
| Paid | optional |
| Needs your own machine | yes |
| Requires | Node.js 20.19+ or 22.12+ (Bun and uv are installed automatically), a local background worker service |
| Notes | Hooks nine lifecycle events, including every tool call. The observer model runs on a 30-day trial, then on your own Anthropic plan unless you subscribe or bring an OpenRouter/Gemini key, so it consumes usage. Data lives in a folder in your home directory; wrap text in `<private>` tags to keep it out. Anonymous telemetry is on by default and can be switched off. The README embraces a third-party crypto token (CMEM); the plugin itself does not require it. |
| Source | <https://github.com/thedotmack/claude-mem> |

```text
/plugin marketplace add thedotmack/claude-mem
/plugin install claude-mem
```

<sub>Evidence: [1](https://github.com/thedotmack/claude-mem) · [2](https://www.datacamp.com/pt/tutorial/claude-mem-guide) · [3](https://www.augmentcode.com/learn/claude-mem-persistent-memory-claude-code)</sub>

### Elephant-Goldfish Model (EGM)

🟡 situational · plugin · community (Google (not an officially supported product)) · ★ 28.3k (2026-12)

Drafts a design document with full context, then has fresh reviewers that never saw the conversation check it against the code before anything is built.

| | |
| --- | --- |
| Use when | A change is large or costly enough to deserve a written design reviewed before coding. |
| Avoid when | Small changes — several reviewers read the document and code separately, which uses many tokens. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Notes | Each review stage writes a report file and waits for your decision. Its own README says it does not replace code review or tests. Superpowers also plans before coding; use one planning workflow per task. Apache 2.0. |
| Source | <https://github.com/google/elephant-goldfish-model> |

```text
claude plugin marketplace add google/elephant-goldfish-model
claude plugin install egm@egm
```

<sub>Evidence: [1](https://github.com/google/elephant-goldfish-model)</sub>

### feature-dev

🟡 situational · plugin · Anthropic (Anthropic)

Feature workflow with separate agents for exploring the codebase, designing the architecture and reviewing the result.

| | |
| --- | --- |
| Use when | Adding a sizeable feature to an existing codebase without adopting a full methodology. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | superpowers |
| Notes | Superpowers covers the same ground with more process; keep one. |
| Source | <https://github.com/anthropics/claude-plugins-official/tree/main/plugins/feature-dev> |

```text
/plugin install feature-dev@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/feature-dev)</sub>

### GitHub

🟡 situational · plugin · official vendor (GitHub)

Issues, pull requests and Actions through the GitHub MCP server.

| | |
| --- | --- |
| Use when | Heavy issue/PR work across repositories. |
| Avoid when | The `gh` CLI is available and authenticated — it does the same with no always-loaded tools. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install github@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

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

### hookify

🟡 situational · plugin · Anthropic (Anthropic)

Helps write and manage Claude Code hooks.

| | |
| --- | --- |
| Use when | You need a rule enforced automatically (block a command, run a formatter after edits). |
| Context cost | low |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install hookify@claude-plugins-official
```

<sub>Evidence: [1](https://dev.to/wonderlab/one-open-source-project-a-day-no-70-claude-plugins-official-a-complete-tour-of-anthropics-4lgo)</sub>

### mcp-server-dev

🟡 situational · plugin · Anthropic (Anthropic)

Skills for designing and building MCP servers: remote, bundled or local deployment, tool design, auth and interactive apps.

| | |
| --- | --- |
| Use when | The project is an MCP server or ships one. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official/tree/main/plugins/mcp-server-dev> |

```text
/plugin install mcp-server-dev@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/mcp-server-dev)</sub>

### Planning with Files

🟡 situational · plugin · community (Ahmad Adi) · ★ 28.7k (2026-12)

Keeps the plan, findings and progress in Markdown files so long work survives context resets.

| | |
| --- | --- |
| Use when | Multi-session tasks that keep losing their plan after compaction. |
| Avoid when | Superpowers is installed — it already writes plans to files. |
| Context cost | **high** |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | no |
| Notes | The plugin hooks every prompt and most tool calls to re-read the plan. Writes planning files into the project. MIT. |
| Source | <https://github.com/OthmanAdi/planning-with-files> |

```text
npx skills add OthmanAdi/planning-with-files --skill planning-with-files -a claude-code
```

<sub>Evidence: [1](https://github.com/OthmanAdi/planning-with-files)</sub>

### skill-creator

🟡 situational · plugin · Anthropic (Anthropic)

Scaffolds new skills from an interview and evaluates or improves existing ones.

| | |
| --- | --- |
| Use when | A workflow repeats often enough to deserve its own skill. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install skill-creator@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### task-observer

🟡 situational · skill · community (rebelytics) · ★ 4.0k (2026-12)

Watches multi-step sessions, logs your corrections and repeated workflows, and proposes skill updates or new skills that you approve before anything changes.

| | |
| --- | --- |
| Use when | You build and maintain your own skills and keep correcting Claude the same way across sessions. |
| Avoid when | Projects without custom skills, or tight context budgets. |
| Context cost | **high** |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | no |
| Needs your own machine | no |
| Notes | The core SKILL.md (~600 lines, ~10k tokens by the author's estimate) loads every session, plus a backlog scan that grows with open observations. Setup asks for a 31-line block in CLAUDE.md and writes observation logs and proposed updates to a folder you choose. License CC BY 4.0. |
| Source | <https://github.com/rebelytics/one-skill-to-rule-them-all> |

```text
/plugin marketplace add rebelytics/one-skill-to-rule-them-all
/plugin install task-observer@one-skill-to-rule-them-all
```

<sub>Evidence: [1](https://github.com/rebelytics/one-skill-to-rule-them-all) · [2](https://skillselion.com/guides/task-observer-skill-claude-code-guide)</sub>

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
