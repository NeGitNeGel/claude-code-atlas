# Code review, security and repo workflow

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-18 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [security-guidance](#security-guidance) | 🟢 core | plugin | low | none |
| [code-review](#code-review) | 🔵 recommended | plugin | low | none |
| [Superpowers](#superpowers) | 🔵 recommended | plugin | medium | none |
| [Backend Design](#backend-design) | 🟡 situational | plugin | medium | settings / hooks / CLAUDE.md |
| [commit-commands](#commit-commands) | 🟡 situational | plugin | low | none |
| [GitHub](#github) | 🟡 situational | plugin | medium | none |
| [plugin-dev / agent-sdk-dev](#plugin-dev--agent-sdk-dev) | 🟡 situational | plugin | low | none |
| [pr-review-toolkit](#pr-review-toolkit) | 🟡 situational | plugin | low | none |
| [Sentry](#sentry) | 🟡 situational | plugin | medium | none |
| [Strix](#strix) | 🟡 situational | cli | low | own folder |

### security-guidance

🟢 core · plugin · Anthropic (Anthropic)

Checks Claude's diffs for common vulnerability patterns.

| | |
| --- | --- |
| Use when | Any project that ships code. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install security-guidance@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### code-review

🔵 recommended · plugin · Anthropic (Anthropic)

Parallel review agents over a change set before commit.

| | |
| --- | --- |
| Use when | Any non-trivial change before merge. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install code-review@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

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

### Backend Design

🟡 situational · plugin · community (sheitabrk)

Senior-backend disciplines — data modelling, migrations, idempotency, observability, auth, query and testing habits.

| | |
| --- | --- |
| Use when | Building APIs, workers or data pipelines without an experienced backend reviewer. |
| Context cost | medium |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | no |
| Needs your own machine | no |
| Notes | Ships a PreToolUse hook. |
| Source | <https://claude.com/plugins> |

```text
# Anthropic Directory: /plugin → Discover → Backend Design
```

<sub>Evidence: [1](https://claude.com/plugins)</sub>

### commit-commands

🟡 situational · plugin · Anthropic (Anthropic)

Conventional commit messages from staged changes.

| | |
| --- | --- |
| Use when | The repository enforces a commit convention. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install commit-commands@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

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

### plugin-dev / agent-sdk-dev

🟡 situational · plugin · Anthropic (Anthropic)

Scaffolding and tests for your own plugins, and tooling for the Claude Agent SDK.

| | |
| --- | --- |
| Use when | Building a plugin or an agent. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install plugin-dev@claude-plugins-official
/plugin install agent-sdk-dev@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### pr-review-toolkit

🟡 situational · plugin · Anthropic (Anthropic)

Pull request summaries and line-level feedback.

| | |
| --- | --- |
| Use when | You review other people's pull requests. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install pr-review-toolkit@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### Sentry

🟡 situational · plugin · official vendor (Sentry)

Production errors and traces inside the session.

| | |
| --- | --- |
| Use when | The app already reports to Sentry. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install sentry@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### Strix

🟡 situational · cli · community (usestrix) · ★ 57k (2026-12)

Multi-agent penetration testing in a Docker sandbox; validates every finding with a working proof of concept.

| | |
| --- | --- |
| Use when | Before releasing an application you own or are authorised to test. |
| Avoid when | Any target you do not own or lack written permission for. |
| Context cost | low |
| Writes to | own folder |
| Paid | yes |
| Needs your own machine | no |
| Requires | Docker, Python 3.12+, A separate LLM API key |
| Source | <https://github.com/usestrix/strix> |

```text
npx skills add usestrix/strix
pipx install strix-agent
```

<sub>Evidence: [1](https://github.com/usestrix) · [2](https://gitee.com/gitstr/strix)</sub>
