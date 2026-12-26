# Code intelligence (language servers, codebase graphs)

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Context7](#context7) | 🔵 recommended | mcp | low | none |
| [Language server plugins (11 languages)](#language-server-plugins-11-languages) | 🔵 recommended | plugin | low | none |
| [Archify](#archify) | 🟡 situational | skill | low | own folder |
| [Graphify](#graphify) | 🟡 situational | skill | medium | settings / hooks / CLAUDE.md |
| [SpannerCG](#spannercg) | 🟡 situational | plugin | low | settings / hooks / CLAUDE.md |
| [Understand Anything](#understand-anything) | 🟡 situational | plugin | low | own folder |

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

### Language server plugins (11 languages)

🔵 recommended · plugin · Anthropic (Anthropic)

Go-to-definition, references and live type errors for TypeScript, Python, Go, Rust, C/C++, C#, Java, Kotlin, Lua, PHP and Swift.

| | |
| --- | --- |
| Use when | Any project in one of those languages; install only the project's own languages. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Requires | The language server binary for that language |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install typescript-lsp@claude-plugins-official
# others: pyright-lsp, gopls-lsp, rust-analyzer-lsp, clangd-lsp, csharp-lsp, jdtls-lsp, kotlin-lsp, lua-lsp, php-lsp, swift-lsp
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### Archify

🟡 situational · skill · community (tt-a1i)

Verifiable architecture, workflow and sequence diagrams compiled from a typed JSON spec.

| | |
| --- | --- |
| Use when | Documenting a real codebase's architecture. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Requires | Node.js |
| Conflicts with | diagram-design, drawio-skill |
| Source | <https://github.com/tt-a1i/archify> |

```text
npx skills add tt-a1i/archify -g
```

<sub>Evidence: [1](https://betterstack.com/community/guides/ai/archify-architecture/)</sub>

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

### SpannerCG

🟡 situational · plugin · official vendor (Google Cloud) · ★ 3.5k (2026-12)

One code graph shared by a whole team, held in Google Cloud Spanner: source, call paths and change impact in a single query.

| | |
| --- | --- |
| Use when | A team on Google Cloud that wants one shared index across many or large repositories. |
| Avoid when | A single developer or a small project — the built-in search or a local graph tool is simpler and costs nothing to host. |
| Context cost | low |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | yes |
| Needs your own machine | no |
| Requires | Node.js 22.16+, A Cloud Spanner instance or a local Spanner Omni container |
| Notes | Spanner is billed by Google Cloud; the shared setup uses an Enterprise edition instance. The local Spanner Omni route is meant for trying it out and has its own edition terms. Derived from CodeGraph; Google's token savings figures are its own tests. MIT. |
| Source | <https://github.com/cloudspannerecosystem/spannercg> |

```text
claude plugin marketplace add cloudspannerecosystem/spannercg
claude plugin install spannercg@spannercg
```

<sub>Evidence: [1](https://github.com/cloudspannerecosystem/spannercg) · [2](https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner)</sub>

### Understand Anything

🟡 situational · plugin · community (Egonex / KnowifyLab) · ★ 97.7k (2026-12)

Analyses a codebase into an interactive map of files, functions and dependencies, with guided tours, plain-language explanations and change-impact views.

| | |
| --- | --- |
| Use when | People need to learn a large, unfamiliar codebase or explain it to newcomers. |
| Avoid when | Small projects, or when only the agent needs the graph — Graphify is aimed at that. |
| Context cost | low |
| Writes to | own folder |
| Paid | optional |
| Needs your own machine | no |
| Requires | Node.js |
| Notes | The first analysis reads the whole codebase and can use many tokens; later runs cover changed files only. Hooks run at session start and after shell commands, but updating the map after commits is off until you enable it. Checks for a new release once a day. Formerly at Egonex-AI. The hosted sharing service is paid. MIT. |
| Source | <https://github.com/KnowifyLab/Understand-Anything> |

```text
/plugin marketplace add KnowifyLab/Understand-Anything
/plugin install understand-anything@understand-anything
```

<sub>Evidence: [1](https://github.com/KnowifyLab/Understand-Anything)</sub>
