# Token efficiency and output style

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-17 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Graphify](#graphify) | 🟡 situational | skill | medium | settings / hooks / CLAUDE.md |
| [Ponytail](#ponytail) | 🟡 situational | plugin | high | none |
| [Caveman](#caveman) | 🔴 avoid | plugin | high | none |
| [RTK (Rust Token Killer)](#rtk-rust-token-killer) | 🔴 avoid | cli | high | settings / hooks / CLAUDE.md |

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
