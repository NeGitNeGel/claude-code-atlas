# Automation and integrations

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-26 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [CLI-Anything](#cli-anything) | 🟡 situational | plugin | low | own folder |
| [Composio](#composio) | 🟡 situational | mcp | medium | none |
| [Craft Anything](#craft-anything) | 🟡 situational | app | medium | project files |
| [Google Workspace CLI](#google-workspace-cli) | 🟡 situational | cli | low | none |
| [n8n-MCP](#n8n-mcp) | 🟡 situational | mcp | medium | none |
| [Notion skills](#notion-skills) | 🟡 situational | skill | low | none |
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

### Craft Anything

🟡 situational · app · community (ArtCraft (storytold)) · ★ 56.1k (2026-12)

Studies a website, app or game, has Claude Code build a new version of it, then compares the result with the original and refines it. Desktop app, CLI and MCP server.

| | |
| --- | --- |
| Use when | Rebuilding or migrating a website, app or game that you own or have permission to examine. |
| Avoid when | Copying someone else's product — copyright, trademark and licence-terms risk. |
| Context cost | medium |
| Writes to | **project files** |
| Paid | optional |
| Needs your own machine | yes |
| Requires | a signed-in Claude Code for building; inspecting needs no AI, optional: Ghidra for deeper study of programs; a fal.ai key for generated pictures and 3D models |
| Notes | Early alpha. Auto mode is on by default, so the builder runs most commands without asking; turn it off in Settings → Safety to be asked. The default clean-room mode works only from what is visible from outside, but it is a rule and not a sandbox; Deep mode reads the original's code. Has 320 tools, offered to an agent in groups; Deep builds load them all. Connecting it to Claude Code adds an MCP server and a skill to the user's configuration. MIT or Apache 2.0. |
| Source | <https://github.com/storytold/craft-anything> |

```text
# app for Windows, macOS or Linux: https://github.com/storytold/craft-anything/releases
# optional, connects it to Claude Code: craft-anything-cli setup
```

<sub>Evidence: [1](https://github.com/storytold/craft-anything) · [2](https://github.com/storytold/craft-anything/blob/main/docs/claude-code.md) · [3](https://github.com/storytold/craft-anything/blob/main/docs/STATUS.md)</sub>

### Google Workspace CLI

🟡 situational · cli · community (googleworkspace) · ★ 32.9k (2026-12)

Command-line access to Gmail, Drive, Docs, Sheets, Calendar and Chat, with a skill for each service.

| | |
| --- | --- |
| Use when | Scripts or agents that work with Google Workspace from a terminal. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | yes |
| Requires | a Google account with OAuth set up |
| Notes | The repository describes itself as a community CLI. It can send mail and change files, so grant the narrowest scopes. Apache 2.0. |
| Source | <https://github.com/googleworkspace/cli> |

```text
npx skills add https://github.com/googleworkspace/cli/tree/main/skills/gws-drive -a claude-code
```

<sub>Evidence: [1](https://github.com/googleworkspace/cli)</sub>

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

### Notion skills

🟡 situational · skill · official vendor (Notion) · ★ 195 (2026-12)

Working with Notion through its CLI, and building Notion apps.

| | |
| --- | --- |
| Use when | Docs or tasks live in Notion and you prefer a CLI to the MCP server. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Requires | a Notion workspace |
| Notes | MIT. The Notion MCP plugin is in the official marketplace as `notion`. |
| Source | <https://github.com/makenotion/skills> |

```text
npx skills add makenotion/skills --skill notion-cli -a claude-code
```

<sub>Evidence: [1](https://github.com/makenotion/skills)</sub>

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
