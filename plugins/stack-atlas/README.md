# stack-atlas

Picks, justifies and audits the plugins, skills and MCP servers a project needs, using the [Claude Code Atlas](https://github.com/NeGitNeGel/claude-code-atlas) catalog.

- **bootstrap** — reads the project, starts from the closest starter kit, looks for newer tools, scores every candidate on six criteria, shows a plan with each tool's cost, and records the decisions in `ATLAS.md`. You add the tools you approve; the plugin never adds third-party tools itself.
- **audit** — finds add-ons that conflict, cost more than they give, or no longer fit the project.

Each tool's source link, full notes and evidence are on its page in the Atlas.

The plugin is only instructions and a catalog: it contains no code and does nothing until you call a skill. MIT licensed.
