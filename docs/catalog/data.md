# Data analysis and documents

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-24 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [ClickHouse skills](#clickhouse-skills) | 🔵 recommended | plugin | low | none |
| [data (Anthropic)](#data-anthropic) | 🔵 recommended | plugin | low | none |
| [dbt skills](#dbt-skills) | 🔵 recommended | plugin | low | none |
| [document-skills (docx, pptx, xlsx, pdf)](#document-skills-docx-pptx-xlsx-pdf) | 🔵 recommended | plugin | low | none |
| [DuckDB skills](#duckdb-skills) | 🔵 recommended | plugin | low | none |
| [Databricks](#databricks) | 🟡 situational | plugin | medium | settings / hooks / CLAUDE.md |
| [Diagram Design](#diagram-design) | 🟡 situational | plugin | low | own folder |
| [doc-coauthoring (Anthropic example skill)](#doc-coauthoring-anthropic-example-skill) | 🟡 situational | skill | low | none |
| [Frontend Slides](#frontend-slides) | 🟡 situational | plugin | low | own folder |
| [PostHog plugin](#posthog-plugin) | 🟡 situational | plugin | medium | none |

### ClickHouse skills

🔵 recommended · plugin · official vendor (ClickHouse) · ★ 588 (2026-12)

Rules for ClickHouse schema design, queries and ingestion, plus architecture and client troubleshooting.

| | |
| --- | --- |
| Use when | The project uses ClickHouse. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Apache 2.0. |
| Source | <https://github.com/ClickHouse/agent-skills> |

```text
/plugin install clickhouse-best-practices@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/ClickHouse/agent-skills)</sub>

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

### dbt skills

🔵 recommended · plugin · official vendor (dbt Labs) · ★ 796 (2026-12)

dbt models, unit tests, the semantic layer, documentation, troubleshooting and platform migration.

| | |
| --- | --- |
| Use when | Analytics engineering with dbt. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Apache 2.0. |
| Source | <https://github.com/dbt-labs/dbt-agent-skills> |

```text
/plugin marketplace add dbt-labs/dbt-agent-skills
/plugin install dbt@dbt-agent-marketplace
```

<sub>Evidence: [1](https://github.com/dbt-labs/dbt-agent-skills)</sub>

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

### DuckDB skills

🔵 recommended · plugin · official vendor (DuckDB) · ★ 634 (2026-12)

Query, convert and explore local or S3 files with DuckDB, with documentation search.

| | |
| --- | --- |
| Use when | Analysing CSV, Parquet or JSON files too large to read into context. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Requires | DuckDB CLI (the plugin can install it) |
| Notes | MIT. |
| Source | <https://github.com/duckdb/duckdb-skills> |

```text
/plugin marketplace add duckdb/duckdb-skills
/plugin install duckdb-skills@duckdb-skills
```

<sub>Evidence: [1](https://github.com/duckdb/duckdb-skills)</sub>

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
| Conflicts with | archify, drawio-skill |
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

### PostHog plugin

🟡 situational · plugin · official vendor (PostHog) · ★ 109 (2026-12)

Product analytics, feature flags, experiments and error tracking from Claude Code.

| | |
| --- | --- |
| Use when | The product is instrumented with PostHog. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Requires | a PostHog account |
| Notes | Sending Claude Code sessions to PostHog is optional; the separate posthog-telemetry plugin does only that. MIT. |
| Source | <https://github.com/PostHog/ai-plugin> |

```text
/plugin install posthog@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/PostHog/ai-plugin)</sub>
