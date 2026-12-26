# Token efficiency and output style

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Claude HUD](#claude-hud) | 🟡 situational | plugin | low | settings / hooks / CLAUDE.md |
| [claude-mem](#claude-mem) | 🟡 situational | plugin | high | own folder |
| [Context Mode](#context-mode) | 🟡 situational | plugin | high | own folder |
| [Graphify](#graphify) | 🟡 situational | skill | medium | settings / hooks / CLAUDE.md |
| [Headroom](#headroom) | 🟡 situational | cli | low | settings / hooks / CLAUDE.md |
| [Ponytail](#ponytail) | 🟡 situational | plugin | high | none |
| [session-report](#session-report) | 🟡 situational | plugin | low | project files |
| [Caveman](#caveman) | 🔴 avoid | plugin | high | none |
| [RTK (Rust Token Killer)](#rtk-rust-token-killer) | 🔴 avoid | cli | high | settings / hooks / CLAUDE.md |

### Claude HUD

🟡 situational · plugin · community (Jarrod Watts) · ★ 29.4k (2026-12)

Status line that shows context use and subscription limits, with optional lines for tools, agents and todos.

| | |
| --- | --- |
| Use when | You work in the terminal and want to see context and limits filling up while you work. |
| Context cost | low |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | no |
| Needs your own machine | yes |
| Requires | Node.js 22.18+, Claude Code 2.1.260+ |
| Notes | It measures usage and does not reduce it. Replaces the current status line, after asking. Reads the session transcript locally; its README describes a restricted process without access to credentials or the network. MIT. |
| Source | <https://github.com/jarrodwatts/claude-hud> |

```text
/plugin marketplace add jarrodwatts/claude-hud
/plugin install claude-hud@claude-hud
# then, inside Claude Code: /hud
```

<sub>Evidence: [1](https://github.com/jarrodwatts/claude-hud)</sub>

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

### Context Mode

🟡 situational · plugin · community (mksglu) · ★ 43.7k (2026-12)

Keeps large tool output out of the context window: runs it in a sandbox, indexes it in local SQLite and returns only what is asked for.

| | |
| --- | --- |
| Use when | Sessions flooded by logs, big files or web pages. |
| Context cost | **high** |
| Writes to | own folder |
| Paid | optional |
| Needs your own machine | yes |
| Conflicts with | headroom |
| Notes | Hooks Bash, Read, Grep, WebFetch, Write and Edit calls. Savings figures are the author's own; no independent test found. Elastic License 2.0, not open source in the OSI sense; the hosted Gateway is a separate paid service. |
| Source | <https://github.com/mksglu/context-mode> |

```text
/plugin marketplace add mksglu/context-mode
/plugin install context-mode@context-mode
```

<sub>Evidence: [1](https://github.com/mksglu/context-mode)</sub>

### Graphify

🟡 situational · skill · community (safishamsi / Graphify-Labs)

Turns code, docs, PDFs and images into a queryable knowledge graph the agent consults instead of grepping.

| | |
| --- | --- |
| Use when | Large or unfamiliar codebases and architecture questions. |
| Avoid when | Small projects — the graph costs more to build than it saves. |
| Context cost | medium |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | no |
| Needs your own machine | no |
| Notes | `graphify claude install` writes a CLAUDE.md section and a PreToolUse hook; document extraction sends file contents to the model. |
| Source | <https://github.com/safishamsi/graphify> |

```text
pip install graphifyy && graphify install
# optional, makes Claude use it by default: graphify claude install
```

<sub>Evidence: [1](https://pypi.org/project/graphifyy/0.3.0/) · [2](https://github.com/Graphify-Labs/graphify)</sub>

### Headroom

🟡 situational · cli · community (Headroom Labs (Tejas Chopra)) · ★ 81.7k (2026-12)

Local proxy that compresses tool outputs, logs, JSON and files before they reach the model; `headroom wrap claude` launches Claude Code through it.

| | |
| --- | --- |
| Use when | Sessions dominated by large tool outputs — logs, JSON API responses, search results — where you hit context limits. |
| Avoid when | Prose-heavy or already-compact work, or setups where every request must reach Anthropic unmodified. |
| Context cost | low |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | optional |
| Needs your own machine | yes |
| Requires | Python 3.11+ |
| Conflicts with | context-mode |
| Notes | All model traffic passes through a local proxy. Its own benchmarks show 47–92% savings on tool-heavy workloads; the README says prose and dense output "compress very little". No independent test yet. `headroom learn` writes to CLAUDE.local.md (or CLAUDE.md), optional Serena is added to Claude's user-level MCP settings, and an anonymous telemetry beacon is on by default (the README explains how to switch it off). A paid Enterprise tier promises larger savings. |
| Source | <https://github.com/headroomlabs-ai/headroom> |

```text
uv tool install --python 3.13 "headroom-ai[all]"
headroom wrap claude
# undo: headroom unwrap claude
```

<sub>Evidence: [1](https://github.com/headroomlabs-ai/headroom) · [2](https://pypi.org/project/headroom-ai/0.32.1/) · [3](https://medium.com/@creativeaininja/headroom-can-cut-agent-context-by-up-to-95-heres-where-that-number-actually-holds-24a04ebf54dc)</sub>

### Ponytail

🟡 situational · plugin · community (DietrichGebert)

Stops the agent over-building; every reply ends with what was skipped and the risks.

| | |
| --- | --- |
| Use when | Local software projects where the agent tends to over-engineer. |
| Avoid when | Cloud sessions, `claude -p` and the VS Code chat panel — it does not run there. |
| Context cost | **high** |
| Writes to | none |
| Paid | no |
| Needs your own machine | yes |
| Conflicts with | caveman |
| Notes | Independent test (JetBrains, 80 paired tasks): code −15%, cost −10.3%, time −11%, against an advertised −54% code / −20% cost. |
| Source | <https://github.com/DietrichGebert/ponytail> |

```text
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail
```

<sub>Evidence: [1](https://blog.jetbrains.com/ai/2026/07/ponytail-skill-claude-tested/) · [2](https://gitee.com/devai/ponytail)</sub>

### session-report

🟡 situational · plugin · Anthropic (Anthropic)

Builds an HTML report of recent Claude Code usage from local transcripts, by project, skill, subagent and most expensive prompts.

| | |
| --- | --- |
| Use when | Usage is higher than expected and you want to see which projects, skills or prompts cause it. |
| Context cost | low |
| Writes to | **project files** |
| Paid | no |
| Needs your own machine | yes |
| Requires | Node.js |
| Notes | Covers the last seven days unless told otherwise. Saves the report in the current folder; it can quote your prompts, so keep it out of the repository. |
| Source | <https://github.com/anthropics/claude-plugins-official/tree/main/plugins/session-report> |

```text
/plugin install session-report@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/session-report)</sub>

### Caveman

🔴 avoid · plugin · community (Julius Brussee)

Makes the model answer in terse fragments; code and commands stay byte-exact.

| | |
| --- | --- |
| Avoid when | Adds ~1–1.5k input tokens per turn to save output tokens, and replies get harder to read. |
| Context cost | **high** |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | ponytail |
| Notes | Vendor reports 65% mean output reduction (range 22–87%); only prose is compressed, not input, context or thinking. |
| Source | <https://github.com/JuliusBrussee/caveman> |

```text
claude plugin marketplace add JuliusBrussee/caveman
claude plugin install caveman@caveman
```

<sub>Evidence: [1](https://docsearch.algolia.com/mcp/docs/repo/juliusbrussee/caveman) · [2](https://thenewstack.io/caveman-mode-token-savings/)</sub>

### RTK (Rust Token Killer)

🔴 avoid · cli · community (rtk-ai)

Rewrites shell commands through a proxy that compresses their output before the model reads it.

| | |
| --- | --- |
| Avoid when | Measured +7.6% cost at low effort and no gain at high effort; Claude Code's Read and Grep tools bypass it. |
| Context cost | **high** |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | no |
| Needs your own machine | no |
| Notes | Independent test (JetBrains): +7.6% cost at low effort, no difference at high effort, quality unchanged. |
| Source | <https://github.com/rtk-ai/rtk> |

```text
rtk init -g
```

<sub>Evidence: [1](https://blog.jetbrains.com/ruby/author/duuusha/r) · [2](https://github.com/Lyther/rtk)</sub>
