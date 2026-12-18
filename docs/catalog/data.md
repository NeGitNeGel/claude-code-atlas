# Data analysis and documents

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-18 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [data (Anthropic)](#data-anthropic) | 🔵 recommended | plugin | low | none |
| [document-skills (docx, pptx, xlsx, pdf)](#document-skills-docx-pptx-xlsx-pdf) | 🔵 recommended | plugin | low | none |
| [Databricks](#databricks) | 🟡 situational | plugin | medium | settings / hooks / CLAUDE.md |
| [Diagram Design](#diagram-design) | 🟡 situational | plugin | low | own folder |
| [doc-coauthoring (Anthropic example skill)](#doc-coauthoring-anthropic-example-skill) | 🟡 situational | skill | low | none |
| [Frontend Slides](#frontend-slides) | 🟡 situational | plugin | low | own folder |

### data (Anthropic)

🔵 recommended · plugin · Anthropic (Anthropic)

SQL, statistical analysis, dashboards, and validation before sharing.

| | |
| --- | --- |
| Use when | Analysis work. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/knowledge-work-plugins> |

```text
/plugin marketplace add anthropics/knowledge-work-plugins
/plugin install data@knowledge-work-plugins
```

<sub>Evidence: [1](https://github.com/anthropics/knowledge-work-plugins)</sub>

### document-skills (docx, pptx, xlsx, pdf)

🔵 recommended · plugin · Anthropic (Anthropic)

Create and edit Word, PowerPoint, Excel and PDF files.

| | |
| --- | --- |
| Use when | The deliverable is an Office file or PDF. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/skills> |

```text
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
```

<sub>Evidence: [1](https://github.com/anthropics/skills)</sub>

### Databricks

🟡 situational · plugin · official vendor (Databricks)

CLI, Apps, Lakebase, Model Serving, Jobs, pipelines, serverless migration.

| | |
| --- | --- |
| Use when | Work on a Databricks workspace. |
| Context cost | medium |
| Writes to | **settings / hooks / CLAUDE.md** |
| Paid | yes |
| Needs your own machine | no |
| Notes | Registers PostToolUse, SessionStart and UserPromptSubmit hooks. |
| Source | <https://github.com/databricks/databricks-agent-skills> |

```text
# Anthropic Directory: /plugin → Discover → databricks
```

<sub>Evidence: [1](https://claude.com/plugins)</sub>

### Diagram Design

🟡 situational · plugin · community (Cathryn Lavery)

45 editorial diagram types as self-contained HTML/SVG, matched to your brand.

| | |
| --- | --- |
| Use when | Diagrams for docs, posts or slides. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | archify |
| Source | <https://github.com/cathrynlavery/diagram-design> |

```text
/plugin marketplace add cathrynlavery/diagram-design
/plugin install diagram-design@diagram-design
```

<sub>Evidence: [1](https://raw.githubusercontent.com/cathrynlavery/diagram-design/HEAD/README.md)</sub>

### doc-coauthoring (Anthropic example skill)

🟡 situational · skill · Anthropic (Anthropic)

Structured workflow for writing specs, proposals and decision docs with Claude — gathers context, drafts section by section, then tests the doc against a fresh reader.

| | |
| --- | --- |
| Use when | Writing technical specs, RFCs, proposals or decision documents that other people must act on. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Ships inside the example-skills plugin (12 skills). Loads only when you start a documentation task. |
| Source | <https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring> |

```text
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

<sub>Evidence: [1](https://github.com/anthropics/skills/blob/main/skills/doc-coauthoring/SKILL.md)</sub>

### Frontend Slides

🟡 situational · plugin · community (zarazhangrui)

Single-file animated HTML presentations; converts PPTX.

| | |
| --- | --- |
| Use when | A talk that will be published as a web page. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/zarazhangrui/frontend-slides> |

```text
/plugin marketplace add https://github.com/zarazhangrui/frontend-slides
/plugin install frontend-slides@frontend-slides
```

<sub>Evidence: [1](https://github.com/zarazhangrui/frontend-slides)</sub>
