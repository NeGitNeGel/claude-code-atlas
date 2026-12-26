# Databases

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [ClickHouse skills](#clickhouse-skills) | 🔵 recommended | plugin | low | none |
| [DuckDB skills](#duckdb-skills) | 🔵 recommended | plugin | low | none |
| [Elastic skills](#elastic-skills) | 🔵 recommended | collection | low | none |
| [MongoDB skills](#mongodb-skills) | 🔵 recommended | plugin | low | none |
| [Neon skills](#neon-skills) | 🔵 recommended | plugin | medium | none |
| [Prisma skills](#prisma-skills) | 🔵 recommended | skill | low | none |
| [Redis skills](#redis-skills) | 🔵 recommended | plugin | medium | none |
| [Supabase agent skills](#supabase-agent-skills) | 🔵 recommended | skill | low | none |
| [pg-aiguide](#pg-aiguide) | 🟡 situational | plugin | low | none |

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

### Elastic skills

🔵 recommended · collection · official vendor (Elastic) · ★ 620 (2026-12)

Elasticsearch queries and index design, Kibana, observability and security detection rules.

| | |
| --- | --- |
| Use when | The project uses Elasticsearch or Kibana. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Notes | Five separate plugins; pick by product. Apache 2.0. |
| Source | <https://github.com/elastic/agent-skills> |

```text
claude plugin marketplace add https://github.com/elastic/agent-skills
claude plugin install elastic-elasticsearch@elastic-agent-skills
```

<sub>Evidence: [1](https://github.com/elastic/agent-skills)</sub>

### MongoDB skills

🔵 recommended · plugin · official vendor (MongoDB) · ★ 222 (2026-12)

Schema design, query tuning, connection settings, Atlas Search and natural-language queries.

| | |
| --- | --- |
| Use when | The project uses MongoDB. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Apache 2.0. |
| Source | <https://github.com/mongodb/agent-skills> |

```text
/plugin install mongodb@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/mongodb/agent-skills)</sub>

### Neon skills

🔵 recommended · plugin · official vendor (Neon) · ★ 129 (2026-12)

Neon serverless Postgres: connections, branching, auth and functions.

| | |
| --- | --- |
| Use when | The database is on Neon. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Requires | a Neon account |
| Notes | Plugin includes an MCP server. Apache 2.0. |
| Source | <https://github.com/neondatabase/agent-skills> |

```text
/plugin marketplace add neondatabase/agent-skills
/plugin install neon-postgres@neon
```

<sub>Evidence: [1](https://github.com/neondatabase/agent-skills)</sub>

### Prisma skills

🔵 recommended · skill · official vendor (Prisma) · ★ 87 (2026-12)

Prisma CLI, client API, database setup, driver adapters and version upgrades.

| | |
| --- | --- |
| Use when | The project uses Prisma ORM, especially when upgrading a major version. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | MIT. |
| Source | <https://github.com/prisma/skills> |

```text
npx skills add prisma/skills --skill prisma-cli prisma-client-api -a claude-code
```

<sub>Evidence: [1](https://github.com/prisma/skills)</sub>

### Redis skills

🔵 recommended · plugin · official vendor (Redis) · ★ 186 (2026-12)

Redis data modelling, search, clustering, connections, security and semantic caching.

| | |
| --- | --- |
| Use when | The project uses Redis for more than a simple cache. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Plugin includes a documentation MCP server; the skills-only install does not. MIT. |
| Source | <https://github.com/redis/agent-skills> |

```text
/plugin install redis-development@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/redis/agent-skills)</sub>

### Supabase agent skills

🔵 recommended · skill · official vendor (Supabase) · ★ 3.3k (2026-12)

Postgres best practices and Supabase development guidance as on-demand skills.

| | |
| --- | --- |
| Use when | Postgres schema or query work, on Supabase or elsewhere. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Guidance only; the `supabase` plugin connects to a live project. MIT. |
| Source | <https://github.com/supabase/agent-skills> |

```text
/plugin marketplace add supabase/agent-skills
/plugin install postgres-best-practices@supabase-agent-skills
```

<sub>Evidence: [1](https://github.com/supabase/agent-skills)</sub>

### pg-aiguide

🟡 situational · plugin · official vendor (Timescale) · ★ 1.9k (2026-12)

Postgres table design, migrations, hybrid search, pgvector, PostGIS and TimescaleDB guidance.

| | |
| --- | --- |
| Use when | Postgres with TimescaleDB, PostGIS, pgvector or hybrid search. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | The skills work alone; the plugin also adds a documentation MCP server. Apache 2.0. |
| Source | <https://github.com/timescale/pg-aiguide> |

```text
npx skills add timescale/pg-aiguide --skill postgres -a claude-code
```

<sub>Evidence: [1](https://github.com/timescale/pg-aiguide)</sub>
