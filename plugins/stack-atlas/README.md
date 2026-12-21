# stack-atlas

Picks, justifies and audits the plugins, skills and MCP servers a project needs, using the [Claude Code Atlas](https://github.com/NeGitNeGel/claude-code-atlas) catalog.

- `/stack-atlas:bootstrap` — reads the project, starts from the closest starter kit, searches for newer tools, scores every candidate on six criteria, shows a plan with each tool's cost and source link, and records the decisions in `ATLAS.md`. You install the tools you approve; the plugin never installs third-party tools itself.
- `/stack-atlas:audit` — finds installed add-ons that conflict, cost more than they give, or no longer fit the project.

Install:

```text
/plugin marketplace add NeGitNeGel/claude-code-atlas
/plugin install stack-atlas@claude-code-atlas
```

No hooks, no MCP servers, nothing runs until you call a skill. MIT licensed.
