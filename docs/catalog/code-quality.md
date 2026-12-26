# Code review, security and repo workflow

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [security-guidance](#security-guidance) | 🟢 core | plugin | low | none |
| [code-review](#code-review) | 🔵 recommended | plugin | low | none |
| [SkillSpector](#skillspector) | 🔵 recommended | cli | low | none |
| [Superpowers](#superpowers) | 🔵 recommended | plugin | medium | none |
| [Backend Design](#backend-design) | 🟡 situational | plugin | medium | settings / hooks / CLAUDE.md |
| [cc-safety-net](#cc-safety-net) | 🟡 situational | plugin | medium | own folder |
| [Codex for Claude Code](#codex-for-claude-code) | 🟡 situational | plugin | low | project files |
| [commit-commands](#commit-commands) | 🟡 situational | plugin | low | none |
| [Elephant-Goldfish Model (EGM)](#elephant-goldfish-model-egm) | 🟡 situational | plugin | low | project files |
| [feature-dev](#feature-dev) | 🟡 situational | plugin | low | none |
| [flare-redact](#flare-redact) | 🟡 situational | library | low | project files |
| [GitHub](#github) | 🟡 situational | plugin | medium | none |
| [Open Code Review (Alibaba)](#open-code-review-alibaba) | 🟡 situational | cli | low | none |
| [plugin-dev / agent-sdk-dev](#plugin-dev--agent-sdk-dev) | 🟡 situational | plugin | low | none |
| [pr-review-toolkit](#pr-review-toolkit) | 🟡 situational | plugin | low | none |
| [security-audit (Cloudflare)](#security-audit-cloudflare) | 🟡 situational | skill | low | none |
| [Sentry](#sentry) | 🟡 situational | plugin | medium | none |
| [Strix](#strix) | 🟡 situational | cli | low | own folder |
| [Sentry engineering skills](#sentry-engineering-skills) | 🧺 cherry-pick | collection | low | none |
| [Trail of Bits skills](#trail-of-bits-skills) | 🧺 cherry-pick | collection | low | none |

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
| Conflicts with | open-code-review |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install code-review@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### SkillSpector

🔵 recommended · cli · official vendor (NVIDIA) · ★ 30.3k (2026-12)

Scans an agent skill for prompt injection, hidden commands, credential access and excess permissions before you install it.

| | |
| --- | --- |
| Use when | Before installing any community skill, or in CI for a repository that ships skills. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Requires | Python 3.12+ |
| Notes | Static analysis runs offline with --no-llm. The optional LLM pass needs a provider key and sends file contents to it. Apache 2.0. |
| Source | <https://github.com/NVIDIA/SkillSpector> |

```text
uv tool install --python 3.13 skillspector
skillspector scan ./path-to-skill --no-llm
```

<sub>Evidence: [1](https://github.com/NVIDIA/SkillSpector)</sub>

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

### cc-safety-net

🟡 situational · plugin · community (kenryu42) · ★ 2.3k (2026-12)

Checks each command before it runs and blocks destructive Git and file-system operations.

| | |
| --- | --- |
| Use when | Claude runs with broad permissions on a machine or repository you cannot easily restore. |
| Context cost | medium |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Requires | Node.js |
| Notes | A PreToolUse hook runs on every tool call but adds no text unless it blocks something. A guard, not a sandbox: the author documents known bypasses. MIT. |
| Source | <https://github.com/kenryu42/cc-safety-net> |

```text
/plugin marketplace add kenryu42/cc-marketplace
/plugin install cc-safety-net@cc-marketplace
```

<sub>Evidence: [1](https://github.com/kenryu42/cc-safety-net) · [2](https://github.com/kenryu42/cc-safety-net/blob/main/docs/secret-protection-known-limitations.md)</sub>

### Codex for Claude Code

🟡 situational · plugin · official vendor (OpenAI) · ★ 36.2k (2026-12)

Runs OpenAI's Codex from Claude Code for a second code review, a review that challenges the design, or a delegated task.

| | |
| --- | --- |
| Use when | A risky change deserves a second opinion from a different model family. |
| Context cost | low |
| Writes to | **project files** |
| Paid | optional |
| Needs your own machine | no |
| Requires | Node.js 18.18+, a ChatGPT account (the free plan works) or an OpenAI API key |
| Notes | Sends the code under review to OpenAI and counts against Codex limits. The two review commands are read-only; a delegated task can edit files. An optional review gate at the end of every turn is off by default, and OpenAI warns it can loop and drain limits. Apache 2.0. |
| Source | <https://github.com/openai/codex-plugin-cc> |

```text
/plugin marketplace add openai/codex-plugin-cc
/plugin install codex@openai-codex
# then, inside Claude Code: /codex:setup
```

<sub>Evidence: [1](https://github.com/openai/codex-plugin-cc)</sub>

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

### flare-redact

🟡 situational · library · community (Umud Hasanli (flare-collection)) · ★ 57 (2026-12)

Masks API keys and personal data in logs, error reports, LLM prompts and commits by reading the values. Also runs as a local gateway that masks what Claude Code sends to the model.

| | |
| --- | --- |
| Use when | Apps that log or send customer data to an AI provider, or repositories where keys could be committed. |
| Avoid when | You need guaranteed anonymisation or legal compliance from the tool alone. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | yes |
| Requires | Node.js 20+; Python, Go, Rust, Java and .NET versions exist |
| Notes | Detection is best effort. National IDs, and names in free text, are only caught when those groups are switched on. With the gateway, all model traffic including your login passes through a local process; it listens only on your own machine by default and its code is written not to log request contents. New project with few stars. No runtime dependencies or install scripts. MIT. |
| Source | <https://github.com/flare-collection/flare-redact> |

```text
npm install flare-redact
# optional pre-commit check: npx flare-redact init --hook
# optional gateway for Claude Code: npx flare-redact gateway --upstream https://api.anthropic.com, then follow the README's coding-agents section
```

<sub>Evidence: [1](https://github.com/flare-collection/flare-redact) · [2](https://github.com/flare-collection/flare-redact/blob/main/docs/guide.md) · [3](https://github.com/flare-collection/flare-redact/blob/main/docker/README.md)</sub>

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

### Open Code Review (Alibaba)

🟡 situational · cli · official vendor (Alibaba) · ★ 59.8k (2026-12)

Code-review CLI and skills that combine deterministic checks with a model, usable locally or in CI.

| | |
| --- | --- |
| Use when | You need the same review locally and in CI, or with a model other than Claude. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Conflicts with | code-review |
| Notes | The delegate skill uses Claude's own model; the standalone `ocr` CLI needs a model key. Apache 2.0. |
| Source | <https://github.com/alibaba/open-code-review> |

```text
npx skills add alibaba/open-code-review -a claude-code
```

<sub>Evidence: [1](https://github.com/alibaba/open-code-review)</sub>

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

### security-audit (Cloudflare)

🟡 situational · skill · official vendor (Cloudflare) · ★ 89.4k (2026-12)

Multi-phase security audit of a repository in which separate agents verify each finding; output is machine-readable.

| | |
| --- | --- |
| Use when | A deep audit before launch of a codebase you own. |
| Avoid when | Quick checks on a diff — use security-guidance or code-review. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Requires | Node.js 18+, Git |
| Notes | Slow and token-heavy by design: the README reports about 40 minutes for one small repository. MIT. |
| Source | <https://github.com/cloudflare/security-audit-skill> |

```text
git clone https://github.com/cloudflare/security-audit-skill.git ~/src/security-audit-skill
mkdir -p ~/.claude/skills && cp -rL ~/src/security-audit-skill/skills/security-audit ~/.claude/skills/security-audit
```

<sub>Evidence: [1](https://github.com/cloudflare/security-audit-skill)</sub>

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

### Sentry engineering skills

🧺 cherry-pick · collection · official vendor (Sentry) · ★ 1.3k (2026-12)

32 skills Sentry's own team uses: PR writing, iterating on CI, finding bugs, Django access and performance review, GitHub Actions security.

| | |
| --- | --- |
| Use when | You want a tested PR or GitHub Actions review routine. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Some skills encode Sentry's house conventions. Separate from the `sentry` monitoring plugin. Apache 2.0. |
| Source | <https://github.com/getsentry/skills> |

```text
npx skills add getsentry/skills --skill iterate-pr gha-security-review -a claude-code
```

<sub>Evidence: [1](https://github.com/getsentry/skills)</sub>

### Trail of Bits skills

🧺 cherry-pick · collection · official vendor (Trail of Bits) · ★ 9.1k (2026-12)

48 security plugins from an audit firm: static analysis with CodeQL and Semgrep, differential review, variant analysis, fuzzing, supply-chain and smart-contract checks.

| | |
| --- | --- |
| Use when | Security review of your own code, or code you are authorised to audit. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Install single plugins, never the set. The gh-cli and modern-python plugins add hooks that intercept commands. CC BY-SA 4.0. |
| Source | <https://github.com/trailofbits/skills> |

```text
/plugin marketplace add trailofbits/skills
/plugin install differential-review@trailofbits
/plugin install static-analysis@trailofbits
```

<sub>Evidence: [1](https://github.com/trailofbits/skills)</sub>
