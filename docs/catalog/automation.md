# Automation and integrations

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-17 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [CLI-Anything](#cli-anything) | 🟡 situational | plugin | low | own folder |
| [Composio](#composio) | 🟡 situational | mcp | medium | none |
| [n8n-MCP](#n8n-mcp) | 🟡 situational | mcp | medium | none |
| [Slack, Notion, Linear, Asana, Atlassian](#slack-notion-linear-asana-atlassian) | 🟡 situational | plugin | medium | none |
| [Zapier MCP](#zapier-mcp) | 🟡 situational | mcp | medium | none |

### CLI-Anything

🟡 situational · plugin · community (HKUDS)

Turns desktop software (GIMP, Blender…) into a CLI the agent can drive.

| | |
| --- | --- |
| Use when | Automating a specific desktop application that has no MCP server. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | yes |
| Source | <https://github.com/HKUDS/CLI-Anything> |

```text
/plugin marketplace add HKUDS/CLI-Anything
/plugin install cli-anything
```

<sub>Evidence: [1](https://www.skills.sh/terrylica/cc-skills/cli-anything) · [2](https://trendshift.io/repositories/22991)</sub>

### Composio

🟡 situational · mcp · official vendor (Composio)

One gateway to many SaaS apps.

| | |
| --- | --- |
| Use when | Many app integrations through one key. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Conflicts with | zapier |
| Source | <https://github.com/ComposioHQ/awesome-claude-plugins> |

```text
claude --plugin-dir ./connect-apps
```

<sub>Evidence: [1](https://github.com/ComposioHQ/awesome-claude-plugins)</sub>

### n8n-MCP

🟡 situational · mcp · community (czlonkowski)

Create, edit, test and run n8n workflows.

| | |
| --- | --- |
| Use when | You self-host n8n. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/czlonkowski/n8n-mcp> |

```text
# see the repo; needs your n8n instance URL and API key
```

<sub>Evidence: [1](https://apidog.com/blog/n8n-mcp-with-claude-code)</sub>

### Slack, Notion, Linear, Asana, Atlassian

🟡 situational · plugin · official vendor (each vendor)

Official integrations for team chat, notes, tasks and tickets.

| | |
| --- | --- |
| Use when | Only the apps the team actually uses. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install <slack|notion|linear|asana|atlassian>@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### Zapier MCP

🟡 situational · mcp · official vendor (Zapier)

Actions across 9,000+ apps, and recurring Zaps built by the agent.

| | |
| --- | --- |
| Use when | Connecting SaaS apps without writing integrations. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Conflicts with | composio |
| Source | <https://docs.zapier.com/mcp/home> |

```text
# follow docs.zapier.com/mcp/get-started/connect/claude-code (also an official Claude Code plugin)
```

<sub>Evidence: [1](https://docs.zapier.com/mcp/get-started/connect/claude-code)</sub>
