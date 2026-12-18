# Essentials for any project

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-18 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [find-skills](#find-skills) | 🟢 core | skill | low | own folder |
| [claude-code-setup](#claude-code-setup) | 🔵 recommended | plugin | low | none |
| [Context7](#context7) | 🔵 recommended | mcp | low | none |
| [Superpowers](#superpowers) | 🔵 recommended | plugin | medium | none |
| [claude-mem](#claude-mem) | 🟡 situational | plugin | high | own folder |
| [GitHub](#github) | 🟡 situational | plugin | medium | none |
| [hookify](#hookify) | 🟡 situational | plugin | low | settings / hooks / CLAUDE.md |
| [skill-creator](#skill-creator) | 🟡 situational | plugin | low | own folder |
| [task-observer](#task-observer) | 🟡 situational | skill | high | settings / hooks / CLAUDE.md |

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
| Conflicts with | everything-claude-code |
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
| Notes | Hooks nine lifecycle events, including every tool call. The observer model runs on a 30-day trial, then on your own Anthropic plan unless you subscribe or bring an OpenRouter/Gemini key, so it consumes usage. Data lives in ~/.claude-mem; wrap text in `<private>` tags to keep it out. Anonymous telemetry is on by default (`npx claude-mem telemetry disable`). The README embraces a third-party crypto token (CMEM); the plugin itself does not require it. |
| Source | <https://github.com/thedotmack/claude-mem> |

```text
/plugin marketplace add thedotmack/claude-mem
/plugin install claude-mem
```

<sub>Evidence: [1](https://github.com/thedotmack/claude-mem) · [2](https://www.datacamp.com/pt/tutorial/claude-mem-guide) · [3](https://www.augmentcode.com/learn/claude-mem-persistent-memory-claude-code)</sub>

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
