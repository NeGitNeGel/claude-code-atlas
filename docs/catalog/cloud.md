# Cloud, infrastructure and observability

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [AWS Agent Toolkit](#aws-agent-toolkit) | 🔵 recommended | collection | medium | own folder |
| [Azure skills](#azure-skills) | 🔵 recommended | plugin | medium | none |
| [Elastic skills](#elastic-skills) | 🔵 recommended | collection | low | none |
| [Grafana skills](#grafana-skills) | 🔵 recommended | collection | low | none |
| [HashiCorp skills](#hashicorp-skills) | 🔵 recommended | plugin | low | none |
| [Netlify skills](#netlify-skills) | 🔵 recommended | plugin | medium | none |
| [Pulumi skills](#pulumi-skills) | 🔵 recommended | plugin | low | none |
| [Datadog skills](#datadog-skills) | 🟡 situational | plugin | medium | none |
| [PostHog plugin](#posthog-plugin) | 🟡 situational | plugin | medium | none |
| [Google skills](#google-skills) | 🧺 cherry-pick | collection | low | none |

### AWS Agent Toolkit

🔵 recommended · collection · official vendor (AWS) · ★ 3.9k (2026-12)

Official AWS plugins for core services, agents, data analytics and DevSecOps, with more than 180 skills.

| | |
| --- | --- |
| Use when | The project runs on AWS. |
| Context cost | medium |
| Writes to | own folder |
| Paid | optional |
| Needs your own machine | no |
| Requires | an AWS account, Python for the hooks |
| Notes | aws-core hooks Bash and AWS calls to catch leaked secrets. Add aws-agents or aws-data-analytics only when needed. Apache 2.0; AWS usage is billed. |
| Source | <https://github.com/aws/agent-toolkit-for-aws> |

```text
/plugin install aws-core@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/aws/agent-toolkit-for-aws)</sub>

### Azure skills

🔵 recommended · plugin · official vendor (Microsoft) · ★ 1.7k (2026-12)

Azure deployment, AKS, cost, observability and AI services, with MCP configuration.

| | |
| --- | --- |
| Use when | The project runs on Azure. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Requires | an Azure subscription |
| Notes | MIT; Azure usage is billed. |
| Source | <https://github.com/microsoft/azure-skills> |

```text
/plugin install azure@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/microsoft/azure-skills)</sub>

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

### Grafana skills

🔵 recommended · collection · official vendor (Grafana Labs) · ★ 343 (2026-12)

54 skills for dashboards, alerting, Loki, Tempo, Mimir, Alloy, k6 and plugin development.

| | |
| --- | --- |
| Use when | Monitoring runs on Grafana or Grafana Cloud. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Install grafana-core first; add lgtm, k6 or plugins as needed. Apache 2.0. |
| Source | <https://github.com/grafana/skills> |

```text
claude plugin marketplace add grafana/skills
claude plugin install grafana-core@grafana-skills
```

<sub>Evidence: [1](https://github.com/grafana/skills)</sub>

### HashiCorp skills

🔵 recommended · plugin · official vendor (HashiCorp) · ★ 959 (2026-12)

Terraform style, module refactoring, tests, policy and provider development, plus Packer images.

| | |
| --- | --- |
| Use when | Infrastructure is written in Terraform or images are built with Packer. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | MPL 2.0. |
| Source | <https://github.com/hashicorp/agent-skills> |

```text
claude plugin marketplace add hashicorp/agent-skills
claude plugin install terraform@hashicorp
```

<sub>Evidence: [1](https://github.com/hashicorp/agent-skills)</sub>

### Netlify skills

🔵 recommended · plugin · official vendor (Netlify) · ★ 63 (2026-12)

Netlify functions, edge functions, forms, blobs, database, identity, caching and deploys.

| | |
| --- | --- |
| Use when | The site is hosted on Netlify. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Requires | a Netlify account |
| Notes | Bundles MCP configuration. MIT. |
| Source | <https://github.com/netlify/context-and-tools> |

```text
/plugin install netlify-skills@claude-plugins-official
```

<sub>Evidence: [1](https://github.com/netlify/context-and-tools)</sub>

### Pulumi skills

🔵 recommended · plugin · official vendor (Pulumi) · ★ 85 (2026-12)

Pulumi authoring, components, secrets and migration from Terraform, CDK, CloudFormation or ARM.

| | |
| --- | --- |
| Use when | Infrastructure is written in Pulumi, or is moving to it. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Apache 2.0. |
| Source | <https://github.com/pulumi/agent-skills> |

```text
/plugin marketplace add pulumi/agent-skills
/plugin install pulumi
```

<sub>Evidence: [1](https://github.com/pulumi/agent-skills)</sub>

### Datadog skills

🟡 situational · plugin · official vendor (Datadog) · ★ 191 (2026-12)

Datadog agent setup, APM, logs, monitors, LLM observability and cloud integrations.

| | |
| --- | --- |
| Use when | Monitoring runs on Datadog. |
| Context cost | medium |
| Writes to | none |
| Paid | yes |
| Needs your own machine | no |
| Requires | a Datadog account |
| Notes | Large set (about 100 skills); prefer installing single skills. MIT. |
| Source | <https://github.com/datadog-labs/agent-skills> |

```text
claude plugin marketplace add datadog-labs/agent-skills
claude plugin install agent-skills@datadog-labs
```

<sub>Evidence: [1](https://github.com/datadog-labs/agent-skills)</sub>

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

### Google skills

🧺 cherry-pick · collection · official vendor (Google) · ★ 26.5k (2026-12)

Google's skill catalogue: BigQuery, Cloud SQL, AlloyDB, Firestore, GKE, Genkit and the agent platform.

| | |
| --- | --- |
| Use when | The project uses a specific Google Cloud product. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Requires | a Google Cloud project |
| Notes | More than 240 skills; install one plugin per product. Apache 2.0. |
| Source | <https://github.com/google/skills> |

```text
claude plugin marketplace add google/skills
claude plugin install bigquery@google-plugins
```

<sub>Evidence: [1](https://github.com/google/skills)</sub>
