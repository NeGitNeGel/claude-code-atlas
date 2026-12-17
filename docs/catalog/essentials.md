# Essentials for any project

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-17 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [find-skills](#find-skills) | 🟢 core | skill | low | own folder |
| [claude-code-setup](#claude-code-setup) | 🔵 recommended | plugin | low | none |
| [Context7](#context7) | 🔵 recommended | mcp | low | none |
| [Superpowers](#superpowers) | 🔵 recommended | plugin | medium | none |
| [GitHub](#github) | 🟡 situational | plugin | medium | none |
| [hookify](#hookify) | 🟡 situational | plugin | low | settings / hooks / CLAUDE.md |
| [skill-creator](#skill-creator) | 🟡 situational | plugin | low | own folder |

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
